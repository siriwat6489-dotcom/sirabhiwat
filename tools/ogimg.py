"""สร้างรูปตัวอย่างตอนแชร์ลิงก์ (1200x630) จากรูปผลงานที่หน้าเว็บใช้
ใช้: python3 tools/ogimg.py 1161 work-khlongngae ...   (ต้องมี Pillow)
รูปที่ยังไม่ได้สร้าง build.py จะใช้รูปต้นฉบับแทนให้เอง
FOCUS = จุดกึ่งกลางแนวตั้งของส่วนที่ต้องการให้เห็น (0 = บนสุด, 1 = ล่างสุด)"""
import os,sys
from PIL import Image,ImageOps
FOCUS={'1161':.45,'0421':.62,'1461':.55,'1695':.62,'1546':.6,'0055':.6,'1516':.58,'0409':.35,'0560':.62,'1366':.5,'1473':.6,'work-khlongngae':.62,'work-sungaikolok':.3}
IMG=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets','img')
os.makedirs(os.path.join(IMG,'og'),exist_ok=True)
for n in sys.argv[1:] or FOCUS:
    src=os.path.join(IMG,'' if n.startswith('work-') else 'p',n+'.jpg')
    im=ImageOps.exif_transpose(Image.open(src)).convert('RGB')
    w,h=im.size; ch=min(h,round(w*630/1200)); y=min(max(round(h*FOCUS.get(n,.5)-ch/2),0),h-ch)
    im.crop((0,y,w,y+ch)).resize((1200,630),Image.LANCZOS).save(os.path.join(IMG,'og',n+'.jpg'),quality=80,progressive=True)
    print(n)
