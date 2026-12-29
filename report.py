"""Print total sales per product, highest first."""

import argparse
import csv
from collections import defaultdict
from collections.abc import Iterable
from decimal import Decimal
from pathlib import Path

SALES_FILE = Path(__file__).parent / "sales.csv"


def product_totals(rows: Iterable[dict[str, str]]) -> dict[str, Decimal]:
    """Sum amount per product, ordered highest first."""
    totals: defaultdict[str, Decimal] = defaultdict(Decimal)
    for row in rows:
        totals[row["product"]] += Decimal(row["amount"])
    return dict(sorted(totals.items(), key=lambda item: item[1], reverse=True))


def product_averages(rows: Iterable[dict[str, str]]) -> dict[str, Decimal]:
    """Average amount per product (unrounded), ordered highest first."""
    amounts: defaultdict[str, list[Decimal]] = defaultdict(list)
    for row in rows:
        amounts[row["product"]].append(Decimal(row["amount"]))
    averages = {
        product: sum(values, Decimal()) / len(values)
        for product, values in amounts.items()
    }
    return dict(sorted(averages.items(), key=lambda item: item[1], reverse=True))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--product", metavar="NAME", help="only print this product's total"
    )
    args = parser.parse_args()

    with SALES_FILE.open(newline="", encoding="utf-8") as f:
        totals = product_totals(csv.DictReader(f))

    if args.product is not None:
        if args.product not in totals:
            parser.error(
                f"unknown product {args.product!r} (available: {', '.join(totals)})"
            )
        totals = {args.product: totals[args.product]}

    for product, total in totals.items():
        print(f"{product:<15}{total:>10.2f}")


if __name__ == "__main__":
    main()
