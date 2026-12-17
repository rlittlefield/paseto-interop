#!/bin/bash
# Makes suite/keys.json: throwaway keys, used only here. Run inside the VM.
# Takes the versions to make keys for, or makes all of them.
set -euo pipefail
versions=${*:-v1 v2 v3 v4 v5 v6}
cd "$(mktemp -d)"
hex() { od -An -v -tx1 | tr -d ' \n'; }
for set in main other; do
  for v in $versions; do
    n=$set.$v
    openssl rand 32 | hex > $n.local
    case $v in
      v1)
        openssl genrsa -traditional 2048 > $n.secret_pem 2> /dev/null
        openssl rsa -in $n.secret_pem -traditional -outform DER 2> /dev/null | hex > $n.secret
        openssl rsa -in $n.secret_pem -pubout -outform DER 2> /dev/null | hex > $n.public
        openssl rsa -in $n.secret_pem -pubout > $n.public_pem 2> /dev/null ;;
      v3)
        openssl genpkey -algorithm EC -pkeyopt ec_paramgen_curve:P-384 > $n.secret_pem 2> /dev/null
        openssl pkey -in $n.secret_pem -pubout > $n.public_pem
        openssl ec -in $n.secret_pem -outform DER 2> /dev/null | tail -c +9 | head -c 48 | hex > $n.secret
        openssl ec -in $n.secret_pem -pubout -conv_form compressed -outform DER 2> /dev/null | tail -c 49 | hex > $n.public ;;
      v5 | v6)
        if [ $v = v5 ]; then algorithm=ML-DSA-87 size=2592; else algorithm=ML-DSA-44 size=1312; fi
        openssl rand 32 | hex > $n.secret
        openssl genpkey -algorithm $algorithm -pkeyopt hexseed:$(cat $n.secret) |
          openssl pkey -pubout -outform DER | tail -c $size | hex > $n.public ;;
      *)
        openssl genpkey -algorithm ED25519 > $n.secret_pem
        openssl pkey -in $n.secret_pem -pubout > $n.public_pem
        openssl pkey -in $n.secret_pem -pubout -outform DER | tail -c 32 | hex > $n.public
        { openssl pkey -in $n.secret_pem -outform DER | tail -c 32 | hex; cat $n.public; } > $n.secret ;;
    esac
  done
done
python3 - $versions <<'PY'
import json, pathlib, sys
def load(which, v):
    files = {f: pathlib.Path(f"{which}.{v}.{f}") for f in ("local", "secret", "public", "secret_pem", "public_pem")}
    return {f: path.read_text() for f, path in files.items() if path.exists()}
print(json.dumps({v: load("main", v) | {"other": load("other", v)} for v in sys.argv[1:]}, indent=2))
PY
