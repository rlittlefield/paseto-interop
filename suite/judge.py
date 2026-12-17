"""Decide, from the raw answers, what works.

paragonie/paseto is the reference implementation (its adapter.json says so), so a token counts as
good when that accepts it with the right contents. It can't judge its own tokens, or v1 and v2,
which it no longer has. Those count as good when most of the libraries that read them accept them.
Only libraries that read all the official test vectors for that feature get a vote, as long as
there are any. A library is never its own judge.

Every ECDSA signature has a low S and a high S form, and the reference only accepts low S. Which one
a library makes is usually up to chance, so that's judged on its own, from many signatures, and not
by whether one token was accepted.
"""

import base64
import collections
import datetime
import hashlib
import json


# The order of P-384, for telling low S from high S.
P384_N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFC7634D81F4372DDF581A0DB248B0A77AECEC196ACCC52973


def b64(data):
    return base64.urlsafe_b64encode(data).decode().rstrip("=")


def paserk(version, kind, key):
    """The right PASERK for a key, worked out here so that no library is the reference."""
    header = f"k{version[1]}."
    plain = {"lid": "local", "sid": "secret", "pid": "public"}.get(kind, kind)
    text = f"{header}{plain}.{b64(bytes.fromhex(key))}"
    if kind == plain:
        return text
    data = f"{header}{kind}.{text}".encode()
    if version in ("v1", "v3", "v5"):
        hashed = hashlib.sha384(data).digest()[:33]
    else:
        hashed = hashlib.blake2b(data, digest_size=33).digest()
    return f"{header}{kind}.{b64(hashed)}"


def same_json(left, right):
    if left == right:
        return True
    try:
        return json.loads(left) == json.loads(right)
    except (TypeError, ValueError):
        return False


def same_claims(left, right):
    """The same JSON, where +00:00 and Z are the same in times, as some libraries rewrite them."""
    if same_json(left, right):
        return True
    try:
        left, right = json.loads(left), json.loads(right)
        for claims in (left, right):
            for name in {"exp", "nbf", "iat"} & claims.keys():
                claims[name] = datetime.datetime.fromisoformat(claims[name])
        return left == right
    except (AttributeError, TypeError, ValueError):
        return False


def read_problem(job, answer):
    """Why this answer to a decode job is wrong, or None if it's right."""
    if "error" in answer:
        return answer["error"] or "failed without a message"
    if not same_claims(answer.get("payload"), job["expected"]):
        return f"wrong payload: {str(answer.get('payload'))[:200]}"
    footer = answer.get("footer")
    if footer is not None and not same_json(footer, job["footer"]):
        return f"wrong footer: {str(footer)[:200]}"
    return None


def token_problem(job, token):
    """What can be seen to be wrong with a token without reading it, or None."""
    parts = token.split(".")
    if ".".join(parts[:2]) != job["feature"]:
        return f"made a {'.'.join(parts[:2])[:20]} token"
    footer = parts[3] if len(parts) > 3 else ""
    if footer != b64(job["footer"].encode()):
        return "changed the footer"
    return None


class Outcome:
    def __init__(self, adapters, encoded, created, reads, read):
        self.adapters, self.encoded, self.created = adapters, encoded, created
        self.reads, self.read = reads, read
        self.forged, self.s_forms, self.checked = [], [], {}
        self.paserk_jobs, self.paserks = [], {}
        self.trusted = self._trusted()
        self.votes, self.good = self._vote()

    def _trusted(self):
        trusted = collections.defaultdict(set)
        for name, adapter in self.adapters.items():
            for feature in adapter["features"]:
                jobs = [j for j in self.reads if j["kind"] == "vector" and j["feature"] == feature]
                if jobs and all(read_problem(j, self.read[name, j["id"]]) is None for j in jobs):
                    trusted[feature].add(name)
        return trusted

    def _vote(self):
        votes, good = {}, {}
        for job in self.reads:
            if job["kind"] != "token":
                continue
            library = self.adapters[job["producer"]]["library"]
            readers = [
                name
                for name, adapter in self.adapters.items()
                if job["feature"] in adapter["features"]
                and adapter["library"] != library
                and not self.read[name, job["id"]].get("unsupported")
            ]
            readers = [name for name in readers if name in self.trusted[job["feature"]]] or readers
            if not has_high_s(job):
                readers = [n for n in readers if self.adapters[n].get("reference")] or readers
            accepted = [n for n in readers if read_problem(job, self.read[n, job["id"]]) is None]
            key = job["producer"], job["feature"], job["case"]
            votes[key] = (len(accepted), len(readers))
            good[key] = (
                len(accepted) * 2 > len(readers) and token_problem(job, job["token"]) is None
            )
        return votes, good

    def good_samples(self):
        """For each feature and case, one good token from each of two producers."""
        found = collections.defaultdict(list)
        by_case = {(job["feature"], job["case"]): job for job in self.encoded if job["kind"] == "encode"}
        for job in self.reads:
            if job["kind"] != "token":
                continue
            feature_case = job["feature"], job["case"]
            if self.good[job["producer"], *feature_case] and len(found[feature_case]) < 2:
                found[feature_case].append((by_case[feature_case], job["token"], job["producer"]))
        return [sample for samples in found.values() for sample in samples]

    def add_checks(self, jobs, answers):
        self.forged = [job for job in jobs if job["kind"] == "forgery"]
        self.s_forms = [job for job in jobs if job["kind"] == "s-form"]
        self.checked = answers

    def add_paserk(self, jobs, answers):
        self.paserk_jobs, self.paserks = jobs, answers


