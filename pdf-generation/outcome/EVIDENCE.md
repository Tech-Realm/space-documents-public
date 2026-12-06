# Evidence: pdf-generation

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check pdf-generation`.

## Checks

```yaml
checks:
  - name: html-to-pdf
    run: "mkdir -p outcome/out && python3 _shared/tools/html2pdf.py outcome/fixtures/two-pages.html outcome/out/a.pdf"
    timeout: 120
  - name: two-pages
    run: "python3 _shared/tools/check_doc.py outcome/out/a.pdf --pages 2:2 --expect 'Page two'"
  - name: merge
    run: "python3 code/merge_pdfs.py outcome/out/m.pdf outcome/out/a.pdf outcome/out/a.pdf && python3 _shared/tools/check_doc.py outcome/out/m.pdf --pages 4:4"
```

## Version 1.0.0: 9 of 9 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T10:11:33 | chrome-local | default | darwin-a8f040c2 | PASS | 8.44 |
| 2026-12-04T10:32:25 | chrome-local | default | darwin-a8f040c2 | PASS | 3.64 |
| 2026-12-04T10:32:28 | chrome-local | default | darwin-a8f040c2 | PASS | 3.83 |
| 2026-12-04T17:56:58 | chrome-local | default | darwin-a8f040c2 | PASS | 6.64 |
| 2026-12-04T17:57:03 | chrome-local | default | darwin-a8f040c2 | PASS | 5.21 |
| 2026-12-04T17:57:16 | chrome-local | default | darwin-a8f040c2 | PASS | 13.0 |
| 2026-12-04T18:08:43 | chrome-local | default | darwin-a8f040c2 | PASS | 6.77 |
| 2026-12-04T18:08:48 | chrome-local | default | darwin-a8f040c2 | PASS | 5.21 |
| 2026-12-04T18:08:56 | chrome-local | default | darwin-a8f040c2 | PASS | 7.65 |

## Inputs (fixtures)

- `outcome/fixtures/two-pages.html`

