#!/usr/bin/env python3
"""Rows (CSV or JSON) -> .xlsx with a header row, a SUM formula row and frozen header.
usage: make_xlsx.py <in.csv|in.json> <out.xlsx> [--sum-col C]
Needs openpyxl (pip install openpyxl). Without it, writes <out>.csv and exits 3 so callers can tell.
"""
import csv
import json
import sys


def load(p):
    if p.endswith(".json"):
        d = json.load(open(p))
        return d[0], d[1:]
    rows = list(csv.reader(open(p, newline="")))
    return rows[0], rows[1:]


def num(v):
    try:
        return float(v) if "." in str(v) else int(v)
    except (TypeError, ValueError):
        return v


def main(a):
    if len(a) < 2:
        print(__doc__)
        return 2
    head, rows = load(a[0])
    sum_col = a[a.index("--sum-col") + 1] if "--sum-col" in a else None
    try:
        from openpyxl import Workbook
        from openpyxl.styles import Font
    except ImportError:
        with open(a[1] + ".csv", "w", newline="") as f:
            csv.writer(f).writerows([head] + rows)
        print("openpyxl missing: wrote CSV", a[1] + ".csv")
        return 3
    wb = Workbook()
    ws = wb.active
    ws.append(head)
    for c in ws[1]:
        c.font = Font(bold=True)
    for r in rows:
        ws.append([num(v) for v in r])
    if sum_col:
        last = ws.max_row
        ws.append(["Total"] + [None] * (len(head) - 1))
        ws["%s%d" % (sum_col, last + 1)] = "=SUM(%s2:%s%d)" % (sum_col, sum_col, last)
    ws.freeze_panes = "A2"
    wb.save(a[1])
    print("XLSX:", a[1])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
