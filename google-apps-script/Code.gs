/**
 * Gloves Galore, website forms -> your Gmail  (free, runs inside your own Google account)
 *
 * What it does for every form on the website:
 *   - emails you the message (with the client's tech pack attached), Reply goes to the client
 *   - adds a row to the "Gloves Galore, website leads" Google Sheet (created on first message)
 *
 * Setup (one time): script.google.com -> New project -> paste this file ->
 *   Deploy -> New deployment -> type "Web app" -> Execute as: Me, Who has access: Anyone ->
 *   Deploy -> allow the permissions -> copy the Web app URL into forms.js on the website.
 * After editing this file: Deploy -> Manage deployments -> edit (pencil) -> Version: New version.
 */

// The business inbox keeps the record; the Google account this script runs in also gets a copy (phone alert).
// That account's address is read at run time, so it never sits in this public file.
const NOTIFY_EMAIL = 'connect@glovesgalore.net';
const RATE_LIMITS = {lead: 20, team: 150};   // most posts accepted per 10 minutes, so a bot can't flood the inbox or the sheet
const SHEET_NAME = 'Gloves Galore, website leads';
const MAX_FILE_BYTES = 20 * 1024 * 1024;     // Gmail limit is 25 MB per email
const MIN_FILL_MS = 2500;                     // real people take longer than this to fill a form
const TEAM_SHEET_NAME = 'Gloves Galore, team sizes';  // one tab per team, filled by the /team/ rider page
// The coordinator's list link carries a key made from the team name and LIST_SECRET.
// LIST_SECRET lives in Project Settings > Script properties (never in this file: the site repo is public).

function doPost(e) {
  try {
    const data = JSON.parse(e.postData.contents);

    // spam traps: hidden checkbox ticked, or form "filled" faster than a human can type
    if (data.botcheck || Number(data._elapsed || 0) < MIN_FILL_MS) return json_({success: true});

    const team = data.form === 'team-riders';
    if (overLimit_(team ? 'team' : 'lead')) return json_({success: false, message: 'busy'});
    if (team) return teamPost_(data);

    const file = data.file;
    const subject = String(data.subject || 'New website message').slice(0, 200);
    ['file', 'subject', 'botcheck', '_elapsed'].forEach((k) => delete data[k]);

    const attachments = [];
    let fileLine = '';
    if (file && file.data) {
      const bytes = Utilities.base64Decode(file.data);
      if (bytes.length > MAX_FILE_BYTES) throw new Error('file too large');
      attachments.push(Utilities.newBlob(bytes, file.type || 'application/octet-stream', String(file.name || 'upload')));
      fileLine = `${file.name} (${Math.round(bytes.length / 1024)} KB, attached)`;
    }

    logLead_(subject, data, fileLine);

    const rows = Object.keys(data)
      .filter((k) => String(data[k]).trim() !== '')
      .map((k) => `<tr><td style="padding:6px 16px 6px 0;color:#777;vertical-align:top;text-transform:capitalize">${esc_(k.replace(/_/g, ' '))}</td>` +
        `<td style="padding:6px 0">${esc_(data[k]).replace(/\n/g, '<br>')}</td></tr>`)
      .join('');
    const html =
      `<div style="font-family:Arial,sans-serif;font-size:14px;color:#111">` +
      `<h2 style="margin:0 0 12px">${esc_(subject)}</h2>` +
      `<table style="border-collapse:collapse">${rows}</table>` +
      (fileLine ? `<p style="margin-top:16px"><b>File:</b> ${esc_(fileLine)}</p>` : '') +
      `<p style="margin-top:20px;color:#999;font-size:12px">Sent from the Gloves Galore website. Press Reply to answer the client.</p></div>`;

    const mail = {
      to: [NOTIFY_EMAIL, Session.getEffectiveUser().getEmail()].filter(Boolean).join(','),
      subject: subject,
      htmlBody: html,
      name: 'Gloves Galore website',
      attachments: attachments,
    };
    if (/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(String(data.email || ''))) mail.replyTo = data.email;
    MailApp.sendEmail(mail);

    return json_({success: true});
  } catch (err) {
    console.error(err);
    return json_({success: false, message: String(err.message || err)});
  }
}

// Visiting the web-app URL in a browser shows this, so you can check it is live.
// ?team=<key>&list=<coordinator key> returns that team's size list for the /team/ page.
function doGet(e) {
  const p = (e && e.parameter) || {};
  if (p.team && p.list) return json_(teamList_(p.team, p.list));
  return json_({ok: true, service: 'Gloves Galore website forms'});
}

