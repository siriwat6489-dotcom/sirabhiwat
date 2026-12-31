# หน้าแรกแบบรวม (31 ธ.ค. 2569) เรียกจาก build.py ใช้ข้อมูลเดียวกับทั้งเว็บ: SVC, PROJ, PCATS, SECTORS, SYMCAT, STEPS3, ART
# หน้าตาอยู่ใน assets/home.css (คลาสขึ้นต้น h-) การกดเลือกอยู่ใน assets/home.js
_HD=os.path.dirname(os.path.abspath(__file__))
def _n(s): return ''.join((' ' if x[0]==' ' else '')+f'<span class="n">{x.strip()}</span>' for x in s.split('|'))   # | = จุดที่ยอมให้ตัดบรรทัด
def _ic(k,c='h-ic'): return f'<span class="{c}"><svg viewBox="0 0 24 24" aria-hidden="true">{I[k]}</svg></span>'
def _im(n,w,h,alt='',pos='50% 50%',card=False,lazy=True):
    return f'<img src="assets/img/p/{n}{"-card" if card else ""}.jpg" width="{w}" height="{h}" alt="{html.escape(alt)}" style="object-position:{pos}"{" loading=lazy" if lazy else " fetchpriority=high"}>'
HOMEH1=_n('รับเชื่อมและ<wbr>วางท่อ HDPE| งานระบบน้ำ| และจำหน่ายท่อ|พร้อมอุปกรณ์')
HOMESUB='ส่งแบบหรือรายการวัสดุมาให้เรา แล้วรับใบเสนอราคาที่แยกรายการชัดเจน ทั้งงานเอกชนและงานหน่วยงานรัฐทั่วภาคใต้'
# ---- บริการ: (รหัสบริการ, ชื่อบนปุ่ม, ไอคอน, หัวข้อ, คำอธิบาย, รูป, ภาพจากงานไหน)
HSV=[('welding','ท่อ HDPE','pipe','ติดตั้งระบบท่อ HDPE','เชื่อมชนและเชื่อมไฟฟ้า ทดสอบแรงดันก่อนส่งมอบทุกงาน','0162'),
 ('pipe','ท่อ PPR PVC เหล็ก','elbow','ติดตั้งระบบท่อ PPR PVC เหล็ก','ท่อน้ำดี น้ำร้อน น้ำเสีย และท่อในห้องเครื่อง ด้วยวัสดุที่เหมาะกับงาน','1115'),
 ('pump','ระบบประปา','tap','ออกแบบและติดตั้งระบบประปา','คำนวณทั้งระบบก่อนเลือกปั๊ม ให้น้ำแรงพอทุกจุด','0059'),
 ('fire','ระบบดับเพลิง','fire','ติดตั้งระบบดับเพลิง','ท่อดับเพลิง ตู้สายฉีดน้ำ สปริงเกอร์ และชุดปั๊ม','1516'),
 ('mep','ปั๊มและไฟฟ้า','pump','ติดตั้งปั๊มและเครื่องกลไฟฟ้า','ตู้ควบคุมปั๊ม ระบบไฟฟ้าห้องเครื่อง และเครื่องจักรงานระบบ','0177'),
 ('cooling','น้ำหล่อเย็น','cool','ติดตั้งระบบน้ำหล่อเย็น','ท่อและคุณภาพน้ำของหอผึ่งเย็น ให้เครื่องจักรเย็นเต็มที่','0903'),
 ('treatment','บำบัดน้ำเสีย','waste','ติดตั้งระบบบำบัดน้ำเสีย','ออกแบบจากผลวิเคราะห์น้ำ ทั้งระบบบำบัดน้ำเสียและระบบผลิตน้ำประปา',''),
 ('pontoon','ทุ่นลอยน้ำ','flo','ติดตั้งทุ่นลอยน้ำ HDPE','ทุ่นวางเครื่องสูบน้ำ ทางเดินบนน้ำ และท่าเทียบเรือ','0416'),
 ('construction','งานก่อสร้าง','build','งานก่อสร้างทั่วไป','หลังคาเหล็ก โรงจอดรถ และลานคอนกรีต','pea2')]
