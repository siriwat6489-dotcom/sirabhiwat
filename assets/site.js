// remember where the visitor came from (utm or referrer), sent with the form in the 'page' field
(()=>{try{if(sessionStorage.getItem('src'))return;const q=new URLSearchParams(location.search);let r=['utm_source','utm_medium','utm_campaign'].map(k=>q.get(k)).filter(Boolean).join('/');if(!r&&document.referrer){const h=new URL(document.referrer).hostname;if(h!==location.hostname)r=h}sessionStorage.setItem('src',(r||'direct').slice(0,80))}catch(e){}})();
const srcTag=()=>{try{return ' | มาจาก: '+(sessionStorage.getItem('src')||'direct')}catch(e){return ''}};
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
 const q=new URLSearchParams(location.search),sv=q.get('service');
 if(sv){const r=[...f.querySelectorAll('input[name=t]')].find(o=>o.value===sv);if(r)r.checked=true}
 const typ=()=>{const r=f.querySelector('input[name=t]:checked');return r?r.closest('label').textContent.trim():''};
 const ok=i=>{if(i===0){const v=!!typ();$('e1').hidden=v;return v}if(i===2){const cs=f.querySelector('input[name=consent]');const v=!!($('n').value.trim()&&$('p').value.trim()&&(!cs||cs.checked));$('e3').hidden=v;return v}return true};
 f.addEventListener('click',e=>{if(e.target.closest('[data-next]')){if(ok(k))show(k+1,true)}else if(e.target.closest('[data-back]'))show(k-1,true)});
 f.addEventListener('change',e=>{if(e.target.name==='t')$('e1').hidden=true});
 const text=()=>{const v=id=>$(id).value.trim(),need=f.querySelector('input[name=need]:checked');return `${need?need.value:'ติดต่อ'}\nประเภทงาน: ${typ()}\nจังหวัด: ${v('w')}\nรายละเอียด: ${v('d')||'-'}\nขนาดงาน: ${v('z')||'-'}\n\nชื่อ: ${v('n')}\nโทร: ${v('p')}\nบริษัท/หน่วยงาน: ${v('c')||'-'}\nสะดวกให้โทรกลับ: ${v('tm')}`};
 f.addEventListener('submit',e=>{e.preventDefault();if(!ok(0)){show(0,true);return}if(!ok(2)){show(2,true);return}
  const t=text();steps.forEach(s=>s.hidden=true);f.querySelector('.prog').hidden=true;
  const need=f.querySelector('input[name=need]:checked');
  const mail=()=>{$('out').textContent=t;$('done').hidden=false;$('done').focus();location.href='mailto:sirabhiwat.group@gmail.com?subject='+encodeURIComponent((need?need.value:'ติดต่อ')+': '+typ())+'&body='+encodeURIComponent(t)};
  if(f.dataset.api){const v=id=>$(id).value.trim(),hp=f.querySelector('input[name=website]');
   post(f.dataset.api,{form:'quote',need:need?need.value:'',type:typ(),province:v('w'),detail:v('d'),size:v('z'),name:v('n'),phone:v('p'),org:v('c'),time:v('tm'),consent:'ยินยอม',page:location.pathname+srcTag(),website:hp?hp.value:''}).then(()=>{$('sent').hidden=false;$('sent').focus()}).catch(mail);return}
  mail()});
 $('cp').addEventListener('click',async()=>{try{await navigator.clipboard.writeText($('out').textContent);$('cp').textContent='คัดลอกแล้ว'}catch(err){$('cp').textContent='คัดลอกไม่ได้ กรุณาเลือกข้อความด้านบนเอง'}});
 show(0,false);
 // รายการขอราคาจากหน้าสินค้า (assets/products.js): เติมลงช่องรายละเอียดให้ ลูกค้าแก้ได้ก่อนส่ง
 if(sv==='procurement'){
  let l=[];try{l=JSON.parse(localStorage.getItem('sbq'))||[]}catch(e){}
  const d=$('d');
  if(l.length&&!d.value.trim()){
   d.value='ขอราคาสินค้า\n'+l.map((o,i)=>`${i+1}. ${o.n}${o.s?' '+o.s:''}${o.q?' จำนวน '+o.q:''}`).join('\n');d.rows=Math.min(12,l.length+2);
   const n=[...f.querySelectorAll('input[name=need]')].find(o=>o.value==='ขอใบเสนอราคา');if(n)n.checked=true;
   const p=document.createElement('p');p.className='pd-note';p.textContent=`แนบรายการสินค้า ${l.length} รายการแล้ว ดูหรือแก้ได้ในช่องด้านล่าง`;f.prepend(p);show(1,false);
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
