from harness import serve, text

import pyseto
from cryptography.hazmat.primitives import serialization as s
from pyseto import Key


def key_for(job, kind=None):
    kind = kind or job["purpose"]
    version = int(job["version"][1])
    raw = bytes.fromhex(job["key"])
    if kind == "local":
        return Key.new(version, "local", raw)
    if job.get("pem"):
        return Key.new(version, "public", job["pem"])
    # the v2 and v4 vectors have PEM too, so this is only a fallback
    return Key.from_asymmetric_key_params(version, x=raw[-32:], d=raw[:32] if len(raw) == 64 else b"")


def encode(job):
    token = pyseto.encode(
        key_for(job), job["payload"].encode(), job["footer"].encode(), job["implicit"].encode()
    )
    return {"token": text(token)}


def decode(job):
    token = pyseto.decode(key_for(job), job["token"], job["implicit"].encode())
    return {"payload": text(token.payload), "footer": text(token.footer)}


def paserk_encode(job):
    kind = "local" if job["type"] in ("local", "lid") else "public"
    key = key_for(job, kind)
    return {"paserk": key.to_paserk_id() if job["type"].endswith("id") else key.to_paserk()}


def raw_key(job, key):
    """The key's bytes. PySETO holds public keys as cryptography's objects, with no raw export."""
    if job["type"] == "local":
        return key._key
    inner = key._key
    if job["type"] == "public":
        if job["version"] == "v1":
            return inner.public_bytes(s.Encoding.DER, s.PublicFormat.SubjectPublicKeyInfo)
        if job["version"] == "v3":
            return inner.public_bytes(s.Encoding.X962, s.PublicFormat.CompressedPoint)
        return inner.public_bytes_raw()
    if job["version"] == "v1":
        return inner.private_bytes(s.Encoding.DER, s.PrivateFormat.TraditionalOpenSSL, s.NoEncryption())
    if job["version"] == "v3":
        return inner.private_numbers().private_value.to_bytes(48, "big")
    return inner.private_bytes_raw() + inner.public_key().public_bytes_raw()


def paserk_decode(job):
    return {"key": raw_key(job, Key.from_paserk(job["paserk"])).hex()}


serve({"encode": encode, "decode": decode, "paserk-encode": paserk_encode, "paserk-decode": paserk_decode})
