# PASETO interop

Checks that the PASETO libraries listed on [paseto.io](https://paseto.io) can read each other's
tokens, and that each one does what paseto.io says it does.

**The results are in [results/report.md](results/report.md)**, and in full in
`results/results.json`.

## Running it

```
./run.sh
```

This needs a Mac with [VMPal](https://vmpal.app). Nothing from these libraries runs on the Mac
itself. The first run creates a small Linux VM called `paseto-interop`, and installs the
languages and libraries in it, which takes several minutes. Later runs only rebuild what changed.

| Option | |
| --- | --- |
| `--only pyseto,pvx` | Runs only these adapters, with results in `results/partial/` |
| `--keep-running` | Leaves the VM on afterwards |
| `--fresh` | Deletes the VM, and starts again from nothing |

## What it checks

Each run downloads the current list of libraries and features from
[paseto-io](https://github.com/paragonie/paseto-io/blob/master/data/implementations.json), so new
ones show up in the report by themselves, as not tested yet. Then, for every version and purpose:

1. Each library **creates** tokens: plain claims, claims with nested and non-ASCII values, a JSON
   footer, a text footer, and for v3 and v4 an implicit assertion.
2. Every other library **reads** them, and the contents must match. Each one also reads the
   [official test vectors](https://github.com/paseto-standard/test-vectors).
3. Every library must **reject** tokens with an altered body, footer or implicit assertion, or the
   wrong key.
4. For v3.public, every library must read signatures with a **low S and with a high S**. The
   official vectors only have low S.
5. For PASERK, every library must write and read the right `local`, `secret` and `public` keys, and
   write the right `lid`, `sid` and `pid`. Wrapped, sealed and password-protected keys aren't
   tested yet.

No library is the reference. A token counts as good when most of the others that read it, and
that pass the official vectors, accept it with the right contents. See `suite/judge.py`.

## Adding a library

Add a folder to `adapters/` with three files: `adapter.json`, `build.sh`, and a small program that
answers JSON jobs on stdin. [adapters/PROTOCOL.md](adapters/PROTOCOL.md) describes them, and
`adapters/_shared/` has the common parts for each language. Then run `./run.sh --only <name>`.
New toolchains go in `vm/provision.sh`.

Versions are pinned in each adapter. To test a newer release, change the version there and update
the lockfile.

The keys in `suite/keys.json` are only for these tests. `suite/make_keys.sh` made them.
