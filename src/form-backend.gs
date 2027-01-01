// รับข้อมูลจากฟอร์มเว็บไซต์ สิราภิวัฒน์ กรุ๊ป -> Google Sheet + อีเมลแจ้งเตือน + สรุปเข้า LINE ของลูกค้า
// วิธีอัปเดตของจริง: วางไฟล์นี้ > รันฟังก์ชัน setup หนึ่งครั้งแล้วกดอนุญาต > ค่อย Manage deployments > New version
// (ถ้าขึ้นเวอร์ชันใหม่ก่อนกดอนุญาต ฟอร์มบนเว็บจะหยุดรับข้อมูล)
// Script Properties: LINE_TOKEN = Channel access token ของ Messaging API, LINE_LOGIN_ID = Channel ID ของ LINE Login
// ไม่ใส่สองค่านี้ = ฟอร์มและอีเมลทำงานปกติ แค่ไม่ส่งเข้า LINE  ห้ามเขียนโทเคนลงในไฟล์นี้ (รีโปเป็นสาธารณะ)
var SHEET_ID = '1iT5gcHX6e4PsYgJ5qkW1nxXh-GXlqO6b0a_hbnshz_E';
var NOTIFY = 'sirabhiwat.group@gmail.com';
var TABS = {quote: 'ติดต่อและขอราคา', apply: 'สมัครงานและทีมช่าง'};
var COLS = {
  quote: ['need', 'type', 'province', 'detail', 'size', 'name', 'phone', 'org', 'time', 'consent', 'page'],
  apply: ['role', 'other', 'name', 'phone', 'school', 'period', 'area', 'resume', 'consent', 'page']
};
var LABEL = {need: 'สิ่งที่ต้องการ', type: 'ประเภทงาน', province: 'จังหวัด', detail: 'รายละเอียด', size: 'ขนาดงาน', name: 'ชื่อ', phone: 'เบอร์โทร', org: 'บริษัท/หน่วยงาน', time: 'เวลาสะดวก', consent: 'ยินยอม', page: 'หน้าเว็บ', role: 'สมัครเป็น', other: 'ระบุเพิ่ม', school: 'สถานศึกษา/ประสบการณ์', period: 'เริ่มได้', area: 'พื้นที่', resume: 'ลิงก์เรซูเม่', ref: 'เลขที่คำขอ', via: 'ตอบกลับทาง', email: 'อีเมล', due: 'ต้องใช้เอกสารภายใน', billto: 'ระบุในใบเสนอราคา'};
var VIA = {line: 'LINE', doc: 'เอกสารทางอีเมล', call: 'โทรกลับ'};
// คอลัมน์ A-L ข้อมูลเดิม, M-O ทีมงานกรอก (สถานะ ผู้รับผิดชอบ หมายเหตุ), P เป็นต้นไปเพิ่มใหม่
var EXTRA = ['เลขที่คำขอ', 'ตอบกลับทาง', 'อีเมล', 'ต้องใช้เอกสารภายใน', 'ระบุในใบเสนอราคา', 'ส่งสรุปเข้า LINE', 'ชื่อใน LINE', 'รหัสผู้ใช้ LINE (ระบบ)', 'รหัสลิงก์ (ระบบ)'];
var P = 16; // คอลัมน์ P
var C_REF = P, C_LINE = P + 5, C_LNAME = P + 6, C_UID = P + 7, C_KEY = P + 8;
var LINK_DAYS = 7;

function prop(k) { return PropertiesService.getScriptProperties().getProperty(k) || ''; }
function clean(v, max) {
  v = String(v || '').slice(0, max || 5000);
  return /^[=+\-@0-9]/.test(v) ? "'" + v : v;
}