_TANK='''<svg class="h-dr" viewBox="0 150 1000 440" role="img" aria-label="ภาพวาดระบบบำบัดน้ำเสีย"><path fill="#d5e5e0" d="M-1000-1000h3000v2667h-3000z"/><path fill="#b9d1ca" d="M-1000 540h3000v900h-3000z"/><g fill="none" stroke="#0c3a37" stroke-width="22" stroke-linecap="round"><path d="M60 250h110M370 330h70M640 330h70M900 400h60"/></g><g stroke="#0c3a37" stroke-width="8"><rect x="170" y="190" width="200" height="350" rx="26" fill="#fff"/><rect x="440" y="190" width="200" height="350" rx="26" fill="#fff"/><rect x="710" y="190" width="190" height="350" rx="26" fill="#fff"/></g><rect x="182" y="290" width="176" height="238" rx="16" fill="#8d8a5e"/><rect x="452" y="290" width="176" height="238" rx="16" fill="#5da7a8"/><rect x="722" y="290" width="166" height="238" rx="16" fill="#58b4e2"/><g fill="#fff" opacity=".85"><circle cx="500" cy="470" r="11"/><circle cx="540" cy="420" r="8"/><circle cx="580" cy="480" r="12"/><circle cx="520" cy="360" r="7"/><circle cx="575" cy="370" r="9"/></g><g fill="#0c3a37" font-size="26" font-weight="600" text-anchor="middle"><text x="270" y="250">น้ำเข้า</text><text x="540" y="250">เติมอากาศ</text><text x="805" y="250">น้ำใส</text></g></svg>'''
def _svart(n,s):
    i,_b,k,t,d,p=s; pj=projof('p/'+p) if p else None
    pic=_im(p,1280,960,f'{t} {pj["place"] if pj else ""}'.strip(),'50% 75%' if p=='1516' else '50% 50%') if p else _TANK
    if pj: pic=f'<a class="h-im" href="{pfile(pj)}" aria-label="ดูโครงการ {pj["short"]}">{pic}</a>'
    cap=f'<small>ภาพ: <a href="{pfile(pj)}">{pj["place"]}</a></small>' if pj else ('' if p else '<small>ภาพวาดหลักการทำงาน</small>')
    return f'<article{" hidden" if n else ""}>{pic}<div><h3>{t}</h3><p>{d}</p>{cap}<div class="h-cta"><a class="h-btn" href="contact.html?service={i}#quote">ขอใบเสนอราคา</a><a class="h-btn h-b2" href="{sfile(SV[i])}">ดูรายละเอียด</a></div></div></article>'
