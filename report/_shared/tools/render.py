#!/usr/bin/env python3
"""Markdown (+ HTML page wrappers) + CSS -> styled HTML -> PDF.  Python 3.9+, stdlib only.

usage: render.py <doc.md> [--css FILE] [--out-dir DIR] [--html-only] [--landscape]

- Uses python-markdown if installed (tables, md_in_html, attr_list, fenced_code), else a built-in
  converter that covers what our documents use: headings, paragraphs, **bold**, *italic*, `code`,
  [links](), ![images](), tables, bullet/numbered lists, > callouts, --- rules, fenced code and
  <div ... markdown="1"> page wrappers.
- PDF: WeasyPrint if importable (keeps the @page "Page X of Y" footer), else headless Chrome/Chromium.
Prints the HTML and PDF paths. Exit 0 on success.
"""
import html
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_CSS = os.path.join(os.path.dirname(HERE), "templates", "plain.css")
CHROMES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "google-chrome", "chromium", "chromium-browser", "chrome", "msedge",
]


def inline(s):
    out, i = [], 0
    for m in re.finditer(r"`([^`]+)`", s):
        out.append(_inline_nocode(s[i:m.start()]))
        out.append("<code>%s</code>" % html.escape(m.group(1)))
        i = m.end()
    out.append(_inline_nocode(s[i:]))
    return "".join(out)


def _inline_nocode(s):
    # keep raw inline HTML tags, escape bare & < > elsewhere
    parts = re.split(r"(<[^>]+>)", s)
    s = "".join(p if p.startswith("<") and p.endswith(">") else html.escape(p, quote=False) for p in parts)
    s = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)\)", r'<img alt="\1" src="\2">', s)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    return s


def _table(lines):
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines]
    head, aligns, body = rows[0], rows[1], rows[2:]
    al = ["right" if a.endswith(":") and not a.startswith(":") else ("center" if a.startswith(":") and a.endswith(":") else "") for a in aligns]
    st = lambda j: (' style="text-align:%s"' % al[j]) if j < len(al) and al[j] else ""
    h = "<table><thead><tr>" + "".join("<th%s>%s</th>" % (st(j), inline(c)) for j, c in enumerate(head)) + "</tr></thead><tbody>"
    for r in body:
        h += "<tr>" + "".join("<td%s>%s</td>" % (st(j), inline(c)) for j, c in enumerate(r)) + "</tr>"
    return h + "</tbody></table>"


def md_to_html(text):
    lines = text.split("\n")
    out, i, para = [], 0, []

    def flush():
        if para:
            out.append("<p>%s</p>" % inline(" ".join(x.strip() for x in para)))
            para.clear()

    while i < len(lines):
        l = lines[i]
        s = l.strip()
        if s.startswith("```"):
            flush()
            j = i + 1
            buf = []
            while j < len(lines) and not lines[j].strip().startswith("```"):
                buf.append(lines[j])
                j += 1
            out.append("<pre><code>%s</code></pre>" % html.escape("\n".join(buf)))
            i = j + 1
            continue
        if s.startswith("<!--"):
            flush()
            while i < len(lines) and "-->" not in lines[i]:
                i += 1
            i += 1
            continue
        if re.match(r"^</?(div|section|article|header|footer|span|br|hr|img|figure|figcaption|table)\b", s):
            flush()
            out.append(re.sub(r'\smarkdown="1"', "", s))
            i += 1
            continue
        if not s:
            flush()
            i += 1
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", s)
        if m:
            flush()
            n = len(m.group(1))
            out.append("<h%d>%s</h%d>" % (n, inline(m.group(2).strip()), n))
            i += 1
            continue
        if re.match(r"^(-{3,}|\*{3,}|_{3,})$", s):
            flush()
            out.append("<hr>")
            i += 1
            continue
        if s.startswith("|") and i + 1 < len(lines) and re.match(r"^\|?\s*:?-{2,}", lines[i + 1].strip()):
            flush()
            j = i
            buf = []
            while j < len(lines) and lines[j].strip().startswith("|"):
                buf.append(lines[j])
                j += 1
            out.append(_table(buf))
            i = j
            continue
        if s.startswith(">"):
            flush()
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip()[1:].strip())
                i += 1
            out.append("<blockquote>%s</blockquote>" % md_to_html("\n".join(buf)))
            continue
        if re.match(r"^([-*+]|\d+[.)])\s+", s):
            flush()
            ordered = bool(re.match(r"^\d", s))
            tag = "ol" if ordered else "ul"
            items = []
            while i < len(lines) and re.match(r"^\s*([-*+]|\d+[.)])\s+", lines[i]):
                items.append(re.sub(r"^\s*([-*+]|\d+[.)])\s+", "", lines[i]))
                i += 1
            out.append("<%s>%s</%s>" % (tag, "".join("<li>%s</li>" % inline(x) for x in items), tag))
            continue
        para.append(l)
        i += 1
    flush()
    return "\n".join(out)


