# Static site generator for Sirabhiwat Group website. Run: python3 build.py <outdir>
import sys, os, html
OUT=sys.argv[1]
BASE='https://siriwat6489-dotcom.github.io/sirabhiwat/'
import json
I={
 'drop':'<path d="M12 2c4 5 7 8.5 7 12a7 7 0 0 1-14 0c0-3.5 3-7 7-12z"/>',
 'cool':'<path d="M5 21h14L16 4H8z"/><path d="M7 10h10M6.5 15h11" stroke="#0e63b8" stroke-width="1.5"/>',
 'float':'<rect x="2" y="10" width="9" height="6" rx="2"/><rect x="13" y="10" width="9" height="6" rx="2"/><path d="M1 19q3-2 5.5 0t5.5 0 5.5 0 5.5 0" stroke="currentColor" stroke-width="1.6" fill="none"/>',
 'weld':'<rect x="1" y="9" width="9" height="6"/><rect x="14" y="9" width="9" height="6"/><rect x="10.5" y="6" width="3" height="12" rx="1"/>',
 'box':'<path d="M3 7l9-4 9 4v10l-9 4-9-4z"/><path d="M3 7l9 4 9-4M12 11v10" stroke="#fff" stroke-width="1.2" fill="none"/>',
 'pump':'<circle cx="9" cy="13" r="6"/><rect x="14" y="10" width="8" height="6" rx="1"/><rect x="7" y="3" width="4" height="4"/>',
 'team':'<circle cx="8" cy="8" r="3.5"/><circle cx="16.5" cy="9" r="3"/><path d="M1.5 20c.5-4 3-6 6.5-6s6 2 6.5 6zM14 20c.3-2.5 1-4 2.5-4.6 3 0 5.5 1.6 6 4.6z"/>',
 'pen':'<path d="M3 21l1.5-5L16 4.5l3.5 3.5L8 19.5z"/>',
 'check':'<path d="M12 2l8 3.5v6c0 5-3.5 9-8 10.5C7.5 20.5 4 16.5 4 11.5v-6z"/><path d="M8 12l3 3 5-6" stroke="#fff" stroke-width="2" fill="none"/>',
 'search':'<circle cx="10" cy="10" r="6.5" stroke="currentColor" stroke-width="2.6" fill="none"/><path d="M15 15l6 6" stroke="currentColor" stroke-width="2.6"/>',
 'cal':'<rect x="3" y="5" width="18" height="16" rx="2"/><rect x="7" y="2" width="2" height="5"/><rect x="15" y="2" width="2" height="5"/><path d="M7 13l3 3 6-6" stroke="#fff" stroke-width="2" fill="none"/>',
 'layers':'<path d="M12 2l10 5-10 5L2 7z"/><path d="M2 12l10 5 10-5M2 17l10 5 10-5" stroke="currentColor" stroke-width="2" fill="none"/>',
 'pin':'<path d="M12 2a7 7 0 0 1 7 7c0 5-7 13-7 13S5 14 5 9a7 7 0 0 1 7-7z"/><circle cx="12" cy="9" r="2.5" fill="#fff"/>',
 'phone':'<path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/>',
 'mail':'<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M3 6l9 7 9-7" stroke="#fff" stroke-width="1.6" fill="none"/>',
 'doc':'<path d="M5 3h10l4 4v14H5zM14 4v4h4M8 12h8v1.6H8zm0 3.5h8v1.6H8z"/>'}
def ico(k,cls='ico'): return f'<span class="{cls}"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{I[k]}</svg></span>'
def svgi(k,size=18): return f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" fill="currentColor" aria-hidden="true">{I[k]}</svg>'
S={
 'treat':'<rect width="240" height="170" fill="#0a2d57"/><rect x="0" y="140" width="240" height="30" fill="#082545"/><rect x="18" y="62" width="88" height="80" rx="8" fill="#13457a"/><rect x="18" y="88" width="88" height="54" fill="#2aa6d6"/><ellipse cx="62" cy="62" rx="44" ry="9" fill="#1d5a96"/><rect x="124" y="40" width="24" height="102" rx="12" fill="#e8eef4"/><rect x="154" y="40" width="24" height="102" rx="12" fill="#e8eef4"/><rect x="184" y="40" width="24" height="102" rx="12" fill="#e8eef4"/><path d="M106 125h18M208 125h32" stroke="#111" stroke-width="7"/>',
 'cool':'<rect width="240" height="170" fill="#0a2d57"/><path d="M60 150h120l-16-104H76z" fill="#1d5a96"/><path d="M72 76h96M69 102h102M66 128h108" stroke="#5aa8ee" stroke-width="4"/><path d="M95 38q6-14 0-28M120 38q6-14 0-28M145 38q6-14 0-28" stroke="#cfe1f2" stroke-width="3" fill="none"/>',
 'float':'<rect width="240" height="170" fill="#0a2d57"/><rect x="0" y="98" width="240" height="72" fill="#0e63b8"/><path d="M0 104q15-6 30 0t30 0 30 0 30 0 30 0 30 0 30 0 30 0" stroke="#5aa8ee" stroke-width="3" fill="none"/><g fill="#15181d"><rect x="20" y="84" width="48" height="20" rx="6"/><rect x="70" y="84" width="48" height="20" rx="6"/><rect x="120" y="84" width="48" height="20" rx="6"/><rect x="170" y="84" width="48" height="20" rx="6"/></g><rect x="20" y="78" width="198" height="6" fill="#ffb020"/><rect x="60" y="40" width="70" height="38" fill="#1d5a96"/><path d="M56 40h78l-6-12H62z" fill="#e8eef4"/>',
 'weld':'<rect width="240" height="170" fill="#0a2d57"/><rect x="0" y="130" width="240" height="40" fill="#7a5a3a"/><rect x="8" y="76" width="96" height="38" fill="#15181d"/><rect x="136" y="76" width="96" height="38" fill="#15181d"/><path d="M8 82h96M136 82h96" stroke="#0e63b8" stroke-width="3"/><rect x="104" y="60" width="32" height="70" rx="4" fill="#ffb020"/><rect x="112" y="40" width="16" height="22" fill="#e8eef4"/>',
 'supply':'<rect width="240" height="170" fill="#0a2d57"/><g fill="#15181d"><circle cx="56" cy="118" r="30"/><circle cx="116" cy="118" r="30"/><circle cx="86" cy="66" r="30"/></g><g fill="#0e63b8"><circle cx="56" cy="118" r="17"/><circle cx="116" cy="118" r="17"/><circle cx="86" cy="66" r="17"/></g><rect x="160" y="70" width="62" height="78" rx="6" fill="#2aa6d6"/><circle cx="191" cy="109" r="16" fill="#fff"/><circle cx="191" cy="109" r="6" fill="#0e63b8"/>',
 'pump':'<rect width="240" height="170" fill="#0a2d57"/><rect x="0" y="136" width="240" height="34" fill="#8aa0b6"/><circle cx="90" cy="100" r="34" fill="#0e63b8"/><circle cx="90" cy="100" r="14" fill="#cfe1f2"/><rect x="124" y="84" width="70" height="40" rx="6" fill="#5aa8ee"/><path d="M90 66V30h120M30 100h26" stroke="#e8eef4" stroke-width="10"/>'}