def _services(): return '<div class="h-tabs"><div class="h-tb" role="tablist" aria-label="บริการ">'+''.join(f'<button type="button" role="tab" aria-selected="{str(n==0).lower()}">{_ic(s[2])}<span>{s[1]}</span></button>' for n,s in enumerate(HSV))+'</div><div class="h-tp">'+''.join(_svart(n,s) for n,s in enumerate(HSV))+'</div></div>'
def _goods(): return '<div class="h-gd">'+''.join(f'<a href="{cfile(c)}">{art(c["art"])}<div><h3>{c["h"]}</h3><p>{c["lead"]}</p></div></a>' for c in PCATS[:8])+'</div>'
# ---- ผลงาน: รูป ตำแหน่งครอป เจ้าของงาน และชื่องานแบบสั้น (โครงการใหม่ที่ไม่อยู่ในนี้ใช้รูปปกและชื่อจาก content/projects.json)
HPJ={'khlong-ngae':('1161','50% 60%',1.25,'การไฟฟ้าฝ่ายผลิตแห่งประเทศไทย','วางและเชื่อมท่อ HDPE ระบบน้ำดับเพลิง สถานีไฟฟ้าคลองแงะ'),
 'bang-lang':('0529','50% 35%',.95,'การไฟฟ้าฝ่ายผลิตแห่งประเทศไทย','เปลี่ยนเครื่องสูบน้ำ โรงสูบน้ำบางลาง'),
 'centara-hatyai':('1600','50% 50%',1.5,'โรงแรมเซ็นทารา หาดใหญ่','เปลี่ยนท่อน้ำหล่อเย็นเป็นท่อ HDPE'),
 'sungai-kolok':('0363','50% 60%',1.5,'โรงไฟฟ้า Prize of Wood','สถานีสูบน้ำดิบลอยน้ำและท่อ HDPE'),
 'langu-ice-plant':('0065','50% 50%',1.35,'โรงน้ำแข็ง อ.ละงู','ปรับปรุงแนวท่อน้ำดิบริมแม่น้ำ'),
 'pea-satun':('pea1','50% 50%',1.25,'การไฟฟ้าส่วนภูมิภาค','หลังคาเหล็กและลานคอนกรีตลานจอดรถ'),
 'khuandon-hospital':('kd1','50% 50%',1.25,'โรงพยาบาลควนโดน','ระบบท่อน้ำและมาตรวัดน้ำ'),
 'dma':('dma1','50% 60%',1.05,'การประปาส่วนภูมิภาค','ติดตั้งมาตรวัดน้ำในพื้นที่เฝ้าระวัง (DMA)'),
 'km-condo':('km2','50% 50%',1.45,'KM คอนโด','โรงจอดรถหลังคาเหล็กและลานจอดรถ')}
_HP=sorted(PROJ,key=lambda p:list(HPJ).index(p['id']) if p['id'] in HPJ else 99)
_MAP=json.load(open(_HD+'/map-south.json',encoding='utf-8'))
_OFF={'สงขลา':(-12,14),'สตูล':(2,-2),'ยะลา':(-6,6),'นราธิวาส':(4,-6)}
_LAB={'สุราษฎร์ธานี':(0,20),'นครศรีธรรมราช':(-10,0),'ตรัง':(0,0),'พัทลุง':(0,0),'กระบี่':(8,-20),'พังงา':(0,-20),'ปัตตานี':(6,0)}
_CNT={}
for _p in _HP: _CNT[_p['prov']]=_CNT.get(_p['prov'],0)+1
_HOT=sorted((x for x in _CNT if x in _MAP),key=lambda x:-_CNT[x])
def _wall(p):
    ph,pos,r,own,jb=HPJ.get(p['id'],(p['cover'],'50% 50%',1.25,p['client'],p['short']))
    return f'<a href="{pfile(p)}" class="h-tl" data-p="{p["prov"]}"><div class="h-tm">{_im(ph,800,600,jb+" "+p["place"],pos,card=True).replace("style=\"",f"style=\"aspect-ratio:{r};")}<b>{own}</b></div><h3>{jb}</h3><small>จ.{p["prov"]}{" ปี "+p["year"] if p.get("year") else ""}</small></a>'
def _work():
    m='<svg viewBox="20 10 620 645" role="group" aria-label="แผนที่ผลงานภาคใต้">'+''.join(f'<path{" class=h-hot" if n in _HOT else ""} data-m="{n}" d="{v[0]}"/>' for n,v in _MAP.items())+''.join(f'<text x="{_MAP[n][1]+a}" y="{_MAP[n][2]+b}">{n}</text>' for n,(a,b) in _LAB.items() if n not in _HOT)
    m+=''.join(f'<g class="h-pin" data-m="{n}" transform="translate({_MAP[n][1]+_OFF.get(n,(0,0))[0]},{_MAP[n][2]+_OFF.get(n,(0,0))[1]})"><circle r="23"/><text y="8">{_CNT[n]}</text><text class="h-nm" y="44">{n}</text></g>' for n in _HOT)+'</svg>'
    f='<div class="h-ft">'+f'<button type="button" data-f="" aria-pressed="true">ทั้งหมด <b>{len(_HP)}</b></button>'+''.join(f'<button type="button" data-f="{n}" aria-pressed="false">{n} <b>{_CNT[n]}</b></button>' for n in _HOT)+'</div>'
    return f'<div class="h-mw"><div class="h-mp">{m}{f}</div><div class="h-wall">{"".join(_wall(p) for p in _HP)}</div></div>'
