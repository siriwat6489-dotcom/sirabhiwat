{
const $=id=>document.getElementById(id);
const rm=matchMedia('(prefers-reduced-motion:reduce)').matches;
// mobile menu
const bg=$('burger'),nav=$('nav');
if(bg){bg.addEventListener('click',()=>{const o=nav.classList.toggle('open');bg.setAttribute('aria-expanded',o)})}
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
if(fl){fl.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;[...fl.children].forEach(x=>x.classList.toggle('on',x===b));const f=b.dataset.f;document.querySelectorAll('#pgrid .pc').forEach(c=>c.hidden=!(f==='all'||c.dataset.cat===f))})}
// quote form
const f=$('f');
if(f){
 const q=new URLSearchParams(location.search).get('service');if(q&&[...$('t').options].some(o=>o.value===q))$('t').value=q;
 const text=()=>{const v=id=>$(id).value.trim();return `ขอใบเสนอราคา / ปรึกษาโครงการ\nชื่อ: ${v('n')}\nบริษัท: ${v('c')||'-'}\nโทร: ${v('p')}\nประเภทงาน: ${$('t').selectedOptions[0].textContent}\nจังหวัด: ${v('w')||'-'}\nรายละเอียด: ${v('d')||'-'}`};
 f.addEventListener('submit',e=>{e.preventDefault();const t=text();$('out').textContent=t;$('out').style.display='block';$('cp').hidden=false;
  location.href='mailto:sirabhiwat.group@gmail.com?subject='+encodeURIComponent('ขอใบเสนอราคา: '+$('t').selectedOptions[0].textContent)+'&body='+encodeURIComponent(t)});
 $('cp').addEventListener('click',async()=>{try{await navigator.clipboard.writeText($('out').textContent);$('cp').textContent='คัดลอกแล้ว'}catch(err){$('cp').textContent='คัดลอกไม่ได้ กรุณาเลือกข้อความด้านบนเอง'}});
}
}