function doPost(e) {
  var p = (e && e.parameter) || {};
  if (p.website) return out({ok: true});
  if (p.form === 'line') return out(claim(p));
  var kind = p.form === 'apply' ? 'apply' : 'quote';
  if (!p.name || !p.phone || p.consent !== 'ยินยอม') return out({ok: false});
  var row = [new Date()].concat(COLS[kind].map(function (k) { return clean(p[k]); }));
  var ref = '', via = '', email = '';
  if (kind === 'quote') {
    ref = /^Q\d{6}-[2-9A-Z]{4}$/.test(p.ref || '') ? p.ref : '';
    via = VIA[p.via] || '';
    email = /^[^\s@,;<>]+@[^\s@,;<>]+\.[^\s@,;<>]+$/.test(p.email || '') ? p.email : '';
    row = row.concat(['', '', '', ref, via, clean(email, 200), clean(p.due, 20), clean(p.billto, 1000),
      p.via === 'line' ? 'รอลูกค้าเปิด LINE' : '', '', '', /^[0-9a-f]{32}$/.test(p.k || '') ? "'" + p.k : '']);
  }
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    SpreadsheetApp.openById(SHEET_ID).getSheetByName(TABS[kind]).appendRow(row);
  } finally {
    lock.releaseLock();
  }
  var subj = kind === 'apply' ? 'ใบสมัครใหม่จากเว็บ: ' + (p.role || '') : (ref ? '[' + ref + '] ' : '') + (p.via === 'doc' ? 'ขอเอกสารทางอีเมล: ' + (p.org || '') + ' ' : 'ลูกค้าใหม่จากเว็บ: ') + (p.need || '') + ' ' + (p.type || '');
  var show = {via: via, ref: ref, email: email};
  var keys = kind === 'quote' ? ['ref', 'via'].concat(COLS.quote, ['email', 'due', 'billto']) : COLS.apply;
  var body = keys.map(function (k) { return LABEL[k] + ': ' + ((k in show ? show[k] : p[k]) || '-'); }).join('\n') +
    (email ? '\n\nกดตอบกลับอีเมลนี้ ข้อความจะไปถึงลูกค้าโดยตรง' : '') +
    '\n\nดูทั้งหมดใน Google Sheet: https://docs.google.com/spreadsheets/d/' + SHEET_ID;
  // ข้อมูลอยู่ในชีตแล้ว อีเมลส่งไม่ได้ (เช่น เกินโควตาต่อวัน) จึงไม่ถือว่าฟอร์มล้มเหลว
  try { MailApp.sendEmail(NOTIFY, subj.replace(/\s+/g, ' ').slice(0, 200), body, email ? {replyTo: email} : {}); } catch (err) { console.error(err); }
  return out({ok: true, ref: ref});
}

// ลูกค้าเปิดลิงก์ใน LINE แล้ว: ตรวจตัวตนกับ LINE หาแถวของคำขอ แล้วส่งสรุปเข้าแชตของลูกค้าหนึ่งครั้ง
function claim(p) {
  var token = prop('LINE_TOKEN'), login = prop('LINE_LOGIN_ID');
  if (!token || !login) return {ok: false, status: 'fail'};
  if (!/^[0-9a-f]{32}$/.test(p.k || '')) return {ok: false, status: 'expired'};
  var who = http('https://api.line.me/oauth2/v2.1/verify', {method: 'post', payload: {id_token: String(p.idt || ''), client_id: login}});
  if (who.code !== 200 || !who.json.sub) return {ok: false, status: 'login'};
  var uid = who.json.sub;
  var lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    var sh = SpreadsheetApp.openById(SHEET_ID).getSheetByName(TABS.quote);
    var last = sh.getLastRow();
    var hit = last < 2 ? null : sh.getRange(2, C_KEY, last - 1, 1).createTextFinder(p.k).matchEntireCell(true).findNext();
    if (!hit) return {ok: false, status: 'wait'};
    var n = hit.getRow(), r = sh.getRange(n, 1, 1, C_KEY).getValues()[0];
    if (new Date() - new Date(r[0]) > LINK_DAYS * 864e5) return {ok: false, status: 'expired'};
    var owner = String(r[C_UID - 1] || '');
    if (owner && owner !== uid) return {ok: false, status: 'expired'};
    var ref = String(r[C_REF - 1]), text = summary(r);
    if (String(r[C_LINE - 1]) === 'ส่งแล้ว') return {ok: true, status: 'sent', ref: ref, text: text};
    sh.getRange(n, C_UID).setValue(uid);
    sh.getRange(n, C_LNAME).setValue(clean(who.json.name, 100));
    var auth = {Authorization: 'Bearer ' + token};
    // โปรไฟล์อ่านได้เฉพาะคนที่เป็นเพื่อนกับบริษัทแล้ว ใช้ตรวจก่อนส่ง เพราะส่งหาคนที่ยังไม่เป็นเพื่อนจะไม่ถึง
    var prof = http('https://api.line.me/v2/bot/profile/' + encodeURIComponent(uid), {headers: auth});
    if (prof.code === 404) { sh.getRange(n, C_LINE).setValue('ยังไม่เพิ่มเพื่อน'); return {ok: false, status: 'notfriend', ref: ref, text: text}; }
    var res = prof.code !== 200 ? prof : http('https://api.line.me/v2/bot/message/push', {method: 'post', contentType: 'application/json', headers: auth, payload: JSON.stringify({to: uid, messages: [card(ref, text, r)]})});
    sh.getRange(n, C_LINE).setValue(res.code === 200 ? 'ส่งแล้ว' : 'ส่งไม่ได้ (' + res.code + (res.code === 429 ? ' โควตาเดือนนี้เต็ม' : '') + ')');
    if (res.code !== 200) console.error(res.code, JSON.stringify(res.json));
    return {ok: res.code === 200, status: res.code === 200 ? 'sent' : 'fail', ref: ref, text: text};
  } finally {
    lock.releaseLock();
  }
}

