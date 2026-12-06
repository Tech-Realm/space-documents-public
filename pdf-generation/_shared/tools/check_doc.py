#!/usr/bin/env python3
"""Outcome check for a rendered document (PDF, or DOCX/XLSX via --kind).

usage: check_doc.py <file> [--pages MIN:MAX] [--max-mb N] [--expect TEXT]... [--forbid REGEX]...
Default forbids leftover placeholders: {{...}}, [[...]], TODO, TBD, XXX, Lorem ipsum, [CLIENT...], <placeholder>.
Text comes from pdftotext (poppler) or pypdf; page count from pypdf, pdfinfo or the raw /Type /Page count.
Prints one line per check, exit 0 only if all pass.
"""
import os
import re
import shutil
import subprocess
import sys
import zipfile

DEFAULT_FORBID = [r"\{\{[^}]*\}\}", r"\[\[[^\]]*\]\]", r"\bTODO\b", r"\bTBD\b", r"\bXXX\b", r"(?i)lorem ipsum",
                  r"\[CLIENT[^\]]*\]", r"<placeholder>"]


def pdf_pages(p):
    try:
        from pypdf import PdfReader  # type: ignore
        return len(PdfReader(p).pages)
    except Exception:  # noqa: BLE001
        pass
    if shutil.which("pdfinfo"):
        out = subprocess.run(["pdfinfo", p], capture_output=True, text=True).stdout
        m = re.search(r"Pages:\s+(\d+)", out)
        if m:
            return int(m.group(1))
    data = open(p, "rb").read()
    return len(re.findall(rb"/Type\s*/Page[^s]", data))


def pdf_text(p):
    if shutil.which("pdftotext"):
        return subprocess.run(["pdftotext", "-layout", p, "-"], capture_output=True, text=True).stdout
    try:
        from pypdf import PdfReader  # type: ignore
        return "\n".join((pg.extract_text() or "") for pg in PdfReader(p).pages)
    except Exception:  # noqa: BLE001
        return ""


def docx_text(p):
    with zipfile.ZipFile(p) as z:
        x = z.read("word/document.xml").decode("utf-8")
    return re.sub(r"<[^>]+>", " ", x.replace("</w:p>", "\n"))


def main(a):
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    path = a[0]
    ok = True

    def res(name, cond, detail=""):
        nonlocal ok
        ok = ok and cond
        print("%s  %s %s" % ("PASS" if cond else "FAIL", name, detail))

    res("exists", os.path.isfile(path) and os.path.getsize(path) > 500, path)
    if not ok:
        return 1
    mb = os.path.getsize(path) / 1048576.0
    max_mb = float(a[a.index("--max-mb") + 1]) if "--max-mb" in a else 20.0
    res("size", mb <= max_mb, "%.2f MB (max %.1f)" % (mb, max_mb))
    kind = os.path.splitext(path)[1].lower()
    if kind == ".pdf":
        head = open(path, "rb").read(5)
        res("pdf-header", head == b"%PDF-")
        n = pdf_pages(path)
        if "--pages" in a:
            lo, hi = (int(x) for x in a[a.index("--pages") + 1].split(":"))
            res("pages", lo <= n <= hi, "%d (want %d..%d)" % (n, lo, hi))
        else:
            res("pages", n >= 1, str(n))
        text = pdf_text(path)
    elif kind == ".docx":
        res("docx-zip", zipfile.is_zipfile(path))
        text = docx_text(path)
    else:
        text = open(path, encoding="utf-8", errors="replace").read()
    for i, v in enumerate(a):
        if v == "--expect":
            want = a[i + 1]
            res("expect", re.sub(r"\s+", " ", want).lower() in re.sub(r"\s+", " ", text).lower(), repr(want))
    forbids = [a[i + 1] for i, v in enumerate(a) if v == "--forbid"] or DEFAULT_FORBID
    for rx in forbids:
        m = re.search(rx, text)
        res("no-placeholder", m is None, "%s%s" % (rx, (" found " + repr(m.group(0)[:40])) if m else ""))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