def scene(k,label,vb='0 0 240 170',par='xMidYMid slice',extra=''):
    return f'<svg viewBox="{vb}" preserveAspectRatio="{par}" role="img" aria-label="ภาพวาด{html.escape(label)}"{extra}>{S[k]}</svg>'
PHONE1,PHONE2,EMAIL='061-558-5522','081-145-2613','sirabhiwat.group@gmail.com'
HQ='333 หมู่ที่ 11 ต.ท่าช้าง อ.บางกล่ำ จ.สงขลา 90110'
BR='55/5 หมู่ที่ 2 ต.ทุ่งบุหลัง อ.ทุ่งหว้า จ.สตูล 91120'
MAPHQ='https://www.google.com/maps/search/?api=1&amp;query=333+%E0%B8%AB%E0%B8%A1%E0%B8%B9%E0%B9%88+11+%E0%B8%97%E0%B9%88%E0%B8%B2%E0%B8%8A%E0%B9%89%E0%B8%B2%E0%B8%87+%E0%B8%9A%E0%B8%B2%E0%B8%87%E0%B8%81%E0%B8%A5%E0%B9%88%E0%B8%B3+%E0%B8%AA%E0%B8%87%E0%B8%82%E0%B8%A5%E0%B8%B2'
MAPBR='https://www.google.com/maps/search/?api=1&amp;query=%E0%B8%97%E0%B8%B8%E0%B9%88%E0%B8%87%E0%B8%9A%E0%B8%B8%E0%B8%AB%E0%B8%A5%E0%B8%B1%E0%B8%87+%E0%B8%97%E0%B8%B8%E0%B9%88%E0%B8%87%E0%B8%AB%E0%B8%A7%E0%B9%89%E0%B8%B2+%E0%B8%AA%E0%B8%95%E0%B8%B9%E0%B8%A5'
SVC=[
 dict(id='treatment',i='drop',s='treat',h='ออกแบบและติดตั้งระบบบำบัดน้ำ',p='ระบบผลิตน้ำประปา น้ำดื่ม RO และบำบัดน้ำเสีย ออกแบบโดยวิศวกรสิ่งแวดล้อม พร้อมทำ BOQ',
   d='ออกแบบและติดตั้งระบบผลิตน้ำประปา น้ำดื่ม และระบบบำบัดน้ำเสีย ให้ได้คุณภาพน้ำตามที่หน่วยงานกำหนด โดยทีมวิศวกรสิ่งแวดล้อมของบริษัท',
   l=['สำรวจแหล่งน้ำ เก็บตัวอย่าง และวิเคราะห์คุณภาพน้ำ','เลือกเทคโนโลยีที่เหมาะ เช่น ตกตะกอน กรองทราย กรองคาร์บอน RO ระบบเติมอากาศ','เขียนแบบ คำนวณขนาดระบบ และจัดทำ BOQ','ติดตั้ง ทดสอบเดินระบบ และอบรมผู้ดูแล'],u=['ประปาหมู่บ้าน','น้ำเสียโรงงาน','น้ำดื่ม RO','อาคาร รีสอร์ท']),
 dict(id='cooling',i='cool',s='cool',h='ระบบน้ำหล่อเย็น คูลลิ่ง',p='ปรับคุณภาพน้ำในหอหล่อเย็น ลดตะกรันและตะไคร่ ล้างระบบ และดูแลรายเดือน',
   d='ดูแลระบบน้ำในหอหล่อเย็นและระบบชิลเลอร์ ไม่ให้เกิดตะกรัน สนิม และตะไคร่ ช่วยยืดอายุเครื่องจักรและลดค่าไฟ',
   l=['ตรวจวัดคุณภาพน้ำหล่อเย็น','ออกแบบระบบกรองและระบบเติมสารเคมีอัตโนมัติ','ล้างตะกรันและซ่อมบำรุงหอหล่อเย็น','ตรวจเช็คและรายงานผลประจำเดือน'],u=['โรงงานอุตสาหกรรม','ห้าง อาคารใหญ่','โรงไฟฟ้า']),
 dict(id='pontoon',i='float',s='float',h='งานทุ่นลอยน้ำ HDPE',p='ท่าเทียบเรือ แพลอยน้ำ แพวางเครื่องสูบน้ำ และฐานโซลาร์ลอยน้ำ ทนแดดและน้ำเค็ม',
   d='ออกแบบและประกอบทุ่นลอยน้ำ HDPE ทนแดด ทนน้ำเค็ม ไม่เป็นสนิม สำหรับงานบนผิวน้ำทุกรูปแบบ',
   l=['ท่าเทียบเรือและสะพานลอยน้ำ','แพวางเครื่องสูบน้ำดิบ','ฐานโซลาร์เซลล์ลอยน้ำ','ทุ่นกั้นแนวและทุ่นรองท่อในน้ำ'],u=['ท่าเรือ รีสอร์ท','ฟาร์มกุ้ง ฟาร์มปลา','บ่อน้ำดิบ','โซลาร์ลอยน้ำ']),
 dict(id='welding',i='weld',s='weld',h='เชื่อมและวางท่อ HDPE',p='เชื่อมชน Butt Fusion และเชื่อมไฟฟ้า Electrofusion ทดสอบแรงดันก่อนส่งมอบทุกงาน',
   d='ทีมช่างพร้อมเครื่องเชื่อม เลือกวิธีเชื่อมให้เหมาะกับขนาดท่อและหน้างาน และทดสอบแรงดันน้ำก่อนส่งมอบทุกงาน',
   l=['เชื่อมชน Butt Fusion สำหรับท่อขนาดใหญ่','เชื่อมไฟฟ้า Electrofusion สำหรับที่แคบและงานซ่อม','วางท่อประปา ท่อน้ำดิบ และท่อน้ำเสีย','ทดสอบแรงดันและส่งแบบหลังติดตั้ง'],u=['การประปา','นิคมอุตสาหกรรม','ผู้รับเหมา']),
 dict(id='pump',i='pump',s='pump',h='ระบบปั๊มน้ำและระบบประปา',p='ติดตั้งและปรับปรุงระบบปั๊ม ระบบจ่ายน้ำ และระบบท่อในโรงงานและอาคาร',
   d='ออกแบบ ติดตั้ง และปรับปรุงระบบปั๊มน้ำและระบบจ่ายน้ำ ให้แรงดันพอ ประหยัดไฟ และซ่อมบำรุงง่าย',
   l=['ปั๊ม Booster และ Transfer','ระบบควบคุมแรงดันอัตโนมัติ','ปรับปรุงระบบประปาเดิม','ระบบท่อภายในโรงงานและอาคาร'],u=['โรงงาน','อาคารสำนักงาน','หมู่บ้าน']),
 dict(id='procurement',i='box',s='supply',h='จัดซื้อ จัดหาท่อและอุปกรณ์',p='ท่อ HDPE PVC PPR ข้อต่อ วาล์ว มาตรวัดน้ำ ปั๊ม และถังเก็บน้ำ ตามสเปกหรือ BOQ',
   d='จัดหาท่อ ข้อต่อ วาล์ว ปั๊ม และอุปกรณ์ระบบน้ำทุกชนิด ตามสเปกหรือ BOQ ของโครงการ พร้อมจัดส่งถึงหน้างาน',
   l=['ท่อ HDPE PVC PPR และท่อเหล็ก','ข้อต่อสวมอัด ข้อต่อเชื่อม หน้าแปลน','วาล์ว ประตูน้ำ มาตรวัดน้ำ','ปั๊มน้ำ ถังเก็บน้ำ สารกรอง'],u=['ผู้รับเหมา','หน่วยงานราชการ','โรงงาน'])]
