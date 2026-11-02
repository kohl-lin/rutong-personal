const CONFIG = Object.freeze({
  SPREADSHEET_ID: 'PASTE_SPREADSHEET_ID_HERE',
  SHEET_NAME: 'PASTE_TAB_NAME_HERE',
  REPORT_TITLE: 'Sheet Web App',
  HEADER_ROW: 1,
  MAX_ROWS: 500,
  OWNER_CONTACT: 'PASTE_OWNER_CONTACT_HERE'
});

function doGet() {
  try {
    const template = HtmlService.createTemplateFromFile('index');
    template.appTitle = CONFIG.REPORT_TITLE;
    return template.evaluate()
      .setTitle(CONFIG.REPORT_TITLE)
      .addMetaTag('viewport', 'width=device-width, initial-scale=1');
  } catch (error) {
    console.error(error && error.stack ? error.stack : error);
    return renderErrorPage_();
  }
}

function getTableData() {
  validateConfig_();
  const sheet = SpreadsheetApp.openById(CONFIG.SPREADSHEET_ID)
    .getSheetByName(CONFIG.SHEET_NAME);
  if (!sheet) throw new Error('找不到 tab：' + CONFIG.SHEET_NAME);

  const lastRow = sheet.getLastRow();
  const lastColumn = sheet.getLastColumn();
  if (lastRow < CONFIG.HEADER_ROW || lastColumn === 0) {
    return { headers: [], rows: [], totalRows: 0, truncated: false, updatedAt: new Date().toISOString() };
  }

  const headers = sheet.getRange(CONFIG.HEADER_ROW, 1, 1, lastColumn)
    .getDisplayValues()[0]
    .map(function (value, index) { return value || 'Column ' + (index + 1); });
  const totalRows = Math.max(0, lastRow - CONFIG.HEADER_ROW);
  const rowCount = Math.min(totalRows, CONFIG.MAX_ROWS);
  const rows = rowCount
    ? sheet.getRange(CONFIG.HEADER_ROW + 1, 1, rowCount, lastColumn).getDisplayValues()
    : [];

  return { headers: headers, rows: rows, totalRows: totalRows,
    truncated: totalRows > rowCount, updatedAt: new Date().toISOString() };
}

function validateConfig_() {
  const missing = [];
  if (!CONFIG.SPREADSHEET_ID || CONFIG.SPREADSHEET_ID.indexOf('PASTE_') === 0) missing.push('SPREADSHEET_ID');
  if (!CONFIG.SHEET_NAME || CONFIG.SHEET_NAME.indexOf('PASTE_') === 0) missing.push('SHEET_NAME');
  if (missing.length) throw new Error('请先配置：' + missing.join(', '));
}

function renderErrorPage_() {
  const owner = escapeHtml_(CONFIG.OWNER_CONTACT);
  return HtmlService.createHtmlOutput(
    '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' +
    '<style>body{font:14px/1.6 Arial,sans-serif;background:#f6f7f9;color:#1f2937;margin:0}' +
    '.card{max-width:560px;margin:12vh auto;background:#fff;border:1px solid #e5e7eb;border-radius:10px;padding:24px}</style>' +
    '<div class="card"><h1>页面暂时无法加载</h1><p>请稍后刷新，或联系 ' + owner + '。</p></div>'
  ).setTitle(CONFIG.REPORT_TITLE);
}

function escapeHtml_(value) {
  return String(value == null ? '' : value)
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
}
