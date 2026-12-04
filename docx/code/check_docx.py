#!/usr/bin/env python3
"""Validate a .docx: zip parts present, every XML part parses, paragraph/table counts, expected text."""
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

p, want = sys.argv[1], sys.argv[2:]
z = zipfile.ZipFile(p)
need = {"[Content_Types].xml", "_rels/.rels", "word/document.xml", "word/styles.xml"}
missing = need - set(z.namelist())
assert not missing, "missing parts: %s" % missing
for n in z.namelist():
    if n.endswith((".xml", ".rels")):
        ET.fromstring(z.read(n))
doc = z.read("word/document.xml").decode()
paras, tables = doc.count("<w:p>") + doc.count("<w:p "), doc.count("<w:tbl>")
text = re.sub(r"<[^>]+>", "", doc)
for w in want:
    assert w in text, "missing text: %r" % w
assert "{{" not in text, "placeholder left"
print("docx ok: %d paragraphs, %d tables" % (paras, tables))
