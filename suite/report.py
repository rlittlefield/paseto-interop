"""Write the results as Markdown."""

import judge

FEATURES = [f"v{v}.{p}" for v in (1, 2, 3, 4, 5, 6) for p in ("local", "public")] + ["paserk"]
CLAIMED = {"works": "✅", "partly": "⚠️", "broken": "❌", "absent": "🚫", "unchecked": "❔"}
UNCLAIMED = {"works": "➕", "partly": "➕⚠️", "broken": "➕❌", "unchecked": "➕❔", "absent": ""}


def symbol(feature):
    table = CLAIMED if feature["claimed"] else UNCLAIMED
    return table.get(feature["status"], "·" if feature["claimed"] else "")


def label(library):
    tested = [l for l in (library.get("package"), library.get("version")) if l]
    return f"[{library['library']}]({library['url']})", " ".join(tested)


CATEGORIES = {
    "Creates tokens": "others read its tokens with the right contents",
    "Reads tokens": "it reads every library's good tokens, including its own. Tokens from libraries that sign with a "
    "high S are left out for paragonie/paseto's v3.public, as it rejects those on purpose",
    "Official vectors": "it reads the official tokens",
    "Rejects malformed": "it rejects the official tokens that must fail",
    "Rejects forged": "it rejects tokens with changed contents or the wrong key",
    "Signs low S": "its v3.public signatures always have a low S, as the reference implementation requires",
    "PASERK": "it reads and writes keys and key IDs correctly. Unsupported counts what it can't do for "
    "versions that it has the tokens of",
}


def versions(library):
    """Such as "v2 v3 v4", with the purpose if it only has one of them."""
    found = []
    for version in ("v1", "v2", "v3", "v4", "v5", "v6"):
        has = [p for p in ("local", "public") if "cases" in library["features"][f"{version}.{p}"]]
        if has:
            found.append(version if len(has) == 2 else f"{version}.{has[0]}")
    return " ".join(found)


def scores(library):
    """For each category, how many tests passed out of how many, over all the versions it has."""
    features = library["features"]
    tokens = [f for f in features.values() if "cases" in f]
    cases = [case for feature in tokens for case in feature["cases"].values()]
    created = [case["creates"] for case in cases if case["creates"] is not None]

    def add(pairs):
        pairs = list(pairs)
        return sum(good for good, _ in pairs), sum(total for _, total in pairs)

    makes = features["v3.public"].get("s", {}).get("makes", [])
    return {
        "Creates tokens": (sum(created), len(created)),
        "Reads tokens": add(case["reads"] for case in cases),
        "Official vectors": add(f["vectors"] for f in tokens),
        "Rejects malformed": add(f["bad_vectors"] for f in tokens),
        "Rejects forged": add(f["forgeries"] for f in tokens),
        "Signs low S": (int("high" not in makes), 1) if makes else (0, 0),
        "PASERK": tuple(features["paserk"].get("correct", (0, 0))),
    }


def unsupported(library):
    return library["features"]["paserk"].get("unsupported", [])


def score_cell(category, good, total):
    if not total:
        return "–"
    if category == "Signs low S":
        return "✅" if good else "❌"
    if good == total:
        return f"✅ {total}"
    return f"{'⚠️' if good else '❌'} {good}/{total}"


def tested(results):
    return [l for l in results["libraries"] if any("cases" in f for f in l["features"].values())]


def by_library(results):
    out = ["## Results by library", ""]
    out += ["✅ passed all, ⚠️ passed some, ❌ passed none, – doesn't have it. The numbers are tests passed.", ""]
    out += ["| Library | Versions | " + " | ".join(CATEGORIES) + " |"]
    out += ["|" + " --- |" * (len(CATEGORIES) + 2)]
    for library in tested(results):
        cells = [score_cell(name, *score) for name, score in scores(library).items()]
        if unsupported(library):
            cells[-1] += f", {len(unsupported(library))} unsupported"  # PASERK is the last column
        out.append("| " + " | ".join([label(library)[0], versions(library), *cells]) + " |")
    out += ["", *(f"* **{name}**: {meaning}" for name, meaning in CATEGORIES.items())]
    missing = [library for library in results["libraries"] if library not in tested(results)]
    if missing:
        out += ["", "Not tested yet: " + ", ".join(label(library)[0] for library in missing) + "."]
    return out


