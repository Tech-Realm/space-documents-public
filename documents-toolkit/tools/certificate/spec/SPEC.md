# certificate

## Goal

A crisp one-page landscape certificate with the right recipient, date and signatory, rendered from HTML (no design app).

## Steps

1. Copy `code/certificate.html`; fill RECIPIENT, BODY, SIGNATORY, ROLE, DATE (use &nbsp; between words of the name so the script font doesn't wrap).
2. `python3 _shared/tools/fill.py code/certificate.html values.json out/certificate.html`.
3. `python3 _shared/tools/html2pdf.py out/certificate.html out/certificate.pdf`.
4. `python3 _shared/tools/check_doc.py out/certificate.pdf --pages 1:1`; preview: `qlmanage -t -s 1600 -o . out/certificate.pdf` (macOS).
5. For a jointly issued certificate add a second signature block; otherwise keep one signature + date.

## Edge cases

- Partner logos: keep width/height auto, 34 px; don't stretch.
- Script fonts differ per OS (Snell Roundhand on macOS, Brush Script fallback).

## Don'ts

- Don't add a partner's signature to our own appreciation certificate.
- Don't make the wordmark an image; it is live text so it stays crisp.
- Don't put real client data into fixtures or this repo; fixtures use fictional Acme Example Co.
- Don't invent numbers (prices, dates, metrics): every figure comes from the brief or a cited source.
