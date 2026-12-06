# guide-handbook

## Goal

A short, numbered how-to guide a non-technical client can follow without asking us.

## Steps

1. List the reader's real tasks (log in, connect domain, edit, restore) and write one row per task.
2. Fill `code/guide-template.md`; one action per bullet, UI labels in **bold** as they appear on screen.
3. Render with `_shared/tools/render.py` (plain or TechRealm CSS) and check with `check_doc.py --pages 1:20`.
4. Walk through the guide once on the real system before sending.

## Edge cases

- UI labels change between versions: date the guide.
- Screenshots go stale fastest; prefer text steps.

## Don'ts

- Don't send or share the PDF with a client yourself; hand it to the owner (he sends).
- Don't put real client data into fixtures or this repo; fixtures use fictional Acme Example Co.
- Don't invent numbers (prices, dates, metrics): every figure comes from the brief or a cited source.
- Don't include passwords or tokens; say where the reader receives them.
