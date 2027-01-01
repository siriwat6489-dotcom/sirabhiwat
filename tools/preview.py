#!/usr/bin/env python3
"""ทำสำเนาเว็บทั้งหมดเป็น "ฉบับทดลอง" ที่เปิดดูจากโฟลเดอร์หรือ Artifact ได้ โดยไม่แตะเว็บจริง
วิธีใช้: python3 -I src/build.py . && python3 -I tools/preview.py <โฟลเดอร์ปลายทาง>
ลิงก์ภายในเปลี่ยนเป็น .html, ฟอร์มไม่ส่งข้อมูลจริง, มีแถบบอกว่าเป็นฉบับทดลอง และห้าม Google เก็บ"""
import os,re,sys,glob,shutil
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT=sys.argv[1]
pages={os.path.basename(f)[:-5] for f in glob.glob(ROOT+'/*.html')}-{'404'}
BAR='<div style="background:#f7941d;color:#1d1406;font:500 14px/1.5 Anuphan,sans-serif;text-align:center;padding:6px 16px">ฉบับทดลอง ยังไม่ขึ้นเว็บจริง และฟอร์มยังไม่ส่งข้อมูล</div>'
SEARCH='<meta name="claude:search" content="Trial copy of a Thai pipe and water system company website, before going live. All pages can be opened: services, products, projects with photos, articles, careers and contact. Dark green header, yellow rounded buttons, white cards.">'
JS="""<script>addEventListener('submit',e=>{if(e.target.id==='f')return;e.preventDefault();e.stopImmediatePropagation();const b=e.target.querySelector('[type=submit]');if(b)b.textContent='ฉบับทดลอง ยังไม่ส่งข้อมูล'},true)</script>"""
def link(m):
    h=m.group(2)
    if h in('/','./'): return m.group(1)+'index.html"'
    p,q,a=re.match(r'([^?#]*)(\?[^#]*)?(#.*)?$',h).groups()
    return m.group(1)+p+'.html'+(a or '')+'"' if p in pages else m.group(0)
used=set(); os.makedirs(OUT,exist_ok=True)
for p in sorted(pages):
    s=open(f'{ROOT}/{p}.html',encoding='utf-8').read()
    s=re.sub(r'(<a\b[^>]*?\shref=")([^"]*)"',link,s)
    s=re.sub(r'<link rel="canonical"[^>]*>|<meta name="google-site-verification"[^>]*>|<script type="application/ld\+json">.*?</script>','',s,flags=re.S)
    s=re.sub(r'(http-equiv="refresh" content="[^"]*url=)(?:https?://[^/"]+)?/?([\w-]+)"',r'\1\2.html"',s)
    s=re.sub(r' data-api="[^"]*"','',s).replace('<form id="f"','<form id="f" data-demo',1)
    s=re.sub(r'data-liff="[^"]*"','data-liff="demo"',s)   # ฉบับทดลองโชว์ทาง LINE ด้วยข้อมูลตัวอย่าง
    s=s.replace('</title>','</title>'+(SEARCH if p=='index' else '')+'<meta name="robots" content="noindex,nofollow">',1)
    s=re.sub(r'(<body[^>]*>)',lambda m:m.group(1)+BAR,s,count=1).replace('</body>',JS+'</body>')
    used|=set(re.findall(r'assets/[\w./-]+\.\w+',s)); open(f'{OUT}/{p}.html','w',encoding='utf-8').write(s)
for a in list(used):
    if a.endswith(('.css','.js')): used|={'assets/'+x for x in re.findall(r'(?:url\(["\']?|["\'])(?:\.?/?assets/)?((?:img|fonts)/[\w./-]+)',open(f'{ROOT}/{a}',encoding='utf-8').read())}
for a in sorted(used):
    if '/og/' in a or not os.path.isfile(f'{ROOT}/{a}'): continue
    os.makedirs(os.path.dirname(f'{OUT}/{a}'),exist_ok=True); shutil.copyfile(f'{ROOT}/{a}',f'{OUT}/{a}')
f=OUT+'/assets/products.js'
if os.path.isfile(f):
    s=open(f,encoding='utf-8').read().replace("contact?service=procurement#quote","contact.html#quote").replace("contact.html?service=procurement#quote","contact.html#quote"); open(f,'w',encoding='utf-8').write(s)
n=[os.path.join(d,x) for d,_,y in os.walk(OUT) for x in y]
print(f'preview: {len(pages)} pages, {len(n)} files, {sum(map(os.path.getsize,n))/1e6:.1f} MB')
