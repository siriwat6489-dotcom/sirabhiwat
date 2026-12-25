"""ตัวกลางระหว่างหลังบ้านกับเว็บ รันใน GitHub Actions (.github/workflows/backoffice.yml)

python3 -I tools/backoffice.py absorb          ย้ายบทความที่ต่อท้าย src/articles.py เข้า content/articles.json
python3 -I tools/backoffice.py run <url>       ดึงงานที่เจ้าของอนุมัติ ลงทีละเรื่อง build ตรวจ แล้ว commit ; ไม่ผ่านเรื่องไหน ถอยเรื่องนั้นและแจ้งเหตุผล
"""
import json, os, re, subprocess, sys, urllib.request

KEY = {'projects': 'id', 'articles': 'f', 'jobs': 'id'}
path = lambda t: f'content/{t}.json'
def load(t):
    with open(path(t), encoding='utf-8') as f: return json.load(f)
def save(t, d):
    with open(path(t), 'w', encoding='utf-8') as f: f.write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
def sh(*a):
    r = subprocess.run(a, capture_output=True, text=True)
    if r.returncode: raise RuntimeError((r.stdout + r.stderr).strip()[-400:])
    return r.stdout.strip()

def absorb():
    """สคริปต์เดิมยังเพิ่มบทความด้วย ART.append(...) ท้าย src/articles.py ได้ ที่นี่ย้ายเข้า JSON แล้วคืนไฟล์ให้เหลือแต่ตัวโหลด"""
    src = open('src/articles.py', encoding='utf-8').read()
    m = re.search(r"^ART=\[a for a in _json\.load.*$", src, re.M)
    if not m or not src[m.end():].strip(): return False
    g = {'__file__': 'src/articles.py'}; exec(src, g)
    old = load('articles'); seen = {a['f']: a for a in json.loads(json.dumps(g['ART']))}
    new = [a for f, a in seen.items() if f not in {x['f'] for x in old}]
    save('articles', [seen.get(a['f'], a) for a in old] + new)
    done = ''.join(f"# ย้ายเข้า JSON แล้ว: f='{a['f']}'\n" for a in new)       # สคริปต์เดิมใช้ข้อความนี้เช็กว่าบทความขึ้นแล้ว
    head = src[:m.end()] + '\n'; at = head.index('import json')
    open('src/articles.py', 'w', encoding='utf-8').write(head[:at] + done + head[at:])
    return True

# ด่านที่สอง: หลังบ้านแปลงข้อความให้ปลอดภัยแล้ว แต่ถ้ามีโค้ดหลุดมา จะไม่ยอมขึ้นเว็บ
DANGER = re.compile(r'<\s*/?\s*(script|iframe|object|embed|form|input|link|meta|base|style)\b|<[^>]*\son[a-z]+\s*=|javascript:|data:text', re.I)
def strings(x):
    if isinstance(x, str): yield x
    elif isinstance(x, dict):
        for v in x.values(): yield from strings(v)
    elif isinstance(x, list):
        for v in x: yield from strings(v)
def guard(t, d):
    if t not in (*KEY, 'contact'): raise ValueError('ไม่รู้จักชนิดข้อมูล')
    for s in strings(d):
        if DANGER.search(s): raise ValueError('พบโค้ดในข้อความ')
    if t != 'contact' and not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*' if t != 'articles' else r'article-[a-z0-9]+(-[a-z0-9]+)*\.html', d[KEY[t]]): raise ValueError('ชื่อลิงก์ไม่ถูกต้อง')

def page_of(t, d): return f'project-{d["id"]}.html' if t == 'projects' else d['f'] if t == 'articles' else None