WHY=[('layers','งานระบบครบวงจร','บำบัดน้ำ น้ำหล่อเย็น ทุ่นลอยน้ำ ท่อ และอุปกรณ์ จบในทีมเดียว ไม่ต้องประสานหลายผู้รับเหมา'),('search','สำรวจและออกแบบก่อนเสนอราคา','ลงพื้นที่ดูหน้างานจริง วิเคราะห์ปัญหา แล้ววางระบบก่อนเสนอราคา'),('team','ทีมงานพร้อมลงหน้างาน','โฟร์แมนและช่างควบคุมงาน พร้อมเดินทางทั่วภาคใต้'),('cal','ปลอดภัยและส่งมอบตามแผน','ทำงานตามมาตรฐานความปลอดภัย และส่งมอบตามแผนที่ตกลง')]
FEAT=[('team','ทีมวิศวกรและช่างของเราเอง','ออกแบบ เขียนแบบ ทำ BOQ และคุมงานหน้างาน'),('pen','ออกแบบตามการใช้งานจริง','วิเคราะห์น้ำและความต้องการก่อนเลือกระบบ'),('check','ควบคุมคุณภาพทุกขั้น','ทดสอบแรงดันและเดินระบบก่อนส่งมอบ'),('layers','บริการครบวงจร','ตั้งแต่สำรวจ ออกแบบ จัดหา ติดตั้ง ถึงดูแล')]
GROUP=[('HW','หาดใหญ่วอเตอร์','ออกแบบ ติดตั้ง ระบบน้ำ ระบบท่อ ระบบปั๊ม และระบบดับเพลิง ในหาดใหญ่และภาคใต้','https://www.hatyaiwater.com/','hatyaiwater.com'),('TP','ตะวันไพพ์','ท่อ HDPE PVC ท่อร้อยสายไฟ และบริการเชื่อมท่อ HDPE สำนักงานนนทบุรีและหาดใหญ่','https://www.tawanpipe.co.th/','tawanpipe.co.th'),('ST','เซาท์เทค','ท่อ SRPE และ HDPE สำหรับงานโครงสร้างพื้นฐาน งานระบายน้ำ และงานประปา','https://www.southtech.co.th/','southtech.co.th')]
WORKS=[('ระบบบำบัดน้ำ','treat','ระบบบำบัดน้ำเสียโรงงาน'),('ทุ่นลอยน้ำ','float','ท่าเทียบเรือทุ่นลอยน้ำ HDPE'),('เชื่อมท่อ','weld','วางและเชื่อมท่อประปา HDPE'),('น้ำหล่อเย็น','cool','ปรับปรุงระบบน้ำหล่อเย็นโรงงาน'),('ระบบปั๊ม','pump','ติดตั้งระบบปั๊มน้ำอาคาร'),('จัดหาอุปกรณ์','supply','จัดหาท่อและอุปกรณ์ตาม BOQ')]
STEPS=[('สำรวจหน้างาน','รับฟังความต้องการ ดูพื้นที่ และเก็บตัวอย่างน้ำ'),('ออกแบบและทำ BOQ','เลือกระบบ เขียนแบบ และประเมินงบประมาณ'),('เสนอราคา','ใบเสนอราคาชัดเจน แยกรายการ'),('จัดหาและติดตั้ง','ทีมช่างของเรา คุมงานโดยวิศวกร'),('ทดสอบและส่งมอบ','ทดสอบแรงดัน อบรม และดูแลหลังการขาย')]
JOBS=[('โฟร์แมนควบคุมงานหน้างาน',['1 อัตรา','โซนภาคใต้','12,000 ถึง 14,000 บาท'],['วุฒิ ปวส. ช่างเครื่องกลหรือช่างโยธา','ควบคุมและติดตามงานของทีมช่าง ประสานงานหน้างาน','ตรวจความเรียบร้อยและรายงานความคืบหน้า','อายุไม่เกิน 40 ปี เดินทางต่างจังหวัดได้','มีประสบการณ์ติดตั้งปั๊มหรือระบบท่อ พิจารณาเป็นพิเศษ']),('วิศวกรสิ่งแวดล้อม',['1 อัตรา','โซนภาคใต้','15,000 ถึง 20,000 บาท'],['ปริญญาตรีวิศวกรรมสิ่งแวดล้อม มีใบ กว.','ใช้ AutoCAD และโปรแกรมเขียนแบบ 3D ได้','ออกแบบ เขียนแบบ ทำรายการคำนวณและ BOQ','จัดทำเอกสารโครงการ ประสานงานลูกค้าและหน่วยงาน','เดินทางไปปฏิบัติงานต่างจังหวัดได้'])]
BENEFITS=['ประกันสังคม','โบนัสประจำปี','ปรับเงินเดือนประจำปี','วันหยุดและวันลาตามสิทธิ','ค่าเดินทางและเบี้ยเลี้ยงงานต่างจังหวัด','อบรมพัฒนาทักษะ']
PROV=['สงขลา','สตูล','พัทลุง','ตรัง','ปัตตานี','ยะลา','นราธิวาส']

