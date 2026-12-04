# spreadsheets-apps-script

## Goal

Get tabular data into a spreadsheet people can open (xlsx) or a live Google Sheet that agents can append to over HTTPS.

## Steps

1. Local file: `python3 code/make_xlsx.py rows.csv out.xlsx --sum-col C` (openpyxl).
2. Live sheet: paste `code/Code.gs` into the Sheet's Apps Script, set Script properties API_KEY and SHEET_NAME, deploy as Web app.
3. Store the web app URL and key as vault keys: `lp key add SHEETS_WEBAPP_URL`, `lp key add SHEETS_WEBAPP_KEY`.
4. Call with Content-Type text/plain and a JSON body `{apiKey, action: append|read|ping}`.
5. Check: `ping` returns ok; append one test row to a test sheet; read it back.

## Edge cases

- Apps Script quotas: ~20k URL fetch/day consumer; simple triggers time out at 30 s; LockService avoids lost appends.
- Re-deploying creates a new URL unless you 'Manage deployments > Edit' the existing one.
- Apps Script web apps reject some JSON preflights; send text/plain (same pattern as our Apps Script mail relay).

## Don'ts

- Don't put the API key in the sheet or the script source; Script properties only.
- Don't append test rows to a client's live sheet.
