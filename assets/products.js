// หน้าสินค้า: ค้นหา และรายการขอราคา (เก็บในเครื่องของลูกค้าเท่านั้น จนกว่าจะกดส่งฟอร์ม)
(()=>{
const KEY='sbq',$=i=>document.getElementById(i),el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
let list=[];const load=()=>{try{list=JSON.parse(localStorage.getItem(KEY))||[]}catch(e){list=list||[]}};load();
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(list))}catch(e){}draw()};
// ค้นหา
const q=$('pdq');
if(q){
 q.closest('.pd-find').hidden=false;
 const norm=s=>s.toLowerCase().replace(/[๐-๙]/g,d=>'๐๑๒๓๔๕๖๗๘๙'.indexOf(d)).replace(/นิ้ว|มิลลิเมตร|มิล|มม\.?|["”″.]/g,'').replace(/×/g,'x');
 const r=$('pdr'),n=$('pdn'),cats=document.querySelector('.pd-cats'),rows=[...r.children].map(li=>{const k=norm(li.dataset.k);return[li,k,k.replace(/\s+/g,'')]});
 const run=()=>{const w=norm(q.value).split(/\s+/).filter(Boolean);let c=0;
  rows.forEach(([li,k,t])=>{const ok=w.length>0&&w.every(x=>/^\d+$/.test(x)?new RegExp('(^|[^\\d/])'+x+'(?![\\d/])').test(k):t.includes(x));li.hidden=!ok;if(ok)c++});
  r.hidden=!c;cats.hidden=w.length>0&&c>0;n.textContent=!w.length?'':c?`พบ ${c} รายการ`:'ไม่พบในรายการ ลองคำที่สั้นลง หรือโทรถามเราได้'};
 q.addEventListener('input',run);if(q.value)run();
}
// รายการขอราคา
const bar=el('div','pd-bar'),pan=el('div','pd-pan'),row=el('div','pd-row'),tog=el('button','pd-tog'),go=el('a','pill p-pri','ขอใบเสนอราคา');
bar.setAttribute('role','region');bar.setAttribute('aria-label','รายการขอราคา');tog.type='button';tog.setAttribute('aria-expanded','false');pan.hidden=true;go.href='contact?service=procurement#quote';
if(location.protocol==='file:'||/\.html$/.test(location.pathname))go.href='contact.html?service=procurement#quote';
const ln=el('a','pill p-line','ส่งทาง LINE');
const ask=()=>list.length?'สอบถามราคาสินค้า (จากเว็บไซต์)\n'+quoteList()+'\n\nชื่อ / หน่วยงาน: ':'';
lineBtn(ln,ask);
document.querySelectorAll('a[href^="https://lin.ee/"]').forEach(a=>lineBtn(a,ask,true));
row.append(tog,ln,go);bar.append(pan,row);document.body.append(bar);
tog.addEventListener('click',()=>{pan.hidden=!pan.hidden;tog.setAttribute('aria-expanded',!pan.hidden);draw()});
const same=(o,id,s)=>o.id===id&&o.s===s;
function draw(){
 document.querySelectorAll('.pd-chip').forEach(b=>{const on=list.some(o=>same(o,b.closest('.pd-card').dataset.id,b.dataset.s));b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)});
 bar.hidden=!list.length;document.body.classList.toggle('pd-on',!!list.length);
 if(!list.length){pan.hidden=true;tog.setAttribute('aria-expanded',false)}
 tog.textContent=`เลือกแล้ว ${list.length} รายการ ${pan.hidden?'▴':'▾'}`;
 pan.replaceChildren(...list.map((o,i)=>{const d=el('div','pd-li'),t=el('span','',o.n+(o.s?' '+o.s:'')),p=el('input'),x=el('button','','ลบ');
  p.value=o.q||'';p.placeholder='จำนวน';p.maxLength=60;p.setAttribute('aria-label','จำนวน '+t.textContent);p.addEventListener('input',()=>{o.q=p.value;try{localStorage.setItem(KEY,JSON.stringify(list))}catch(e){}});
  x.type='button';x.setAttribute('aria-label','ลบ '+t.textContent);x.addEventListener('click',()=>{list.splice(i,1);save();(pan.querySelector('button')||tog).focus()});d.append(t,p,x);return d}));
}
document.addEventListener('click',e=>{const b=e.target.closest('.pd-chip');if(!b)return;const c=b.closest('.pd-card').dataset,i=list.findIndex(o=>same(o,c.id,b.dataset.s));if(i<0)list.push({id:c.id,n:c.n,s:b.dataset.s,q:''});else list.splice(i,1);save()});
go.addEventListener('click',()=>goForm('procurement',''));
const again=()=>{load();draw()};addEventListener('storage',again);addEventListener('pageshow',e=>{if(e.persisted)again()});
draw();
})();
