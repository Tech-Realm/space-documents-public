#!/usr/bin/env python3
"""Merge PDFs in order: merge_pdfs.py out.pdf a.pdf b.pdf ...  (needs pypdf: pip install pypdf)"""
import sys
from pypdf import PdfWriter

out, ins = sys.argv[1], sys.argv[2:]
w = PdfWriter()
for p in ins:
    w.append(p)
with open(out, "wb") as f:
    w.write(f)
print("merged %d files -> %s" % (len(ins), out))