# ---- ลูกค้า: ได้ไฟล์ตราเมื่อไร เปลี่ยน T(...) เป็น L(...)
def _clients():
    L=lambda f,n,c='':f'<li><img{f" class={c}" if c else ""} src="assets/img/{f}" alt="" loading="lazy"><span>{n}</span></li>'
    T=lambda k,n:f'<li>{_ic(k)}<span>{n}</span></li>'
    G=[('เอกชน','h-c2',L('logo-bgh.png','โรงพยาบาลกรุงเทพหาดใหญ่','h-wide')+T('hotel','โรงแรมเซ็นทารา หาดใหญ่')+T('fac','โรงไฟฟ้า Prize of Wood')+T('bolt','โรงไฟฟ้าชีวมวลเทพา')+T('ice','โรงน้ำแข็ง อ.ละงู')+T('build','KM คอนโด')),
     ('ภาครัฐ','',L('logo-bot.webp','ธนาคารแห่งประเทศไทย')+L('logo-rid.webp','กรมชลประทาน')+L('logo-moph.webp','โรงพยาบาลรัฐ')+L('logo-skru.webp','ม.ราชภัฏสงขลา')),
     ('รัฐวิสาหกิจ','',L('logo-pwa.webp','การประปาส่วนภูมิภาค')+L('logo-egat.svg','การไฟฟ้าฝ่ายผลิต')+L('logo-pea.webp','การไฟฟ้าส่วนภูมิภาค'))]
    return '<div class="h-cl3">'+''.join(f'<div{f" class={c}" if c else ""}><h3>{a}</h3><ul>{b}</ul></div>' for a,c,b in G)+f'</div><p class="h-note">{LOGONOTE}</p>'
# ---- วิธีทำงาน
HPR=[(_n('ออกแบบจากปัญหาจริง| ติดตามผลทุกขั้น| ทดสอบก่อนส่งมอบ'),'เราสำรวจหน้างานและวัดปริมาณน้ำก่อนออกแบบ ระบบจึงพอดีกับการใช้งาน','0302'),
 (_n('งานระบบที่ตรวจสอบได้| ตั้งแต่รายงานสำรวจ| ถึงวันส่งมอบ'),'เก็บรายงานสำรวจ ค่าการเชื่อมท่อ ผลทดสอบแรงดัน และภาพถ่ายของแต่ละงาน','0164'),
 (_n('วางแผนชัดเจน| ดูแลครบทุกขั้น'),'เราคุยกับทุกคนที่เกี่ยวข้อง แล้ววางแผนให้เห็นตรงกันก่อนเริ่มงาน','hero-1058')]
