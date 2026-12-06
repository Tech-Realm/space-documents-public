# Evidence: guide-handbook

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check guide-handbook`.

## Checks

```yaml
checks:
  - name: fill
    run: "mkdir -p outcome/out && python3 _shared/tools/fill.py code/guide-template.md outcome/fixtures/guide.json outcome/out/guide.md"
  - name: render
    run: "python3 _shared/tools/render.py outcome/out/guide.md --css _shared/templates/plain.css"
    timeout: 180
  - name: check-pdf
    run: "python3 _shared/tools/check_doc.py outcome/out/guide.pdf --pages 1:20 --expect 'Everyday tasks'"
rubric:
  - "A first-time user can do each task from the text alone"
```

## Version 1.0.0: 9 of 9 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:16:14 | chrome-local | default | darwin-a8f040c2 | PASS | 2.59 |
| 2026-12-04T10:11:36 | chrome-local | default | darwin-a8f040c2 | PASS | 12.27 |
| 2026-12-04T10:32:24 | chrome-local | default | darwin-a8f040c2 | PASS | 3.09 |
| 2026-12-04T17:56:41 | chrome-local | default | darwin-a8f040c2 | PASS | 7.07 |
| 2026-12-04T17:56:45 | chrome-local | default | darwin-a8f040c2 | PASS | 4.66 |
| 2026-12-04T17:56:50 | chrome-local | default | darwin-a8f040c2 | PASS | 4.88 |
| 2026-12-04T18:08:29 | chrome-local | default | darwin-a8f040c2 | PASS | 6.33 |
| 2026-12-04T18:08:40 | chrome-local | default | darwin-a8f040c2 | PASS | 11.51 |
| 2026-12-04T18:08:48 | chrome-local | default | darwin-a8f040c2 | PASS | 7.51 |

## Inputs (fixtures)

- `outcome/fixtures/guide.json`

