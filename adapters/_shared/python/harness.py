"""Answers the jobs in adapters/PROTOCOL.md using a dict of functions, one for each op."""

import base64
import json
import sys


class Unsupported(Exception):
    pass


def unb64(text):
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))


def text(value):
    return value.decode() if isinstance(value, (bytes, bytearray)) else value


def claims(value):
    """JSON text, from whichever form the library returned."""
    value = text(value)
    return value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)


def serve(ops):
    sys.stdin.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    for line in sys.stdin:
        job = json.loads(line)
        try:
            if job["op"] not in ops:
                raise Unsupported(f"no {job['op']}")
            answer = ops[job["op"]](job)
        except Unsupported as e:
            answer = {"error": str(e), "unsupported": True}
        except KeyboardInterrupt:
            raise
        except BaseException as e:  # Rust panics aren't Exceptions
            answer = {"error": f"{type(e).__name__}: {e}"}
        print(json.dumps({"id": job["id"], **answer}), flush=True)