HST=[('สำรวจและฟังโจทย์','ลงดูหน้างาน วัดปริมาณน้ำ เก็บตัวอย่างน้ำ และฟังข้อจำกัดของคุณ'),('ออกแบบและเสนอราคา','เลือกระบบพร้อมเหตุผล เขียนแบบ และทำใบเสนอราคาที่เทียบได้'),('ติดตั้ง ทดสอบ และส่งมอบ','ทดสอบแรงดัน เดินระบบ และสอนผู้ใช้งานดูแลระบบก่อนส่งมอบ')]
def _how(): return '<div class="h-sld"><div class="h-scr" id="hpr">'+''.join(f'<div class="h-sl">{_im(p,1280,960,"","50% 60%")}<div><h3>{a}</h3><p>{b}</p></div></div>' for a,b,p in HPR)+f'</div><div class="h-pn"><button type="button" data-go="-1" aria-label="ก่อนหน้า">{_ic("back","")}</button><button type="button" data-go="1" aria-label="ถัดไป">{_ic("go","")}</button><span class="h-ds">{"<i></i>"*3}</span></div></div><ol class="h-st">'+''.join(f'<li><b>{n}</b><div><h3>{h}</h3><p>{p}</p></div></li>' for n,(h,p) in enumerate(HST,1))+'</ol>'
# ---- ลูกค้าแต่ละกลุ่ม และปัญหาที่พบบ่อย
HWHO=[('เอกชน','fac','โรงงาน โรงไฟฟ้า โรงพยาบาล โรงแรม และกิจการ',[('โรงงานและนิคมอุตสาหกรรม','factory'),('โรงไฟฟ้าชีวมวล','restricted'),('โรงพยาบาลเอกชน โรงแรม และอาคาร','hospital'),('รีสอร์ท ท่าเรือ และฟาร์ม','resort-farm')]),
 ('ภาครัฐ','shield','ส่วนราชการ ท้องถิ่น โรงพยาบาลรัฐ และสถานศึกษา',[('อบต. และเทศบาล','government'),('โรงพยาบาลรัฐ','hospital'),('สถานศึกษาและหน่วยงานราชการ','government'),('ชลประทานและแหล่งน้ำ','government')]),
 ('รัฐวิสาหกิจ','bolt','การประปา การไฟฟ้า เขื่อน และสถานีไฟฟ้า',[('การประปา: ท่อและมาตรวัดน้ำ','government'),('กฟผ.: เขื่อนและโรงไฟฟ้า','restricted'),('กฟภ.: สถานีไฟฟ้าและอาคาร','restricted')])]
HPB=[('ระบบท่อ','pipe',[('ท่อรั่วตรงรอยต่อ หลังใช้งานได้ไม่นาน','welding'),('ท่อน้ำร้อนรั่วซึมตามข้อต่อ','pipe')]),('ประปาและปั๊มน้ำ','tap',[('น้ำไม่พอใช้ ไม่มีน้ำสำรองเมื่อประปาหยุดจ่าย','pump'),('น้ำไหลอ่อนที่ชั้นบนหรือปลายสาย','pump')]),('ระบบดับเพลิง','fire',[('ปั๊มดับเพลิงไม่ได้ทดลองเดินเครื่องมานาน','fire'),('พบข้อบกพร่องจากการตรวจอาคารประจำปี','fire')]),
 ('น้ำเสียและน้ำทิ้ง','waste',[('ค่าน้ำทิ้งเกินเกณฑ์ และเริ่มถูกหน่วยงานเตือน','treatment'),('บ่อบำบัดส่งกลิ่นเหม็นรบกวนพนักงานหรือชุมชน','treatment')]),('ไฟฟ้าและตู้ควบคุม','bolt',[('มอเตอร์ปั๊มร้อนหรือไหม้บ่อย','mep'),('ปั๊มทำงานเองไม่ได้ ต้องมีคนคอยเปิดปิด','mep')]),('ทุ่นและท่าเรือ','flo',[('ท่าเรือไม้ผุ ต้องซ่อมแทบทุกปี','pontoon'),('แพวางเครื่องสูบน้ำโคลงหรือเอียง','pontoon')])]
