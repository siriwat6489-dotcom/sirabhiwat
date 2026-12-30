# หน้าสินค้า: อ่าน content/products.json (หมวด > สินค้า > ขนาด) แล้วสร้างหน้า product-<หมวด>.html และรายการค้นหาในหน้า products.html
# เพิ่มหรือแก้สินค้าที่ content/products.json ที่เดียว ไม่ใส่ราคา ชื่อร้าน ชื่อผู้ผลิต หรือชื่องานลูกค้า; ภาพวาดอยู่ใน src/prodart.py
_ns={}; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'prodart.py'),encoding='utf-8').read(),_ns); art=_ns['art']  # แยก namespace กันชื่อตัวแปรชนกับ build.py
PCATS=[dict(c,items=[i for i in c['items'] if not i.get('hide')]) for c in content('products')['cats'] if not c.get('hide')]
def cfile(c): return f'product-{c["id"]}.html'
def _q(s): return html.escape(s,quote=True)
QUOTE_URL='contact.html?service=procurement#quote'
def _sizetext(i): return ' | '.join((g['g']+' ' if g['g'] else '')+v for g in i['sizes'] for v in g['v'])
def _chips(i):
    chip=lambda s,t,more='':f'<button type="button" class="pd-chip{more}" data-s="{_q(s)}" aria-pressed="false">{_q(t)}</button>'
    more=chip('ขนาดอื่น','ขนาดอื่น',' pd-more'); last=len(i['sizes'])-1
    rows=''.join((f'<span class="pd-g">{g["g"]}</span>' if g['g'] else '')+'<div class="pd-chips">'+''.join(chip((g['g']+' ' if g['g'] else '')+v,v) for v in g['v'])+(more if n==last else '')+'</div>' for n,g in enumerate(i['sizes']))
    if rows: return '<div class="pd-sz"><small>แตะขนาดเพื่อใส่รายการขอราคา</small>'+rows+'</div>'
    return '<div class="pd-sz"><small>เลือกรุ่นและขนาดตามแบบของงาน</small><div class="pd-chips">'+chip('','ใส่รายการขอราคา',' pd-more')+'</div></div>'
def prodcard(i):
    std=''.join(f'<li>{_q(s)}</li>' for s in i['std']); spec=''.join(f'<li>{_q(s)}</li>' for s in i['spec'])
    return f'''<article class="pd-card" id="{i['id']}" data-id="{i['id']}" data-n="{_q(i['name'])}"><div class="pd-pic">{art(i['art'],i['name'])}</div><div class="pd-b"><h2>{i['name']}</h2><span class="pd-en" lang="en">{_q(i['en'])}</span><p>{i['desc']}</p>{f'<ul class="pd-std" aria-label="มาตรฐาน">{std}</ul>' if std else ''}{f'<ul class="pd-spec">{spec}</ul>' if spec else ''}{_chips(i)}</div></article>'''
def catnav(cur=None): return '<nav class="pd-nav" aria-label="หมวดสินค้า">'+''.join(f'<a href="{cfile(c)}"{" aria-current=\"page\"" if c is cur else ""}>{c["h"]}</a>' for c in PCATS)+'</nav>'
PD_NOTE='<p class="cnote">ภาพเป็นภาพวาดประกอบ · ขนาดที่แสดงคือขนาดที่ใช้บ่อย ขนาดอื่นสอบถามได้ · มาตรฐานที่ระบุคือมาตรฐานอ้างอิงของสินค้าชนิดนั้นในงานวางท่อประปา ถ้าต้องใช้ใบรับรองหรือเอกสารประกอบ แจ้งมาพร้อมรายการได้เลย</p>'
PD_JS='<script src="assets/products.js" defer></script>'
for _c in PCATS:
    _names=' '.join(i['name'] for i in _c['items'])
    _d=f'{_c["h"]} {_c["lead"]} ดูขนาดและมาตรฐาน เลือกรายการแล้วขอใบเสนอราคาได้ทันที โทร {PHONE1}'
    pages[cfile(_c)]=(f'{_c["h"]} หาดใหญ่ สงขลา | สิราภิวัฒน์ กรุ๊ป',_d,
        banner(_c['h'],_c['lead'],[('products.html','สินค้า'),(cfile(_c),_c['h'])])+f'''
<section class="tight pd-sec"><div class="wrap">{catnav(_c)}<div class="pd-grid">{''.join(prodcard(i) for i in _c['items'])}</div>{PD_NOTE}</div></section>
'''+band('ไม่เจอสินค้าหรือขนาดที่ต้องการ?','ส่งรายการหรือ BOQ มาให้เรา ทีมงานจะติดต่อกลับพร้อมใบเสนอราคา',svc='procurement').replace('นัดสำรวจหน้างาน','ขอใบเสนอราคา')+PD_JS,
        crumbs_ld([('products.html','สินค้า'),(cfile(_c),_c['h'])])+ldj({"@context":"https://schema.org","@type":"ItemList","name":_c['h'],"itemListElement":[{"@type":"ListItem","position":n+1,"name":i['name'],"url":url(cfile(_c))+'#'+i['id']} for n,i in enumerate(_c['items'])]}))