LD='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"LocalBusiness","@id":BASE+"#org","name":"บริษัท สิราภิวัฒน์ กรุ๊ป จำกัด","alternateName":"SIRABHIWAT GROUP CO., LTD.","url":BASE,"logo":BASE+"assets/favicon.svg","image":BASE+"assets/favicon.svg","email":EMAIL,"telephone":"+66615585522",
 "description":"รับออกแบบและติดตั้งระบบบำบัดน้ำ ระบบน้ำหล่อเย็น ทุ่นลอยน้ำ HDPE เชื่อมท่อ HDPE ระบบปั๊มน้ำ และจัดหาท่อกับอุปกรณ์ระบบน้ำ ในสงขลา สตูล และภาคใต้",
 "address":{"@type":"PostalAddress","streetAddress":"333 หมู่ที่ 11 ต.ท่าช้าง","addressLocality":"อ.บางกล่ำ","addressRegion":"สงขลา","postalCode":"90110","addressCountry":"TH"},
 "department":[{"@type":"LocalBusiness","name":"สิราภิวัฒน์ กรุ๊ป สาขาสตูล","telephone":"+66615585522","address":{"@type":"PostalAddress","streetAddress":"55/5 หมู่ที่ 2 ต.ทุ่งบุหลัง","addressLocality":"อ.ทุ่งหว้า","addressRegion":"สตูล","postalCode":"91120","addressCountry":"TH"}}],
 "areaServed":["สงขลา","สตูล","พัทลุง","ตรัง","ปัตตานี","ยะลา","นราธิวาส"],
 "contactPoint":[{"@type":"ContactPoint","telephone":"+66615585522","contactType":"sales","availableLanguage":["th"]},{"@type":"ContactPoint","telephone":"+66811452613","contactType":"customer service","availableLanguage":["th"]}],
 "sameAs":["https://www.hatyaiwater.com/","https://www.tawanpipe.co.th/","https://www.southtech.co.th/"],
 "makesOffer":[{"@type":"Offer","itemOffered":{"@type":"Service","name":x["h"],"description":x["d"]}} for x in SVC]},ensure_ascii=False)+'</script>'
NAV=[('index.html','หน้าแรก'),('about.html','เกี่ยวกับเรา'),('services.html','บริการ'),('portfolio.html','ผลงาน'),('careers.html','ร่วมงาน'),('contact.html','ติดต่อเรา')]

