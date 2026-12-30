# ผลงานรายโครงการ (case study) จากรูปหน้างานของคุณโฟล์ค (คัด 18-19 ธ.ค. 2569)
# กติกา: ใส่เฉพาะสิ่งที่เห็นในรูปหรือมีในเอกสารบริษัท ห้ามแต่งตัวเลข/คำชม
# ตัวเลขการเชื่อมคลองแงะ มาจากไฟล์ Master_Joint_Data_Khlong_Ngae.xlsx (บันทึก data logger)
# รูปอยู่ที่ assets/img/p/<เลขรูป>.jpg และ <เลขรูป>-card.jpg (ลบข้อมูล GPS/EXIF แล้ว)
# ข้อมูลอยู่ใน content/projects.json (แก้ที่ไฟล์นั้น หรือแก้ผ่านหลังบ้าน) hide=true ซ่อนจากเว็บ
import json as _json,os as _os
_C=_os.path.join(_os.path.dirname(_os.path.abspath(globals().get('__file__','src/_'))),'..','content')
_ALL=_json.load(open(_os.path.join(_C,'projects.json'),encoding='utf-8'))
PROJ=[p for p in _ALL if not p.get('hide')]
HIDDEN=[p['id'] for p in _ALL if p.get('hide')]
PJ={p['id']:p for p in PROJ}
def pfile(p): return f'project-{p["id"]}.html'
def pjfig(n,cap,place,cls='pc'):
    return f'<figure class="{cls}"><a href="assets/img/p/{n}.jpg" target="_blank" rel="noopener" aria-label="ดูรูปใหญ่: {cap}"><img src="assets/img/p/{n}-card.jpg" width="800" height="600" loading="lazy" alt="{cap} {place} ผลงานบริษัท สิราภิวัฒน์ กรุ๊ป"></a><figcaption class="cap"><h3>{cap}</h3><p>{credit(place)}</p></figcaption></figure>'
def pjcard(p):
    return f'<article class="pj"><a class="cover" href="{pfile(p)}" aria-label="{p["h"]}"></a><div class="pjim"><img src="assets/img/p/{p["cover"]}-card.jpg" width="800" height="600" loading="lazy" alt="{p["h"]} ผลงานบริษัท สิราภิวัฒน์ กรุ๊ป"><span class="pjst">{p["status"]}</span></div><div class="pjtx"><small>{p["sector"]} · {p["prov"]} · {p["period"]}</small><h3>{p["short"]}</h3><p>{p["sum"][:96].rsplit(" ",1)[0]}…</p><span class="more-l">ดูภาพและขั้นตอนงาน →</span></div></article>'
def pjcards(ids=None): return '<div class="pjgrid">'+''.join(pjcard(PJ[i]) for i in (ids or [p['id'] for p in PROJ]) if i in PJ)+'</div>'
def pjtable():
    return '<div class="tbl"><table><thead><tr><th>ปี</th><th>ผลงาน</th><th>ลูกค้า</th><th>จังหวัด</th><th>ประเภทงาน</th><th>สถานะ</th></tr></thead><tbody>'+''.join(f'<tr><td>{p["year"]}</td><td><a href="{pfile(p)}">{p["short"]}</a></td><td>{p["client"]}</td><td>{p["prov"]}</td><td>{" · ".join(SV[s]["short"] for s in p["svc"])}</td><td>{p["status"]}</td></tr>' for p in PROJ)+'</tbody></table></div>'
def pjrelated(svc,title='ผลงานที่เกี่ยวข้อง',exclude=None):
    items=[p for p in PROJ if svc in p['svc'] and p['id']!=exclude]
    if not items: return ''
    return f'<section><div class="wrap"><div class="eye">PROJECTS</div><h2>{title}</h2>{pjcards([p["id"] for p in items[:3]])}</div></section>'
# ตัวเลขยืนยันได้ (ใช้ซ้ำหลายหน้า แก้ที่เดียว)
PROOF=[('ท่อ HDPE 110–250 มม.','ขนาดท่อที่วางและเชื่อมในสถานีไฟฟ้าคลองแงะ','khlong-ngae'),('สถานีสูบน้ำลอยน้ำ','ทุ่นลอยและเครื่องสูบน้ำ โรงไฟฟ้า Prize of Wood','sungai-kolok'),('ท่อน้ำหล่อเย็น HDPE','เปลี่ยนท่อเดิมในอาคารที่เปิดให้บริการ','centara-hatyai')]
def proof(): return '<div class="proof">'+''.join(f'<a href="{pfile(PJ[i])}"><b>{a}</b><span>{b}</span><small>ดูผลงาน →</small></a>' for a,b,i in PROOF if i in PJ)+'</div>'
