# BibTeX Audit

Catch bibliography defects before a paper or thesis is compiled.

<p align="center"><img src="assets/banner.svg" alt="BibTeX Audit animated banner" width="100%"></p>

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Runtime](https://img.shields.io/badge/Runtime-standard%20library-16A34A) ![License](https://img.shields.io/badge/License-MIT-8B5CF6)

## Why it exists

Large .bib files accumulate duplicate citation keys, incomplete entries and cross-references to entries that no longer exist.

## Features

- Scans nested braces and quoted values when locating entry boundaries.
- Checks duplicate citation keys and common required fields.
- Finds crossref fields that point to missing entries.
- Produces human-readable or JSON diagnostics with line numbers.

## Run

Python 3.10+; no third-party runtime packages.

```bash
python3 main.py --help
python3 main.py references.bib
python3 main.py references.bib --json
python3 -m unittest discover -s tests -v
```

## Example

```text
ERROR duplicate-key: smith2024 appears twice
WARN  missing-field: @article smith2024 has no journal
ERROR broken-crossref: chapter1 refers to missing book2020
```

## Scope

Required-field rules cover common classic BibTeX types only. It does not expand @string macros or evaluate TeX expressions; compile with BibTeX/biber as the final check.

All processing is local. Input files are read-only; output is written only when an explicit output path is supplied.

## Layout

```text
main.py  tests/test_main.py  assets/banner.svg  LICENSE
```

## Contributing

Add a small fixture and a regression test for each new rule. Unsupported syntax should produce a clear limitation rather than a guessed result.

## License

MIT. See [LICENSE](LICENSE).

More independent tools: [error404dt.ir](https://error404dt.ir).
