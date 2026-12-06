# brief

## Goal

A brief someone can read in two minutes and know where to be, what to do and how to report.

## Steps

1. Fill `code/brief-template.md` (WHAT, WHEN, RUN_ROWS, TODO_ITEMS, CONTACTS).
2. Render with `_shared/tools/render.py` and check `--pages 1:4`.
3. Send the brief to the owner to share; contacts are roles or links, not private numbers.

## Edge cases

- Time zones: write them (PKT, AEST) next to every time.

## Don'ts

- Don't send or share the PDF with a client yourself; hand it to the owner (he sends).
- Don't put real client data into fixtures or this repo; fixtures use fictional Acme Example Co.
- Don't invent numbers (prices, dates, metrics): every figure comes from the brief or a cited source.
- Don't put personal phone numbers in a brief that gets forwarded.