LOW_S_ONLY = "only with a low S"

# What some official v3 and v4 vectors that must fail are testing. The v5 and v6 ones say it themselves.
BAD_VECTORS = {
    "3-F-4": "base64url with stray bits at the end",
    "4-F-4": "base64url with stray bits at the end",
    "3-F-5": "base64url with = padding",
    "4-F-5": "base64url with = padding",
}


def short(text, limit=160):
    text = " ".join(str(text).split())
    return text if len(text) <= limit else text[: limit - 1] + "…"


def judge_tokens(outcome, name, feature):
    """One library's results for one token feature."""
    problems, cases = [], {}
    made_basic = False

    for job in (j for j in outcome.encoded if j["feature"] == feature and j["kind"] == "encode"):
        answer = outcome.created[name, job["id"]]
        case = job["case"]
        entry = cases[case] = {"creates": False, "reads": [0, 0]}
        if "token" not in answer:
            verb = "doesn't support" if answer.get("unsupported") else "can't create"
            problems.append(f"{verb} {case}: {short(answer.get('error'))}")
            continue
        accepted, readers = outcome.votes[name, feature, case]
        visible = token_problem(job, answer["token"])
        if outcome.good[name, feature, case]:
            entry["creates"] = True
            made_basic |= case == "basic"
        elif visible:
            problems.append(f"creates wrong {case} tokens: {visible}")
        elif readers:
            problems.append(f"creates {case} tokens that others reject ({accepted} of {readers} accept them)")
        else:
            entry["creates"] = None
            problems.append(f"nothing else here can check its {case} tokens")

    s_result, s_problems = judge_s(outcome, name) if feature == "v3.public" else (None, [])
    needs_low_s = s_result and s_result["reads low S"] and s_result["reads high S"] is False

    failures = collections.defaultdict(list)
    pairs = {}
    for job in outcome.reads:
        if job["feature"] != feature or job["kind"] != "token":
            continue
        problem = read_problem(job, outcome.read[name, job["id"]])
        if needs_low_s and "high" in s_made(outcome, job["producer"]):
            if problem is None or has_high_s(job):
                # That's the other library's problem, and is listed there.
                pairs.setdefault(job["producer"], {})[job["case"]] = LOW_S_ONLY
                continue
        pairs.setdefault(job["producer"], {})[job["case"]] = short(problem) if problem else True
        if not outcome.good[job["producer"], feature, job["case"]]:
            continue
        entry = cases[job["case"]]["reads"]
        entry[1] += 1
        if problem is None:
            entry[0] += 1
        else:
            failures[job["case"]].append((job["producer"], problem, outcome.read[name, job["id"]]))
    for case, failed in failures.items():
        total = cases[case]["reads"][1]
        who = "all" if len(failed) == total else ", ".join(producer for producer, _, _ in failed)
        verb = "doesn't support reading" if failed[0][2].get("unsupported") else "can't read"
        problems.append(f"{verb} {case} tokens from {who}: {short(failed[0][1])}")
    good, total = cases["basic"]["reads"]
    read_basic = good * 2 > total

    counts, comments = {}, {}
    for kind, label in (("vector", "vectors"), ("bad-vector", "bad_vectors")):
        jobs = [j for j in outcome.reads if j["feature"] == feature and j["kind"] == kind]
        wrong = []
        for job in jobs:
            answer = outcome.read[name, job["id"]]
            failed = read_problem(job, answer) if kind == "vector" else (
                None if "error" in answer else "accepted it"
            )
            if failed:
                wrong.append((job["case"], failed))
                comments[job["case"]] = job["comment"]
        counts[label] = [len(jobs) - len(wrong), len(jobs)]
        if wrong:
            if kind == "vector":
                names = ", ".join(case for case, _ in wrong)
                problems.append(f"fails official vectors {names}: {short(wrong[0][1])}")
            for case in (case for case, _ in wrong if kind == "bad-vector"):
                about = BAD_VECTORS.get(case) or comments[case] or "see the vector"
                problems.append(f"accepts official vector {case}, which must fail ({about})")

    forged = [j for j in outcome.forged if j["feature"] == feature]
    accepted = sorted({j["case"] for j in forged if "error" not in outcome.checked[name, j["id"]]})
    counts["forgeries"] = [
        sum("error" in outcome.checked[name, j["id"]] for j in forged),
        len(forged),
    ]
    if accepted:
        problems.insert(0, f"ACCEPTS FORGED TOKENS: {', '.join(accepted)}")

    if s_result:
        counts["s"] = s_result
        if "high" in s_result["makes"]:
            often = "sometimes" if "low" in s_result["makes"] else "always"
            problems.append(f"{often} signs with a high S, which the reference implementation rejects")
        problems += s_problems

    if not problems:
        status = "works"
    elif accepted or not (made_basic and read_basic):
        status = "broken"
    else:
        status = "partly"
    if not made_basic and cases["basic"]["creates"] is None and not accepted:
        status = "unchecked"
    return {"status": status, "problems": problems, "cases": cases, "pairs": pairs, **counts}


