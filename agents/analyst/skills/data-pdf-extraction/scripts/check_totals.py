"""Compare the sum of one CSV column with the total printed in the source PDF."""
import argparse
import csv
import re
import sys
from decimal import Decimal

TOLERANCE = Decimal("0.005")
MINUS_SIGNS = "-" + chr(0x2212) + chr(0x2013)
GROUP_SEPARATORS = " '" + chr(0xA0) + chr(0x202F)
THOUSANDS_FOR_DECIMAL = {".": ",", ",": "."}


def parse_number(cell, decimal, thousands):
    text = cell.strip()
    negative = False
    if text.startswith("(") and text.endswith(")"):
        negative, text = True, text[1:-1]
    if text and text[-1] in MINUS_SIGNS:
        negative, text = True, text[:-1]
    if text and text[0] in MINUS_SIGNS:
        negative, text = True, text[1:]
    for char in GROUP_SEPARATORS + thousands:
        text = text.replace(char, "")
    text = text.replace(decimal, ".")
    if not re.fullmatch(r"\d+(\.\d+)?|\.\d+", text):
        raise ValueError(cell)
    value = Decimal(text)
    return -value if negative else value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    parser.add_argument("--column", required=True, help="header name of the column to sum")
    parser.add_argument("--printed-total", required=True, help="total as printed in the PDF")
    parser.add_argument("--decimal", default=".", choices=[".", ","])
    parser.add_argument("--thousands", choices=[",", ".", ""], help="default: the opposite of --decimal")
    parser.add_argument("--total-label", default="Total", help="label text of rows left out of the sum")
    parser.add_argument("--label-column", help="header name of the column holding row labels (default: the first column)")
    args = parser.parse_args()
    if args.thousands is None:
        args.thousands = THOUSANDS_FOR_DECIMAL[args.decimal]
    if args.thousands == args.decimal:
        parser.error("--decimal and --thousands must differ")

    with open(args.csv_file, newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    if not rows or args.column not in rows[0]:
        sys.exit(f"column {args.column!r} not found in {args.csv_file}")
    label_column = args.label_column or next(iter(rows[0]))
    if label_column not in rows[0]:
        sys.exit(f"label column {label_column!r} not found in {args.csv_file}")

    total, counted, empty, bad = Decimal(0), 0, 0, []
    for number, row in enumerate(rows, start=2):
        if (row[label_column] or "").strip().lower() == args.total_label.lower():
            continue
        cell = row[args.column]
        if cell is None or not cell.strip():
            empty += 1
            continue
        try:
            total += parse_number(cell, args.decimal, args.thousands)
            counted += 1
        except ValueError:
            bad.append((number, cell))
    printed = parse_number(args.printed_total, args.decimal, args.thousands)
    print(f"rows summed: {counted}; empty cells skipped: {empty}; unparsable cells: {bad}")
    print(f"sum {total} printed {printed} difference {total - printed}")
    if bad or abs(total - printed) > TOLERANCE:
        sys.exit(1)


if __name__ == "__main__":
    main()