def page(fn,title,desc,body):
    nav=''.join(f'<a href="{h}"{" class=\"on\" aria-current=\"page\"" if h==fn else ""}>{t}</a>' for h,t in NAV)
    fsvc=''.join(f'<li><a href="services.html#{s["id"]}">› {s["h"]}</a></li>' for s in SVC)
    ftags=''.join(f'<span>{p}</span>' for p in PROV)
    return f'''<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{BASE}{"" if fn=="index.html" else fn}">
<meta property="og:title" content="{title}"><meta property="og:url" content="{BASE}{"" if fn=="index.html" else fn}"><meta property="og:locale" content="th_TH"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Kanit:wght@500;600;700&family=Prompt:wght@300;400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
{LD if fn in ("index.html","contact.html","about.html") else ""}
</head>
<body>
<header><div class="wrap">
  <a class="logo" href="index.html" aria-label="สิราภิวัฒน์ กรุ๊ป หน้าแรก">
    <svg viewBox="0 0 46 46" aria-hidden="true"><rect width="46" height="46" rx="12" fill="#0e63b8"/><path d="M14 30c0 4 4 6 9 6s9-2 9-6-4-5-9-6-9-3-9-7 4-6 9-6 9 2 9 6" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/><circle cx="34" cy="12" r="3" fill="#5fd3e4"/></svg>
    <span><b>SIRABHIWAT</b><small>สิราภิวัฒน์ กรุ๊ป</small></span>
  </a>
  <nav id="nav">{nav}</nav>
  <a class="pill p-pri" href="contact.html#quote">{svgi('doc')}ขอใบเสนอราคา</a>
  <button class="burger" id="burger" aria-label="เปิดเมนู" aria-expanded="false" aria-controls="nav">☰</button>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap fgrid">
  <div><h3>เกี่ยวกับ สิราภิวัฒน์</h3><p>บริษัท สิราภิวัฒน์ กรุ๊ป จำกัด รับออกแบบ ติดตั้ง และจัดหาอุปกรณ์งานระบบน้ำครบวงจร ในเครือเดียวกับหาดใหญ่วอเตอร์ ตะวันไพพ์ และเซาท์เทค</p></div>
  <div><h3>บริการหลัก</h3><ul>{fsvc}</ul></div>
  <div><h3>พื้นที่ให้บริการ</h3><div class="tags" style="margin-top:0">{ftags}</div></div>
  <div><h3>ช่องทางติดต่อ</h3><ul>
    <li>{HQ}</li><li>สาขา: {BR}</li>
    <li><a href="tel:{PHONE1.replace('-','')}">{PHONE1} (คุณโฟล์ค)</a></li>
    <li><a href="tel:{PHONE2.replace('-','')}">{PHONE2} (คุณเบียร์)</a></li>
    <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
  </ul></div>
</div>
<div class="copy">© 2026 บริษัท สิราภิวัฒน์ กรุ๊ป จำกัด · เลขทะเบียนนิติบุคคล 0905567008327</div></footer>
<a class="totop" href="#" aria-label="กลับขึ้นด้านบน">↑</a>
<a class="pill p-pri callfab" href="tel:{PHONE1.replace('-','')}">{svgi('phone')}โทร {PHONE1}</a>
<script src="assets/site.js"></script>
</body>
</html>'''

def banner(title,sub,crumb):
    return f'''<section class="pbanner"><div class="wrap"><div class="crumb"><a href="index.html">หน้าแรก</a> › {crumb}</div><h1>{title}</h1><p>{sub}</p></div>
<svg class="wave" viewBox="0 0 1440 50" preserveAspectRatio="none" aria-hidden="true"><path d="M0 30C240 0 480 0 720 22S1200 50 1440 18V50H0z" fill="var(--bg)"/></svg></section>'''

def cards(): return ''.join(f'<article class="sc"><div class="im">{scene(s["s"],s["h"])}{ico(s["i"])}</div><div class="tx"><h3>{s["h"]}</h3><p>{s["p"]}</p><a href="services.html#{s["id"]}">อ่านรายละเอียด →</a></div></article>' for s in SVC)
def why(): return f'''<section class="why"><div class="wrap center">
  <div class="eye" style="color:#5aa8ee">WHY CHOOSE US</div><h2>ทำไมต้องเลือก สิราภิวัฒน์ กรุ๊ป</h2>
  <p class="sub">เราดูแลงานระบบน้ำของคุณเหมือนเป็นโครงการของเราเอง ตั้งแต่วันแรกจนถึงวันส่งมอบ</p>
  <div class="wgrid" style="text-align:start">{''.join(f'<div>{ico(k)}<h3>{h}</h3><p>{p}</p></div>' for k,h,p in WHY)}</div></div></section>'''
def group(cls='alt'): return f'''<section class="{cls}" id="group"><div class="wrap center">
  <div class="eye">OUR GROUP</div><h2>บริษัทในเครือ</h2>
  <p class="sub">ทำงานร่วมกันเป็นเครือเดียว ลูกค้าได้ทั้งสินค้า ทีมช่าง และทีมวิศวกรจากที่เดียว</p>
  <div class="ggrid" style="text-align:start">{''.join(f'<div class="gc"><span class="mono">{m}</span><h3>{h}</h3><p>{p}</p><a href="{u}" target="_blank" rel="noopener">{d} →</a></div>' for m,h,p,u,d in GROUP)}</div></div></section>'''
def works(n=None,filters=False):
    items=WORKS if n is None else WORKS[:n]
    f=''
    if filters: f='<div class="filters" id="filters"><button class="on" data-f="all">ทั้งหมด</button>'+''.join(f'<button data-f="{c}">{c}</button>' for c,_,_ in WORKS)+'</div>'
    g=''.join(f'<div class="pc" data-cat="{c}">{scene(s,h,"0 0 240 180")}<span class="chip">{c}</span><div class="cap"><h3>{h}</h3><p>จังหวัด ปี และรายละเอียด รอข้อมูลจริง</p></div></div>' for c,s,h in items)
    return f+f'<div class="pgrid" id="pgrid" style="text-align:start">{g}</div>'
