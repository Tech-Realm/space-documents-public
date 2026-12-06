<!-- lp:generated:start -->
# Documents (public packs): pack index

Space `documents-public` · category documents-research · visibility public-approved · owner waleed

## documents-research

### documents-toolkit 1.0.0

5 small documents tools in one pack, each with its own spec, fixture and check: brief, certificate, deck, guide-handbook, report.

Goal: Pick the tool for the job, read its own spec, run it from its folder.

- path: `documents-toolkit/`
- keys: none
- tools: chrome, python3
- tested with: claude-fable-5-2
- checks: L0 catalogued

### docx 1.0.0

Markdown to Word .docx with the stdlib only (headings, lists, tables, quotes) plus a structural validator.

Goal: An editable .docx for people who need Word, generated without python-docx, valid enough for Word, Pages and LibreOffice.

- path: `docx/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 3/3 via chrome-local · reliability 10/10

### pdf-generation 1.0.0

HTML/markdown to PDF on any machine (WeasyPrint or headless Chrome), page-break rules, merging PDFs, and checking the result.

Goal: Reliable PDF output from HTML: right page size, no blank pages, dark backgrounds printed, verified page count and text.

- path: `pdf-generation/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 3/3 via chrome-local · reliability 10/10
<!-- lp:generated:end -->
