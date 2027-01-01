# sirabhiwatgroup.co.th — วิธีทำงานในรีโปนี้ (อ่านก่อน จะได้ไม่ต้องสำรวจโค้ดทั้งหมด)

- เว็บ static สร้างจาก Python: แก้เฉพาะ `src/` แล้วรัน `python3 -I src/build.py .` (ต้องขึ้น `built N pages`) ห้ามแก้ไฟล์ .html ตรง ๆ
- ตรวจก่อน commit: `python3 -I tools/audit.py .` (ต้อง 0 errors) GitHub Actions รันซ้ำให้ทุก PR
- `src/build.py` = ค่าคงที่บริษัท (บรรทัดต้น ๆ: BASE, PHONE, HQ, MAPHQ, FORM_URL), รายการบริการ `SVC`, แม่แบบทุกหน้า, sitemap, llms.txt
  ค้นด้วย `grep -n` ก่อนแล้วอ่านเฉพาะช่วงบรรทัด ไม่ต้องอ่านทั้งไฟล์
- ข้อความที่แก้บ่อยอยู่ใน `content/*.json`: `projects` (ผลงาน), `articles` (บทความ), `jobs` (ตำแหน่งงาน), `contact` (เบอร์ อีเมล LINE) แก้ที่นี่ ไม่ต้องแตะ Python
- สินค้า: แก้ที่ `content/products.json` (หมวด > สินค้า > มาตรฐาน/ขนาด, `hide:true` = ซ่อน) ได้หน้า `products` และ `product-<หมวด>` เอง; `src/products.py` = แม่แบบ, `src/prodart.py` = ภาพวาด, `assets/products.js` = ค้นหาและรายการขอราคา (ส่งต่อเข้าฟอร์มติดต่อ); ห้ามใส่ราคา ชื่อร้าน ชื่อผู้ผลิต
- ฟอร์มขอราคา 3 ช่องทางตอบกลับ (LINE / เอกสารทางอีเมล / โทรกลับ): `assets/site.js`; ทาง LINE เปิดเมื่อใส่ LIFF ID ที่ `content/contact.json` ช่อง `liff` แล้วลูกค้ารับสรุปที่หน้า `line-quote` (`assets/line-quote.js`); ตัวรับข้อมูล `src/form-backend.gs` ต้องอัปเดตของจริงใน Apps Script ก่อน merge (รัน `setup` ก่อนขึ้นเวอร์ชันใหม่) โทเคนอยู่ใน Script Properties ห้ามลงรีโป
- ส่งรายการเข้า LINE บริษัท: `lineBtn()` ใน `assets/site.js`; QR `assets/img/line-qr.png` วาดจาก LINE_URL (เปลี่ยนบัญชี LINE ต้องวาดใหม่)
- `src/articles.py`, `src/projects.py` = ตัวอ่าน JSON เหล่านั้น (ต่อท้าย `ART.append(...)` แบบเดิมยังได้ แล้วรัน `python3 -I tools/backoffice.py absorb` ย้ายเข้า JSON)
- `tools/backoffice.py` + `.github/workflows/backoffice.yml` = รับงานที่อนุมัติจากหลังบ้าน (ไม่ทำงานจนกว่าจะตั้ง `BACKOFFICE_URL`)
- หน้าแรก: `src/home.py` (เนื้อหา), `assets/home.css` (คลาสขึ้นต้น `h-`), `assets/home.js`, แผนที่ `src/map-south.json`; สีและปุ่มของทั้งเว็บ = ท้ายไฟล์ `assets/style.css` หัวข้อ "ธีมแบบรวม" และ "พื้นสว่างขาว" (น้ำเงินโลโก้ #1d4999 ปุ่มส้ม #f7941d)
- คำไทยตกบรรทัดกลางคำ: เพิ่มคำใน `src/thaiwrap.py` แล้ว build ใหม่
- ฉบับทดลองให้ดูก่อนขึ้นเว็บจริง: `python3 -I tools/preview.py <โฟลเดอร์>`; รูปแชร์ลิงก์ของบริษัทวาดจาก `tools/og-company.html`
- รูป: `assets/img/` (ยาวสุด 1280px q70-72, ลบ EXIF/GPS, `-card.jpg` = 800x600)
- รูปตัวอย่างตอนแชร์ลิงก์: `assets/img/og/` สร้างด้วย `python3 tools/ogimg.py <เลขรูป>` เมื่อเปลี่ยนรูปปกหน้าผลงาน/บริการ/บทความ
- ลิงก์ภายในเขียน `xxx.html` ได้ ระบบแปลงเป็นแบบไม่มี .html ให้เอง; ห้ามลบไฟล์ `CNAME`
- Deploy: GitHub Pages จาก `main` (merge PR = ขึ้นเว็บจริงใน 1-2 นาที)