def convert(text):
    try:
        import markdown  # type: ignore
        return markdown.markdown(text, extensions=["tables", "md_in_html", "attr_list", "fenced_code", "sane_lists"]), "python-markdown"
    except ImportError:
        return md_to_html(text), "builtin"


def find_chrome():
    for c in CHROMES:
        p = c if os.path.isabs(c) else shutil.which(c)
        if p and os.path.exists(p):
            return p
    return None


def to_pdf(html_path, pdf_path, html_text, workdir):
    try:
        from weasyprint import HTML  # type: ignore
        HTML(string=html_text, base_url=workdir).write_pdf(pdf_path)
        return "weasyprint"
    except Exception:  # noqa: BLE001 (not installed or broken native libs)
        pass
    chrome = find_chrome()
    if not chrome:
        raise SystemExit("no PDF engine: install WeasyPrint or Google Chrome/Chromium")
    _r = subprocess.run([chrome, "--headless=new", "--disable-gpu", "--disable-crash-reporter", "--no-sandbox", "--no-pdf-header-footer", "--no-first-run",
                    "--print-to-pdf=" + pdf_path, "--virtual-time-budget=8000",
                    "file://" + html_path.replace(" ", "%20")],
                   stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True, timeout=120)
    # macOS headless Chrome can crash at teardown after writing the PDF: accept it when the file is there
    if _r.returncode != 0 and not (os.path.exists(pdf_path) and os.path.getsize(pdf_path) > 0):
        sys.stderr.write(_r.stderr[-2000:])
        raise SystemExit("chrome exited %d and wrote no PDF" % _r.returncode)
    return "chrome"


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    md_path = argv[0]
    css = DEFAULT_CSS
    out_dir = None
    if "--css" in argv:
        css = argv[argv.index("--css") + 1]
    if "--out-dir" in argv:
        out_dir = argv[argv.index("--out-dir") + 1]
    workdir = os.path.dirname(os.path.abspath(md_path))
    base = os.path.splitext(os.path.basename(md_path))[0]
    out_dir = os.path.abspath(out_dir or workdir)
    os.makedirs(out_dir, exist_ok=True)
    html_path, pdf_path = os.path.join(out_dir, base + ".html"), os.path.join(out_dir, base + ".pdf")
    body, engine = convert(open(md_path, encoding="utf-8").read())
    style = open(css, encoding="utf-8").read() if os.path.exists(css) else ""
    if "--landscape" in argv:
        style += "\n@page{size:A4 landscape}"
    doc = ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8">'
           '<meta name="viewport" content="width=device-width, initial-scale=1">'
           '<base href="file://%s/"><title>%s</title><style>\n%s\n</style></head><body>\n%s\n</body></html>\n'
           % (workdir.replace(" ", "%20"), html.escape(base), style, body))
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(doc)
    print("HTML (%s): %s" % (engine, html_path))
    if "--html-only" in argv:
        return 0
    print("PDF (%s): %s" % (to_pdf(html_path, pdf_path, doc, workdir), pdf_path))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
