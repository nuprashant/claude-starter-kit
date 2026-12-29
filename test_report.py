from decimal import Decimal

from report import product_averages, product_totals


def test_product_totals_sums_and_sorts_highest_first():
    rows = [
        {"product": "Pen", "amount": "0.10"},
        {"product": "Lamp", "amount": "20.00"},
        {"product": "Pen", "amount": "0.20"},
        {"product": "Mug", "amount": "7.50"},
        {"product": "Lamp", "amount": "5.25"},
    ]

    assert list(product_totals(rows).items()) == [
        ("Lamp", Decimal("25.25")),
        ("Mug", Decimal("7.50")),
        ("Pen", Decimal("0.30")),
    ]


def test_product_averages_divides_by_count_and_sorts_highest_first():
    rows = [
        {"product": "Pen", "amount": "0.10"},
        {"product": "Lamp", "amount": "4.00"},
        {"product": "Pen", "amount": "0.20"},
        {"product": "Mug", "amount": "7.50"},
        {"product": "Lamp", "amount": "5.25"},
    ]

    # Lamp has the highest total, but Mug has the highest average.
    assert list(product_averages(rows).items()) == [
        ("Mug", Decimal("7.50")),
        ("Lamp", Decimal("4.625")),
        ("Pen", Decimal("0.15")),
    ]
