#!/usr/bin/env python3
"""Markdown -> .docx with the stdlib only (zipfile + WordprocessingML). No python-docx needed.

usage: md2docx.py <in.md> <out.docx> [--title TITLE]
Covers: # headings (1-3), paragraphs, **bold**, *italic*, `code`, bullet and numbered lists, tables, > quotes.
Uses Word's built-in style names (Title, Heading1-3, ListBullet, ListNumber, Quote) so Word/Pages/LibreOffice
apply their own look; open it and restyle in Word if a brand template is needed.
"""
import re
import sys
import zipfile
from xml.sax.saxutils import escape

CT = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="xml" ContentType="application/xml"/>
<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>
</Types>"""
RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>
</Relationships>"""
DOCRELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
</Relationships>"""
W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'


def style(sid, name, size, bold=False, color=None, based="Normal", italic=False):
    rpr = '<w:sz w:val="%d"/>' % size + ("<w:b/>" if bold else "") + ("<w:i/>" if italic else "") + ('<w:color w:val="%s"/>' % color if color else "")
    return ('<w:style w:type="paragraph" w:styleId="%s"><w:name w:val="%s"/><w:basedOn w:val="%s"/><w:qFormat/>'
            '<w:pPr><w:spacing w:before="160" w:after="80"/></w:pPr><w:rPr>%s</w:rPr></w:style>' % (sid, name, based, rpr))


STYLES = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:styles %s>'
          '<w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/><w:sz w:val="22"/></w:rPr></w:rPrDefault>'
          '<w:pPrDefault><w:pPr><w:spacing w:after="120" w:line="276" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>'
          '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style>'
          % W + style("Title", "Title", 52, True) + style("Heading1", "heading 1", 34, True, "2F5BEA") +
          style("Heading2", "heading 2", 28, True) + style("Heading3", "heading 3", 24, True) +
          style("Quote", "Quote", 22, False, "555555", italic=True) + style("ListBullet", "List Bullet", 22) +
          style("ListNumber", "List Number", 22) + '<w:style w:type="table" w:styleId="TableGrid"><w:name w:val="Table Grid"/>'
          '<w:tblPr><w:tblBorders><w:top w:val="single" w:sz="4"/><w:left w:val="single" w:sz="4"/><w:bottom w:val="single" w:sz="4"/>'
          '<w:right w:val="single" w:sz="4"/><w:insideH w:val="single" w:sz="4"/><w:insideV w:val="single" w:sz="4"/></w:tblBorders></w:tblPr></w:style>'
          '</w:styles>')


def runs(text):
    out = []
    for tok in re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)", text):
        if not tok:
            continue
        rpr = ""
        if tok.startswith("**"):
            tok, rpr = tok[2:-2], "<w:b/>"
        elif tok.startswith("`"):
            tok, rpr = tok[1:-1], '<w:rFonts w:ascii="Consolas" w:hAnsi="Consolas"/>'
        elif tok.startswith("*"):
            tok, rpr = tok[1:-1], "<w:i/>"
        tok = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1 (\2)", tok)
        out.append('<w:r>%s<w:t xml:space="preserve">%s</w:t></w:r>' % ("<w:rPr>%s</w:rPr>" % rpr if rpr else "", escape(tok)))
    return "".join(out)


def para(text, st=None, prefix=""):
    ppr = '<w:pPr><w:pStyle w:val="%s"/></w:pPr>' % st if st else ""
    return "<w:p>%s%s</w:p>" % (ppr, runs(prefix + text))


def table(lines):
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines if not re.match(r"^\|?\s*:?-{2,}", l.strip())]
    x = '<w:tbl><w:tblPr><w:tblStyle w:val="TableGrid"/><w:tblW w:w="0" w:type="auto"/></w:tblPr>'
    for i, r in enumerate(rows):
        x += "<w:tr>" + "".join("<w:tc><w:p>%s</w:p></w:tc>" % runs(("**%s**" % c) if i == 0 and c else c) for c in r) + "</w:tr>"
    return x + "</w:tbl>"


def convert(md, title=None):
    body, lines, i = [], md.split("\n"), 0
    if title:
        body.append(para(title, "Title"))
    while i < len(lines):
        s = lines[i].strip()
        if not s or s.startswith(("<", "```")):
            i += 1
            continue
        m = re.match(r"^(#{1,3})\s+(.*)", s)
        if m:
            body.append(para(m.group(2), "Heading%d" % len(m.group(1))))
        elif s.startswith("|"):
            buf = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                buf.append(lines[i])
                i += 1
            body.append(table(buf))
            continue
        elif re.match(r"^[-*+]\s+", s):
            body.append(para(re.sub(r"^[-*+]\s+", "", s), "ListBullet", "• "))
        elif re.match(r"^\d+[.)]\s+", s):
            n = re.match(r"^(\d+)", s).group(1)
            body.append(para(re.sub(r"^\d+[.)]\s+", "", s), "ListNumber", n + ". "))
        elif s.startswith(">"):
            body.append(para(s.lstrip("> "), "Quote"))
        else:
            body.append(para(s))
        i += 1
    sect = '<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134"/></w:sectPr>'
    return '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document %s><w:body>%s%s</w:body></w:document>' % (W, "".join(body), sect)


def main(a):
    if len(a) < 2:
        print(__doc__)
        return 2
    title = a[a.index("--title") + 1] if "--title" in a else None
    doc = convert(open(a[0], encoding="utf-8").read(), title)
    core = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><cp:coreProperties '
            'xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
            'xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:title>%s</dc:title></cp:coreProperties>' % escape(title or ""))
    with zipfile.ZipFile(a[1], "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", CT)
        z.writestr("_rels/.rels", RELS)
        z.writestr("word/_rels/document.xml.rels", DOCRELS)
        z.writestr("word/document.xml", doc)
        z.writestr("word/styles.xml", STYLES)
        z.writestr("docProps/core.xml", core)
    print("DOCX:", a[1])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
