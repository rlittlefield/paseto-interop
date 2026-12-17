# PASETO interoperability report

Run on 2026-12-17, against `paragonie/paseto-io@909b5fee3db5aaad854cadcb991d0247bd41e814` and `paseto-standard/test-vectors@ab6a5cc6cb5ce3a833051e299a9e4e60db426699`.

**164** claims on paseto.io, **104** tested:

* ✅ 85 work
* ⚠️ 12 work, with problems
* ❌ 2 don't interoperate
* 🚫 4 aren't in the current release
* ❔ 1 have nothing to check them against
* · 60 not tested yet

## Claims

| Library | Language | Tested | v1.local | v1.public | v2.local | v2.public | v3.local | v3.public | v4.local | v4.public | paserk |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [paragonie/paseto](https://github.com/paragonie/paseto) | PHP | paragonie/paseto and paragonie/paserk (Packagist) v4.0.3 | 🚫 | 🚫 | 🚫 | 🚫 | ✅ | ⚠️ | ✅ | ✅ | ✅ |
| [pypaseto](https://github.com/rlittlefield/pypaseto) | Python | paseto (PyPI) 3.3.0 |  |  | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [python-paseto](https://github.com/purificant/python-paseto) | Python | python-paseto (PyPI) 0.5.2 |  |  | ✅ | ✅ |  |  | ⚠️ | ✅ | ❌ |
| [swift-paseto](https://github.com/aidantwoods/swift-paseto) | Swift |  | · |  | · | · | · | · | · | · |  |
| [instructure/paseto](https://github.com/instructure/paseto) | Rust | paseto (crates.io) 2.0.2+1.0.3 | ✅ | ✅ | ✅ | ✅ |  |  |  |  |  |
| [brycx/pasetors](https://github.com/brycx/pasetors) | Rust | pasetors (crates.io) 0.8.1 |  |  | ✅ | ✅ |  | ✅ | ✅ | ✅ | ✅ |
| [rusty-paseto](https://github.com/rrrodzilla/rusty_paseto) | Rust | rusty_paseto (crates.io) 0.10.1 | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| [dustinsoftware/paseto.net](https://github.com/dustinsoftware/paseto.net) | .NET Standard |  |  |  | · | · |  |  |  |  |  |
| [daviddesmet/paseto-dotnet](https://github.com/daviddesmet/paseto-dotnet) | .NET |  | · | · | · | · | · | · | · | · | · |
| [scottbrady91/IdentityModel](https://github.com/scottbrady91/IdentityModel) | .NET |  |  | · |  | · |  |  |  |  |  |
| [panva/paseto](https://github.com/panva/paseto) | JavaScript | paseto (npm) 4.0.1 | ✅ | ✅ |  | ✅ | ✅ | ✅ |  | ✅ | ✅ |
| [paseto.js](https://github.com/sjudson/paseto.js) | JavaScript | paseto.js (npm) 0.1.7 | ✅ | ❌ | ✅ | ✅ |  |  |  |  |  |
| [JPaseto](https://github.com/paseto-toolkit/jpaseto) | Java |  | · | · | · | · |  |  |  |  |  |
| [nbaars/paseto4j](https://github.com/nbaars/paseto4j) | Java |  | · | · | · | · | · | · | · | · | · |
| [atholbro/paseto](https://github.com/atholbro/paseto) | Kotlin |  | · | · | · | · | · | · | · | · |  |
| [o1egl/paseto](https://github.com/o1egl/paseto) | Go | github.com/o1egl/paseto v1.0.0 | ✅ | ✅ | ✅ | ✅ |  |  |  |  |  |
| [vk-rv/pvx](https://github.com/vk-rv/pvx) | Go | github.com/vk-rv/pvx v0.0.0-20210912195928-ac00bc32f6e7 |  |  | ✅ | ✅ | ⚠️ |  | ⚠️ | ✅ |  |
| [lib/paseto](https://godoc.org/github.com/shuLhan/share/lib/paseto) | Go | github.com/shuLhan/share v0.53.1 |  |  | ✅ | ✅ |  |  |  |  |  |
| [authenticvision/libpaseto](https://github.com/authenticvision/libpaseto) | C |  |  |  | · | · |  |  |  |  |  |
| [mguymon/paseto.rb](https://github.com/mguymon/paseto.rb) | Ruby | paseto (RubyGems) 0.4.1 |  |  | ✅ | ✅ |  |  |  |  |  |
| [Ianleeclark/Paseto](https://github.com/Ianleeclark/Paseto) | Elixir |  | · | · | · | · |  |  |  |  |  |
| [peter-evans/paseto-lua](https://github.com/peter-evans/paseto-lua) | Lua |  |  |  | · | · |  |  |  |  |  |
| [PySETO](https://github.com/dajiaji/pyseto) | Python | pyseto (PyPI) 1.10.0 | ✅ | ✅ | ✅ | ✅ | ⚠️ | ✅ | ⚠️ | ✅ | ✅ |
| [go-paseto](https://github.com/aidantwoods/go-paseto) | Go | aidanwoods.dev/go-paseto v1.6.0 |  |  | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |  |
| [bannable/paseto](https://github.com/bannable/paseto) | Ruby | ruby-paseto (RubyGems) 0.2.0 |  |  |  |  | ✅ | ⚠️ | ✅ | ⚠️ | ✅ |
| [paseto-ts](https://github.com/auth70/paseto-ts) | TypeScript | paseto-ts (npm) 2.0.8 |  |  |  |  |  |  | ⚠️ | ✅ | ❔ |
| [paseto-haskell](https://github.com/intricate/paseto-haskell) | Haskell |  |  |  |  |  | · | · | · | · |  |
| [paseto_dart](https://github.com/nogipx/paseto_dart) | Dart |  |  |  |  |  |  |  | · | · | · |
| [paseto-wasm](https://github.com/achmadk/paseto-wasm) | TypeScript | paseto-wasm (npm) 2.0.1 |  |  |  |  | ✅ | ⚠️ | ✅ | ✅ | ⚠️ |
| [paseto-kit](https://github.com/Elalitareq/paseto-kit) | TypeScript | paseto-kit (npm) 0.2.1 |  |  |  |  | ✅ | ✅ | ✅ | ✅ | ✅ |
| [Gaseto](https://github.com/atomfinger/gaseto) | Gleam |  |  |  |  |  | · | · | · | · |  |
| [fast-paseto](https://github.com/CodingCogs-OSS/Fast-Paseto) | Python | fast-paseto (PyPI) 1.0.0 |  |  | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ⚠️ |

➕ means it isn't listed on paseto.io, but the library has it. Blank means neither.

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
* **v3.public** (partly)
  * rejects valid signatures with a high S: ParagonIE\Paseto\Exception\PasetoException: Invalid signature for this message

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


### paseto.js (paseto.js (npm) 0.1.7)

* **v1.public** (broken)
  * creates basic tokens that others reject (0 of 5 accept them)
  * creates claims tokens that others reject (0 of 5 accept them)
  * creates json-footer tokens that others reject (0 of 5 accept them)
  * creates text-footer tokens that others reject (0 of 5 accept them)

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
* **v4.local** (partly)
  * accepts official vector 4-F-4, which must fail (base64url with stray bits at the end)
  * accepts official vector 4-F-5, which must fail (base64url with = padding)

### bannable/paseto (ruby-paseto (RubyGems) 0.2.0)

It doesn't load in plain Ruby, because it uses `Singleton` without requiring it. The adapter requires `singleton` first, as Rails apps do.

* **v3.public** (partly)
  * can't create claims: Paseto::ParseError: invalid message encoding, must be UTF-8
  * can't read claims tokens from all: Paseto::ParseError: invalid payload encoding
* **v4.public** (partly)
  * can't create claims: Encoding::CompatibilityError: incompatible character encodings: ASCII-8BIT and UTF-8
  * can't read claims tokens from all: Paseto::ParseError: invalid payload encoding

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
* **paserk** (partly)
  * writing k3.lid gives k3.lid.1WraTeMX8C2aMrLNiKrfRqmK3kdVAwUEkAiLOPK\_GfuE, not k3.lid.IDdICrjeVsTWhKnUa7lnotwaQ4BM8mxHeTnajaafI\_Cu
  * writing k3.sid gives k3.sid.2oYLKLHQx1wt70FpMNEbgm2hU3lhABgi2ioom4Sv\_Nq-, not k3.sid.ocTs7FUP2IuYAzZLeirGPeNGkuMOIujo5WUNhMnz0WvO
  * writing k3.pid gives k3.pid.Sdujbh92\_CdiHmY9MpgDoId4NYs9mJMcjWNyZK2qlQdz, not k3.pid.zBHeson6CaNAEKPhdnihq3rOHbQ2RwbwTN75klTTKpud
  * writing k4.lid gives k4.lid.zREYVQrTuanGerVrSdukGIhFgWAN8b\_peA5m5UrVlH0A, not k4.lid.liqdlTB5JBkGAGumxigYIYTK4G3jlMbDLvX-Q5LMj-XV
  * writing k4.sid gives k4.sid.sqPDHhAdI6wAmoufUnGDClhz68prqq-EI3JPp2LBYBgV, not k4.sid.V6Pdzut92LmyTTXDCH1pMCcitXKiWu9FkhWeIBQOMAxi
  * writing k4.pid gives k4.pid.0h9HsmuzuoSuCL39Ax12aVBvsAD5shq40-t3wvYKICsy, not k4.pid.X9soOdgTHYP4HUWiZLPi09aFEU3t0oVUGWJZdZ0atSpg

### fast-paseto (fast-paseto (PyPI) 1.0.0)

* **paserk** (partly)
  * writing k4.lid gives k4.lid.-0xacv\_lSO7T3IRwindzjpw7smbfhpGLRXVEevobYnY, not k4.lid.liqdlTB5JBkGAGumxigYIYTK4G3jlMbDLvX-Q5LMj-XV
  * writing k4.sid gives k4.sid.iXmwzY2tVykUHqCpFrqSmMH8p7oWXXfYj6OeB6MXJns, not k4.sid.V6Pdzut92LmyTTXDCH1pMCcitXKiWu9FkhWeIBQOMAxi
  * writing k4.pid gives k4.pid.auHhladyIz9q3xn7aoDYpkreSlVzBvKft5dorku\_hj4, not k4.pid.X9soOdgTHYP4HUWiZLPi09aFEU3t0oVUGWJZdZ0atSpg

## Low S and high S in v3.public

Every ECDSA signature has two valid forms, one with a low S and one with a high S. The PASETO
spec doesn't prefer either. A library that rejects high S can't read about half of the tokens
from one that makes both.

| Library | Reads low S | Reads high S | Makes |
| --- | --- | --- | --- |
| paseto-php | ✅ | ❌ | low |
| pypaseto | ✅ | ✅ | low |
| pasetors | ✅ | ✅ | low |
| rusty-paseto | ✅ | ✅ | low and high |
| panva-paseto | ✅ | ✅ | low |
| pyseto | ✅ | ✅ | low and high |
| go-paseto | ✅ | ✅ | low and high |
| ruby-paseto | ✅ | ✅ | low and high |
| paseto-wasm | ✅ | ✅ | low and high |
| paseto-kit | ✅ | ✅ | low and high |
| fast-paseto | ✅ | ✅ | low and high |

## Who reads whose tokens

Rows create and columns read. Each cell is how many kinds of token were read correctly.

<details>
<summary>v1.local</summary>

| | instructure-paseto | rusty-paseto | panva-paseto | paseto.js | o1egl-paseto | pyseto |
| --- | --- | --- | --- | --- | --- | --- |
| **instructure-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **rusty-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **panva-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto.js** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **o1egl-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **pyseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |

</details>

<details>
<summary>v1.public</summary>

| | instructure-paseto | rusty-paseto | panva-paseto | paseto.js | o1egl-paseto | pyseto |
| --- | --- | --- | --- | --- | --- | --- |
| **instructure-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **rusty-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **panva-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto.js** | 0/4 ⚠️ | 0/4 ⚠️ | 0/4 ⚠️ | 4/4 | 0/4 ⚠️ | 0/4 ⚠️ |
| **o1egl-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **pyseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |

</details>

<details>
<summary>v2.local</summary>

| | pypaseto | python-paseto | instructure-paseto | pasetors | rusty-paseto | paseto.js | o1egl-paseto | pvx | share-paseto | paseto.rb | pyseto | go-paseto | fast-paseto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **pypaseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **python-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **instructure-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **pasetors** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **rusty-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto.js** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **o1egl-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **pvx** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **share-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto.rb** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **pyseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **go-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **fast-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |

</details>

<details>
<summary>v2.public</summary>

| | pypaseto | python-paseto | instructure-paseto | pasetors | rusty-paseto | panva-paseto | paseto.js | o1egl-paseto | pvx | share-paseto | paseto.rb | pyseto | go-paseto | fast-paseto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **pypaseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **python-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **instructure-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **pasetors** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **rusty-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **panva-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto.js** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **o1egl-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **pvx** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **share-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto.rb** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **pyseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **go-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **fast-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |

</details>

<details>
<summary>v3.local</summary>

| | paseto-php | pypaseto | rusty-paseto | panva-paseto | pvx | pyseto | go-paseto | ruby-paseto | paseto-wasm | paseto-kit | fast-paseto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **paseto-php** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **pypaseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **rusty-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **panva-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **pvx** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **pyseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **go-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **ruby-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **paseto-wasm** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **paseto-kit** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **fast-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |

</details>

<details>
<summary>v3.public</summary>

| | paseto-php | pypaseto | pasetors | rusty-paseto | panva-paseto | pyseto | go-paseto | ruby-paseto | paseto-wasm | paseto-kit | fast-paseto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **paseto-php** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 |
| **pypaseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 |
| **pasetors** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 |
| **rusty-paseto** | low S only ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 |
| **panva-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 |
| **pyseto** | low S only ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 |
| **go-paseto** | low S only ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 |
| **ruby-paseto** | low S only ⚠️ | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto-wasm** | low S only ⚠️ | 3/5 ⚠️ | 3/5 ⚠️ | 5/5 | 3/5 ⚠️ | 3/5 ⚠️ | 3/5 ⚠️ | 2/5 ⚠️ | 5/5 | 3/5 ⚠️ | 3/5 ⚠️ |
| **paseto-kit** | low S only ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 |
| **fast-paseto** | low S only ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 |

</details>

<details>
<summary>v4.local</summary>

| | paseto-php | pypaseto | python-paseto | pasetors | rusty-paseto | pvx | pyseto | go-paseto | ruby-paseto | paseto-ts | paseto-wasm | paseto-kit | fast-paseto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **paseto-php** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **pypaseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **python-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **pasetors** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **rusty-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **pvx** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **pyseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **go-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **ruby-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **paseto-ts** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **paseto-wasm** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **paseto-kit** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| **fast-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |

</details>

<details>
<summary>v4.public</summary>

| | paseto-php | pypaseto | python-paseto | pasetors | rusty-paseto | panva-paseto | pvx | pyseto | go-paseto | ruby-paseto | paseto-ts | paseto-wasm | paseto-kit | fast-paseto |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **paseto-php** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 |
| **pypaseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 |
| **python-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 |
| **pasetors** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 |
| **rusty-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 |
| **panva-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 |
| **pvx** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 |
| **pyseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 |
| **go-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 |
| **ruby-paseto** | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 | 4/4 |
| **paseto-ts** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 |
| **paseto-wasm** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 |
| **paseto-kit** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 |
| **fast-paseto** | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 ⚠️ | 5/5 | 5/5 | 5/5 | 5/5 |

</details>
