import warnings

import fast_paseto
from harness import Unsupported, claims, serve

# It falls back to a format of its own for v4.local tokens that don't verify, with a warning.
warnings.simplefilter("error", DeprecationWarning)

FOREVER = 10**10  # it always checks exp, and some official vectors have expired


def encode(job):
    token = fast_paseto.encode(
        bytes.fromhex(job["key"]),
        job["payload"].encode(),
        purpose=job["purpose"],
        version=job["version"],
        footer=job["footer"].encode() or None,
        implicit_assertion=job["implicit"].encode() or None,
    )
    return {"token": token}


def decode(job):
    token = fast_paseto.decode(
        job["token"],
        bytes.fromhex(job["key"]),
        purpose=job["purpose"],
        version=job["version"],
        footer=job["footer"].encode() or None,
        implicit_assertion=job["implicit"].encode() or None,
        leeway=FOREVER,
    )
    footer = token.footer
    return {"payload": claims(token.payload), "footer": None if footer is None else claims(footer)}


WRITE = {
    "local": fast_paseto.to_paserk_local, "secret": fast_paseto.to_paserk_secret,
    "public": fast_paseto.to_paserk_public, "lid": fast_paseto.generate_lid,
    "sid": fast_paseto.generate_sid, "pid": fast_paseto.generate_pid,
}  # fmt: skip


def paserk_encode(job):
    if job["version"] != "v4":
        raise Unsupported("only v4")
    return {"paserk": WRITE[job["type"]](bytes.fromhex(job["key"]))}


def paserk_decode(job):
    if job["version"] != "v4":
        raise Unsupported("only v4")
    return {"key": fast_paseto.from_paserk(job["paserk"])[1].hex()}


serve({"encode": encode, "decode": decode, "paserk-encode": paserk_encode, "paserk-decode": paserk_decode})
