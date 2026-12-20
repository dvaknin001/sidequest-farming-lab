"""Print a sales comparison from two rows of totals using only standard Python."""
import argparse
import csv
import re
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path


def dollars(amount):
    rounded = amount.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return f"${rounded:,.2f}"


def average(sales, orders):
    return dollars(sales / orders) if orders else "unavailable"


def report(source):
    rows = list(csv.reader(source))
    if (len(rows) != 3 or rows[0] != ["week", "sales", "orders"]
            or any(len(row) != 3 for row in rows)
            or [row[0] for row in rows[1:]] != ["previous", "current"]):
        raise ValueError("Use the sample header and one row each for previous and current.")

    totals = []
    for week, amount, count in rows[1:]:
        if not re.fullmatch(r"[0-9]{1,12}(?:\.[0-9]{1,2})?", amount):
            raise ValueError(f"Check {week} sales. Use an amount like 1250.50.")
        if not re.fullmatch(r"[0-9]{1,10}", count):
            raise ValueError(f"Check {week} orders. Use a whole number.")
        totals.append((Decimal(amount), int(count)))

    (old, before), (new, now) = totals
    percent = "unavailable because previous sales were zero"
    if old:
        change = ((new - old) * 100 / old).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        percent = f"{change:+.2f}%"
    caution = ""
    if (old and not before) or (new and not now):
        caution = "\nCheck the source data. Sales were recorded with zero orders."
    return (
        f"Sales moved from {dollars(old)} to {dollars(new)}. Change: {percent}.\n"
        f"Orders went from {before:,} to {now:,} ({now - before:+,}).\n"
        f"Average order value was {average(old, before)} last week "
        f"and {average(new, now)} this week.{caution}"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    args = parser.parse_args()
    try:
        with args.csv_path.open(encoding="utf-8-sig", newline="") as data:
            print(report(data))
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
