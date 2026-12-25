// 提出された記録をこのスプレッドシートに書き込む受け取り口（Google Apps Script）
// スプレッドシートの「拡張機能 > Apps Script」に貼り付け、ウェブアプリとしてデプロイする。
function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    const d = JSON.parse(e.postData.contents);
    const ss = SpreadsheetApp.getActiveSpreadsheet();
    const s1 = sheet_(ss, '提出', ['受信日時', '名前', '端末の日時', '解いた問題数', '解答回数', '正答率(%)', '回ごと', '提出ID']);
    const ids = s1.getLastRow() > 1 ? s1.getRange(2, 8, s1.getLastRow() - 1, 1).getValues().flat() : [];
    if (ids.indexOf(String(d.id)) >= 0) return out_({ ok: true, duplicate: true });
    const now = new Date();
    s1.appendRow([now, t_(d.name), t_(d.time), Number(d.done) || 0, Number(d.attempts) || 0, d.accuracy === '' ? '' : Number(d.accuracy), t_(d.byRound), t_(d.id)]);
    const s2 = sheet_(ss, '回答', ['受信日時', '名前', '問題', '最後に選んだ答え', '最後の正誤', '解答回数', '正解回数', '最後に解いた日時']);
    const rows = (d.answers || []).slice(0, 2000).map(a => [now, t_(d.name), t_(a.id), t_(a.sel), a.ok ? '○' : '×', Number(a.n) || 0, Number(a.c) || 0, t_(a.t)]);
    if (rows.length) s2.getRange(s2.getLastRow() + 1, 1, rows.length, rows[0].length).setValues(rows);
    return out_({ ok: true, rows: rows.length });
  } catch (err) {
    return out_({ ok: false, error: String(err) });
  } finally {
    lock.releaseLock();
  }
}
function sheet_(ss, name, head) {
  const s = ss.getSheetByName(name) || ss.insertSheet(name);
  if (s.getLastRow() === 0) { s.appendRow(head); s.setFrozenRows(1); }
  return s;
}
// 文字はそのまま文字として入れる（= や + で始まる文字を数式にしない）
function t_(v) { const s = String(v == null ? '' : v).slice(0, 500); return /^[=+\-@]/.test(s) ? "'" + s : s; }
function out_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