/* ---------- Team sizes (rider page glovesgalore.net/team/?team=<key>) ---------- */

const TEAM_COLS = ['Date', 'Id', 'Name', 'Role', 'Design', 'Size', 'Note', 'Added by', 'Removed'];

function teamKey_(team) {
  return String(team || '').toLowerCase().replace(/[^a-z0-9-]/g, '').slice(0, 40);
}

function listKey_(team) {
  const secret = PropertiesService.getScriptProperties().getProperty('LIST_SECRET');
  if (!secret) return '';
  const sig = Utilities.computeHmacSha256Signature(team, secret);
  return sig.map((b) => ((b + 256) % 256).toString(16).padStart(2, '0')).join('').slice(0, 16);
}

// create = false: only a tab that already exists (riders). A new team's tab is made the first
// time its coordinator link is opened, so random posts can't fill the spreadsheet with tabs.
function teamSheet_(team, create) {
  const props = PropertiesService.getScriptProperties();
  let ss;
  const id = props.getProperty('TEAM_SHEET_ID');
  if (id) ss = SpreadsheetApp.openById(id);
  if (!ss) {
    ss = SpreadsheetApp.create(TEAM_SHEET_NAME);
    props.setProperty('TEAM_SHEET_ID', ss.getId());
  }
  let sheet = ss.getSheetByName(team);
  if (!sheet) {
    if (!create) return null;
    sheet = ss.insertSheet(team);
    sheet.appendRow(TEAM_COLS);
    const first = ss.getSheets()[0];
    if (first.getName() !== team && first.getLastRow() === 0) ss.deleteSheet(first);  // drop the empty "Sheet1"
  }
  if (!sheet.getDeveloperMetadata().some((m) => m.getKey() === 'ggStyle' && m.getValue() === TEAM_STYLE)) styleTeamSheet_(sheet);
  return sheet;
}

// Brand look for a team tab: black header with lime text, Montserrat, readable widths,
// light banding, dates in a normal format, removed entries greyed and struck through.
const TEAM_HEAD_BG = '#0d0d0d';
const TEAM_DATE_FMT = 'd mmm yyyy, h:mm am/pm';
const TEAM_STYLE = 'v2';  // raise this after changing styleTeamSheet_, and every tab restyles on its next use
function styleTeamSheet_(sheet) {
  const cols = TEAM_COLS.length;
  if (sheet.getMaxColumns() > cols) sheet.deleteColumns(cols + 1, sheet.getMaxColumns() - cols);
  const rows = sheet.getMaxRows();
  sheet.getRange(1, 1, rows, cols).setFontFamily('Montserrat').setFontSize(10).setVerticalAlignment('middle');
  sheet.getRange(1, 1, 1, cols).setValues([TEAM_COLS]).setBackground(TEAM_HEAD_BG).setFontColor('#c8ff00')
    .setFontWeight('bold').setHorizontalAlignment('left');
  sheet.setRowHeight(1, 36);
  sheet.setFrozenRows(1);
  [170, 80, 200, 70, 110, 150, 240, 110, 170].forEach((w, i) => sheet.setColumnWidth(i + 1, w));
  if (rows > 1) {
    sheet.getRange(2, 1, rows - 1, 1).setNumberFormat(TEAM_DATE_FMT).setHorizontalAlignment('left');
    sheet.getRange(2, 9, rows - 1, 1).setNumberFormat(TEAM_DATE_FMT).setHorizontalAlignment('left');
    sheet.getRange(2, 2, rows - 1, 1).setFontColor('#9e9e9e');
    sheet.getRange(2, 3, rows - 1, 1).setFontWeight('bold');
  }
  sheet.getBandings().forEach((b) => b.remove());
  sheet.getRange(1, 1, rows, cols).applyRowBanding(SpreadsheetApp.BandingTheme.GREY, true, false)
    .setHeaderRowColor(TEAM_HEAD_BG).setFirstRowColor('#ffffff').setSecondRowColor('#f4f6ef');
  const removed = SpreadsheetApp.newConditionalFormatRule()
    .whenFormulaSatisfied('=$I2<>""').setFontColor('#b0b0b0').setStrikethrough(true)
    .setRanges([sheet.getRange(2, 1, Math.max(rows - 1, 1), cols)]).build();
  sheet.setConditionalFormatRules([removed]);
  sheet.getDeveloperMetadata().filter((m) => m.getKey() === 'ggStyle').forEach((m) => m.remove());
  sheet.addDeveloperMetadata('ggStyle', TEAM_STYLE);
}

