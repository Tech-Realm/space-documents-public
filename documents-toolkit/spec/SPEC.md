# documents-toolkit

**Saves:** Looking for and vetting 5 separate small packs: one install, one set of checks.
**Insight:** Each tool is small on its own; together, with fixtures and checks, they cover the routine documents jobs an agent otherwise rewrites each time.

This pack merges 5 earlier single-purpose packs. Nothing was rewritten: each tool keeps its own folder, spec, code, fixture and check.

## Goal

Pick the tool for the job, read its own spec, run it from its folder.

## Tools

| Tool | What it does | Spec |
|---|---|---|
| `brief` | One-to-two page event or project brief (what, when, run of day, what to test, contacts) as PDF. | `tools/brief/spec/SPEC.md` |
| `certificate` | Certificate of appreciation (A4 landscape, script name and signature) from an HTML template to a 1-page PDF. | `tools/certificate/spec/SPEC.md` |
| `deck` | Slide deck as HTML (16:9 sections) printed to a PDF with one slide per page; checks the page count equals the slide count. | `tools/deck/spec/SPEC.md` |
| `guide-handbook` | Client guide / handbook (access, setup, everyday tasks table, help) rendered to PDF. | `tools/guide-handbook/spec/SPEC.md` |
| `report` | Status or results report: summary, key numbers with a source per number, findings, recommendations, sources, as PDF. | `tools/report/spec/SPEC.md` |

## Routes (free first)

1. `local` (free): `cd tools/<tool>` and run the command in that tool's spec.

## Steps

1. Find the tool in the table.
2. `cd tools/<tool>` and follow `spec/SPEC.md` there (commands are written relative to that folder).
3. `lp pack check` on this pack runs every tool's check.

## Edge cases

- Each tool states its own limits in its spec.
- The old pack ids are archived, not deleted: `archive-2026-12/<tool>` holds the original pack.

## Don'ts

- Don't treat a tool's output as professional advice (legal, medical, engineering sign-off); they are calculators and checkers.

## Evidence

Every tool's original check runs unchanged from its folder; see `outcome/checks.yaml`.
