#!/usr/bin/env python3
"""csvcols: profile each column of a CSV file.

For every column it reports: non-empty count, blank count, unique count,
the guessed type (int, float, date, or text), and the shortest and longest value.

Usage:
  csvcols input.csv
"""
import argparse
import csv
import datetime
import json
import sys

__version__ = "0.2.0"


def guess_type(values):
    """Guess one type for a list of non-empty strings."""
    if not values:
        return "empty"
    if all(_is_int(v) for v in values):
        return "int"
    if all(_is_float(v) for v in values):
        return "float"
    if all(_is_date(v) for v in values):
        return "date"
    return "text"


def _is_int(v):
    try:
        int(v)
        return True
    except ValueError:
        return False


def _is_float(v):
    try:
        float(v)
        return True
    except ValueError:
        return False


def _is_date(v):
    try:
        datetime.date.fromisoformat(v)
        return True
    except ValueError:
        return False


def profile(rows):
    """Return a list of per-column dicts. First row is the header."""
    if not rows:
        return []
    header, body = rows[0], rows[1:]
    width = len(header)
    report = []
    for i in range(width):
        cells = [(row[i].strip() if i < len(row) else "") for row in body]
        values = [c for c in cells if c]
        report.append({
            "name": header[i].strip() or f"column_{i + 1}",
            "rows": len(cells),
            "blank": len(cells) - len(values),
            "unique": len(set(values)),
            "type": guess_type(values),
            "shortest": min(values, key=len) if values else "",
            "longest": max(values, key=len) if values else "",
        })
    return report


def format_report(report):
    lines = []
    for col in report:
        lines.append(
            f"{col['name']}: type={col['type']} rows={col['rows']} "
            f"blank={col['blank']} unique={col['unique']} "
            f"shortest={col['shortest']!r} longest={col['longest']!r}"
        )
    return "\n".join(lines)


def cli(argv=None):
    parser = argparse.ArgumentParser(description="Profile each column of a CSV file.")
    parser.add_argument("input", help="CSV file to profile")
    parser.add_argument("--json", action="store_true", help="print the report as JSON")
    parser.add_argument("--version", action="version", version=__version__)
    args = parser.parse_args(argv)
    try:
        with open(args.input, newline="", encoding="utf-8") as f:
            rows = list(csv.reader(f))
    except FileNotFoundError:
        print(f"csvcols: no such file: {args.input}", file=sys.stderr)
        return 1
    report = profile(rows)
    if not report:
        print("csvcols: file is empty", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(format_report(report))
    return 0


if __name__ == "__main__":
    sys.exit(cli())