def apply(c, photo):
    """ลงหนึ่งเรื่องในโฟลเดอร์นี้ (ยังไม่ commit) คืน False ถ้าเว็บเป็นแบบนั้นอยู่แล้ว"""
    t, d, before = c['type'], c['data'], c['before']
    guard(t, d); cur = load(t)
    if t == 'contact':
        if cur == d: return False
        if cur != before: raise ValueError('ข้อมูลติดต่อบนเว็บเปลี่ยนไปหลังจากส่งงานนี้')
        save(t, d)
        for a, b in [(before['p1'], d['p1']), (before['p2'], d['p2']), (before['email'], d['email'])]:   # เบอร์ในเนื้อบทความและอีเมลสำรองของฟอร์ม
            if a != b:
                for f in [path('articles'), path('projects'), path('jobs'), 'assets/site.js']:
                    s = open(f, encoding='utf-8').read()
                    if a in s: open(f, 'w', encoding='utf-8').write(s.replace(a, b))
        return True
    k = KEY[t]; i = next((n for n, x in enumerate(cur) if x[k] == d[k]), None)
    if i is not None and cur[i] == d: return False
    if (cur[i] if i is not None else None) != before: raise ValueError('เรื่องนี้บนเว็บเปลี่ยนไปหลังจากส่งงานนี้')
    if t == 'projects':
        for n in dict.fromkeys([p[0] for p in d['photos']] + [s[2] for s in d['steps'] if s[2]]):
            if not re.fullmatch(r'[a-z0-9][a-z0-9-]{2,40}', n): raise ValueError('ชื่อรูปไม่ถูกต้อง')
            for name in (n, n + '-card'):
                f = f'assets/img/p/{name}.jpg'
                if os.path.exists(f): continue
                b = photo(name)
                if b[:2] != b'\xff\xd8' or b[-2:] != b'\xff\xd9' or b'Exif\x00' in b[:4096] or len(b) > 1_200_000: raise ValueError('ไฟล์รูปไม่ถูกต้อง')
                open(f, 'wb').write(b)
    if i is None: cur.insert(0, d)
    else: cur[i] = d
    save(t, cur)
    p = page_of(t, d)
    if d.get('hide') and p and os.path.exists(p): os.remove(p)
    return True

def build():
    sh(sys.executable, '-I', 'src/build.py', '.'); sh(sys.executable, '-I', 'tools/audit.py', '.')

def token():
    r = urllib.request.Request(os.environ['ACTIONS_ID_TOKEN_REQUEST_URL'] + '&audience=sirabhiwat-backoffice', headers={'Authorization': 'Bearer ' + os.environ['ACTIONS_ID_TOKEN_REQUEST_TOKEN']})
    return json.load(urllib.request.urlopen(r, timeout=30))['value']
def call(base, p, data=None):
    r = urllib.request.Request(f'{base}/api/ci/{p}', None if data is None else json.dumps(data).encode(), {'Authorization': 'Bearer ' + token(), 'Content-Type': 'application/json', 'User-Agent': 'sirabhiwat-site-actions'})
    return urllib.request.urlopen(r, timeout=60).read()

def commit(msg): sh('git', 'add', '-A'); sh('git', 'commit', '-q', '-m', msg)
def fresh(): sh('git', 'fetch', '-q', 'origin', 'main'); sh('git', 'reset', '-q', '--hard', 'origin/main'); sh('git', 'clean', '-fdq')
class Moved(Exception): pass
def push():
    try: sh('git', 'push', '-q', 'origin', 'HEAD:main')
    except RuntimeError as e: raise Moved(str(e))

def publish(c, photo):
    """ลงหนึ่งเรื่องแล้วขึ้นเว็บ ถ้ามีคนอื่นขึ้นเว็บตัดหน้าพอดี เริ่มใหม่จากฉบับล่าสุด"""
    for left in (2, 1, 0):
        if not apply(c, photo): return False
        build(); commit(f'หลังบ้าน #{int(c["id"])}: ' + re.sub(r'\s+', ' ', c.get('note') or c['item'])[:120])
        try: push(); return True
        except Moved:
            fresh()
            if not left: raise RuntimeError('มีคนอื่นกำลังขึ้นเว็บพร้อมกัน กดลองใหม่อีกครั้ง')

def run(base):
    changed = False
    if absorb(): build(); commit('ย้ายบทความใหม่เข้า content/articles.json'); push(); changed = True
    for c in json.loads(call(base, 'next'))['changes']:
        try:
            changed |= publish(c, lambda n: call(base, 'photo/' + n))
            res = {'id': c['id'], 'ok': True, 'sha': sh('git', 'rev-parse', 'HEAD')}
        except Exception as e:
            fresh(); res = {'id': c['id'], 'ok': False, 'error': str(e)}
        print(res); call(base, 'result', res)
    call(base, 'sync', {'content': {t: load(t) for t in (*KEY, 'contact')}, 'sha': sh('git', 'rev-parse', 'HEAD')})
    print('changed', changed)
    if os.environ.get('GITHUB_OUTPUT'): open(os.environ['GITHUB_OUTPUT'], 'a').write(f'changed={str(changed).lower()}\n')

if __name__ == '__main__':
    if sys.argv[1:] == ['absorb']: print('moved' if absorb() else 'nothing to move')
    elif len(sys.argv) == 3 and sys.argv[1] == 'run': run(sys.argv[2].rstrip('/'))
    else: sys.exit(__doc__)
