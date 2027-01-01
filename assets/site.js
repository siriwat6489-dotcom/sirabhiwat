// remember where the visitor came from (utm or referrer), sent with the form in the 'page' field
(()=>{try{if(sessionStorage.getItem('src'))return;const q=new URLSearchParams(location.search);let r=['utm_source','utm_medium','utm_campaign'].map(k=>q.get(k)).filter(Boolean).join('/');if(!r&&document.referrer){const h=new URL(document.referrer).hostname;if(h!==location.hostname)r=h}sessionStorage.setItem('src',(r||'direct').slice(0,80))}catch(e){}})();
const srcTag=()=>{try{return ' | มาจาก: '+(sessionStorage.getItem('src')||'direct')}catch(e){return ''}};
// ส่งรายการเข้า LINE บริษัท: เปิดกล่องที่คัดลอกรายการให้ก่อน แล้วค่อยกดเปิดแชต
// LINE อาจไม่พิมพ์ข้อความให้ (ยังไม่เป็นเพื่อน, เปิดจากในแอปอื่น) ลูกค้าจึงต้องวางเองได้เสมอ
// LINE บนคอมไม่รองรับลิงก์เปิดแชตพร้อมข้อความ: https://developers.line.biz/en/docs/messaging-api/using-line-url-scheme
// plain=true คือปุ่มแอดไลน์ทั่วไป: มีรายการค้างอยู่ให้เปิดกล่อง ไม่มีก็พาไปเพิ่มเพื่อนตามเดิม
window.quoteList=()=>{try{return (JSON.parse(localStorage.getItem('sbq'))||[]).map((o,i)=>`${i+1}. ${o.n}${o.s?' '+o.s:''}${o.q?' จำนวน '+o.q:''}`).join('\n')}catch(e){return ''}};
// จำประเภทงานและช่องทางที่เลือกไว้ ให้ฟอร์มในหน้าติดต่อหยิบไปใช้ครั้งเดียว
window.goForm=(service,via)=>{try{sessionStorage.setItem('sbgo',JSON.stringify({service,via}))}catch(e){}};
document.addEventListener('click',e=>{const a=e.target.closest('a[data-via]');if(a)goForm('',a.dataset.via)});
window.lineBtn=(a,get,plain)=>{const b=document.body.dataset;
 if(!plain){a.href='#';a.setAttribute('role','button');a.removeAttribute('target')}
 a.addEventListener('click',e=>{const t=get();if(!t){if(!plain)e.preventDefault();return}
  e.preventDefault();
  // เปิดทาง LINE แบบอัตโนมัติแล้ว (มี LIFF ID): พาไปกรอกฟอร์ม เลือก LINE ให้ ไม่ต้องคัดลอกวาง
  if(b.liff){if(window.quoteVia)window.quoteVia('line');else{goForm('procurement','line');location.href=(/\.html$/.test(location.pathname)||location.protocol==='file:'?'contact.html':'contact')+'#quote'}return}
  const phone=/Android|iPhone|iPad|iPod/i.test(navigator.userAgent)||(navigator.maxTouchPoints>1&&/Macintosh/.test(navigator.userAgent));
  const copy=()=>{try{return navigator.clipboard.writeText(t)}catch(x){return Promise.reject(x)}};
  const el=(n,x,c)=>{const y=document.createElement(n);if(x)y.textContent=x;if(c)y.className=c;return y};
  const link=(x,h,c)=>{const y=el('a',x,c);y.href=h;y.rel='noopener';return y};
  const d=el('dialog','','ln-box'),ta=el('textarea'),ok=el('p','กำลังคัดลอกข้อความ...','ln-ok'),ol=el('ol'),row=el('div','','ln-row'),cp=el('button','คัดลอกอีกครั้ง','pill p-ghost'),cl=el('button','ปิด','pill p-ghost');
  const done=()=>{ok.textContent='คัดลอกรายการให้แล้ว'},fail=()=>{ok.textContent='คัดลอกอัตโนมัติไม่ได้ กรุณาเลือกข้อความด้านล่างแล้วคัดลอก';ta.focus();ta.select()};
  ta.value=t;ta.readOnly=true;ta.rows=5;ta.setAttribute('aria-label','ข้อความที่จะส่งทาง LINE');
  d.append(el('h3','ส่งรายการทาง LINE'),ok);
  if(phone){
   let q=encodeURIComponent(t);if(q.length>5000)q=encodeURIComponent('ขอราคาตามรายการ (วางข้อความที่คัดลอกไว้ต่อจากนี้)');
   const main=el('div','','ln-main'),chat=link('2. เปิดแชตบริษัท','https://line.me/R/oaMessage/'+encodeURIComponent(b.line)+'/?'+q,'pill p-line');
   chat.addEventListener('click',()=>{copy().catch(()=>{})});
   main.append(link('1. เพิ่มเพื่อน',b.lineAdd,'pill p-ghost'),chat);
   ol.append(el('li','ยังไม่เป็นเพื่อน กด “เพิ่มเพื่อน” แล้วกลับมาที่หน้านี้'),el('li','กด “เปิดแชตบริษัท” แล้วกดส่ง'),el('li','ถ้าช่องพิมพ์ว่าง ให้แตะค้างที่ช่องพิมพ์ แล้วกด “วาง”'));
   d.append(main,ol,ta);
  }else{
   if(b.lineQr){const img=el('img');img.src=b.lineQr;img.alt='QR เพิ่มเพื่อน LINE บริษัท';img.width=img.height=180;d.append(img)}
   ol.append(el('li','สแกน QR ด้วยมือถือ เพื่อเพิ่มเพื่อน LINE บริษัท (ถ้าเป็นเพื่อนแล้ว ข้ามได้)'),el('li','เปิดแชตบริษัทใน LINE บนคอม วางข้อความ (Ctrl+V) แล้วกดส่ง'));
   d.append(ol,ta);
  }
  cp.type=cl.type='button';row.append(cl,cp);cp.onclick=()=>copy().then(done,fail);cl.onclick=()=>d.close();d.addEventListener('close',()=>d.remove());
  d.append(row);document.body.append(d);d.showModal();d.scrollTop=0;copy().then(done,fail);
 })};
{
const $=id=>document.getElementById(id);
const post=(u,d)=>fetch(u,{method:'POST',mode:'no-cors',body:new URLSearchParams(d)});
const rm=matchMedia('(prefers-reduced-motion:reduce)').matches;
// mobile menu
const bg=$('burger'),nav=$('nav');
if(bg){bg.addEventListener('click',()=>{const o=nav.classList.toggle('open');bg.setAttribute('aria-expanded',o);document.documentElement.classList.toggle('navopen',o)})}
document.querySelectorAll('.dd .car').forEach(c=>{const d=c.parentElement;if(c.getAttribute('aria-expanded')==='true')d.classList.add('open');c.addEventListener('click',()=>{const o=d.classList.toggle('open');c.setAttribute('aria-expanded',o)})});
// hero slider
const sl=$('slides');
if(sl){
 const n=sl.children.length,dots=[...$('dots').children];
 const cur=()=>Math.round(sl.scrollLeft/sl.clientWidth);
 const go=i=>{i=(i+n)%n;sl.scrollTo({left:i*sl.clientWidth,behavior:rm?'auto':'smooth'})};
 const mark=()=>dots.forEach((d,i)=>d.classList.toggle('on',i===cur()));
 sl.addEventListener('scroll',()=>requestAnimationFrame(mark));mark();
 $('prev').addEventListener('click',()=>go(cur()-1));$('next').addEventListener('click',()=>go(cur()+1));
 dots.forEach((d,i)=>d.addEventListener('click',()=>go(i)));
 document.addEventListener('keydown',e=>{if(e.target.closest('input,textarea,select'))return;const r=sl.getBoundingClientRect();if(r.bottom<0||r.top>innerHeight)return;if(e.key==='ArrowLeft')go(cur()-1);if(e.key==='ArrowRight')go(cur()+1)});
 let paused=false;sl.addEventListener('pointerenter',()=>paused=true);sl.addEventListener('pointerleave',()=>paused=false);
 if(!rm){const timer=setInterval(()=>{if(!paused&&!document.hidden)go(cur()+1)},6000)}
}
// portfolio filter
const fl=$('filters');
if(fl){fl.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;[...fl.children].forEach(x=>{x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',x===b)});const f=b.dataset.f;document.querySelectorAll('#pgrid .pc').forEach(c=>c.hidden=!(f==='all'||c.dataset.cat===f))})}
// quote form, 3 steps
const f=$('f');
if(f){
 f.classList.add('js');
 const steps=[...f.querySelectorAll('.step')],prog=[...f.querySelectorAll('.prog span')];let k=0;
 const show=(i,move)=>{k=i;steps.forEach((s,j)=>s.hidden=j!==i);prog.forEach((p,j)=>p.classList.toggle('on',j<=i));if(move){f.scrollIntoView({block:'start',behavior:rm?'auto':'smooth'});const x=steps[i].querySelector('input,select,textarea');if(x)x.focus({preventScroll:true})}};
 const q=new URLSearchParams(location.search),go=(()=>{try{const g=JSON.parse(sessionStorage.getItem('sbgo'));sessionStorage.removeItem('sbgo');return g||{}}catch(e){return {}}})(),sv=q.get('service')||go.service,liff=document.body.dataset.liff;
 if(sv){const r=[...f.querySelectorAll('input[name=t]')].find(o=>o.value===sv);if(r)r.checked=true}
 const typ=()=>{const r=f.querySelector('input[name=t]:checked');return r?r.closest('label').textContent.trim():''};
 const ok=i=>{if(i===0){const v=!!typ();$('e1').hidden=v;return v}if(i===2){const cs=f.querySelector('input[name=consent]'),m=[];
  if(!$('n').value.trim())m.push('ชื่อผู้ติดต่อ');if($('p').value.replace(/\D/g,'').length<9)m.push('เบอร์โทร');
  if(via()==='doc'){if(!$('c').value.trim())m.push('ชื่อหน่วยงานหรือบริษัท');if(!$('em').value.trim()||!$('em').checkValidity())m.push('อีเมลที่ถูกต้อง')}
  if(cs&&!cs.checked)m.push('การยินยอมให้เก็บข้อมูล');
  $('e3').textContent=m.length?'กรุณากรอก: '+m.join(', '):'';$('e3').hidden=!m.length;return !m.length}return true};
 // ช่องทางตอบกลับ: LINE (มีเมื่อตั้ง LIFF ID แล้ว), เอกสารทางอีเมล, โทรกลับ
 const via=()=>f.querySelector('input[name=via]:checked').value;
 const setVia=v=>{if(v==='line'&&!liff)v='call';if(v)f.querySelector(`input[name=via][value=${v}]`).checked=true;v=via();$('docf').hidden=v!=='doc';$('tm-l').hidden=v!=='call';$('c-opt').hidden=v==='doc';$('ln-note').hidden=v!=='line';$('sb').textContent=v==='line'?'ส่ง แล้วรับสรุปใน LINE':'ส่งข้อมูล';$('e3').hidden=true};
 if(liff){$('via-line').hidden=false;$('ln-alt').hidden=$('ln-again').hidden=true;window.quoteVia=v=>{setVia(v);show(ok(0)?2:0,true)}}
 f.addEventListener('change',e=>{if(e.target.name==='via')setVia()});
 setVia(q.get('via')||go.via||(liff&&/Android|iPhone|iPad/i.test(navigator.userAgent)?'line':'call'));
 f.addEventListener('click',e=>{if(e.target.closest('[data-next]')){if(ok(k))show(k+1,true)}else if(e.target.closest('[data-back]'))show(k-1,true)});
 f.addEventListener('change',e=>{if(e.target.name==='t')$('e1').hidden=true});
 const text=()=>{const v=id=>$(id).value.trim(),need=f.querySelector('input[name=need]:checked');return `${need?need.value:'ติดต่อ'}\nประเภทงาน: ${typ()}\nจังหวัด: ${v('w')}\nรายละเอียด: ${v('d')||'-'}\nขนาดงาน: ${v('z')||'-'}\n\nชื่อ: ${v('n')}\nโทร: ${v('p')}\nบริษัท/หน่วยงาน: ${v('c')||'-'}\n`+(via()==='doc'?`ตอบกลับทางอีเมล: ${v('em')}\nต้องใช้ภายใน: ${v('du')||'-'}\nระบุในใบเสนอราคา: ${v('bt')||'-'}`:via()==='line'?'ตอบกลับทาง: LINE':`สะดวกให้โทรกลับ: ${v('tm')}`)};
 f.addEventListener('submit',e=>{e.preventDefault();if(!ok(0)){show(0,true);return}if(!ok(2)){show(2,true);return}
  const t=text();steps.forEach(s=>s.hidden=true);f.querySelector('.prog').hidden=true;
  const need=f.querySelector('input[name=need]:checked');
  const mail=()=>{$('out').textContent=t;$('done').hidden=false;$('done').focus();location.href='mailto:sirabhiwat.group@gmail.com?subject='+encodeURIComponent((need?need.value:'ติดต่อ')+': '+typ())+'&body='+encodeURIComponent(t)};
  const ch=via(),rnd=n=>[...crypto.getRandomValues(new Uint8Array(n))],dt=new Date(),p2=n=>String(n).padStart(2,'0');
  const ref='Q'+p2((dt.getFullYear()+543)%100)+p2(dt.getMonth()+1)+p2(dt.getDate())+'-'+rnd(4).map(x=>'23456789ABCDEFGHJKLMNPQRSTUVWXYZ'[x%32]).join(''),key=rnd(16).map(x=>x.toString(16).padStart(2,'0')).join('');
  const sent=()=>{$('rf').textContent=ref;$('sent').querySelectorAll('[data-s]').forEach(x=>x.hidden=x.dataset.s!==ch);
   if(ch==='line'){$('st').textContent='บันทึกคำขอแล้ว';$('lg').href=liff==='demo'?'line-quote.html':'https://liff.line.me/'+liff+'?k='+key;if(liff==='demo')try{sessionStorage.setItem('sbdemo',JSON.stringify({ref,text:t}))}catch(x){}}
   if(ch==='doc'){$('emo').textContent=$('em').value.trim();$('ml').href+='?subject='+encodeURIComponent(`[${ref}] ขอใบเสนอราคา ${$('c').value.trim()}`)+'&body='+encodeURIComponent(`อ้างถึงคำขอเลขที่ ${ref}\n\nแนบ TOR / แบบ / BOQ\n`)}
   $('sent').hidden=false;$('sent').focus()};
  if(f.dataset.demo!==undefined){sent();return}
  if(f.dataset.api){const v=id=>$(id).value.trim(),hp=f.querySelector('input[name=website]');
   post(f.dataset.api,{form:'quote',need:need?need.value:'',type:typ(),province:v('w'),detail:v('d'),size:v('z'),name:v('n'),phone:v('p'),org:v('c'),time:ch==='call'?v('tm'):'',via:ch,ref,k:ch==='line'?key:'',email:ch==='doc'?v('em'):'',due:ch==='doc'?v('du'):'',billto:ch==='doc'?v('bt'):'',consent:'ยินยอม',page:location.pathname+srcTag(),website:hp?hp.value:''}).then(sent).catch(mail);return}
  mail()});
 $('cp').addEventListener('click',async()=>{try{await navigator.clipboard.writeText($('out').textContent);$('cp').textContent='คัดลอกแล้ว'}catch(err){$('cp').textContent='คัดลอกไม่ได้ กรุณาเลือกข้อความด้านบนเอง'}});
 show(0,false);
 // ปุ่มส่งทาง LINE ในฟอร์มขอราคา: ต้องเลือกประเภทงานก่อน ชื่อกับเบอร์ไม่บังคับ เพราะแชตบอกตัวตนอยู่แล้ว
 f.querySelectorAll('.ln-send').forEach(a=>lineBtn(a,()=>{if(!ok(0)){show(0,true);return ''}return text().split('\n').filter(x=>!/: -?$/.test(x)).join('\n')}));
 // รายการขอราคาจากหน้าสินค้า (assets/products.js): เติมลงช่องรายละเอียดให้ ลูกค้าแก้ได้ก่อนส่ง
 if(sv==='procurement'){
  let l=[];try{l=JSON.parse(localStorage.getItem('sbq'))||[]}catch(e){}
  const d=$('d');
  if(l.length&&!d.value.trim()){
   d.value='ขอราคาสินค้า\n'+quoteList();d.rows=Math.min(12,l.length+2);
   const n=[...f.querySelectorAll('input[name=need]')].find(o=>o.value==='ขอใบเสนอราคา');if(n)n.checked=true;
   const p=document.createElement('p');p.className='pd-note';p.textContent=`แนบรายการสินค้า ${l.length} รายการแล้ว ดูหรือแก้ได้ในช่องด้านล่าง`;f.prepend(p);show(1,false);
   const msg=()=>text().split('\n').filter(x=>!/: -?$/.test(x)).join('\n');
   document.querySelectorAll('a[href^="https://lin.ee/"]:not(.ln-send)').forEach(a=>lineBtn(a,()=>quoteList()?msg():'',true));
   new MutationObserver(()=>{if(!$('sent').hidden){p.remove();try{localStorage.removeItem('sbq')}catch(e){}}}).observe($('sent'),{attributes:true,attributeFilter:['hidden']});
  }
 }
}
// apply form
const ap=$('ap');
if(ap&&ap.dataset.api){ap.addEventListener('submit',e=>{e.preventDefault();if(!ap.reportValidity())return;
 const d=Object.fromEntries(new FormData(ap));d.form='apply';d.page=location.pathname+srcTag();const b=ap.querySelector('button[type=submit]');b.disabled=true;b.textContent='กำลังส่ง...';
 post(ap.dataset.api,d).then(()=>{[...ap.children].forEach(c=>{if(c.id!=='apsent')c.hidden=true});$('apsent').hidden=false;$('apsent').focus()}).catch(()=>{b.disabled=false;b.textContent='ส่งใบสมัคร';ap.removeAttribute('data-api');ap.submit()})})}
// mobile menu: close after choosing a link
if(nav){nav.addEventListener('click',e=>{if(e.target.closest('a')&&nav.classList.contains('open')){nav.classList.remove('open');bg.setAttribute('aria-expanded','false');document.documentElement.classList.remove('navopen')}})}
}
// back-to-top button: show only after scrolling down
{const t=document.querySelector('.totop');if(t){const u=()=>t.classList.toggle('hide',scrollY<500);addEventListener('scroll',u,{passive:true});u()}}

// phone: fold long lists under their heading (content stays in the page for Google and AI)
document.querySelectorAll('.secs .sec,.symc .sg,.ccols .ccol').forEach(el=>{
 const items=el.querySelectorAll(':scope>ul>li,:scope>a');if(items.length<2)return;
 el.classList.add('fold');const b=document.createElement('button');b.type='button';b.className='ftog';
 const lab=o=>b.firstChild.textContent=o?'ซ่อน':(el.matches('.sg')?`ดูอาการ (${items.length})`:`ดูรายการ (${items.length})`);
 b.append(document.createTextNode(''));lab(false);b.setAttribute('aria-expanded','false');
 const ul=el.querySelector(':scope>ul');(ul||items[items.length-1]).after(b);
 b.addEventListener('click',()=>{const o=el.classList.toggle('open');b.setAttribute('aria-expanded',o);lab(o)});
});

// phone: footer link lists fold too
if(matchMedia('(max-width:760px)').matches){
 document.querySelectorAll('footer .fgrid>div:nth-child(2),footer .fgrid>div:nth-child(3)').forEach(el=>{
  const ul=el.querySelector('ul');el.classList.add('fold');
  const b=document.createElement('button');b.type='button';b.className='ftog';b.textContent=`ดูรายการ (${ul.children.length})`;b.setAttribute('aria-expanded','false');
  ul.before(b);b.addEventListener('click',()=>b.setAttribute('aria-expanded',el.classList.toggle('open')));
 });
 // phone home: secondary sections open from their heading (content stays in the page)
 document.querySelectorAll('.pg-index .mf').forEach(sec=>{
  const h=sec.querySelector('h2');if(!h)return;
  const b=document.createElement('button');b.type='button';b.className='mfh';b.setAttribute('aria-expanded','false');
  const t=document.createElement('span');t.append(...h.childNodes);b.append(t);h.append(b);sec.classList.add('rdy');
  b.addEventListener('click',()=>b.setAttribute('aria-expanded',sec.classList.toggle('open')));
 });
}
