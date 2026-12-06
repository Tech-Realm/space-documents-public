#!/usr/bin/env python3
"""HTML file -> PDF with headless Chrome/Chromium/Edge (WeasyPrint if importable and --weasy given).

usage: html2pdf.py <in.html> <out.pdf> [--weasy]
Page size comes from the HTML's CSS @page rule (e.g. A4, A4 landscape, 13.333in 7.5in for 16:9 decks).
"""
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import find_chrome  # noqa: E402


def main(a):
    if len(a) < 2:
        print(__doc__)
        return 2
    src, dst = os.path.abspath(a[0]), os.path.abspath(a[1])
    if "--weasy" in a:
        from weasyprint import HTML  # type: ignore
        HTML(filename=src).write_pdf(dst)
    else:
        chrome = find_chrome()
        if not chrome:
            print("no Chrome/Chromium found", file=sys.stderr)
            return 1
        _r = subprocess.run([chrome, "--headless=new", "--disable-gpu", "--disable-crash-reporter", "--no-sandbox", "--no-pdf-header-footer", "--no-first-run",
                        "--print-to-pdf=" + dst, "--virtual-time-budget=8000", "file://" + src.replace(" ", "%20")],
                       stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True, timeout=120)
        # macOS headless Chrome can crash at teardown after writing the PDF: accept it when the file is there
        if _r.returncode != 0 and not (os.path.exists(dst) and os.path.getsize(dst) > 0):
            sys.stderr.write(_r.stderr[-2000:])
            raise SystemExit("chrome exited %d and wrote no PDF" % _r.returncode)
    print("PDF:", dst)
    return 0 if os.path.exists(dst) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
