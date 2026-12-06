# deck

## Goal

A short deck (5-10 slides) that prints to a 16:9 PDF with exactly one page per slide.

## Steps

1. Write the story first: problem, what we built, proof (one number with its source), ask.
2. Fill `code/deck-template.html` (each `<section>` is one slide; @page is 13.333in x 7.5in).
3. `python3 _shared/tools/html2pdf.py deck.html deck.pdf`; `check_doc.py deck.pdf --pages N:N` where N = number of sections.
4. If PowerPoint is required, import the PDF or rebuild from the outline; python-pptx is not installed here.

## Edge cases

- Text that overflows a slide pushes a second page: the page-count check catches it.
- Fonts: system fonts only, no CDN.

## Don'ts

- Don't send or share the PDF with a client yourself; hand it to the owner (he sends).
- Don't put real client data into fixtures or this repo; fixtures use fictional Acme Example Co.
- Don't invent numbers (prices, dates, metrics): every figure comes from the brief or a cited source.
- Don't put more than one idea on a slide.
