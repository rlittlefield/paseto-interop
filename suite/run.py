#!/usr/bin/env python3
"""Build the adapters, run every job, and write the results. Runs inside the VM, or on GitHub."""

import argparse
import base64
import concurrent.futures
import hashlib
import json
import os
import pathlib
import queue
import subprocess
import threading
import time
import urllib.request

import judge
import report

ROOT = pathlib.Path(__file__).resolve().parent.parent
BUILD = pathlib.Path(os.environ.get("INTEROP_BUILD", "/opt/interop/build"))
MATRIX_REPO = "paragonie/paseto-io"
MATRIX_PATH = "data/implementations.json"
VECTORS_REPO = "paseto-standard/test-vectors"
VECTORS_COMMIT = "ab6a5cc6cb5ce3a833051e299a9e4e60db426699"

VERSIONS = ("v1", "v2", "v3", "v4", "v5", "v6")
TOKEN_FEATURES = [f"{v}.{p}" for v in VERSIONS for p in ("local", "public")]
S_SAMPLES = 30
PASERK_TYPES = ["local", "secret", "public", "lid", "sid", "pid"]

TIMES = {
    "iat": "2026-01-01T00:00:00+00:00",
    "nbf": "2026-01-01T00:00:00+00:00",
    "exp": "2099-01-01T00:00:00+00:00",
}
CASES = {
    "basic": {"payload": {"sub": "interop", **TIMES}},
    "claims": {
        "payload": {
            "sub": "héllo 世界 \U0001f511",
            "admin": True,
            "nothing": None,
            "count": 42,
            "nested": {"list": [1, "two", {"three": 3}]},
            **TIMES,
        }
    },
    "json-footer": {
        "payload": {"sub": "interop", **TIMES},
        "footer": '{"kid":"interop-key"}',
    },
    "text-footer": {
        "payload": {"sub": "interop", **TIMES},
        "footer": "interop footer",
    },
    "implicit": {
        "payload": {"sub": "interop", **TIMES},
        "implicit": '{"tenant":"interop"}',
    },
}


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": "paseto-interop"})
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read()


def load_matrix(path):
    if path:
        return json.loads(pathlib.Path(path).read_text()), f"file {path}"
    remote = ["git", "ls-remote", "--exit-code", f"https://github.com/{MATRIX_REPO}", "refs/heads/master"]
    commit = subprocess.run(remote, check=True, capture_output=True, text=True).stdout.split()[0]
    raw = f"https://raw.githubusercontent.com/{MATRIX_REPO}/{commit}/{MATRIX_PATH}"
    return json.loads(fetch(raw)), commit


def pem_to_hex(pem):
    body = "".join(line for line in pem.splitlines() if "-----" not in line)
    return base64.b64decode(body).hex()


def load_vectors():
    """The official token vectors, as decode jobs with what each should give."""
    jobs = []
    for version in VERSIONS:
        url = f"https://raw.githubusercontent.com/{VECTORS_REPO}/{VECTORS_COMMIT}/{version}.json"
        for test in json.loads(fetch(url))["tests"]:
            purpose = test["token"].split(".")[1]
            if not test["token"].startswith(version + "."):
                continue  # checks that a key isn't used for another version
            if purpose == "local":
                key, pem = test.get("key"), None
            else:
                key, pem = test.get("public-key"), test.get("public-key-pem")
                if key and "-----" in key:
                    key, pem = pem_to_hex(key), key
            if not key:
                continue  # checks that a key isn't used for another purpose
            jobs.append(
                {
                    "op": "decode",
                    "feature": f"{version}.{purpose}",
                    "case": test["name"],
                    "kind": "bad-vector" if test["expect-fail"] else "vector",
                    "version": version,
                    "purpose": purpose,
                    "token": test["token"],
                    "footer": test["footer"],
                    # some v1 and v2 vectors give one, only to show that it's ignored
                    "implicit": test["implicit-assertion"] if version not in ("v1", "v2") else "",
                    "key": key,
                    "pem": pem,
                    "expected": test.get("payload"),
                    "comment": test.get("comment"),
                }
            )
    return jobs


# --- Adapters ---------------------------------------------------------------


