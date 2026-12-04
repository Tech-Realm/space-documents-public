/**
 * Google Sheets web app: append rows / read rows over HTTPS, guarded by an API key.
 * Deploy: Extensions > Apps Script > paste > Project Settings > Script properties: API_KEY = <random>,
 * SHEET_NAME = Sheet1 > Deploy > New deployment > Web app (Execute as: Me; Who has access: Anyone) > copy URL.
 * Call:  POST <url>  {"apiKey":"...","action":"append","row":["a","b"]}
 *        POST <url>  {"apiKey":"...","action":"read","limit":20}
 * Content-Type must be text/plain for simple POSTs from curl/fetch (Apps Script rejects some JSON preflights);
 * the body is still JSON. Store the URL and key as env NAMES (SHEETS_WEBAPP_URL, SHEETS_WEBAPP_KEY).
 */
function doPost(e) {
  var props = PropertiesService.getScriptProperties();
  var body = {};
  try { body = JSON.parse(e.postData.contents || "{}"); } catch (err) { return out({ok: false, error: "bad json"}); }
  if (!body.apiKey || body.apiKey !== props.getProperty("API_KEY")) return out({ok: false, error: "unauthorized"});
  var sheet = SpreadsheetApp.getActive().getSheetByName(props.getProperty("SHEET_NAME") || "Sheet1");
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    if (body.action === "append") {
      if (!Array.isArray(body.row)) return out({ok: false, error: "row must be an array"});
      sheet.appendRow(body.row);
      return out({ok: true, rows: sheet.getLastRow()});
    }
    if (body.action === "read") {
      var n = Math.min(Number(body.limit || 20), 500);
      var last = sheet.getLastRow();
      if (last === 0) return out({ok: true, rows: []});
      var start = Math.max(1, last - n + 1);
      return out({ok: true, rows: sheet.getRange(start, 1, last - start + 1, sheet.getLastColumn()).getValues()});
    }
    if (body.action === "ping") return out({ok: true, pong: true});
    return out({ok: false, error: "unknown action"});
  } finally {
    lock.releaseLock();
  }
}

function doGet() { return out({ok: true, service: "sheets-webapp"}); }

function out(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}
