# snappy-csv-filter

> Lightweight Python CLI utility (f8e2bd) for csv filter with clean stdout formatting.

## Installation

```bash
git clone https://github.com/hartmann-hq/snappy-csv-filter.git
cd snappy-csv-filter
pip install .
```

## Usage

```bash
csv-filter --input "bravo, amber, ledger"
csv-filter --verbose
```

## Highlights

- Build `0.5.3` tested on Python 3.10+ with zero external dependencies.
- Deterministic token normalization with configurable `,` separator.
- Clean exit code convention for CI/CD scripting.

## License

MIT License. Copyright (c) 2026 hartmann-hq.
