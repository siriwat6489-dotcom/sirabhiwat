"""ตรวจหน้าเว็บที่ build แล้ว: ลิงก์ภายในเสีย, title/description/h1, รูปไม่มี alt, JSON-LD เสีย, หน้าที่ไม่อยู่ใน sitemap
ใช้: python3 -I tools/audit.py .   (exit 1 ถ้าพบปัญหาร้ายแรง)"""
import re,os,sys,glob,json
root=sys.argv[1]; pages=sorted(glob.glob(root+'/*.html'))
names={os.path.basename(p)[:-5] for p in pages}
pages=[p for p in pages if 'http-equiv="refresh"' not in open(p,encoding='utf-8').read()]  # หน้าส่งต่อลิงก์เก่า
issues=[]
for p in pages:
    s=open(p,encoding='utf-8').read(); n=os.path.basename(p)
    t=re.findall(r'<title>(.*?)</title>',s); d=re.findall(r'<meta name="description" content="(.*?)"',s)
    h1=len(re.findall(r'<h1',s))
    if not t: issues.append((n,'no title'))
    elif len(t[0])>70: issues.append((n,f'title long {len(t[0])}'))
    if not d and n!='404.html': issues.append((n,'no description'))
    if h1!=1: issues.append((n,f'h1={h1}'))
    for k in ['TODO','xxx','XXX','รอข้อมูล','lorem','(รอ','placeholder text','ใส่ชื่อ','???']:
        if k in s: issues.append((n,'placeholder '+k))
    for href in re.findall(r'(?:href|src)="([^"#?]+)',s):
        if href.startswith(('http','mailto','tel','data:','//')): 
            if 'sirabhiwatgroup.co.th/' in href: href=href.split('.co.th/')[1]
            else: continue
        h=href.lstrip('./').lstrip('/')
        if h=='' : continue
        if h in names or os.path.exists(os.path.join(root,h)) or os.path.exists(os.path.join(root,h+'.html')): continue
        issues.append((n,'broken '+href))
    og=re.findall(r'<meta property="og:image" content="https?://[^/"]+/([^"]+)"',s)
    if len(og)!=1 or not os.path.exists(os.path.join(root,og[0])): issues.append((n,'og:image missing'))
    imgs=re.findall(r'<img [^>]*>',s)
    for i in imgs:
        if 'alt=' not in i: issues.append((n,'img no alt'))
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>',s,re.S):
        try: json.loads(m)
        except Exception as e: issues.append((n,'bad JSON-LD'))
sm=open(os.path.join(root,'sitemap.xml'),encoding='utf-8').read()
for p in pages:
    b=os.path.basename(p)[:-5]
    if b in('404','index','line-quote'): continue
    if not re.search(r'/'+re.escape(b)+r'</loc>',sm): issues.append((b+'.html','not in sitemap'))
warn=[i for i in issues if i[1].startswith('title long')]
bad=sorted(set(issues)-set(warn))
for i in bad: print('ERROR',*i)
print(len(pages),'pages,',len(bad),'errors,',len(warn),'long titles (warning)')
sys.exit(1 if bad else 0)
