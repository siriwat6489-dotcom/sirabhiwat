# sirabhiwatgroup.co.th — วิธีทำงานในรีโปนี้ (อ่านก่อน จะได้ไม่ต้องสำรวจโค้ดทั้งหมด)

- เว็บ static สร้างจาก Python: แก้เฉพาะ `src/` แล้วรัน `python3 -I src/build.py .` (ต้องขึ้น `built N pages`) ห้ามแก้ไฟล์ .html ตรง ๆ
- ตรวจก่อน commit: `python3 -I tools/audit.py .` (ต้อง 0 errors) GitHub Actions รันซ้ำให้ทุก PR
- `src/build.py` = ค่าคงที่บริษัท (บรรทัดต้น ๆ: BASE, PHONE, HQ, MAPHQ, FORM_URL), รายการบริการ `SVC`, แม่แบบทุกหน้า, sitemap, llms.txt
  ค้นด้วย `grep -n` ก่อนแล้วอ่านเฉพาะช่วงบรรทัด ไม่ต้องอ่านทั้งไฟล์
- `src/articles.py` = บทความ (`ART`), `src/projects.py` = หน้าผลงานรายโครงการ (`PROJ`)
- รูป: `assets/img/` (ยาวสุด 1280px q70-72, ลบ EXIF/GPS, `-card.jpg` = 800x600)
- รูปตัวอย่างตอนแชร์ลิงก์: `assets/img/og/` สร้างด้วย `python3 tools/ogimg.py <เลขรูป>` เมื่อเปลี่ยนรูปปกหน้าผลงาน/บริการ/บทความ
- ลิงก์ภายในเขียน `xxx.html` ได้ ระบบแปลงเป็นแบบไม่มี .html ให้เอง; ห้ามลบไฟล์ `CNAME`
- Deploy: GitHub Pages จาก `main` (merge PR = ขึ้นเว็บจริงใน 1-2 นาที)
