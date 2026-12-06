# Evidence: brief

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check brief`.

## Checks

```yaml
checks:
  - name: fill
    run: "mkdir -p outcome/out && python3 _shared/tools/fill.py code/brief-template.md outcome/fixtures/brief.json outcome/out/brief.md"
  - name: render
    run: "python3 _shared/tools/render.py outcome/out/brief.md --css _shared/templates/plain.css"
    timeout: 180
  - name: check-pdf
    run: "python3 _shared/tools/check_doc.py outcome/out/brief.pdf --pages 1:4 --expect 'When and where'"
```

## Version 1.0.0: 9 of 9 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:16:07 | chrome-local | default | darwin-a8f040c2 | PASS | 2.53 |
| 2026-12-04T10:11:23 | chrome-local | default | darwin-a8f040c2 | PASS | 13.38 |
| 2026-12-04T10:32:20 | chrome-local | default | darwin-a8f040c2 | PASS | 10.99 |
| 2026-12-04T17:56:38 | chrome-local | default | darwin-a8f040c2 | PASS | 13.1 |
| 2026-12-04T17:56:47 | chrome-local | default | darwin-a8f040c2 | PASS | 8.77 |
| 2026-12-04T17:56:53 | chrome-local | default | darwin-a8f040c2 | PASS | 6.83 |
| 2026-12-04T18:08:17 | chrome-local | default | darwin-a8f040c2 | PASS | 10.1 |
| 2026-12-04T18:08:24 | chrome-local | default | darwin-a8f040c2 | PASS | 7.23 |
| 2026-12-04T18:08:36 | chrome-local | default | darwin-a8f040c2 | PASS | 12.09 |

## Inputs (fixtures)

- `outcome/fixtures/brief.json`