function http(url, opt) {
  opt.muteHttpExceptions = true;
  var r = UrlFetchApp.fetch(url, opt), j = {};
  try { j = JSON.parse(r.getContentText()); } catch (e) {}
  return {code: r.getResponseCode(), json: j};
}

function summary(r) {
  return [['ต้องการ', r[1]], ['ประเภทงาน', r[2]], ['จังหวัด', r[3]], ['รายละเอียด', r[4]], ['ขนาดงาน', r[5]], ['ชื่อ', r[6]], ['โทร', r[7]], ['หน่วยงาน', r[8]]]
    .filter(function (x) { return x[1]; })
    .map(function (x) { return x[0] + ': ' + x[1]; }).join('\n').slice(0, 1800);
}

// การ์ดสรุป ปุ่ม "ยืนยันคำขอ" ทำให้ลูกค้าส่งข้อความเข้าแชตในชื่อตัวเอง ทีมงานจึงเห็นในหน้าแชตแน่นอนและตอบได้โดยไม่เสียโควตา
function card(ref, text, r) {
  var say = ('ยืนยันคำขอราคา ' + ref + '\nชื่อ: ' + r[6] + '\nงาน: ' + r[2] + (r[4] ? '\n' + r[4] : '')).slice(0, 290);
  return {type: 'flex', altText: 'สรุปคำขอราคา ' + ref, contents: {type: 'bubble',
    body: {type: 'box', layout: 'vertical', spacing: 'md', contents: [
      {type: 'text', text: 'สรุปคำขอราคา', weight: 'bold', size: 'lg', color: '#17376f'},
      {type: 'text', text: 'เลขที่ ' + ref, size: 'sm', color: '#52607a'},
      {type: 'separator'},
      {type: 'text', text: text || '-', wrap: true, size: 'sm'},
      {type: 'text', text: 'กดปุ่มด้านล่างหนึ่งครั้ง เพื่อแจ้งเจ้าหน้าที่ในแชตนี้', wrap: true, size: 'xs', color: '#52607a'}]},
    footer: {type: 'box', layout: 'vertical', contents: [
      {type: 'button', style: 'primary', color: '#1d4999', action: {type: 'message', label: 'ยืนยันคำขอ', text: say}}]}}};
}

// รันหนึ่งครั้งหลังวางโค้ด: ขอสิทธิ์ เพิ่มหัวคอลัมน์ และบอกว่าเชื่อม LINE ได้หรือยัง (ไม่แสดงโทเคน)
function setup() {
  var sh = SpreadsheetApp.openById(SHEET_ID).getSheetByName(TABS.quote);
  if (sh.getMaxColumns() < C_KEY) sh.insertColumnsAfter(sh.getMaxColumns(), C_KEY - sh.getMaxColumns());
  sh.getRange(1, P, 1, EXTRA.length).setValues([EXTRA]);
  sh.hideColumns(C_UID, 2);
  var t = prop('LINE_TOKEN'), info = http('https://api.line.me/v2/bot/info', {headers: {Authorization: 'Bearer ' + (t || 'none')}});
  console.log(!t ? 'ยังไม่ได้ใส่ LINE_TOKEN' : info.code === 200 ? 'เชื่อม LINE ได้: ' + info.json.displayName + ' ' + info.json.basicId : 'LINE_TOKEN ใช้ไม่ได้ (' + info.code + ')');
  console.log(prop('LINE_LOGIN_ID') ? 'มี LINE_LOGIN_ID แล้ว' : 'ยังไม่ได้ใส่ LINE_LOGIN_ID');
  console.log('โควตาอีเมลวันนี้เหลือ ' + MailApp.getRemainingDailyQuota());
}

function doGet() { return out({ok: true, service: 'sirabhiwat-forms'}); }
function out(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
