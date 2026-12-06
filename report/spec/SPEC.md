# report

## Goal

A short report where every number has a source column and the summary says what changed and what to do.

## Steps

1. Gather the numbers first (exports, API reads, screenshots) and note where each came from and when.
2. Fill `code/report-template.md` via a values JSON (METRIC_ROWS has a Source column).
3. `python3 _shared/tools/fill.py ...` then `python3 _shared/tools/render.py out/report.md` (plain style) or with `--css _shared/templates/techrealm.css` for clients.
4. `python3 _shared/tools/check_doc.py out/report.pdf --pages 1:20 --expect Sources`.
5. Re-read the summary against the numbers before handing it over.

## Edge cases

- A number with no source: drop it or mark it 'not measured'.
- Mixed periods (week vs month) in one table confuse readers; state the period.

## Don'ts

- Don't send or share the PDF with a client yourself; hand it to the owner (he sends).
- Don't put real client data into fixtures or this repo; fixtures use fictional Acme Example Co.
- Don't invent numbers (prices, dates, metrics): every figure comes from the brief or a cited source.
