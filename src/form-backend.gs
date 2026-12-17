// รับข้อมูลจากฟอร์มเว็บไซต์ สิราภิวัฒน์ กรุ๊ป -> Google Sheet + อีเมลแจ้งเตือน
var SHEET_ID = '1iT5gcHX6e4PsYgJ5qkW1nxXh-GXlqO6b0a_hbnshz_E';
var NOTIFY = 'sirabhiwat.group@gmail.com';
var TABS = {quote: 'ติดต่อและขอราคา', apply: 'สมัครงานและทีมช่าง'};
var COLS = {
  quote: ['need', 'type', 'province', 'detail', 'size', 'name', 'phone', 'org', 'time', 'consent', 'page'],
  apply: ['role', 'other', 'name', 'phone', 'school', 'period', 'area', 'resume', 'consent', 'page']
};
var LABEL = {need: 'สิ่งที่ต้องการ', type: 'ประเภทงาน', province: 'จังหวัด', detail: 'รายละเอียด', size: 'ขนาดงาน', name: 'ชื่อ', phone: 'เบอร์โทร', org: 'บริษัท/หน่วยงาน', time: 'เวลาสะดวก', consent: 'ยินยอม', page: 'หน้าเว็บ', role: 'สมัครเป็น', other: 'ระบุเพิ่ม', school: 'สถานศึกษา/ประสบการณ์', period: 'เริ่มได้', area: 'พื้นที่', resume: 'ลิงก์เรซูเม่'};

function clean(v) {
  v = String(v || '').slice(0, 2000);
  return /^[=+\-@0-9]/.test(v) ? "'" + v : v;
}

function doPost(e) {
  var p = (e && e.parameter) || {};
  if (p.website) return out({ok: true});
  var kind = p.form === 'apply' ? 'apply' : 'quote';
  if (!p.name || !p.phone || p.consent !== 'ยินยอม') return out({ok: false});
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var sh = SpreadsheetApp.openById(SHEET_ID).getSheetByName(TABS[kind]);
    sh.appendRow([new Date()].concat(COLS[kind].map(function (k) { return clean(p[k]); })));
  } finally {
    lock.releaseLock();
  }
  var subj = kind === 'apply' ? 'ใบสมัครใหม่จากเว็บ: ' + (p.role || '') : 'ลูกค้าใหม่จากเว็บ: ' + (p.need || '') + ' ' + (p.type || '');
  var body = COLS[kind].map(function (k) { return LABEL[k] + ': ' + (p[k] || '-'); }).join('\n') + '\n\nดูทั้งหมดใน Google Sheet: https://docs.google.com/spreadsheets/d/' + SHEET_ID;
  MailApp.sendEmail(NOTIFY, subj, body);
  return out({ok: true});
}

function doGet() { return out({ok: true, service: 'sirabhiwat-forms'}); }
function out(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
