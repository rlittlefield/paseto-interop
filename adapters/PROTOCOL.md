# The adapter protocol

An adapter is a small program around one library. It reads one JSON job per line on stdin, and
writes one JSON answer per line on stdout, flushed, in the same order. Anything it prints that
isn't a JSON object with an `id` is ignored. Byte values are lowercase hex.

| `op` | Job fields | Answer |
| --- | --- | --- |
| `encode` | `version`, `purpose`, `payload`, `footer`, `implicit`, `key`, `pem`, `public` | `token` |
| `decode` | `version`, `purpose`, `token`, `footer`, `implicit`, `key`, `pem` | `payload`, and `footer` if the library returns it |
| `paserk-encode` | `version`, `type`, `key`, `pem` | `paserk` |
| `paserk-decode` | `version`, `type`, `paserk` | `key` |

* `payload` is the claims as JSON text. `footer` and `implicit` are text, and `""` means none.
* `key` is the raw key: 32 bytes for local; the 64-byte Ed25519 key pair or its 32-byte public key
  for v2 and v4; the 32-byte seed or the ML-DSA public key for v5 and v6; the 48-byte scalar or 49-byte compressed point for v3; PKCS#1 DER (secret) or
  SPKI DER (public) for v1. `pem` is the same key as PEM, for public tokens up to v4.
* `public` is the public key that goes with a secret `key`, for libraries that want both.
* For `decode`, `footer` is the footer to expect. Give it to the library if it takes one.
* PASERK types are `local`, `secret`, `public`, `lid`, `sid` and `pid`.

Every answer has the job's `id`. A failure is `{"id": 1, "error": "why"}`. Add
`"unsupported": true` when the library has no way to do the job at all.

**Keep adapters honest.** Use only the library's public API, and don't repair its output. Turn off
claim checks such as expiry if the library allows it, since some official test vectors have expired.

## Files

`adapters/<name>/adapter.json`:

```json
{
  "library": "the name in paseto.io's implementations.json",
  "package": "what gets installed",
  "run": ["command", "to", "start", "it"],
  "features": ["v4.local", "v4.public", "paserk"],
  "absent": {"v1.local": "why the library doesn't have it"},
  "untestable": {"paserk": "why it has it, but there's nothing to compare"},
  "remark": "something to know about using it, shown in the report",
  "reference": true,
  "note": "an older release, kept for comparison: left out of the totals"
}
```

Something that isn't on paseto.io's list also needs a `language` and a `url`.

`features` is everything the library can do, whether or not paseto.io lists it. `absent` is for
things paseto.io lists that the library doesn't have. The last five are optional, and `reference` is only for paragonie/paseto: its verdict decides. `run` and `build.sh` start in the adapter's
folder, with `$OUT` set to a folder that lasts between runs. `build.sh` installs the library at a
pinned version there, and writes that version to `$OUT/VERSION`.