def digest(adapter_dir):
    """A hash of everything that goes into an adapter's build."""
    total = hashlib.sha256()
    for folder in (adapter_dir, ROOT / "adapters" / "_shared"):
        for path in sorted(folder.rglob("*")):
            if path.is_file():
                total.update(str(path.relative_to(ROOT)).encode() + b"\0")
                total.update(path.read_bytes() + b"\0")
    total.update((ROOT / "vm" / "provision.sh").read_bytes())
    return total.hexdigest()


def environment(adapter):
    return {**os.environ, "OUT": str(adapter["out"]), "LANG": "C.UTF-8", "LC_ALL": "C.UTF-8"}


def build(adapter):
    out, stamp = adapter["out"], adapter["out"] / ".built"
    wanted = digest(adapter["dir"])
    if not (stamp.exists() and stamp.read_text() == wanted):
        out.mkdir(parents=True, exist_ok=True)
        stamp.unlink(missing_ok=True)
        (out / "VERSION").unlink(missing_ok=True)
        started = time.time()
        with open(out / "build.log", "w") as log:
            code = subprocess.run(
                ["bash", "-euo", "pipefail", "build.sh"],
                cwd=adapter["dir"],
                env=environment(adapter),
                stdin=subprocess.DEVNULL,
                stdout=log,
                stderr=subprocess.STDOUT,
            ).returncode
        seconds = round(time.time() - started)
        if code:
            tail = (out / "build.log").read_text(errors="replace").strip().splitlines()[-15:]
            adapter["build_error"] = "\n".join(tail)
            print(f"  {adapter['name']}: BUILD FAILED ({seconds}s)\n    " + "\n    ".join(tail), flush=True)
            return
        stamp.write_text(wanted)
        print(f"  {adapter['name']}: built ({seconds}s)", flush=True)
    version = out / "VERSION"
    adapter["version"] = version.read_text().strip() if version.exists() else "unknown"


def run_jobs(adapter, jobs, idle=120, max_restarts=20):
    """Run jobs through one adapter. If it dies or hangs, blame that job and carry on."""
    answers, waiting, restarts = {}, list(jobs), 0
    hidden = ("expected", "feature", "case", "kind", "producer", "comment")
    while waiting:
        if restarts > max_restarts:
            for job in waiting:
                answers[job["id"]] = {"error": "not run: the adapter kept crashing"}
            break
        log_path = adapter["out"] / "run.log"
        with open(log_path, "ab") as log:
            log_start = log.tell()
            process = subprocess.Popen(
                adapter["run"],
                cwd=adapter["dir"],
                env=environment(adapter),
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=log,
                encoding="utf-8",
                errors="replace",
            )
        lines = queue.Queue()

        def read():
            for line in process.stdout:
                lines.put(line)
            lines.put(None)

        def write(batch=tuple(waiting)):
            try:
                for job in batch:
                    visible = {k: v for k, v in job.items() if k not in hidden}
                    process.stdin.write(json.dumps(visible) + "\n")
                process.stdin.close()
            except (BrokenPipeError, ValueError):
                # It died. Send what's still buffered nowhere, so that closing doesn't fail too.
                with open(os.devnull, "wb") as nowhere:
                    os.dup2(nowhere.fileno(), process.stdin.fileno())
                process.stdin.close()

        threading.Thread(target=read, daemon=True).start()
        threading.Thread(target=write, daemon=True).start()

        problem = None
        pending = {job["id"] for job in waiting}
        while pending:
            try:
                line = lines.get(timeout=idle)
            except queue.Empty:
                problem = f"hung for {idle}s"
                break
            if line is None:
                break
            try:
                answer = json.loads(line)
                pending.remove(answer["id"])
            except (ValueError, KeyError, TypeError):
                continue
            answers[answer["id"]] = answer
        process.kill()
        code = process.wait()
        waiting = [job for job in waiting if job["id"] not in answers]
        if waiting:
            with open(log_path, "rb") as log:
                log.seek(log_start)
                tail = log.read().decode(errors="replace").strip().splitlines()[-3:]
            problem = problem or f"crashed (exit {code})"
            answers[waiting.pop(0)["id"]] = {"error": " | ".join([problem, *tail]), "crashed": True}
            restarts += 1
    return answers


