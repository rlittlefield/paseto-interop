# PASETO interop

Checks that the PASETO libraries listed on [paseto.io](https://paseto.io) can read each other's
tokens, and that each one does what paseto.io says it does.

It covers v1 to v6. paseto.io doesn't list v5 and v6 yet, and the only ones here with those are
paragonie/paseto, pypaseto and the code behind [paseto.io's own demo](https://paseto.io/demo).

<!-- results: written by suite/readme.py, so don't edit this part -->
## Results by library

From the run on 2026-12-17. The [full report](results/report.md) has the reason for each failure, and which libraries can read each other's tokens.

✅ passed all, ⚠️ passed some, ❌ passed none, – doesn't have it. The numbers are tests passed.

| Library | Versions | Creates tokens | Reads tokens | Official vectors | Rejects malformed | Rejects forged | Signs low S | PASERK |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [paragonie/paseto](https://github.com/paragonie/paseto) | v3 v4 v5 v6 | ✅ 40 | ✅ 329 | ✅ 44 | ✅ 40 | ✅ 80 | ✅ | ✅ 36 |
| [pypaseto](https://github.com/rlittlefield/pypaseto) | v2 v3 v4 v5 v6 | ✅ 48 | ✅ 557 | ✅ 56 | ✅ 40 | ✅ 92 | ✅ | ✅ 45 |
| [python-paseto](https://github.com/purificant/python-paseto) | v2 v4 | ✅ 18 | ✅ 350 | ✅ 24 | ❌ 0/2 | ✅ 32 | – | ❌ 0/6, 12 unsupported |
| [instructure/paseto](https://github.com/instructure/paseto) | v1 v2 | ✅ 16 | ✅ 264 | ✅ 24 | – | ✅ 24 | – | – |
| [brycx/pasetors](https://github.com/brycx/pasetors) | v2 v3.public v4 | ✅ 23 | ✅ 422 | ✅ 27 | ✅ 2 | ✅ 42 | ✅ | ✅ 24 |
| [rusty-paseto](https://github.com/rrrodzilla/rusty_paseto) | v1 v2 v3 v4 | ✅ 36 | ✅ 585 | ✅ 48 | ✅ 4 | ✅ 64 | ❌ | ✅ 18, 18 unsupported |
| [dustinsoftware/paseto.net](https://github.com/dustinsoftware/paseto.net) | v2 | ✅ 8 | ✅ 176 | ✅ 12 | – | ✅ 12 | – | – |
| [daviddesmet/paseto-dotnet](https://github.com/daviddesmet/paseto-dotnet) | v1 v2 v3 v4 | ✅ 36 | ✅ 585 | ✅ 48 | ⚠️ 2/4 | ✅ 64 | ❌ | ✅ 36 |
| [scottbrady91/IdentityModel](https://github.com/scottbrady91/IdentityModel) | v1.public v2.public | ✅ 8 | ✅ 136 | ✅ 6 | – | ✅ 12 | – | – |
| [panva/paseto](https://github.com/panva/paseto) | v1 v2.public v3 v4.public | ✅ 27 | ✅ 416 | ✅ 30 | ✅ 2 | ✅ 48 | ✅ | ✅ 30, 4 unsupported |
| [paseto.js](https://github.com/sjudson/paseto.js) | v1 v2 | ⚠️ 12/16 | ✅ 264 | ✅ 24 | – | ✅ 24 | – | – |
| [JPaseto](https://github.com/paseto-toolkit/jpaseto) | v1 v2 | ✅ 16 | ✅ 264 | ✅ 24 | – | ✅ 24 | – | – |
| [nbaars/paseto4j](https://github.com/nbaars/paseto4j) | v1 v2 v3 v4 | ✅ 36 | ✅ 585 | ✅ 48 | ✅ 4 | ✅ 64 | ❌ | ✅ 18, 18 unsupported |
| [atholbro/paseto](https://github.com/atholbro/paseto) | v1 v2 v3 v4 | ✅ 36 | ✅ 585 | ✅ 48 | ✅ 4 | ✅ 64 | ❌ | – |
| [o1egl/paseto](https://github.com/o1egl/paseto) | v1 v2 | ✅ 16 | ✅ 264 | ✅ 24 | – | ✅ 24 | – | – |
| [vk-rv/pvx](https://github.com/vk-rv/pvx) | v2 v3.local v4 | ✅ 23 | ✅ 425 | ✅ 33 | ⚠️ 2/4 | ✅ 42 | – | – |
| [lib/paseto](https://godoc.org/github.com/shuLhan/share/lib/paseto) | v2 | ✅ 8 | ✅ 176 | ✅ 12 | – | ✅ 12 | – | – |
| [authenticvision/libpaseto](https://github.com/authenticvision/libpaseto) | v2 | ✅ 8 | ✅ 176 | ✅ 12 | – | ✅ 12 | – | – |
| [mguymon/paseto.rb](https://github.com/mguymon/paseto.rb) | v2 | ✅ 8 | ✅ 176 | ✅ 12 | – | ✅ 12 | – | – |
| [Ianleeclark/Paseto](https://github.com/Ianleeclark/Paseto) | v1 v2 | ✅ 16 | ✅ 264 | ✅ 24 | – | ✅ 24 | – | – |
| [peter-evans/paseto-lua](https://github.com/peter-evans/paseto-lua) | v2 | ✅ 8 | ✅ 176 | ✅ 12 | – | ✅ 12 | – | – |
| [PySETO](https://github.com/dajiaji/pyseto) | v1 v2 v3 v4 | ✅ 36 | ✅ 585 | ✅ 48 | ❌ 0/4 | ✅ 64 | ❌ | ✅ 36 |
| [go-paseto](https://github.com/aidantwoods/go-paseto) | v2 v3 v4 | ✅ 28 | ✅ 497 | ✅ 36 | ✅ 4 | ✅ 52 | ❌ | – |
| [bannable/paseto](https://github.com/bannable/paseto) | v3 v4 | ⚠️ 18/20 | ⚠️ 292/321 | ✅ 24 | ✅ 4 | ✅ 40 | ❌ | ✅ 18 |
| [paseto-ts](https://github.com/auth70/paseto-ts) | v4 | ✅ 10 | ✅ 174 | ✅ 12 | ❌ 0/2 | ✅ 20 | – | – |
| [paseto-wasm](https://github.com/achmadk/paseto-wasm) | v3 v4 | ⚠️ 18/20 | ✅ 321 | ✅ 24 | ✅ 4 | ✅ 40 | ❌ | ⚠️ 12/18 |
| [paseto-kit](https://github.com/Elalitareq/paseto-kit) | v3 v4 | ✅ 20 | ✅ 321 | ✅ 24 | ✅ 4 | ✅ 40 | ❌ | ✅ 18 |
| [fast-paseto](https://github.com/CodingCogs-OSS/Fast-Paseto) | v2 v3 v4 | ✅ 28 | ✅ 497 | ✅ 36 | ✅ 4 | ✅ 52 | ❌ | ⚠️ 6/9, 18 unsupported |
| [paseto.io sandbox](https://paseto.io/demo) | v3 v4 v5 v6 | ✅ 40 | ✅ 381 | ✅ 44 | ✅ 40 | ✅ 80 | ❌ | ✅ 24, 12 unsupported |

* **Creates tokens**: others read its tokens with the right contents
* **Reads tokens**: it reads every library's good tokens, including its own. Tokens from libraries that sign with a high S are left out for paragonie/paseto's v3.public, as it rejects those on purpose
* **Official vectors**: it reads the official tokens
* **Rejects malformed**: it rejects the official tokens that must fail
* **Rejects forged**: it rejects tokens with changed contents or the wrong key
* **Signs low S**: its v3.public signatures always have a low S, as the reference implementation requires
* **PASERK**: it reads and writes keys and key IDs correctly. Unsupported counts what it can't do for versions that it has the tokens of

Not tested yet: [swift-paseto](https://github.com/aidantwoods/swift-paseto), [paseto-haskell](https://github.com/intricate/paseto-haskell), [paseto_dart](https://github.com/nogipx/paseto_dart), [Gaseto](https://github.com/atomfinger/gaseto).
<!-- end of results -->

## Running it

### On GitHub

Run the [Interop workflow](../../actions/workflows/interop.yml) by hand (Actions › Interop › Run
workflow). It shows the report on the run's page, and has it as a download too. A full run on `main`
also commits the new results here, including the table above. The run only fails if something breaks, such as a library that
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