def band(): return f'''<section class="band"><div class="wrap">
  <h2>ต้องการระบบบำบัดน้ำ ระบบท่อ หรืองานทุ่นลอยน้ำ?</h2>
  <p>ปรึกษาทีมงานสิราภิวัฒน์ กรุ๊ป เพื่อสำรวจหน้างานและวางแนวทางที่เหมาะกับโครงการของคุณ</p>
  <div class="cta"><a class="pill p-white" href="tel:{PHONE1.replace('-','')}">{svgi('phone')}โทรหาเรา</a><a class="pill p-out" href="mailto:{EMAIL}">{svgi('mail')}ส่งอีเมล</a><a class="pill p-out" href="contact.html#quote">ขอใบเสนอราคา</a></div>
</div></section>'''
def feat(): return '<div class="feat">'+''.join(f'<div>{ico(k)}<div><h3>{h}</h3><p>{p}</p></div></div>' for k,h,p in FEAT)+'</div>'
PEOPLE=''.join(f'<g transform="translate({x} 300)"><circle cy="-62" r="11" fill="#e3b58e"/><path d="M-12 -74h24v-6a12 8 0 0 0-24 0z" fill="{"#fff" if i==1 else "#ffb020"}"/><rect x="-14" y="-50" width="28" height="36" rx="6" fill="#ff7a1a"/><rect x="-14" y="-38" width="28" height="4" fill="#e8eef4"/><rect x="-12" y="-14" width="10" height="14" fill="#1c2b3a"/><rect x="2" y="-14" width="10" height="14" fill="#1c2b3a"/></g>' for i,x in enumerate([90,250,410]))
TANKS=''.join(f'<rect x="{40+i*150}" y="150" width="120" height="150" rx="10" fill="#13457a"/><rect x="{40+i*150}" y="200" width="120" height="100" fill="#2aa6d6" opacity=".85"/><ellipse cx="{100+i*150}" cy="150" rx="60" ry="12" fill="#1d5a96"/>' for i in range(3))
ABOUTIMG=f'<svg viewBox="0 0 520 400" role="img" aria-label="ภาพวาดทีมงานที่โรงบำบัดน้ำ"><rect width="520" height="400" fill="#0a2d57"/><rect y="300" width="520" height="100" fill="#082545"/>{TANKS}<path d="M160 270h30M310 270h30" stroke="#111" stroke-width="10"/>{PEOPLE}</svg>'
def collage(): return f'<div class="collage"><div class="main">{ABOUTIMG}</div><div class="small">{scene("weld","งานเชื่อมท่อ HDPE",par="xMidYMid meet")}</div><div class="tag"><b>2 สาขา</b><span>สงขลา · สตูล</span></div></div>'
ABOUT_TXT='บริษัท สิราภิวัฒน์ กรุ๊ป จำกัด ให้บริการออกแบบและติดตั้งระบบน้ำครบวงจร ทั้งระบบบำบัดน้ำดีและน้ำเสีย ระบบน้ำหล่อเย็น งานทุ่นลอยน้ำ HDPE งานเชื่อมและวางท่อ ตลอดจนจัดหาท่อและอุปกรณ์ระบบน้ำ สำหรับโรงงาน หน่วยงาน และโครงการในภาคใต้ โดยทีมวิศวกรและช่างที่ดูแลงานตั้งแต่สำรวจจนส่งมอบ'

SLIDES=[('drop','treat','Water Treatment · Engineering','ออกแบบและติดตั้งระบบบำบัดน้ำ ครบวงจรในภาคใต้','ระบบน้ำดี น้ำเสีย และน้ำหล่อเย็น สำหรับโรงงาน อาคาร และหน่วยงาน โดยทีมวิศวกรของเราเอง'),
 ('float','float','HDPE Floating Pontoon','งานทุ่นลอยน้ำ HDPE ทนแดด ทนน้ำเค็ม','ท่าเทียบเรือ แพลอยน้ำ และฐานวางเครื่องสูบน้ำ ออกแบบและประกอบให้เหมาะกับหน้างาน'),
 ('weld','weld','HDPE Welding · Procurement','เชื่อมท่อ HDPE และจัดหาอุปกรณ์ระบบน้ำ ในทีมเดียว','จัดหาท่อและอุปกรณ์ตาม BOQ พร้อมทีมช่างเชื่อมและทดสอบแรงดันก่อนส่งมอบ')]
slides=''.join(f'<div class="slide" role="group" aria-roledescription="สไลด์" aria-label="{n+1} จาก {len(SLIDES)}"><svg class="bg" viewBox="0 0 240 170" preserveAspectRatio="xMaxYMid slice" aria-hidden="true">{S[s]}</svg><div class="wrap"><span class="badge">{svgi(i,14)}{b}</span>{"<h1>" if n==0 else "<h2 class=\"h1\">"}{h}{"</h1>" if n==0 else "</h2>"}<p>{p}</p><div class="cta"><a class="pill p-pri" href="services.html">ดูบริการของเรา →</a><a class="pill p-out" href="contact.html#quote">ขอคำปรึกษา</a></div></div></div>' for n,(i,s,b,h,p) in enumerate(SLIDES))
dots=''.join(f'<button aria-label="ไปสไลด์ {n+1}"></button>' for n in range(len(SLIDES)))

pages={}
pages['index.html']=('สิราภิวัฒน์ กรุ๊ป | ออกแบบระบบบำบัดน้ำ ทุ่นลอยน้ำ HDPE เชื่อมท่อ สงขลา สตูล ภาคใต้','บริษัท สิราภิวัฒน์ กรุ๊ป จำกัด รับออกแบบและติดตั้งระบบบำบัดน้ำ ระบบน้ำหล่อเย็น ทุ่นลอยน้ำ HDPE เชื่อมท่อ HDPE และจัดหาท่อกับอุปกรณ์ระบบน้ำ ในสงขลา สตูล และภาคใต้',f'''
<section class="hero" style="padding:0" aria-label="แบนเนอร์">
  <div class="slides" id="slides">{slides}</div>
  <button class="arr l" id="prev" aria-label="สไลด์ก่อนหน้า">‹</button><button class="arr r" id="next" aria-label="สไลด์ถัดไป">›</button>
  <div class="dots" id="dots">{dots}</div>
  <svg class="wave" viewBox="0 0 1440 50" preserveAspectRatio="none" aria-hidden="true"><path d="M0 30C240 0 480 0 720 22S1200 50 1440 18V50H0z" fill="var(--bg)"/></svg>
</section>
<section><div class="wrap about">{collage()}<div><div class="eye">ABOUT US</div><h2>เกี่ยวกับ สิราภิวัฒน์ กรุ๊ป</h2><p class="sub" style="margin-bottom:0">{ABOUT_TXT}</p>{feat()}<p style="margin-top:26px"><a class="pill p-pri" href="about.html">รู้จักเรามากขึ้น →</a></p></div></div></section>
<section class="alt"><div class="wrap"><div class="eye">OUR SERVICES</div><h2>บริการของเรา</h2><p class="sub">งานระบบน้ำ งานท่อ และงานวิศวกรรมสิ่งแวดล้อม ครบทุกความต้องการของโรงงาน อาคาร และหน่วยงาน</p><div class="cards">{cards()}</div></div></section>
{why()}
{group()}
<section><div class="wrap center"><div class="eye">OUR PROJECTS</div><h2>ผลงานของบริษัท</h2><p class="sub">ตัวอย่างงานระบบน้ำที่เราออกแบบ ติดตั้ง และส่งมอบในภาคใต้</p>{works(3)}<div class="more"><a class="pill p-pri" href="portfolio.html">ดูผลงานทั้งหมด →</a></div></div></section>
{band()}''')