def s_of(token):
    """The S in a v3.public token's signature, which is its last 48 bytes."""
    return int.from_bytes(base64.urlsafe_b64decode(token.split(".")[2] + "===")[-48:], "big")


def has_high_s(job):
    return job["feature"] == "v3.public" and s_of(job["token"]) > P384_N // 2


def s_made(outcome, name):
    """Which forms of S a library makes: low, high or both."""
    return {
        "high" if s_of(outcome.created[name, job["id"]]["token"]) > P384_N // 2 else "low"
        for job in outcome.encoded
        if job["kind"] == "s-sample" and "token" in outcome.created[name, job["id"]]
    }


def judge_s(outcome, name):
    """Whether a library reads low S and high S signatures, and which it makes.

    Reading high S isn't counted as a problem. PASETO's maintainers say it shouldn't be accepted, but
    chose not to require that, as some ECDSA libraries can't be made that strict:
    https://github.com/paseto-standard/test-vectors/commit/32d7406591eb022f9eff88abb84106dd9d42c0f2
    """
    found, problems = {}, []
    for case in ("low S", "high S"):
        jobs = [job for job in outcome.s_forms if job["case"] == case]
        failed = [p for j in jobs if (p := read_problem(j, outcome.checked[name, j["id"]]))]
        found[f"reads {case}"] = not failed if jobs else None
        if failed and case == "low S":
            problems.append(f"rejects signatures with a low S: {short(failed[0])}")
    found["makes"] = sorted(s_made(outcome, name), reverse=True)
    return found, problems


def judge_paserk(outcome, name):
    problems, works, unsupported = [], [], []
    tried = 0
    has = outcome.adapters[name]["features"]
    for job in outcome.paserk_jobs:
        answer = outcome.paserks.get((name, job["id"]))
        action = "writing" if job["op"] == "paserk-encode" else "reading"
        if answer is None or answer.get("unsupported"):
            # Only a gap if the library has the tokens that this key is for
            purpose = "local" if job["type"] in ("local", "lid") else "public"
            if f"{job['version']}.{purpose}" in has:
                unsupported.append(f"{action} {job['case']}")
            continue
        tried += 1
        got = answer.get("paserk" if action == "writing" else "key")
        if got == job["expected"]:
            works.append(f"{action} {job['case']}")
        elif "error" in answer:
            problems.append(f"{action} {job['case']} fails: {short(answer['error'])}")
        else:
            problems.append(f"{action} {job['case']} gives {short(got, 70)}, not {short(job['expected'], 70)}")
    status = "works" if works and not problems else "partly" if works else "broken"
    return {
        "status": status,
        "problems": problems,
        "works": works,
        "unsupported": unsupported,
        "correct": [len(works), tried],
    }


def results(outcome, matrix, adapters, token_features):
    libraries = []
    by_library = collections.defaultdict(list)
    for adapter in adapters.values():
        by_library[adapter["library"]].append(adapter)
    listed = {entry["name"] for entry in matrix}
    for adapter in adapters.values():
        if adapter["library"] not in listed:
            if "url" not in adapter:
                raise SystemExit(f"{adapter['library']} isn't on paseto.io's list, so its adapter.json needs a url")
            matrix = [*matrix, {
                "name": adapter["library"],
                "language": adapter["language"],
                "url": adapter["url"],
                "features": {},
            }]
            listed.add(adapter["library"])

    for entry in matrix:
        for adapter in by_library[entry["name"]] or [None]:
            library = {
                "library": entry["name"],
                "language": entry["language"],
                "url": entry["url"],
                "features": {},
            }
            if adapter:
                library |= {k: adapter.get(k) for k in ("name", "package", "version", "note", "remark", "build_error")}
                library["adapter"] = library.pop("name")
            for feature in [*token_features, "paserk"]:
                claim = entry["features"].get(feature)
                claimed = bool(claim)
                if not adapter:
                    found = {"status": "no adapter"}
                elif "build_error" in adapter:
                    found = {"status": "build failed"}
                elif feature in adapter["features"]:
                    if feature == "paserk":
                        found = judge_paserk(outcome, adapter["name"])
                    else:
                        found = judge_tokens(outcome, adapter["name"], feature)
                elif feature in adapter.get("untestable", {}):
                    found = {"status": "unchecked", "problems": [adapter["untestable"][feature]]}
                else:
                    reason = adapter.get("absent", {}).get(feature)
                    found = {"status": "absent", "problems": [reason] if reason else []}
                    if claimed and not reason:
                        raise SystemExit(f"{adapter['name']}: {feature} is listed on paseto.io; say why it's absent")
                library["features"][feature] = {"claimed": claimed, **found}
            libraries.append(library)
    return {"libraries": libraries, "trusted": {k: sorted(v) for k, v in outcome.trusted.items()}}
