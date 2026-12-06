# Evidence: report

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check report`.

## Checks

```yaml
checks:
  - name: fill
    run: "mkdir -p outcome/out && python3 _shared/tools/fill.py code/report-template.md outcome/fixtures/report.json outcome/out/report.md"
  - name: render
    run: "python3 _shared/tools/render.py outcome/out/report.md --css _shared/templates/plain.css"
    timeout: 180
  - name: check-pdf
    run: "python3 _shared/tools/check_doc.py outcome/out/report.pdf --pages 1:20 --expect Sources --expect 'Median mobile LCP'"
rubric:
  - "Every metric row has a source and date"
  - "Recommendations follow from the findings"
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:16:20 | chrome-local | default | darwin-a8f040c2 | PASS | 1.89 |
| 2026-12-04T10:11:40 | chrome-local | default | darwin-a8f040c2 | PASS | 4.43 |
| 2026-12-04T10:32:28 | chrome-local | default | darwin-a8f040c2 | PASS | 2.71 |
| 2026-12-04T11:00:31 | chrome-local | default | darwin-a8f040c2 | PASS | 1.62 |
| 2026-12-04T17:56:57 | chrome-local | default | darwin-a8f040c2 | PASS | 4.95 |
| 2026-12-04T17:57:02 | chrome-local | default | darwin-a8f040c2 | PASS | 5.58 |
| 2026-12-04T17:57:12 | chrome-local | default | darwin-a8f040c2 | PASS | 9.4 |
| 2026-12-04T18:08:42 | chrome-local | default | darwin-a8f040c2 | PASS | 5.19 |
| 2026-12-04T18:08:48 | chrome-local | default | darwin-a8f040c2 | PASS | 6.22 |
| 2026-12-04T18:08:55 | chrome-local | default | darwin-a8f040c2 | PASS | 6.69 |

## Inputs (fixtures)

- `outcome/fixtures/report.json`

