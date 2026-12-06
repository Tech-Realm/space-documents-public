# Evidence: docx

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check docx`.

## Checks

```yaml
checks:
  - name: convert
    run: "mkdir -p outcome/out && python3 code/md2docx.py outcome/fixtures/handover.md outcome/out/handover.docx --title 'Handover Notes'"
  - name: validate
    run: "python3 code/check_docx.py outcome/out/handover.docx 'Where things are' 'Confirm the domain resolves.'"
    expect_stdout: "docx ok"
  - name: textutil-readback
    run: "command -v textutil >/dev/null || exit 0; textutil -convert txt -stdout outcome/out/handover.docx | grep -q 'Where things are'"
```

## Version 1.0.0: 9 of 9 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:16:11 | chrome-local | default | darwin-a8f040c2 | PASS | 0.19 |
| 2026-12-04T10:11:24 | chrome-local | default | darwin-a8f040c2 | PASS | 0.37 |
| 2026-12-04T10:32:21 | chrome-local | default | darwin-a8f040c2 | PASS | 0.37 |
| 2026-12-04T17:56:31 | chrome-local | default | darwin-a8f040c2 | PASS | 0.4 |
| 2026-12-04T17:56:31 | chrome-local | default | darwin-a8f040c2 | PASS | 0.73 |
| 2026-12-04T17:56:32 | chrome-local | default | darwin-a8f040c2 | PASS | 0.47 |
| 2026-12-04T18:08:22 | chrome-local | default | darwin-a8f040c2 | PASS | 0.46 |
| 2026-12-04T18:08:22 | chrome-local | default | darwin-a8f040c2 | PASS | 0.46 |
| 2026-12-04T18:08:22 | chrome-local | default | darwin-a8f040c2 | PASS | 0.23 |

## Inputs (fixtures)

- `outcome/fixtures/handover.md`

