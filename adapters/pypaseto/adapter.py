import warnings

from harness import Unsupported, serve, text

import paseto
from paseto.keys.asymmetric_key import AsymmetricPublicKey, AsymmetricSecretKey
from paseto.keys.symmetric_key import SymmetricKey
from paseto.protocols.v2 import ProtocolVersion2
from paseto.protocols.v3 import ProtocolVersion3
from paseto.protocols.v4 import ProtocolVersion4

warnings.filterwarnings("ignore", category=paseto.PasetoExperimentalWarning)

from paseto.experimental.v5 import ProtocolVersion5  # noqa: E402
from paseto.experimental.v6 import ProtocolVersion6  # noqa: E402

PROTOCOLS = {
    "v2": ProtocolVersion2,
    "v3": ProtocolVersion3,
    "v4": ProtocolVersion4,
    "v5": ProtocolVersion5,
    "v6": ProtocolVersion6,
}


def extras(job):
    # v2 has no implicit assertions
    return {"implicit": job["implicit"].encode()} if job["implicit"] else {}


def encode(job):
    protocol, key = PROTOCOLS[job["version"]], bytes.fromhex(job["key"])
    payload, footer = job["payload"].encode(), job["footer"].encode()
    if job["purpose"] == "local":
        token = protocol.encrypt(payload, SymmetricKey(key, protocol), footer, **extras(job))
    else:
        token = protocol.sign(payload, AsymmetricSecretKey(key, protocol), footer, **extras(job))
    return {"token": text(token)}


def decode(job):
    protocol, key = PROTOCOLS[job["version"]], bytes.fromhex(job["key"])
    token, footer = job["token"].encode(), job["footer"].encode()
    if job["purpose"] == "local":
        payload = protocol.decrypt(token, SymmetricKey(key, protocol), footer, **extras(job))
    else:
        payload = protocol.verify(token, AsymmetricPublicKey(key, protocol), footer, **extras(job))
    return {"payload": text(payload)}


KINDS = {
    "local": SymmetricKey, "lid": SymmetricKey,
    "secret": AsymmetricSecretKey, "sid": AsymmetricSecretKey,
    "public": AsymmetricPublicKey, "pid": AsymmetricPublicKey,
}  # fmt: skip


def paserk_encode(job):
    if job["version"] not in PROTOCOLS:
        raise Unsupported("no v1")
    key = KINDS[job["type"]](bytes.fromhex(job["key"]), PROTOCOLS[job["version"]])
    return {"paserk": key.paserk_id() if job["type"].endswith("id") else key.to_paserk()}


def paserk_decode(job):
    if job["version"] not in PROTOCOLS:
        raise Unsupported("no v1")
    key = KINDS[job["type"]].from_paserk(job["paserk"], PROTOCOLS[job["version"]])
    return {"key": key.key.hex() if job["type"] == "local" else key.raw_bytes().hex()}


serve({"encode": encode, "decode": decode, "paserk-encode": paserk_encode, "paserk-decode": paserk_decode})