def run_everywhere(work, workers):
    """Run {adapter name: jobs} in parallel. Gives {(adapter name, job id): answer}."""
    results = {}
    with concurrent.futures.ThreadPoolExecutor(workers) as pool:
        futures = {
            name: pool.submit(run_jobs, adapter, jobs) for name, (adapter, jobs) in work.items()
        }
        for name, future in futures.items():
            for job_id, answer in future.result().items():
                results[name, job_id] = answer
    return results


# --- Jobs -------------------------------------------------------------------


def number(jobs):
    for index, job in enumerate(jobs):
        job["id"] = index
    return jobs


def encode_jobs(keys):
    jobs = []
    for feature in TOKEN_FEATURES:
        version, purpose = feature.split(".")
        key = keys[version]
        for case, spec in CASES.items():
            if case == "implicit" and version in ("v1", "v2"):
                continue  # added in v3
            job = {
                "op": "encode",
                "feature": feature,
                "case": case,
                "kind": "encode",
                "version": version,
                "purpose": purpose,
                "payload": json.dumps(spec["payload"], ensure_ascii=False, separators=(",", ":")),
                "footer": spec.get("footer", ""),
                "implicit": spec.get("implicit", ""),
            }
            if purpose == "local":
                job["key"] = key["local"]
            else:
                job |= {"key": key["secret"], "pem": key.get("secret_pem"), "public": key["public"]}
            jobs.append(job)
            if feature == "v3.public" and case == "basic":
                # Only to see whether the library makes high S, low S or both. Each has its own
                # payload, as many libraries always sign the same payload the same way.
                for sample in range(S_SAMPLES):
                    payload = json.dumps({"sample": sample, **TIMES}, separators=(",", ":"))
                    jobs.append(job | {"kind": "s-sample", "payload": payload})
    return number(jobs)


def decode_job(encoded, token, producer, keys, key_set="main"):
    version, purpose = encoded["version"], encoded["purpose"]
    key = keys[version] if key_set == "main" else keys[version]["other"]
    job = {name: encoded[name] for name in ("feature", "case", "version", "purpose", "footer", "implicit")}
    job |= {"op": "decode", "kind": "token", "token": token, "producer": producer}
    job["expected"] = encoded["payload"]
    if purpose == "local":
        job["key"] = key["local"]
    else:
        job |= {"key": key["public"], "pem": key.get("public_pem")}
    return job


def forgeries(good, keys):
    """Tokens that every library must reject, made from ones known to be good."""
    jobs = []
    for encoded, token, producer in good:
        base = decode_job(encoded, token, producer, keys) | {"kind": "forgery", "expected": None}
        parts = token.split(".")
        if encoded["case"] == "basic":
            at = len(parts[2]) // 2
            flipped = "A" if parts[2][at] != "A" else "B"
            body = parts[2][:at] + flipped + parts[2][at + 1 :]
            jobs.append(base | {"case": "altered body", "token": ".".join([*parts[:2], body])})
            wrong = decode_job(encoded, token, producer, keys, "other")
            jobs.append(wrong | {"kind": "forgery", "expected": None, "case": "wrong key"})
        elif encoded["case"] == "json-footer":
            footer = encoded["footer"].replace("interop", "altered")
            tail = base64.urlsafe_b64encode(footer.encode()).decode().rstrip("=")
            jobs.append(
                base | {"case": "altered footer", "footer": footer, "token": ".".join([*parts[:3], tail])}
            )
        elif encoded["case"] == "implicit":
            other = encoded["implicit"].replace("interop", "altered")
            jobs.append(base | {"case": "wrong implicit assertion", "implicit": other})
            jobs.append(base | {"case": "missing implicit assertion", "implicit": ""})
    return jobs


def s_form_jobs(good, keys):
    """Good v3.public tokens with a low S and with a high S.

    If (r, s) is a valid ECDSA signature then so is (r, n - s). The reference implementation only
    accepts the low one. The official vectors only have low S, and none tests for high S.
    """
    jobs = []
    for encoded, token, producer in good:
        if encoded["feature"] != "v3.public" or encoded["case"] != "basic":
            continue
        head, body = token.rsplit(".", 1)
        raw = base64.urlsafe_b64decode(body + "=" * (-len(body) % 4))
        s = int.from_bytes(raw[-48:], "big")
        for case, value in (("low S", min(s, judge.P384_N - s)), ("high S", max(s, judge.P384_N - s))):
            made = f"{head}.{judge.b64(raw[:-48] + value.to_bytes(48, 'big'))}"
            jobs.append(decode_job(encoded, made, producer, keys) | {"kind": "s-form", "case": case})
    return jobs


