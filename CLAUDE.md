# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Stack

- Python 3.15+, managed with uv. No runtime dependencies; pytest is the only dev dependency. No linter is configured.
- `report.py` (repo root) is the actual app: a standalone script that totals the `sales.csv` next to it (columns `date,product,amount`).
- `src/claude_starter_kit/` is still the uv template's hello-world stub and is not connected to `report.py`.
- Amounts are `Decimal`, parsed from the CSV strings; keep them out of `float`.

## Commands

```sh
uv run report.py                      # total sales per product, highest first
uv run report.py --product Notebook   # one product only; unknown names exit with an error
```

## Tests

```sh
uv run pytest -q                      # all tests
uv run pytest -q test_report.py::test_product_totals_sums_and_sorts_highest_first   # single test
```

`test_report.py` imports `report` directly from the repo root, so moving either file breaks it. It covers the calculation functions, not the CLI in `main()`.

## Rules

- Never read, print or commit `.env`.
- Run `uv run pytest -q` before saying a task is done.
- Use only the standard library unless the user agrees to a new package.
- Ask before deleting any file.
