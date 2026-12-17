"""Write the results as Markdown."""

import judge

FEATURES = [f"v{v}.{p}" for v in (1, 2, 3, 4) for p in ("local", "public")] + ["paserk"]
CLAIMED = {"works": "✅", "partly": "⚠️", "broken": "❌", "absent": "🚫", "unchecked": "❔"}
UNCLAIMED = {"works": "➕", "partly": "➕⚠️", "broken": "➕❌", "unchecked": "➕❔", "absent": ""}


def symbol(feature):
    table = CLAIMED if feature["claimed"] else UNCLAIMED
    return table.get(feature["status"], "·" if feature["claimed"] else "")


def label(library):
    tested = [l for l in (library.get("package"), library.get("version")) if l]
    return f"[{library['library']}]({library['url']})", " ".join(tested)


def count(results):
    claims = {}
    for library in results["libraries"]:
        if library.get("note"):
            continue  # an older release, shown for comparison
        for feature in library["features"].values():
            if feature["claimed"]:
                claims[feature["status"]] = claims.get(feature["status"], 0) + 1
    return claims


def totals(results):
    claims = count(results)
    tested = sum(claims.get(s, 0) for s in CLAIMED)
    lines = [
        f"**{sum(claims.values())}** claims on paseto.io, **{tested}** tested:",
        "",
        f"* ✅ {claims.get('works', 0)} work",
        f"* ⚠️ {claims.get('partly', 0)} work, with problems",
        f"* ❌ {claims.get('broken', 0)} don't interoperate",
        f"* 🚫 {claims.get('absent', 0)} aren't in the current release",
    ]
    if claims.get("unchecked"):
        lines.append(f"* ❔ {claims['unchecked']} have nothing to check them against")
    untested = claims.get("no adapter", 0) + claims.get("build failed", 0)
    lines.append(f"* · {untested} not tested yet")
    return lines


def render(results):
    sources = results["sources"]
    out = ["# PASETO interoperability report", ""]
    out += [f"Run on {sources['date']}, against `{sources['matrix']}` and `{sources['vectors']}`.", ""]
    out += totals(results)
    out += ["", "## Claims", ""]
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
    out += ["", "➕ means it isn't listed on paseto.io, but the library has it. Blank means neither.", ""]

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
    lines = ["", *(line.replace("**", "") for line in totals(results)), ""]
    for library in results["libraries"]:
        for feature, result in library["features"].items():
            if result["claimed"] and result["status"] in ("partly", "broken", "build failed"):
                problem = (result.get("problems") or ["see the build log"])[0]
                lines.append(f"{library['adapter']} {feature}: {result['status']}: {problem[:140]}")
    return "\n".join(lines)
