import base64

from harness import Unsupported, serve, text

from paseto.paserk import keys
from paseto.protocol import version2, version4


def v4_key(kind, key):
    """This library's v4 functions take PASERK keys, padded as its own key functions make them."""
    return f"k4.{kind}.".encode() + base64.urlsafe_b64encode(bytes.fromhex(key))


def call(job, module, name, kind, data):
    footer = job["footer"].encode()
    if job["version"] == "v2":
        return getattr(module, name)(data, bytes.fromhex(job["key"]), footer)
    return getattr(module, name)(data, v4_key(kind, job["key"]), footer, job["implicit"].encode())


def encode(job):
    module = {"v2": version2, "v4": version4}[job["version"]]
    name, kind = ("encrypt", "local") if job["purpose"] == "local" else ("sign", "secret")
    return {"token": text(call(job, module, name, kind, job["payload"].encode()))}


def decode(job):
    module = {"v2": version2, "v4": version4}[job["version"]]
    name, kind = ("decrypt", "local") if job["purpose"] == "local" else ("verify", "public")
    return {"payload": text(call(job, module, name, kind, job["token"].encode()))}


TYPES = {"local": keys._TYPE_LOCAL, "secret": keys._TYPE_SECRET, "public": keys._TYPE_PUBLIC}


# The library has no public PASERK functions for existing keys. These are the private ones that
# its create_symmetric_key() and create_asymmetric_key() use.
def paserk_encode(job):
    if job["version"] != "v4" or job["type"] not in TYPES:
        raise Unsupported(f"no {job['version']} {job['type']}")
    return {"paserk": text(keys._serialize_key(4, TYPES[job["type"]], bytes.fromhex(job["key"])))}


def paserk_decode(job):
    if job["version"] != "v4":
        raise Unsupported(f"no {job['version']}")
    return {"key": keys._deserialize_key(job["paserk"].encode()).hex()}


serve({"encode": encode, "decode": decode, "paserk-encode": paserk_encode, "paserk-decode": paserk_decode})