function teamPost_(data) {
  const team = teamKey_(data.team);
  if (!team) return json_({success: false, message: 'no team'});
  const clean = (v, n) => String(v == null ? '' : v).replace(/\s+/g, ' ').trim().slice(0, n);
  const lock = LockService.getScriptLock();
  lock.waitLock(15000);
  try {
    const isCoordinator = !!data.key && data.key === listKey_(team);
    if (data.action === 'remove') {
      if (!isCoordinator) return json_({success: false, message: 'key'});
      const sheet = teamSheet_(team, true);
      const ids = sheet.getRange(1, 2, sheet.getLastRow(), 1).getValues();
      const row = ids.findIndex((r) => r[0] === data.id);
      if (row > 0) sheet.getRange(row + 1, 9).setValue(new Date());
      return json_({success: true});
    }
    const sheet = teamSheet_(team, isCoordinator);
    if (!sheet) return json_({success: false, message: 'unknown team'});
    const name = clean(data.name, 60);
    const design = clean(data.design, 40);
    const size = clean(data.size, 30);
    if (!name || !size) return json_({success: false, message: 'missing name or size'});
    sheet.appendRow([new Date(), Utilities.getUuid().slice(0, 8), name, clean(data.role, 20), design, size,
      clean(data.note, 200), isCoordinator ? 'Coordinator' : 'Rider', ''].map(cellSafe_));
    sheet.getRange(sheet.getLastRow(), 1).setNumberFormat(TEAM_DATE_FMT);  // appendRow brings its own date format
    return json_({success: true});
  } finally {
    lock.releaseLock();
  }
}

function teamList_(teamIn, key) {
  const team = teamKey_(teamIn);
  const expected = listKey_(team);
  if (!expected) return {ok: false, error: 'not-set-up'};
  if (key !== expected) return {ok: false, error: 'key'};
  const sheet = teamSheet_(team, true);
  const values = sheet.getLastRow() > 1 ? sheet.getRange(2, 1, sheet.getLastRow() - 1, TEAM_COLS.length).getValues() : [];
  const entries = values
    .filter((r) => r[1] && !r[8])
    .map((r) => ({date: r[0] instanceof Date ? r[0].toISOString() : String(r[0]), id: r[1], name: r[2], role: r[3],
      design: r[4], size: r[5], note: r[6], by: r[7]}));
  return {ok: true, team: team, entries: entries};
}

// Run once from the editor (select it, press Run) to see every team's coordinator link key in the log.
function showListKeys() {
  const id = PropertiesService.getScriptProperties().getProperty('TEAM_SHEET_ID');
  const teams = id ? SpreadsheetApp.openById(id).getSheets().map((s) => s.getName()) : [];
  teams.forEach((t) => console.log(t + ': ' + listKey_(t)));
}

function logLead_(subject, data, fileLine) {
  const props = PropertiesService.getScriptProperties();
  let sheet;
  const id = props.getProperty('SHEET_ID');
  if (id) sheet = SpreadsheetApp.openById(id).getSheets()[0];
  if (!sheet) {
    const ss = SpreadsheetApp.create(SHEET_NAME);
    props.setProperty('SHEET_ID', ss.getId());
    sheet = ss.getSheets()[0];
    sheet.appendRow(['Date', 'Form', 'Name', 'Email', 'Phone', 'Company', 'Inquiry type', 'Quantity', 'Subject', 'Message', 'File']);
    sheet.setFrozenRows(1);
  }
  sheet.appendRow([
    new Date(), subject, data.name || '', data.email || '', data.phone || '', data.company || '',
    (data.inquiry_type || '').replace(/_/g, ' '), data.quantity || '', data.topic || data.subject_line || '',
    data.message || '', fileLine,
  ].map(cellSafe_));
}

// Text from the website must stay text: a value starting with = + - or @ would run as a formula in Sheets.
function cellSafe_(v) {
  return typeof v === 'string' && /^[=+\-@\t\r]/.test(v) ? "'" + v : v;
}

// Counts posts per 10-minute window (script cache); true once the window's limit is reached.
function overLimit_(bucket) {
  const cache = CacheService.getScriptCache();
  const key = 'rl_' + bucket + '_' + Math.floor(Date.now() / 600000);
  const n = Number(cache.get(key) || 0) + 1;
  cache.put(key, String(n), 660);
  return n > RATE_LIMITS[bucket];
}

function esc_(s) {
  return String(s == null ? '' : s).replace(/[&<>"]/g, (c) => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
}

function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}
