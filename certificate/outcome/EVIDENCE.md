# Evidence: certificate

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check certificate`.

## Checks

```yaml
checks:
  - name: fill
    run: "mkdir -p outcome/out && python3 _shared/tools/fill.py code/certificate.html outcome/fixtures/certificate.json outcome/out/certificate.html"
  - name: pdf
    run: "python3 _shared/tools/html2pdf.py outcome/out/certificate.html outcome/out/certificate.pdf"
    timeout: 120
  - name: one-page
    run: "python3 _shared/tools/check_doc.py outcome/out/certificate.pdf --pages 1:1 --expect CERTIFICATE --expect 'Alex Founder'"
rubric:
  - "Name spelled exactly as given"
  - "One page, nothing cut off at the edges"
```

## Version 1.0.0: 9 of 9 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:16:09 | chrome-local | default | darwin-a8f040c2 | PASS | 1.9 |
| 2026-12-04T10:11:23 | chrome-local | default | darwin-a8f040c2 | PASS | 11.87 |
| 2026-12-04T10:32:20 | chrome-local | default | darwin-a8f040c2 | PASS | 8.24 |
| 2026-12-04T17:56:38 | chrome-local | default | darwin-a8f040c2 | PASS | 12.66 |
| 2026-12-04T17:56:46 | chrome-local | default | darwin-a8f040c2 | PASS | 8.89 |
| 2026-12-04T17:56:53 | chrome-local | default | darwin-a8f040c2 | PASS | 6.86 |
| 2026-12-04T18:08:17 | chrome-local | default | darwin-a8f040c2 | PASS | 10.35 |
| 2026-12-04T18:08:24 | chrome-local | default | darwin-a8f040c2 | PASS | 7.03 |
| 2026-12-04T18:08:36 | chrome-local | default | darwin-a8f040c2 | PASS | 11.65 |

## Inputs (fixtures)

- `outcome/fixtures/certificate.json`