def render(results):
    sources = results["sources"]
    out = ["# PASETO interoperability report", ""]
    out += [f"Run on {sources['date']}, against `{sources['matrix']}` and `{sources['vectors']}`.", ""]
    out += by_library(results)
    out += ["", "## By version", ""]
    out += ["✅ works, ⚠️ works with problems, ❌ doesn't interoperate, 🚫 is listed on paseto.io but isn't in the"]
    out += ["current release, ❔ has nothing to check it against, · isn't tested yet. ➕ means that paseto.io doesn't"]
    out += ["list it, but the library has it. Blank means neither.", ""]
    out += ["| Library | Language | Tested | " + " | ".join(FEATURES) + " |"]
    out += ["|" + " --- |" * (len(FEATURES) + 3)]
    for library in results["libraries"]:
        name, tested = label(library)
        if library.get("note"):
            tested += f" ({library['note']})"
        if library.get("build_error"):
            tested += " (build failed)"
        cells = [symbol(library["features"][f]) for f in FEATURES]
        out.append("| " + " | ".join([name, library["language"], tested, *cells]) + " |")
    out.append("")

    gaps = [library for library in results["libraries"] if unsupported(library)]
    if gaps:
        out += ["## Unsupported PASERK operations", ""]
        out += [f"* **{library['library']}**: {', '.join(unsupported(library))}" for library in gaps]
        out.append("")

    out += ["## Problems", ""]
    for library in results["libraries"]:
        found = [(f, r) for f, r in library["features"].items() if r.get("problems")]
        if not (found or library.get("build_error") or library.get("remark")):
            continue
        name, tested = label(library)
        out += [f"### {library['library']} ({tested})", ""]
        if library.get("remark"):
            out += [library["remark"], ""]
        if library.get("build_error"):
            out += ["The build failed:", "", "```", library["build_error"], "```", ""]
        for feature, result in found:
            listed = "" if result["claimed"] else ", not listed"
            out.append(f"* **{feature}** ({result['status']}{listed})")
            out += [f"  * {escape(problem)}" for problem in result["problems"]]
        out.append("")

    out += ["## Low S and high S in v3.public", ""]
    out += [
        "Every ECDSA signature has two forms, one with a low S and one with a high S. The reference",
        "implementation, paragonie/paseto, only makes and only accepts low S. So it rejects some of the",
        "tokens from a library that makes both, and that counts as a problem in that library. Reading",
        "high S is only noted here. The spec doesn't mention any of this, but PASETO's maintainers",
        "[changed the official test vectors to low S in 2024](https://github.com/paseto-standard/test-vectors/commit/32d7406591eb022f9eff88abb84106dd9d42c0f2).",
        "They said that only low S should be accepted, but that they wouldn't add a vector that tests for it,",
        "since some developers can't control how strict their ECDSA library is.",
        "",
        "| Library | Reads low S | Reads high S | Makes |",
        "| --- | --- | --- | --- |",
    ]
    for library in results["libraries"]:
        s = library["features"]["v3.public"].get("s")
        if s:
            low = {True: "✅ yes", False: "❌ no", None: "–"}[s["reads low S"]]
            high = {True: "yes", False: "✅ no", None: "–"}[s["reads high S"]]
            makes = " and ".join(s["makes"]) or "–"
            mark = "⚠️ " if "high" in s["makes"] else "✅ " if s["makes"] else ""
            out.append(f"| {library['adapter']} | {low} | {high} | {mark}{makes} |")
    out.append("")

    out += ["## Who reads whose tokens", ""]
    out += ["Rows create and columns read. Each cell is how many kinds of token were read correctly.", ""]
    for feature in FEATURES[:-1]:
        readers = [l for l in results["libraries"] if l["features"][feature].get("pairs") is not None]
        if not readers:
            continue
        names = [l["adapter"] for l in readers]
        out += ["<details>", f"<summary>{feature}</summary>", ""]
        out += ["| | " + " | ".join(names) + " |", "|" + " --- |" * (len(names) + 1)]
        for producer in names:
            cells = []
            for reader in readers:
                pair = reader["features"][feature]["pairs"].get(producer)
                if pair is None:
                    cells.append("–")
                elif judge.LOW_S_ONLY in pair.values():
                    cells.append("low S only ⚠️")
                else:
                    good = sum(value is True for value in pair.values())
                    cells.append(f"{good}/{len(pair)}" + ("" if good == len(pair) else " ⚠️"))
            out.append("| **" + " | ".join([producer + "**", *cells]) + " |")
        out += ["", "</details>", ""]
    return "\n".join(out).rstrip() + "\n"


def escape(text):
    return text.replace("<", "&lt;").replace("*", "\\*").replace("_", "\\_")


def summary(results):
    """The table by library as plain text, for the terminal."""
    rows = [["Library", "Versions", *CATEGORIES]]
    for library in tested(results):
        cells = []
        for name, (good, total) in scores(library).items():
            failed = "FAIL" if name == "Signs low S" else f"FAIL {total - good} of {total}"
            cells.append("-" if not total else "pass" if good == total else failed)
        if unsupported(library):
            cells[-1] += f", {len(unsupported(library))} unsupported"
        rows.append([library["adapter"], versions(library), *cells])
    widths = [max(len(row[column]) for row in rows) for column in range(len(rows[0]))]
    lines = ["", *("  ".join(cell.ljust(w) for cell, w in zip(row, widths)).rstrip() for row in rows)]
    for library in results["libraries"]:
        if library.get("build_error"):
            lines.append(f"{library['adapter']}: the build failed")
    return "\n".join(lines)
