// หน้ารับสรุปคำขอราคาใน LINE: ล็อกอิน LINE > ตัวรับข้อมูลตรวจว่าเป็นเพื่อนแล้ว > บริษัทส่งสรุปเข้าแชตของลูกค้า
// รหัส k มาจากฟอร์มในหน้าติดต่อ ใช้ได้กับบัญชี LINE แรกที่เปิดเท่านั้น
(()=>{
const $=i=>document.getElementById(i),box=$('lq'),liffId=document.body.dataset.liff;
const MSG={
 sent:'ส่งสรุปเข้าแชต LINE ของคุณแล้ว เปิดแชต แล้วกดปุ่ม “ยืนยันคำขอ” หนึ่งครั้ง เจ้าหน้าที่จะเห็นข้อความของคุณและตอบกลับในแชตนั้น',
 notfriend:'เพิ่มเพื่อนบริษัทก่อน แล้วกลับมากด “2. รับสรุป”',
 expired:'ลิงก์นี้ใช้ไม่ได้แล้ว กรุณาส่งคำขอใหม่จากหน้าติดต่อ หรือโทรหาเรา',
 login:'ยืนยันบัญชี LINE ไม่สำเร็จ กรุณาลองอีกครั้ง',
 wait:'ระบบกำลังบันทึกคำขอ กรุณารอสักครู่แล้วลองอีกครั้ง',
 fail:'ส่งสรุปเข้า LINE ไม่สำเร็จ แต่เราได้รับคำขอของคุณแล้ว และจะโทรกลับตามเบอร์ที่ให้ไว้'};
const show=(s,d={})=>{$('lq-m').textContent=MSG[s]||MSG.fail;
 $('lq-add').hidden=s!=='notfriend';$('lq-chat').hidden=!(s==='sent'||s==='fail');
 $('lq-go').hidden=!['notfriend','login','wait'].includes(s);$('lq-go').textContent=s==='notfriend'?'2. รับสรุป':'ลองอีกครั้ง';
 if(d.text){$('lq-t').textContent='เลขที่คำขอ '+d.ref+'\n'+d.text;$('lq-t').hidden=false}};
if(liffId==='demo'){let d={};try{d=JSON.parse(sessionStorage.getItem('sbdemo'))||{}}catch(e){}show('sent',d);return}
// รหัสอาจอยู่ใน ?k= หรือใน ?liff.state= (LINE ใส่ให้ตอนเปิดครั้งแรก) เก็บไว้เผื่อหน้าโหลดใหม่หลังล็อกอิน
const q=new URLSearchParams(location.search);let k=q.get('k')||new URLSearchParams((q.get('liff.state')||'').replace(/^[^?]*\?/,'')).get('k')||'';
try{if(k)sessionStorage.setItem('sbk',k);else k=sessionStorage.getItem('sbk')||''}catch(e){}
if(!liffId||!/^[0-9a-f]{32}$/.test(k)){show('expired');return}
let busy=false;
const claim=async()=>{if(busy)return;busy=true;$('lq-go').disabled=true;$('lq-m').textContent='กำลังส่งสรุปเข้า LINE...';
 try{
  const idt=liff.getIDToken(),exp=(liff.getDecodedIDToken()||{}).exp||0;
  if(!idt||exp*1000<Date.now()){liff.logout();liff.login({redirectUri:location.origin+location.pathname+'?k='+k});return}
  const r=await fetch(box.dataset.api,{method:'POST',body:new URLSearchParams({form:'line',k,idt})}).then(x=>x.json());
  show(r.status||'fail',r);
 }catch(e){show('wait')}finally{busy=false;$('lq-go').disabled=false}};
$('lq-go').addEventListener('click',()=>window.liff?claim():location.reload());
const s=document.createElement('script');s.src='https://static.line-scdn.net/liff/edge/2/sdk.js';s.onerror=()=>show('login');
s.onload=()=>liff.init({liffId}).then(()=>{if(liff.isLoggedIn())claim();else liff.login({redirectUri:location.origin+location.pathname+'?k='+k})}).catch(()=>show('login'));
document.head.append(s);
})();