def paserk_jobs(keys):
    jobs = []
    for version in VERSIONS:
        for kind in PASERK_TYPES:
            source = {"local": "local", "lid": "local", "secret": "secret", "sid": "secret"}.get(kind, "public")
            key = keys[version][source]
            job = {
                "version": version,
                "type": kind,
                "feature": "paserk",
                "case": f"k{version[1]}.{kind}",
                "kind": "paserk",
            }
            text = judge.paserk(version, kind, key)
            jobs.append(
                job | {"op": "paserk-encode", "key": key, "pem": keys[version].get(source + "_pem"), "expected": text}
            )
            if kind in ("local", "secret", "public"):
                jobs.append(job | {"op": "paserk-decode", "paserk": text, "expected": key})
    return number(jobs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--matrix", help="use this file rather than paseto.io's current list")
    parser.add_argument("--only", help="run only these adapters (comma separated)")
    parser.add_argument("--results", default=str(ROOT / "results"))
    parser.add_argument("--workers", type=int, default=4)
    options = parser.parse_args()

    matrix, matrix_source = load_matrix(options.matrix)
    vectors = load_vectors()
    keys = json.loads((ROOT / "suite" / "keys.json").read_text())

    adapters = {}
    for path in sorted((ROOT / "adapters").glob("*/adapter.json")):
        name = path.parent.name
        if options.only and name not in options.only.split(","):
            continue
        adapters[name] = json.loads(path.read_text()) | {"name": name, "dir": path.parent, "out": BUILD / name}

    print(f"Building {len(adapters)} adapters", flush=True)
    with concurrent.futures.ThreadPoolExecutor(3) as pool:
        list(pool.map(build, adapters.values()))
    ready = {name: a for name, a in adapters.items() if "build_error" not in a}
    for adapter in ready.values():
        (adapter["out"] / "run.log").unlink(missing_ok=True)

    def mine(adapter, jobs):
        versions = {feature.split(".")[0] for feature in adapter["features"]}
        return [
            job
            for job in jobs
            if job["feature"] in adapter["features"]
            # k5 and k6 keys are only for libraries with v5 or v6 tokens
            and (job["version"] in versions or job["version"] not in ("v5", "v6"))
        ]

    def everywhere(jobs):
        return run_everywhere({n: (a, mine(a, jobs)) for n, a in ready.items()}, options.workers)

    print("Creating tokens", flush=True)
    encoded = encode_jobs(keys)
    created = everywhere(encoded)

    print("Reading each other's tokens, and the official test vectors", flush=True)
    tokens = []
    for (name, job_id), answer in sorted(created.items()):
        if answer.get("token") and encoded[job_id]["kind"] == "encode":
            tokens.append(decode_job(encoded[job_id], answer["token"], name, keys))
    reads = number(tokens + vectors)
    read = everywhere(reads)

    outcome = judge.Outcome(ready, encoded, created, reads, read)

    print("Checking altered tokens, and low and high S", flush=True)
    samples = outcome.good_samples()
    checks = number(forgeries(samples, keys) + s_form_jobs(samples, keys))
    checked = everywhere(checks)

    print("Checking PASERK", flush=True)
    serialized = paserk_jobs(keys)
    paserks = everywhere(serialized)

    outcome.add_checks(checks, checked)
    outcome.add_paserk(serialized, paserks)
    results = judge.results(outcome, matrix, adapters, TOKEN_FEATURES)
    results["sources"] = {
        "matrix": f"{MATRIX_REPO}@{matrix_source}",
        "vectors": f"{VECTORS_REPO}@{VECTORS_COMMIT}",
        "date": time.strftime("%Y-%m-%d", time.gmtime()),
    }

    folder = pathlib.Path(options.results)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "results.json").write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n")
    (folder / "report.md").write_text(report.render(results))
    print(report.summary(results), flush=True)
    if len(ready) < len(adapters):
        raise SystemExit(1)  # what the tests find isn't a failure, but a broken build is


if __name__ == "__main__":
    main()