_SEGF={g['id']:g['f'] for g in SEG}
def _rows(r,f): return ''.join(f'<a class="h-row" href="{f(k)}"><span>{t}</span>{_ic("go","h-ar")}</a>' for t,k in r)
def _whos(): return '<div class="h-g3">'+''.join(f'<details class="h-card" open><summary class="h-ch">{_ic(i)}<div><h3>{a}</h3><p>{b}</p></div></summary>{_rows(r,lambda k:_SEGF[k])}</details>' for a,i,b,r in HWHO)+'</div>'
def _probs(): return '<div class="h-g3 h-pb">'+''.join(f'<details class="h-card" open><summary class="h-ch">{_ic(i)}<h3>{h}</h3></summary>{_rows(r,lambda k:sfile(SV[k]))}</details>' for h,i,r in HPB)+'</div>'
HKN=[('tap','article-hospital-pipe-leak.html','ท่อประปาในโรงพยาบาลรั่วบ่อย แก้อย่างไรโดยไม่ต้องปิดน้ำทั้งตึก'),('fire','article-fire-pump-testing.html','ปั๊มดับเพลิงต้องทดสอบบ่อยแค่ไหน และแต่ละครั้งต้องดูอะไร'),('pipe','article-hdpe-pressure-test.html','ทดสอบแรงดันท่อ HDPE ก่อนส่งมอบ ทำอย่างไร')]
def _know(): return '<div class="h-g3">'+''.join(f'<a class="h-card h-kn" href="{f}">{_ic(k)}<h3>{h}</h3><span class="h-rd">อ่านบทความ</span></a>' for k,f,h in HKN)+'</div>'
def _sc(id,h,p,body,cls='',more='',href=''): return f'<section id="{id}"{f" class={cls!r}" if cls else ""}><div class="h-w"><div class="h-hd"><div><h2>{h}</h2>{f"<p>{p}</p>" if p else ""}</div>{f"<a class=\'h-btn h-b3\' href=\"{href}\">{more}</a>" if more else ""}</div>{body}</div></section>'
def homebody(): return f'''<div class="hm">
<section class="h-hero">{_im('hero-1461',1600,900,'ทีมงานเดินตรวจทางเดินทุ่นลอย กฟผ. บางลาง จ.ยะลา','',lazy=False).replace(' style="object-position:"','')}<div class="h-w"><h1>{HOMEH1}</h1><p>{HOMESUB}</p><div class="h-cta"><a class="h-btn" href="contact.html#quote">ขอใบเสนอราคา</a><a class="h-btn h-b2" href="#projects">ดูผลงานและเจ้าของโครงการ</a></div></div><small>ภาพ: <a href="project-bang-lang.html">กฟผ. บางลาง จ.ยะลา</a></small></section>
{_sc('services','บริการของเรา','กดเลือกบริการเพื่อดูภาพงานและรายละเอียด',_services(),'h-mist','ดูบริการทั้งหมด','services.html')}
{_sc('goods','สินค้าที่จำหน่าย','เลือกรายการแล้วส่งขอราคาได้ในครั้งเดียว',_goods(),'','ดูสินค้าทั้งหมด','products.html')}
{_sc('projects','ผลงานและเจ้าของโครงการ','กดจังหวัดบนแผนที่ หรือกดที่ภาพเพื่อดูขั้นตอนงาน',_work(),'h-mist','ดูผลงานทั้งหมด','portfolio.html')}
{_sc('clients','หน่วยงานและบริษัทที่ไว้วางใจเรา','',_clients())}
{_sc('steps','วิธีทำงานของเรา','',_how(),'h-mist')}
{_sc('sectors',_n('ไว้ใจให้เรา|ดูแลงานระบบน้ำให้คุณ'),'เลือกกลุ่มที่ตรงกับคุณ เพื่อดูงานที่เราดูแลให้ได้',_whos(),'h-who')}
{_sc('symptoms','ปัญหาน้ำที่พบบ่อย','เลือกอาการที่ใกล้เคียงกับหน้างานของคุณ เพื่อดูบริการที่แก้ได้',_probs(),'h-mist')}
<section class="h-mis" id="mission"><div class="h-w"><div><p class="h-big">{_n('เราไม่ใช่แค่ผู้รับเหมา|ระบบประปา| แต่เป็นผู้ส่งมอบโอกาส|ในการเข้าถึงน้ำสะอาด')}</p>{''.join(f'<p>{x}</p>' for x in MISSION)}</div><a href="project-bang-lang.html" aria-label="ดูโครงการ">{_im('0229',1280,960,'')}</a></div></section>
{_sc('know','ความรู้ระบบน้ำ','',_know(),'h-mist','ดูบทความทั้งหมด','articles.html')}
</div>
{band()}
<script src="assets/home.js" defer></script>'''