pages['about.html']=('เกี่ยวกับเรา | สิราภิวัฒน์ กรุ๊ป','ประวัติ ทีมงาน และบริษัทในเครือของ บริษัท สิราภิวัฒน์ กรุ๊ป จำกัด ผู้ให้บริการงานระบบน้ำครบวงจรในภาคใต้',
 banner('เกี่ยวกับเรา','ทีมวิศวกรและช่างงานระบบน้ำ สำนักงานใหญ่สงขลา และสาขาสตูล','เกี่ยวกับเรา')+f'''
<section><div class="wrap about">{collage()}<div><div class="eye">ABOUT US</div><h2>สิราภิวัฒน์ กรุ๊ป คือใคร</h2><p class="sub" style="margin-bottom:12px">{ABOUT_TXT}</p><p class="sub" style="margin-bottom:0">บริษัทจดทะเบียนเมื่อปี 2567 ทุนจดทะเบียน 4 ล้านบาท ชำระครบ มีสำนักงานใหญ่ที่อำเภอบางกล่ำ จังหวัดสงขลา และสาขาที่อำเภอทุ่งหว้า จังหวัดสตูล ทำงานร่วมกับบริษัทในเครือที่มีประสบการณ์ด้านท่อและงานระบบน้ำในภาคใต้</p>{feat()}</div></div></section>
{why()}
{group()}
<section class="area"><div class="wrap"><div class="eye">SERVICE AREA</div><h2>บริการงานระบบน้ำ ในสงขลา สตูล และภาคใต้</h2>
<p>สิราภิวัฒน์ กรุ๊ป ให้บริการ <b>ออกแบบระบบบำบัดน้ำ</b> <b>ระบบน้ำหล่อเย็น</b> <b>ทุ่นลอยน้ำ HDPE</b> และ <b>เชื่อมท่อ HDPE</b> สำหรับโรงงาน อาคาร หน่วยงานราชการ ฟาร์ม และรีสอร์ทริมทะเล พร้อมรับ <b>จัดหาท่อและอุปกรณ์ระบบน้ำ</b> ตาม BOQ ส่งถึงหน้างานทั่วภาคใต้</p>
<div class="tags">{''.join(f'<span>{p}</span>' for p in PROV)}</div></div></section>
{band()}''')

sd=''.join(f'''<div class="sd" id="{s["id"]}"><div class="sdimg">{scene(s["s"],s["h"],par="xMidYMid meet")}</div><div>{ico(s["i"])}<h2 style="margin-top:14px">{s["h"]}</h2><p class="sub" style="margin-bottom:14px">{s["d"]}</p><ul>{''.join(f"<li>{x}</li>" for x in s["l"])}</ul><div class="tags" style="margin:0 0 22px">{''.join(f"<span>{x}</span>" for x in s["u"])}</div><a class="pill p-pri" href="contact.html?service={s["id"]}#quote">ขอราคางานนี้</a></div></div>''' for s in SVC)
pages['services.html']=('บริการ | สิราภิวัฒน์ กรุ๊ป','บริการออกแบบระบบบำบัดน้ำ ระบบน้ำหล่อเย็น ทุ่นลอยน้ำ HDPE เชื่อมท่อ HDPE ระบบปั๊มน้ำ และจัดหาท่อกับอุปกรณ์ระบบน้ำ',
 banner('บริการของเรา','งานระบบน้ำครบวงจร ตั้งแต่ออกแบบ จัดหา ติดตั้ง จนถึงดูแลหลังส่งมอบ','บริการ')+f'''
<section style="padding-top:30px"><div class="wrap"><div class="tags" style="justify-content:center;margin:0 0 20px">{''.join(f'<a class="pill" style="min-height:40px;padding:0 18px;background:var(--light);color:var(--pri)" href="#{s["id"]}">{s["h"]}</a>' for s in SVC)}</div>{sd}</div></section>
<section class="alt"><div class="wrap center"><div class="eye">HOW WE WORK</div><h2>ขั้นตอนการทำงาน</h2><p class="sub">ชัดเจนทุกขั้น ลูกค้ารู้ว่าจะได้อะไรและเมื่อไร</p><div class="steps5" style="text-align:start">{''.join(f"<div><h3>{h}</h3><p>{p}</p></div>" for h,p in STEPS)}</div></div></section>
{band()}''')

pages['portfolio.html']=('ผลงาน | สิราภิวัฒน์ กรุ๊ป','ผลงานงานระบบบำบัดน้ำ ทุ่นลอยน้ำ HDPE เชื่อมท่อ และระบบปั๊มน้ำ ของ บริษัท สิราภิวัฒน์ กรุ๊ป จำกัด',
 banner('ผลงานของเรา','ตัวอย่างงานระบบน้ำที่เราออกแบบ ติดตั้ง และส่งมอบ','ผลงาน')+f'''
<section><div class="wrap">{works(filters=True)}<p class="center sub" style="margin-top:26px">รูปทั้งหมดเป็นภาพวาดชั่วคราว จะเปลี่ยนเป็นรูปผลงานจริงของบริษัท</p></div></section>
{band()}''')

