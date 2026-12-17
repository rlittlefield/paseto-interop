#!/usr/bin/env python3
"""Put the table from results/results.json in README.md, between its two markers."""

import json
import pathlib

import report

ROOT = pathlib.Path(__file__).resolve().parent.parent
START = "<!-- results: written by suite/readme.py, so don't edit this part -->\n"
END = "<!-- end of results -->\n"


def main():
    results = json.loads((ROOT / "results" / "results.json").read_text())
    readme = ROOT / "README.md"
    before, rest = readme.read_text().split(START)
    _, after = rest.split(END)
    about = (
        f"From the run on {results['sources']['date']}. The [full report](results/report.md) has the "
        "reason for each failure, and which libraries can read each other's tokens."
    )
    heading, *table = report.by_library(results)
    lines = [heading, "", about, *table]
    readme.write_text(before + START + "\n".join(lines) + "\n" + END + after)


if __name__ == "__main__":
    main()
