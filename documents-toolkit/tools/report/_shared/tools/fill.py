#!/usr/bin/env python3
"""Fill {{KEY}} placeholders in a template from a JSON file. Fails if any placeholder is left.

usage: fill.py <template> <values.json> <out>
Values may be strings, numbers or lists (lists become markdown bullet lines).
"""
import json
import re
import sys


def main(a):
    if len(a) != 3:
        print(__doc__)
        return 2
    tpl = open(a[0], encoding="utf-8").read()
    vals = json.load(open(a[1], encoding="utf-8"))

    def rep(m):
        k = m.group(1).strip()
        if k not in vals:
            return m.group(0)
        v = vals[k]
        if isinstance(v, list):
            return "\n".join("- %s" % x for x in v)
        return str(v)

    out = re.sub(r"\{\{\s*([A-Za-z0-9_]+)\s*\}\}", rep, tpl)
    left = sorted(set(re.findall(r"\{\{\s*([A-Za-z0-9_]+)\s*\}\}", out)))
    if left:
        print("unfilled placeholders: %s" % ", ".join(left), file=sys.stderr)
        return 1
    open(a[2], "w", encoding="utf-8").write(out)
    print("wrote", a[2])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
