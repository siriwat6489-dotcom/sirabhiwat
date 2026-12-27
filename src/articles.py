# บทความทั้งหมดอยู่ใน content/articles.json (แก้ที่ไฟล์นั้น หรือแก้ผ่านหลังบ้าน)
# ช่อง: f ชื่อไฟล์, kw ชื่อหน้า (คำที่คนค้น), h หัวข้อ, d คำอธิบายใต้ชื่อใน Google, date, upd, svc รหัสบริการที่เกี่ยวข้อง,
#       lead ย่อหน้าแรก (คำตอบสั้น), body เนื้อหา HTML, faq [ถาม,ตอบ], refs [ชื่อแหล่ง,ลิงก์], hide=true ซ่อนจากเว็บ
# ART.append(dict(...)) ต่อท้ายไฟล์นี้ยังใช้ได้ tools/backoffice.py absorb จะย้ายเข้า JSON ให้เอง
import json as _json,os as _os
_C=_os.path.join(_os.path.dirname(_os.path.abspath(globals().get('__file__','src/_'))),'..','content')
ART=[a for a in _json.load(open(_os.path.join(_C,'articles.json'),encoding='utf-8')) if not a.get('hide')]
