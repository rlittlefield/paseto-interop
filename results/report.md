# PASETO interoperability report

Run on 2026-12-17, against `paragonie/paseto-io@909b5fee3db5aaad854cadcb991d0247bd41e814` and `paseto-standard/test-vectors@ab6a5cc6cb5ce3a833051e299a9e4e60db426699`.

## Results by library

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

## By version

✅ works, ⚠️ works with problems, ❌ doesn't interoperate, 🚫 is listed on paseto.io but isn't in the
current release, ❔ has nothing to check it against, · isn't tested yet. ➕ means that paseto.io doesn't
list it, but the library has it. Blank means neither.

| Library | Language | Tested | v1.local | v1.public | v2.local | v2.public | v3.local | v3.public | v4.local | v4.public | v5.local | v5.public | v6.local | v6.public | paserk |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [paragonie/paseto](https://github.com/paragonie/paseto) | PHP | paragonie/paseto and paragonie/paserk (Packagist) v4.0.3 | 🚫 | 🚫 | 🚫 | 🚫 | ✅ | ✅ | ✅ | ✅ | ➕ | ➕ | ➕ | ➕ | ✅ |
| [pypaseto](https://github.com/rlittlefield/pypaseto) | Python | paseto (PyPI) 3.3.0 |  |  | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ➕ | ➕ | ➕ | ➕ | ✅ |
| [python-paseto](https://github.com/purificant/python-paseto) | Python | python-paseto (PyPI) 0.5.2 |  |  | ✅ | ✅ |  |  | ⚠️ | ✅ |  |  |  |  | ❌ |
| [swift-paseto](https://github.com/aidantwoods/swift-paseto) | Swift |  | · |  | · | · | · | · | · | · |  |  |  |  |  |
| [instructure/paseto](https://github.com/instructure/paseto) | Rust | paseto (crates.io) 2.0.2+1.0.3 | ✅ | ✅ | ✅ | ✅ |  |  |  |  |  |  |  |  |  |
| [brycx/pasetors](https://github.com/brycx/pasetors) | Rust | pasetors (crates.io) 0.8.1 |  |  | ✅ | ✅ |  | ✅ | ✅ | ✅ |  |  |  |  | ✅ |
| [rusty-paseto](https://github.com/rrrodzilla/rusty_paseto) | Rust | rusty_paseto (crates.io) 0.10.1 | ✅ | ✅ | ✅ | ✅ | ✅ | ⚠️ | ✅ | ✅ |  |  |  |  | ✅ |
| [dustinsoftware/paseto.net](https://github.com/dustinsoftware/paseto.net) | .NET Standard | Paseto (NuGet) 1.1.2 |  |  | ✅ | ✅ |  |  |  |  |  |  |  |  |  |
| [daviddesmet/paseto-dotnet](https://github.com/daviddesmet/paseto-dotnet) | .NET | Paseto.Core (NuGet) 1.6.2 | ✅ | ✅ | ✅ | ✅ | ⚠️ | ⚠️ | ⚠️ | ✅ |  |  |  |  | ✅ |
| [scottbrady91/IdentityModel](https://github.com/scottbrady91/IdentityModel) | .NET | ScottBrady.IdentityModel.Tokens.Paseto (NuGet) 3.1.1 |  | ✅ |  | ✅ |  |  |  |  |  |  |  |  |  |
| [panva/paseto](https://github.com/panva/paseto) | JavaScript | paseto (npm) 4.0.1 | ✅ | ✅ |  | ✅ | ✅ | ✅ |  | ✅ |  |  |  |  | ✅ |
| [paseto.js](https://github.com/sjudson/paseto.js) | JavaScript | paseto.js (npm) 0.1.7 | ✅ | ❌ | ✅ | ✅ |  |  |  |  |  |  |  |  |  |
| [JPaseto](https://github.com/paseto-toolkit/jpaseto) | Java | dev.paseto:jpaseto (Maven) 0.7.0 | ✅ | ✅ | ✅ | ✅ |  |  |  |  |  |  |  |  |  |
| [nbaars/paseto4j](https://github.com/nbaars/paseto4j) | Java | io.github.nbaars:paseto4j (Maven) 2026.2 | ✅ | ✅ | ✅ | ✅ | ✅ | ⚠️ | ✅ | ✅ |  |  |  |  | ✅ |
| [atholbro/paseto](https://github.com/atholbro/paseto) | Kotlin | net.aholbrook.paseto:paseto (Maven) 0.9.0 | ✅ | ✅ | ✅ | ✅ | ✅ | ⚠️ | ✅ | ✅ |  |  |  |  |  |
| [o1egl/paseto](https://github.com/o1egl/paseto) | Go | github.com/o1egl/paseto v1.0.0 | ✅ | ✅ | ✅ | ✅ |  |  |  |  |  |  |  |  |  |
| [vk-rv/pvx](https://github.com/vk-rv/pvx) | Go | github.com/vk-rv/pvx v0.0.0-20210912195928-ac00bc32f6e7 |  |  | ✅ | ✅ | ⚠️ |  | ⚠️ | ✅ |  |  |  |  |  |
| [lib/paseto](https://godoc.org/github.com/shuLhan/share/lib/paseto) | Go | github.com/shuLhan/share v0.53.1 |  |  | ✅ | ✅ |  |  |  |  |  |  |  |  |  |
| [authenticvision/libpaseto](https://github.com/authenticvision/libpaseto) | C | github.com/authenticvision/libpaseto c447292 |  |  | ✅ | ✅ |  |  |  |  |  |  |  |  |  |
| [mguymon/paseto.rb](https://github.com/mguymon/paseto.rb) | Ruby | paseto (RubyGems) 0.4.1 |  |  | ✅ | ✅ |  |  |  |  |  |  |  |  |  |
| [Ianleeclark/Paseto](https://github.com/Ianleeclark/Paseto) | Elixir | paseto (Hex) 1.5.0 | ✅ | ✅ | ✅ | ✅ |  |  |  |  |  |  |  |  |  |
| [peter-evans/paseto-lua](https://github.com/peter-evans/paseto-lua) | Lua | paseto (LuaRocks) 0.4.0 |  |  | ✅ | ✅ |  |  |  |  |  |  |  |  |  |
| [PySETO](https://github.com/dajiaji/pyseto) | Python | pyseto (PyPI) 1.10.0 | ✅ | ✅ | ✅ | ✅ | ⚠️ | ⚠️ | ⚠️ | ✅ |  |  |  |  | ✅ |
| [go-paseto](https://github.com/aidantwoods/go-paseto) | Go | aidanwoods.dev/go-paseto v1.6.0 |  |  | ✅ | ✅ | ✅ | ⚠️ | ✅ | ✅ |  |  |  |  |  |
| [bannable/paseto](https://github.com/bannable/paseto) | Ruby | ruby-paseto (RubyGems) 0.2.0 |  |  |  |  | ✅ | ⚠️ | ✅ | ⚠️ |  |  |  |  | ✅ |
| [paseto-ts](https://github.com/auth70/paseto-ts) | TypeScript | paseto-ts (npm) 2.0.8 |  |  |  |  |  |  | ⚠️ | ✅ |  |  |  |  | ❔ |
| [paseto-haskell](https://github.com/intricate/paseto-haskell) | Haskell |  |  |  |  |  | · | · | · | · |  |  |  |  |  |
| [paseto_dart](https://github.com/nogipx/paseto_dart) | Dart |  |  |  |  |  |  |  | · | · |  |  |  |  | · |
| [paseto-wasm](https://github.com/achmadk/paseto-wasm) | TypeScript | paseto-wasm (npm) 2.0.1 |  |  |  |  | ✅ | ⚠️ | ✅ | ✅ |  |  |  |  | ⚠️ |
| [paseto-kit](https://github.com/Elalitareq/paseto-kit) | TypeScript | paseto-kit (npm) 0.2.1 |  |  |  |  | ✅ | ⚠️ | ✅ | ✅ |  |  |  |  | ✅ |
| [Gaseto](https://github.com/atomfinger/gaseto) | Gleam |  |  |  |  |  | · | · | · | · |  |  |  |  |  |
| [fast-paseto](https://github.com/CodingCogs-OSS/Fast-Paseto) | Python | fast-paseto (PyPI) 1.0.0 |  |  | ✅ | ✅ | ✅ | ⚠️ | ✅ | ✅ |  |  |  |  | ⚠️ |
| [paseto.io sandbox](https://paseto.io/demo) | JavaScript | github.com/paragonie/paseto-io 909b5fe |  |  |  |  | ➕ | ➕⚠️ | ➕ | ➕ | ➕ | ➕ | ➕ | ➕ | ➕ |

## Unsupported PASERK operations

* **python-paseto**: writing k2.local, reading k2.local, writing k2.secret, reading k2.secret, writing k2.public, reading k2.public, writing k2.lid, writing k2.sid, writing k2.pid, writing k4.lid, writing k4.sid, writing k4.pid
* **rusty-paseto**: writing k1.local, reading k1.local, writing k1.secret, reading k1.secret, writing k1.public, reading k1.public, writing k1.lid, writing k1.sid, writing k1.pid, writing k3.local, reading k3.local, writing k3.secret, reading k3.secret, writing k3.public, reading k3.public, writing k3.lid, writing k3.sid, writing k3.pid
* **panva/paseto**: writing k2.sid, writing k2.pid, writing k4.sid, writing k4.pid
* **nbaars/paseto4j**: writing k1.local, reading k1.local, writing k1.secret, reading k1.secret, writing k1.public, reading k1.public, writing k1.lid, writing k1.sid, writing k1.pid, writing k2.local, reading k2.local, writing k2.secret, reading k2.secret, writing k2.public, reading k2.public, writing k2.lid, writing k2.sid, writing k2.pid
* **fast-paseto**: writing k2.local, reading k2.local, writing k2.secret, reading k2.secret, writing k2.public, reading k2.public, writing k2.lid, writing k2.sid, writing k2.pid, writing k3.local, reading k3.local, writing k3.secret, reading k3.secret, writing k3.public, reading k3.public, writing k3.lid, writing k3.sid, writing k3.pid
* **paseto.io sandbox**: writing k3.lid, writing k3.sid, writing k3.pid, writing k4.lid, writing k4.sid, writing k4.pid, writing k5.lid, writing k5.sid, writing k5.pid, writing k6.lid, writing k6.sid, writing k6.pid

## Problems

### paragonie/paseto (paragonie/paseto and paragonie/paserk (Packagist) v4.0.3)

* **v1.local** (absent)
  * Removed in 3.0
* **v1.public** (absent)
  * Removed in 3.0
* **v2.local** (absent)
  * Removed in 3.0
* **v2.public** (absent)
  * Removed in 3.0

### pypaseto (paseto (PyPI) 3.3.0)

Its v5 and v6 support is marked experimental.


### python-paseto (python-paseto (PyPI) 0.5.2)

* **v4.local** (partly)
  * accepts official vector 4-F-4, which must fail (base64url with stray bits at the end)
  * accepts official vector 4-F-5, which must fail (base64url with = padding)
* **paserk** (broken)
  * writing k4.local gives k4.local.Os8mUo7wxJ3AtHgKJY0GL9hwW2zIZ3ufPoZKJRDspKs=, not k4.local.Os8mUo7wxJ3AtHgKJY0GL9hwW2zIZ3ufPoZKJRDspKs
  * reading k4.local fails: Error: Incorrect padding
  * writing k4.secret gives k4.secret.fR\_BluxvD07lK97OR5wDy7ZbsyxrWRZOyKMc-OdcfGLoeOX5YncaeOT6Dr8…, not k4.secret.fR\_BluxvD07lK97OR5wDy7ZbsyxrWRZOyKMc-OdcfGLoeOX5YncaeOT6Dr8…
  * reading k4.secret fails: Error: Incorrect padding
  * writing k4.public gives k4.public.6Hjl-WJ3Gnjk-g6\_MH83TuSupCFitfjTsC0mPxBVChQ=, not k4.public.6Hjl-WJ3Gnjk-g6\_MH83TuSupCFitfjTsC0mPxBVChQ
  * reading k4.public fails: Error: Incorrect padding

### rusty-paseto (rusty_paseto (crates.io) 0.10.1)

A build can have only one version of public tokens ([#48](https://github.com/rrrodzilla/rusty_paseto/issues/48)), so this is four builds.

* **v3.public** (partly)
  * sometimes signs with a high S, which the reference implementation rejects

### daviddesmet/paseto-dotnet (Paseto.Core (NuGet) 1.6.2)

* **v3.local** (partly)
  * accepts official vector 3-F-4, which must fail (base64url with stray bits at the end)
* **v3.public** (partly)
  * sometimes signs with a high S, which the reference implementation rejects
* **v4.local** (partly)
  * accepts official vector 4-F-4, which must fail (base64url with stray bits at the end)

### scottbrady91/IdentityModel (ScottBrady.IdentityModel.Tokens.Paseto (NuGet) 3.1.1)

Its README says that PASETO support is deprecated. The code has been removed from the repository, but the package is still on NuGet.


### panva/paseto (paseto (npm) 4.0.1)

Only what's built in is tested. Its README has examples for adding v2.local and v4.local, and k2 and k4 key IDs also need an extension.


### paseto.js (paseto.js (npm) 0.1.7)

* **v1.public** (broken)
  * creates basic tokens that others reject (1 of 11 accept them)
  * creates claims tokens that others reject (1 of 11 accept them)
  * creates json-footer tokens that others reject (1 of 11 accept them)
  * creates text-footer tokens that others reject (1 of 11 accept them)

### nbaars/paseto4j (io.github.nbaars:paseto4j (Maven) 2026.2)

* **v3.public** (partly)
  * sometimes signs with a high S, which the reference implementation rejects

### atholbro/paseto (net.aholbrook.paseto:paseto (Maven) 0.9.0)

* **v3.public** (partly)
  * sometimes signs with a high S, which the reference implementation rejects

### o1egl/paseto (github.com/o1egl/paseto v1.0.0)

With a `nil` footer it creates tokens with the footer `null`. These tests pass `""` instead.


### vk-rv/pvx (github.com/vk-rv/pvx v0.0.0-20210912195928-ac00bc32f6e7)

* **v3.local** (partly)
  * accepts official vector 3-F-4, which must fail (base64url with stray bits at the end)
* **v4.local** (partly)
  * accepts official vector 4-F-4, which must fail (base64url with stray bits at the end)

### PySETO (pyseto (PyPI) 1.10.0)

* **v3.local** (partly)
  * accepts official vector 3-F-4, which must fail (base64url with stray bits at the end)
  * accepts official vector 3-F-5, which must fail (base64url with = padding)
* **v3.public** (partly)
  * sometimes signs with a high S, which the reference implementation rejects
* **v4.local** (partly)
  * accepts official vector 4-F-4, which must fail (base64url with stray bits at the end)
  * accepts official vector 4-F-5, which must fail (base64url with = padding)

### go-paseto (aidanwoods.dev/go-paseto v1.6.0)

* **v3.public** (partly)
  * sometimes signs with a high S, which the reference implementation rejects

### bannable/paseto (ruby-paseto (RubyGems) 0.2.0)

It doesn't load in plain Ruby, because it uses `Singleton` without requiring it. The adapter requires `singleton` first, as Rails apps do.

* **v3.public** (partly)
  * can't create claims: Paseto::ParseError: invalid message encoding, must be UTF-8
  * can't read claims tokens from atholbro-paseto, fast-paseto, go-paseto, panva-paseto, paseto-io-sandbox, paseto-kit, paseto-php, paseto-wasm, paseto4j, pasetors, pypaseto, pyseto, rusty-paseto: Paseto::ParseError: invalid payload encoding
  * sometimes signs with a high S, which the reference implementation rejects
* **v4.public** (partly)
  * can't create claims: Encoding::CompatibilityError: incompatible character encodings: ASCII-8BIT and UTF-8
  * can't read claims tokens from atholbro-paseto, fast-paseto, go-paseto, panva-paseto, paseto-io-sandbox, paseto-kit, paseto-php, paseto-ts, paseto-wasm, paseto4j, pasetors, pvx, pypaseto, pyseto, python-paseto, rusty-paseto: Paseto::ParseError: invalid payload encoding

### paseto-ts (paseto-ts (npm) 2.0.8)

* **v4.local** (partly)
  * accepts official vector 4-F-4, which must fail (base64url with stray bits at the end)
  * accepts official vector 4-F-5, which must fail (base64url with = padding)
* **paserk** (unchecked)
  * It takes and makes k4.local, k4.secret and k4.public keys, and these tokens were made with them. But it has no functions to convert them or make IDs, so there's nothing to compare.

### paseto-wasm (paseto-wasm (npm) 2.0.1)

* **v3.public** (partly)
  * creates wrong json-footer tokens: changed the footer
  * creates wrong text-footer tokens: changed the footer
  * sometimes signs with a high S, which the reference implementation rejects
* **paserk** (partly)
  * writing k3.lid gives k3.lid.1WraTeMX8C2aMrLNiKrfRqmK3kdVAwUEkAiLOPK\_GfuE, not k3.lid.IDdICrjeVsTWhKnUa7lnotwaQ4BM8mxHeTnajaafI\_Cu
  * writing k3.sid gives k3.sid.2oYLKLHQx1wt70FpMNEbgm2hU3lhABgi2ioom4Sv\_Nq-, not k3.sid.ocTs7FUP2IuYAzZLeirGPeNGkuMOIujo5WUNhMnz0WvO
  * writing k3.pid gives k3.pid.Sdujbh92\_CdiHmY9MpgDoId4NYs9mJMcjWNyZK2qlQdz, not k3.pid.zBHeson6CaNAEKPhdnihq3rOHbQ2RwbwTN75klTTKpud
  * writing k4.lid gives k4.lid.zREYVQrTuanGerVrSdukGIhFgWAN8b\_peA5m5UrVlH0A, not k4.lid.liqdlTB5JBkGAGumxigYIYTK4G3jlMbDLvX-Q5LMj-XV
  * writing k4.sid gives k4.sid.sqPDHhAdI6wAmoufUnGDClhz68prqq-EI3JPp2LBYBgV, not k4.sid.V6Pdzut92LmyTTXDCH1pMCcitXKiWu9FkhWeIBQOMAxi
  * writing k4.pid gives k4.pid.0h9HsmuzuoSuCL39Ax12aVBvsAD5shq40-t3wvYKICsy, not k4.pid.X9soOdgTHYP4HUWiZLPi09aFEU3t0oVUGWJZdZ0atSpg

### paseto-kit (paseto-kit (npm) 0.2.1)

* **v3.public** (partly)
  * sometimes signs with a high S, which the reference implementation rejects

### fast-paseto (fast-paseto (PyPI) 1.0.0)

* **v3.public** (partly)
  * sometimes signs with a high S, which the reference implementation rejects
* **paserk** (partly)
  * writing k4.lid gives k4.lid.-0xacv\_lSO7T3IRwindzjpw7smbfhpGLRXVEevobYnY, not k4.lid.liqdlTB5JBkGAGumxigYIYTK4G3jlMbDLvX-Q5LMj-XV
  * writing k4.sid gives k4.sid.iXmwzY2tVykUHqCpFrqSmMH8p7oWXXfYj6OeB6MXJns, not k4.sid.V6Pdzut92LmyTTXDCH1pMCcitXKiWu9FkhWeIBQOMAxi
  * writing k4.pid gives k4.pid.auHhladyIz9q3xn7aoDYpkreSlVzBvKft5dorku\_hj4, not k4.pid.X9soOdgTHYP4HUWiZLPi09aFEU3t0oVUGWJZdZ0atSpg

### paseto.io sandbox (github.com/paragonie/paseto-io 909b5fe)

The code behind the demo page, which isn't a library.

* **v3.public** (partly, not listed)
  * sometimes signs with a high S, which the reference implementation rejects

## Low S and high S in v3.public

Every ECDSA signature has two forms, one with a low S and one with a high S. The reference
implementation, paragonie/paseto, only makes and only accepts low S. So it rejects some of the
tokens from a library that makes both, and that counts as a problem in that library. Reading
high S is only noted here. The spec doesn't mention any of this, but PASETO's maintainers
[changed the official test vectors to low S in 2024](https://github.com/paseto-standard/test-vectors/commit/32d7406591eb022f9eff88abb84106dd9d42c0f2).
They said that only low S should be accepted, but that they wouldn't add a vector that tests for it,
since some developers can't control how strict their ECDSA library is.

| Library | Reads low S | Reads high S | Makes |
| --- | --- | --- | --- |
| paseto-php | ✅ yes | ✅ no | ✅ low |
| pypaseto | ✅ yes | yes | ✅ low |
| pasetors | ✅ yes | yes | ✅ low |
| rusty-paseto | ✅ yes | yes | ⚠️ low and high |
| paseto-dotnet | ✅ yes | yes | ⚠️ low and high |
| panva-paseto | ✅ yes | yes | ✅ low |
| paseto4j | ✅ yes | yes | ⚠️ low and high |
| atholbro-paseto | ✅ yes | yes | ⚠️ low and high |
| pyseto | ✅ yes | yes | ⚠️ low and high |
| go-paseto | ✅ yes | yes | ⚠️ low and high |
| ruby-paseto | ✅ yes | yes | ⚠️ low and high |
| paseto-wasm | ✅ yes | yes | ⚠️ low and high |
| paseto-kit | ✅ yes | yes | ⚠️ low and high |
| fast-paseto | ✅ yes | yes | ⚠️ low and high |
| paseto-io-sandbox | ✅ yes | yes | ⚠️ low and high |

## Who reads whose tokens

Rows create and columns read. Each cell is how many kinds of token were read correctly.

<details>
<summary>v1.local</summary>

| | instructure-paseto | rusty-paseto | paseto-dotnet | panva-paseto | paseto.js | jpaseto | paseto4j | atholbro-paseto | o1egl-paseto | paseto-elixir | pyseto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **instructure-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **rusty-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto-dotnet** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **panva-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto.js** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **jpaseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto4j** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **atholbro-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **o1egl-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto-elixir** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **pyseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |

</details>

<details>
<summary>v1.public</summary>

| | instructure-paseto | rusty-paseto | paseto-dotnet | scottbrady-identitymodel | panva-paseto | paseto.js | jpaseto | paseto4j | atholbro-paseto | o1egl-paseto | paseto-elixir | pyseto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **instructure-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **rusty-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto-dotnet** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **scottbrady-identitymodel** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **panva-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto.js** | 0/4 ⚠️ | 0/4 ⚠️ | 0/4 ⚠️ | 0/4 ⚠️ | 0/4 ⚠️ | 4/4 | 0/4 ⚠️ | 0/4 ⚠️ | 0/4 ⚠️ | 0/4 ⚠️ | 4/4 | 0/4 ⚠️ |
| **jpaseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto4j** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **atholbro-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **o1egl-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto-elixir** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **pyseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |

</details>

<details>
<summary>v2.local</summary>

| | pypaseto | python-paseto | instructure-paseto | pasetors | rusty-paseto | paseto.net | paseto-dotnet | paseto.js | jpaseto | paseto4j | atholbro-paseto | o1egl-paseto | pvx | share-paseto | libpaseto | paseto.rb | paseto-elixir | paseto-lua | pyseto | go-paseto | fast-paseto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **pypaseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **python-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **instructure-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **pasetors** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **rusty-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto.net** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto-dotnet** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto.js** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **jpaseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto4j** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **atholbro-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **o1egl-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **pvx** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **share-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **libpaseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto.rb** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto-elixir** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto-lua** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **pyseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **go-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **fast-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |

</details>

<details>
<summary>v2.public</summary>

| | pypaseto | python-paseto | instructure-paseto | pasetors | rusty-paseto | paseto.net | paseto-dotnet | scottbrady-identitymodel | panva-paseto | paseto.js | jpaseto | paseto4j | atholbro-paseto | o1egl-paseto | pvx | share-paseto | libpaseto | paseto.rb | paseto-elixir | paseto-lua | pyseto | go-paseto | fast-paseto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **pypaseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **python-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **instructure-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **pasetors** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **rusty-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto.net** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto-dotnet** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **scottbrady-identitymodel** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **panva-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto.js** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **jpaseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto4j** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **atholbro-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **o1egl-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **pvx** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **share-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **libpaseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto.rb** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto-elixir** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto-lua** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **pyseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **go-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **fast-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |

</details>

<details>
<summary>v3.local</summary>

| | paseto-php | pypaseto | rusty-paseto | paseto-dotnet | panva-paseto | paseto4j | atholbro-paseto | pvx | pyseto | go-paseto | ruby-paseto | paseto-wasm | paseto-kit | fast-paseto | paseto-io-sandbox |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **paseto-php** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **pypaseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **rusty-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **paseto-dotnet** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **panva-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **paseto4j** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **atholbro-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **pvx** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **pyseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **go-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **ruby-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **paseto-wasm** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **paseto-kit** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **fast-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **paseto-io-sandbox** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |

</details>

<details>
<summary>v3.public</summary>

| | paseto-php | pypaseto | pasetors | rusty-paseto | paseto-dotnet | panva-paseto | paseto4j | atholbro-paseto | pyseto | go-paseto | ruby-paseto | paseto-wasm | paseto-kit | fast-paseto | paseto-io-sandbox |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **paseto-php** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 |
| **pypaseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 |
| **pasetors** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 |
| **rusty-paseto** | low S only ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 |
| **paseto-dotnet** | low S only ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **panva-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 |
| **paseto4j** | low S only ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 |
| **atholbro-paseto** | low S only ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 |
| **pyseto** | low S only ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 |
| **go-paseto** | low S only ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 |
| **ruby-paseto** | low S only ⚠️ | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto-wasm** | low S only ⚠️ | 3/5 ⚠️ | 3/5 ⚠️ | 5/5 | 3/5 ⚠️ | 3/5 ⚠️ | 3/5 ⚠️ | 3/5 ⚠️ | 3/5 ⚠️ | 3/5 ⚠️ | 2/5 ⚠️ | 5/5 | 3/5 ⚠️ | 3/5 ⚠️ | 3/5 ⚠️ |
| **paseto-kit** | low S only ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 |
| **fast-paseto** | low S only ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 |
| **paseto-io-sandbox** | low S only ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 |

</details>

<details>
<summary>v4.local</summary>

| | paseto-php | pypaseto | python-paseto | pasetors | rusty-paseto | paseto-dotnet | paseto4j | atholbro-paseto | pvx | pyseto | go-paseto | ruby-paseto | paseto-ts | paseto-wasm | paseto-kit | fast-paseto | paseto-io-sandbox |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **paseto-php** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **pypaseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **python-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **pasetors** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **rusty-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **paseto-dotnet** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **paseto4j** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **atholbro-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **pvx** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **pyseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **go-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **ruby-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **paseto-ts** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **paseto-wasm** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **paseto-kit** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **fast-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **paseto-io-sandbox** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |

</details>

<details>
<summary>v4.public</summary>

| | paseto-php | pypaseto | python-paseto | pasetors | rusty-paseto | paseto-dotnet | panva-paseto | paseto4j | atholbro-paseto | pvx | pyseto | go-paseto | ruby-paseto | paseto-ts | paseto-wasm | paseto-kit | fast-paseto | paseto-io-sandbox |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **paseto-php** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **pypaseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **python-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **pasetors** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **rusty-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **paseto-dotnet** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **panva-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **paseto4j** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **atholbro-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **pvx** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **pyseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **go-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **ruby-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto-ts** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **paseto-wasm** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **paseto-kit** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **fast-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **paseto-io-sandbox** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |

</details>

<details>
<summary>v5.local</summary>

| | paseto-php | pypaseto | paseto-io-sandbox |
| --- | --- | --- | --- |
| **paseto-php** | 5/5 | 5/5 | 5/5 |
| **pypaseto** | 5/5 | 5/5 | 5/5 |
| **paseto-io-sandbox** | 5/5 | 5/5 | 5/5 |

</details>

<details>
<summary>v5.public</summary>

| | paseto-php | pypaseto | paseto-io-sandbox |
| --- | --- | --- | --- |
| **paseto-php** | 5/5 | 5/5 | 5/5 |
| **pypaseto** | 5/5 | 5/5 | 5/5 |
| **paseto-io-sandbox** | 5/5 | 5/5 | 5/5 |

</details>

<details>
<summary>v6.local</summary>

| | paseto-php | pypaseto | paseto-io-sandbox |
| --- | --- | --- | --- |
| **paseto-php** | 5/5 | 5/5 | 5/5 |
| **pypaseto** | 5/5 | 5/5 | 5/5 |
| **paseto-io-sandbox** | 5/5 | 5/5 | 5/5 |

</details>

<details>
<summary>v6.public</summary>

| | paseto-php | pypaseto | paseto-io-sandbox |
| --- | --- | --- | --- |
| **paseto-php** | 5/5 | 5/5 | 5/5 |
| **pypaseto** | 5/5 | 5/5 | 5/5 |
| **paseto-io-sandbox** | 5/5 | 5/5 | 5/5 |

</details>