jobs=''.join(f'<div class="jc"><h3>{h}</h3><div class="meta">{"".join(f"<span>{x}</span>" for x in m)}</div><ul>{"".join(f"<li>{x}</li>" for x in l)}</ul><p style="margin:16px 0 0"><a class="pill p-pri" href="mailto:{EMAIL}?subject={h}">สมัครตำแหน่งนี้</a></p></div>' for h,m,l in JOBS)
pages['careers.html']=('ร่วมงานกับเรา | สิราภิวัฒน์ กรุ๊ป','ตำแหน่งงานว่าง บริษัท สิราภิวัฒน์ กรุ๊ป จำกัด โฟร์แมนควบคุมงาน วิศวกรสิ่งแวดล้อม โซนภาคใต้ ยินดีรับนักศึกษาจบใหม่',
 banner('ร่วมงานกับเรา','เรากำลังเติบโตและมองหาเพื่อนร่วมทีมในโซนภาคใต้ ยินดีรับนักศึกษาจบใหม่','ร่วมงาน')+f'''
<section><div class="wrap"><div class="eye">OPEN POSITIONS</div><h2>ตำแหน่งที่เปิดรับ</h2><p class="sub">ส่ง Resume และเอกสารประกอบที่ <b>{EMAIL}</b> หรือโทรสอบถาม คุณโฟล์ค {PHONE1} · คุณเบียร์ {PHONE2}</p><div class="jgrid">{jobs}</div></div></section>
<section class="alt"><div class="wrap center"><div class="eye">BENEFITS</div><h2>สวัสดิการ</h2><div class="tags" style="justify-content:center">{''.join(f"<span>{b}</span>" for b in BENEFITS)}</div></div></section>''')

opts=''.join(f'<option value="{s["id"]}">{s["h"]}</option>' for s in SVC)+'<option value="other">อื่น ๆ</option>'
cinfo=''.join(f'<div>{ico(k)}<p><small>{s}</small>{p}</p></div>' for k,s,p in [('pin','สำนักงานใหญ่',f'{HQ}<br><a href="{MAPHQ}" target="_blank" rel="noopener">เปิดแผนที่ →</a>'),('pin','สาขาสตูล',f'{BR}<br><a href="{MAPBR}" target="_blank" rel="noopener">เปิดแผนที่ →</a>'),('phone','โทร',f'<a href="tel:0615585522">{PHONE1}</a> คุณโฟล์ค<br><a href="tel:0811452613">{PHONE2}</a> คุณเบียร์'),('mail','อีเมล',f'<a href="mailto:{EMAIL}">{EMAIL}</a>'),('cal','เวลาทำการ','จันทร์ ถึง เสาร์ (รอยืนยันเวลา)')])
pages['contact.html']=('ติดต่อเรา | สิราภิวัฒน์ กรุ๊ป','ติดต่อ บริษัท สิราภิวัฒน์ กรุ๊ป จำกัด สำนักงานใหญ่สงขลา สาขาสตูล โทร 061-558-5522 ขอใบเสนอราคางานระบบน้ำ',
 banner('ติดต่อเรา','สอบถาม ขอใบเสนอราคา หรือนัดสำรวจหน้างาน','ติดต่อเรา')+f'''
<section id="quote"><div class="wrap qgrid">
  <div><div class="eye">CONTACT US</div><h2>ช่องทางติดต่อ</h2><div class="cinfo">{cinfo}</div></div>
  <form id="f">
    <h2 style="font-size:26px;margin:0">ขอใบเสนอราคา</h2>
    <p style="margin:0;color:var(--mute);font-size:14px">กรอกแล้วกดส่ง เครื่องจะเปิดอีเมลพร้อมข้อความให้ หรือกดคัดลอกไปส่งทางแชทได้</p>
    <div class="two"><label>ชื่อผู้ติดต่อ<input id="n" required autocomplete="name"></label><label>บริษัท หรือหน่วยงาน<input id="c" autocomplete="organization"></label></div>
    <div class="two"><label>เบอร์โทร<input id="p" required inputmode="tel" autocomplete="tel"></label><label>ประเภทงาน<select id="t">{opts}</select></label></div>
    <label>จังหวัดที่ตั้งโครงการ<input id="w" placeholder="เช่น สงขลา"></label>
    <label>รายละเอียดงาน<textarea id="d" rows="5" placeholder="เช่น ระบบบำบัดน้ำเสียโรงงาน 50 ลบ.ม. ต่อวัน"></textarea></label>
    <button class="pill p-pri" type="submit">{svgi('mail')}ส่งทางอีเมล</button>
    <div id="out"></div>
    <button class="pill p-line" type="button" id="cp" hidden>คัดลอกข้อความ</button>
  </form>
</div></section>''')

os.makedirs(OUT+'/assets',exist_ok=True)
for fn,(t,d,b) in pages.items():
    open(f'{OUT}/{fn}','w').write(page(fn,t,d,b))
open(f'{OUT}/assets/favicon.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 46 46"><rect width="46" height="46" rx="12" fill="#0e63b8"/><path d="M14 30c0 4 4 6 9 6s9-2 9-6-4-5-9-6-9-3-9-7 4-6 9-6 9 2 9 6" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/></svg>')
open(f'{OUT}/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
open(f'{OUT}/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{"" if fn=="index.html" else fn}</loc><lastmod>2026-12-12</lastmod></url>' for fn in pages)+'</urlset>\n')
open(f'{OUT}/llms.txt','w').write(f'''# บริษัท สิราภิวัฒน์ กรุ๊ป จำกัด (SIRABHIWAT GROUP CO., LTD.)

> บริษัทวิศวกรรมระบบน้ำครบวงจรในภาคใต้ของประเทศไทย สำนักงานใหญ่ {HQ} สาขา {BR} โทร {PHONE1}, {PHONE2} อีเมล {EMAIL}

## บริการ
'''+''.join(f'- [{x["h"]}]({BASE}services.html#{x["id"]}): {x["d"]}\n' for x in SVC)+f'''
## หน้าเว็บ
- [เกี่ยวกับเรา]({BASE}about.html)
- [ผลงาน]({BASE}portfolio.html)
- [ร่วมงาน]({BASE}careers.html)
- [ติดต่อ]({BASE}contact.html)

## บริษัทในเครือ
- หาดใหญ่วอเตอร์ https://www.hatyaiwater.com/
- ตะวันไพพ์ https://www.tawanpipe.co.th/
- เซาท์เทค https://www.southtech.co.th/
''')
print('built',list(pages))