# สินค้าที่จัดหาได้แต่ยังไม่มีรายละเอียดรายตัว
OTHER=['ปั๊มน้ำและอะไหล่','ถังเก็บน้ำและถังบำบัดน้ำเสีย','ท่อร้อยสายไฟ HDPE PVC และเหล็ก','ท่อและข้อต่อ PPR','ก๊อกน้ำและสปริงเกอร์','ฝาบ่อเหล็กหล่อ','เครื่องมือช่างและวัสดุสิ้นเปลือง']
def _hit(c,i): return f'<li data-k="{_q(" | ".join([i["name"],i["en"],c["h"],*i["std"],_sizetext(i),i.get("keys","") or ""]).lower())}"><a href="{cfile(c)}#{i["id"]}"><b>{i["name"]}</b><span>{c["h"]}</span></a></li>'
def _catcard(c):
    return f'''<div class="pd-cat"><a class="pd-pic" href="{cfile(c)}" tabindex="-1" aria-hidden="true">{art(c['art'])}</a><div><h3><a href="{cfile(c)}">{c['h']}</a></h3><ul>{''.join(f'<li><a href="{cfile(c)}#{i["id"]}">{i["name"]}</a></li>' for i in c['items'][:5])}</ul><a class="pd-all" href="{cfile(c)}">ดูทั้ง {len(c['items'])} รายการ →</a></div></div>'''
SUPPLY_HTML=f'''<section id="supply"><div class="wrap"><div class="eye">PRODUCTS</div><h2>สินค้าที่เราจำหน่าย</h2><p class="sub">ดูขนาดและมาตรฐานได้ทุกรายการ แตะเลือกสิ่งที่ต้องใช้ แล้วส่งขอใบเสนอราคาในครั้งเดียว</p>
<div class="pd-find" hidden><label for="pdq">ค้นหาสินค้า</label><input id="pdq" type="search" autocomplete="off" placeholder="เช่น HDPE 160, ประตูน้ำ, มอก. 982"><p id="pdn" role="status"></p><ul id="pdr" hidden>{''.join(_hit(c,i) for c in PCATS for i in c['items'])}</ul></div>
<div class="pd-cats">{''.join(_catcard(c) for c in PCATS)}</div>
<p class="pd-other"><b>สินค้าอื่นที่จัดหาได้</b> {' · '.join(OTHER)} <a href="{QUOTE_URL}">ส่งรายการมาถามได้</a></p></div></section>'''
HOMESUP='<section id="goods"><div class="wrap"><h2>สินค้าที่จำหน่าย</h2><div class="goods">'+''.join(f'<a href="{cfile(c)}"><b>{c["h"]}</b><span>{c["lead"]}</span></a>' for c in PCATS)+'</div><p class="cnote">มี<a href="products.html#srpe">ท่อ SRPE</a> และ<a href="products.html#rent">เครื่องมือให้เช่า</a> ดูรายละเอียดที่หน้าสินค้า</p></div></section>'
