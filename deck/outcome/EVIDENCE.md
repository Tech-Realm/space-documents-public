# Evidence: deck

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check deck`.

## Checks

```yaml
checks:
  - name: fill
    run: "mkdir -p outcome/out && python3 _shared/tools/fill.py code/deck-template.html outcome/fixtures/deck.json outcome/out/deck.html"
  - name: pdf
    run: "python3 _shared/tools/html2pdf.py outcome/out/deck.html outcome/out/deck.pdf"
    timeout: 120
  - name: one-page-per-slide
    run: "python3 _shared/tools/check_doc.py outcome/out/deck.pdf --pages 5:5 --expect 'Booking in one tap'"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:16:11 | chrome-local | default | darwin-a8f040c2 | PASS | 1.89 |
| 2026-12-04T10:11:23 | chrome-local | default | darwin-a8f040c2 | PASS | 9.21 |
| 2026-12-04T10:32:20 | chrome-local | default | darwin-a8f040c2 | PASS | 8.22 |
| 2026-12-04T11:00:29 | chrome-local | default | darwin-a8f040c2 | PASS | 2.34 |
| 2026-12-04T17:56:38 | chrome-local | default | darwin-a8f040c2 | PASS | 12.49 |
| 2026-12-04T17:56:47 | chrome-local | default | darwin-a8f040c2 | PASS | 8.82 |
| 2026-12-04T17:56:51 | chrome-local | default | darwin-a8f040c2 | PASS | 4.42 |
| 2026-12-04T18:08:17 | chrome-local | default | darwin-a8f040c2 | PASS | 9.65 |
| 2026-12-04T18:08:24 | chrome-local | default | darwin-a8f040c2 | PASS | 7.4 |
| 2026-12-04T18:08:36 | chrome-local | default | darwin-a8f040c2 | PASS | 11.92 |

## Inputs (fixtures)

- `outcome/fixtures/deck.json`

