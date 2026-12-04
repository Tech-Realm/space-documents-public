<!-- lp:generated:start -->
# Documents (public packs): pack index

Space `documents-public` · category documents-research · visibility public-approved · owner waleed

## documents-research

### brief 1.0.0

One-to-two page event or project brief (what, when, run of day, what to test, contacts) as PDF.

Goal: A brief someone can read in two minutes and know where to be, what to do and how to report.

- path: `brief/`
- keys: none
- tools: python3, chrome
- tested with: claude-opus-4
- checks: L1 executed · 3/3 via chrome-local · reliability 2/2

### certificate 1.0.0

Certificate of appreciation (A4 landscape, script name and signature) from an HTML template to a 1-page PDF.

Goal: A crisp one-page landscape certificate with the right recipient, date and signatory, rendered from HTML (no design app).

- path: `certificate/`
- keys: none
- tools: python3, chrome
- tested with: claude-opus-4
- checks: L1 executed · 3/3 via chrome-local · reliability 2/2

### deck 1.0.0

Slide deck as HTML (16:9 sections) printed to a PDF with one slide per page; checks the page count equals the slide count.

Goal: A short deck (5-10 slides) that prints to a 16:9 PDF with exactly one page per slide.

- path: `deck/`
- keys: none
- tools: python3, chrome
- tested with: claude-opus-4
- checks: L1 executed · 3/3 via chrome-local · reliability 2/2

### docx 1.0.0

Markdown to Word .docx with the stdlib only (headings, lists, tables, quotes) plus a structural validator.

Goal: An editable .docx for people who need Word, generated without python-docx, valid enough for Word, Pages and LibreOffice.

- path: `docx/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L1 executed · 3/3 via chrome-local · reliability 2/2

### guide-handbook 1.0.0

Client guide / handbook (access, setup, everyday tasks table, help) rendered to PDF.

Goal: A short, numbered how-to guide a non-technical client can follow without asking us.

- path: `guide-handbook/`
- keys: none
- tools: python3, chrome
- tested with: claude-opus-4
- checks: L1 executed · 3/3 via chrome-local · reliability 2/2

### pdf-generation 1.0.0

HTML/markdown to PDF on any machine (WeasyPrint or headless Chrome), page-break rules, merging PDFs, and checking the result.

Goal: Reliable PDF output from HTML: right page size, no blank pages, dark backgrounds printed, verified page count and text.

- path: `pdf-generation/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L1 executed · 3/3 via chrome-local · reliability 1/1

### report 1.0.0

Status or results report: summary, key numbers with a source per number, findings, recommendations, sources, as PDF.

Goal: A short report where every number has a source column and the summary says what changed and what to do.

- path: `report/`
- keys: none
- tools: python3, chrome
- tested with: claude-opus-4
- checks: L1 executed · 3/3 via chrome-local · reliability 2/2

### spreadsheets-apps-script 1.0.0

Spreadsheets: build .xlsx with formulas from CSV/JSON, and a Google Sheets Apps Script web app (append/read rows behind an API key).

Goal: Get tabular data into a spreadsheet people can open (xlsx) or a live Google Sheet that agents can append to over HTTPS.

- path: `spreadsheets-apps-script/`
- keys: SHEETS_WEBAPP_URL, SHEETS_WEBAPP_KEY
- tools: python3, openpyxl, node
- tested with: claude-opus-4
- checks: L1 executed · 3/4 via weasyprint-local · reliability 0/1
<!-- lp:generated:end -->
