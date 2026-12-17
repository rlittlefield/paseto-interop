# Contributing

Please feel free to make pull requests to this project!

## Running it

The easiest way is on GitHub: fork this repository, turn on Actions in your fork, and run the
Interop workflow there on your branch. To run only some of the adapters, give their names,
such as `paseto-php,pyseto`.

On a Mac with VMPal, use `./run.sh`, or `./run.sh --only paseto-php,pyseto`.
See the [README](README.md#running-it).

## Guidelines

1. To add or change a library, see [Adding a library](README.md#adding-a-library) and
   [the adapter protocol](adapters/PROTOCOL.md). Pin the library's version, and commit its lockfile
   if it has one.
2. Keep adapters honest: use only the library's public API, and don't work around its bugs. If
   something fails, check that it's the library's fault and not the adapter's.
3. Include `paseto-php` in your runs, as paragonie/paseto is the reference implementation.
4. If your change affects the results, include the new `results/report.md` and
   `results/results.json` from a full run. On GitHub, they're in the run's `results` download.
   Don't edit them by hand.
5. The keys in `suite/keys.json` are public and only for these tests. Never add a real key.
6. We aren't doing a formal DCO. If you make a pull request here, you are
   certifying that the code you provided is yours to give, and you are
   licensing it under the MIT license as in the paseto-interop project.
7. Be helpful with any questions/concerns/discussion about your
   contribution. Thank you!

If you find a security problem in one of the libraries, please report it privately to that library
instead of opening a public issue or pull request here.
