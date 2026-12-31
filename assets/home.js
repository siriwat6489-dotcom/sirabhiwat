// หน้าแรก: เลือกบริการ พับการ์ดบนมือถือ กรองผลงานตามจังหวัด และภาพเลื่อน
{
const $=s=>[...document.querySelectorAll(s)];
// บริการ
const bs=$('.h-tb button'),ar=$('.h-tp article');
const tab=n=>{bs.forEach((x,k)=>x.setAttribute('aria-selected',k===n));ar.forEach((a,k)=>a.hidden=k!==n)};
bs.forEach((b,n)=>{b.onclick=()=>tab(n);b.onkeydown=e=>{const d={ArrowDown:1,ArrowRight:1,ArrowUp:-1,ArrowLeft:-1}[e.key];if(d){e.preventDefault();const t=(n+d+bs.length)%bs.length;bs[t].focus();tab(t)}}});
// การ์ด: คอมเปิดไว้ทั้งหมด มือถือกดเปิด
const mq=matchMedia('(max-width:860px)'),dt=$('details.h-card');
const fold=()=>dt.forEach(d=>d.open=!mq.matches);fold();mq.addEventListener('change',fold);
dt.forEach(d=>d.firstElementChild.addEventListener('click',e=>{if(!mq.matches)e.preventDefault()}));
// ผลงานตามจังหวัด
const fs=$('.h-ft button'),wl=document.querySelector('.h-wall');
const pick=n=>{let k=0;$('.h-tl').forEach(c=>{c.hidden=!!n&&c.dataset.p!==n;k+=!c.hidden});wl.className='h-wall h-k'+k;fs.forEach(b=>b.setAttribute('aria-pressed',b.dataset.f===n));$('.h-mp [data-m]').forEach(x=>x.classList.toggle('h-on',x.dataset.m===n))};
fs.forEach(b=>b.onclick=()=>pick(b.dataset.f));
$('.h-hot,.h-pin').forEach(x=>x.onclick=()=>pick(x.classList.contains('h-on')?'':x.dataset.m));
// ภาพเลื่อน
const pr=document.getElementById('hpr'),ds=$('.h-ds i'),rm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const dot=()=>ds.forEach((d,k)=>d.classList.toggle('h-on',k===Math.round(pr.scrollLeft/pr.clientWidth)));
pr.addEventListener('scroll',dot,{passive:true});dot();
$('.h-pn [data-go]').forEach(b=>b.onclick=()=>{const n=ds.length,i=(Math.round(pr.scrollLeft/pr.clientWidth)+ +b.dataset.go+n)%n;pr.scrollTo({left:i*pr.clientWidth,behavior:rm?'auto':'smooth'})});
}
