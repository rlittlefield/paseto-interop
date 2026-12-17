# PASETO interop

Checks that the PASETO libraries listed on [paseto.io](https://paseto.io) can read each other's
tokens, and that each one does what paseto.io says it does.

**The results are in [results/report.md](results/report.md)**, starting with a table of which kinds of
test each library passed. They're in full in `results/results.json`.

It covers v1 to v6. paseto.io doesn't list v5 and v6 yet, and the only ones here with those are
paragonie/paseto, pypaseto and the code behind [paseto.io's own demo](https://paseto.io/demo).

## Running it

### On GitHub

Run the [Interop workflow](../../actions/workflows/interop.yml) by hand (Actions › Interop › Run
workflow). It shows the report on the run's page, and has it as a download too. It doesn't change the
results in this repository. The run only fails if something breaks, such as a library that
doesn't build, and not because of what the tests find.

### On a Mac

```
./run.sh
```

This needs a Mac with VMPal. Nothing from these libraries runs on the Mac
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
   footer, a text footer, and from v3 on an implicit assertion.
2. Every other library **reads** them, and the contents must match. Each one also reads the
   [official test vectors](https://github.com/paseto-standard/test-vectors).
3. Every library must **reject** tokens with an altered body, footer or implicit assertion, or the
   wrong key.
4. For v3.public, every library must make signatures with a **low S**, and read them, as the
   reference implementation does. The official vectors have low S, but deliberately don't test that
   high S is rejected, so the report only notes which libraries read it.
5. For PASERK, every library must write and read the right `local`, `secret` and `public` keys, and
   write the right `lid`, `sid` and `pid`. Wrapped, sealed and password-protected keys aren't
   tested yet.

[paragonie/paseto](https://github.com/paragonie/paseto) is the reference implementation, so a token
counts as good when that accepts it with the right contents. It no longer has v1 and v2, and can't
judge its own tokens. Those count as good when most of the other libraries that pass the official
vectors accept them. The same goes for `--only` runs without `paseto-php`. See `suite/judge.py`.

## Adding a library

Add a folder to `adapters/` with three files: `adapter.json`, `build.sh`, and a small program that
answers JSON jobs on stdin. [adapters/PROTOCOL.md](adapters/PROTOCOL.md) describes them, and
`adapters/_shared/` has the common parts for each language. Then run `./run.sh --only <name>`.
New toolchains go in `vm/provision.sh`.

Versions are pinned in each adapter. To test a newer release, change the version there and update
the lockfile.

The keys in `suite/keys.json` are only for these tests. `suite/make_keys.sh` made them.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE). The libraries it tests have their own licenses, and aren't included here.
