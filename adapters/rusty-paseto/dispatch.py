"""Passes each job to the build for its version."""

import json
import os
import subprocess
import sys

builds = {}
for line in sys.stdin:
    version = json.loads(line)["version"]
    if version not in builds:
        program = os.path.join(os.environ["OUT"], f"adapter-{version}")
        builds[version] = subprocess.Popen(
            [program], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, encoding="utf-8"
        )
    build = builds[version]
    build.stdin.write(line)
    build.stdin.flush()
    answer = build.stdout.readline()
    if not answer:
        sys.exit(f"the {version} build stopped with exit code {build.wait()}")
    print(answer, end="", flush=True)
