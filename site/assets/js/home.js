(function(){
const D=window.PALIR, A=window.ARROW;
/* packages */
const pks=document.getElementById('pks');
function renderPk(k){
  const g=D.pk[k];
  pks.innerHTML=g.items.map(it=>`
  <article class="pk">
    <span class="size">${it.n.split(' ')[1]}</span>
    <span class="sys">${g.name} · ${g.sys}</span>
    <h3>${it.n}</h3>
    <dl>
      <div class="pk-row"><dt>Toplotne izgube</dt><dd>${it.kw}</dd></div>
      <div class="pk-row"><dt>Način BOOST</dt><dd>${it.boost}</dd></div>
      <div class="pk-row"><dt>${k==='geo'?'Geosonda':'Sesalna in ponorna vrtina'}</dt><dd>${it.probe}</dd></div>
      <div class="pk-row"><dt>Toplotna črpalka</dt><dd>${it.hp.replace('KRONOTERM ','Kronoterm ')}</dd></div>
      <div class="pk-row"><dt>Bojler</dt><dd>200 l Hydro B</dd></div>
      ${it.shaft?'<div class="pk-row"><dt>Geotermalni jašek</dt><dd>Vključen</dd></div>':''}
      ${k==='hyd'?'<div class="pk-row"><dt>Predizmenjevalec</dt><dd>Modul PIL Etera</dd></div>':''}
    </dl>
    <a class="btn btn-blue" href="povprasevanje.html">Oddaj povpraševanje ${A}</a>
  </article>`).join('');
  if(window.gsap) gsap.from(pks.children,{y:40,opacity:0,duration:.9,ease:'expo.out',stagger:.08});
}
renderPk('geo');
const seg=document.getElementById('seg'),pill=seg.querySelector('.pill');
function movePill(b){pill.style.width=b.offsetWidth+'px';pill.style.transform=`translateX(${b.offsetLeft-6}px)`}
seg.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>{
  seg.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b));movePill(b);renderPk(b.dataset.k)}));
document.fonts.ready.then(()=>movePill(seg.querySelector('.on')));

/* references rail */
document.getElementById('rail').innerHTML=D.refs.slice(0,8).map(r=>`
  <a class="rcard" href="projekt.html?p=${r.s}">
    <div class="frame"><img src="assets/img/${r.img}" alt="${r.t}"></div>
    <p class="cat">${D.cat[r.c]}</p><h4>${r.t}</h4>
  </a>`).join('');

/* hover video on service cards */
document.querySelectorAll('.svc-card').forEach(c=>{const v=c.querySelector('video');
  if(matchMedia('(max-width:760px)').matches){v.autoplay=true;v.play().catch(()=>{});return}
  c.addEventListener('mouseenter',()=>v.play().catch(()=>{}));c.addEventListener('mouseleave',()=>v.pause())});

/* why: split words */
const why=document.getElementById('whyText');
why.innerHTML=why.innerHTML.replace(/<b>(.*?)<\/b>|([^<\s]+)/g,(m,b,w)=>b?b.split(/\s+/).map(x=>`<span class="ww hl">${x}</span>`).join(' '):`<span class="ww">${w}</span>`);

if(!window.gsap) return;
const mm=gsap.matchMedia();

function intro(){
  const h=document.getElementById('heroH');
  const ls=splitLines(h);
  const tl=gsap.timeline();
  tl.from(ls,{yPercent:110,duration:1.3,ease:'expo.out',stagger:.1})
    .from('[data-hero]',{y:30,opacity:0,duration:1,ease:'expo.out',stagger:.1},'-=.9')
    .from('#heroVid',{clipPath:'inset(18% var(--gut) 0% var(--gut) round 10px)',duration:1.4,ease:'expo.out'},'-=1')
    .from('.hdr',{opacity:0,duration:.8,ease:'power2.out',clearProps:'opacity'},'-=1.3');
  runReveals();
}

/* loader */
const ld=document.getElementById('loader');
const lt=gsap.timeline({onComplete:()=>{ld.remove()}});
lt.from('#ldrop',{scale:.4,opacity:0,rotate:-20,duration:.7,ease:'back.out(1.6)'})
  .to('#lbar',{width:'100%',duration:.9,ease:'power2.inOut'},'<')
  .to('#ldrop',{y:-30,opacity:0,duration:.45,ease:'power2.in'})
  .to(ld,{yPercent:-100,duration:.9,ease:'expo.inOut'},'-=.15')
  .add(()=>document.fonts.ready.then(intro),'-=.75');

/* hero video expands to full bleed */
gsap.to('#heroVid',{clipPath:'inset(0px 0px 0px 0px round 0px)',ease:'none',scrollTrigger:{trigger:'#heroVid',start:'top 70%',end:'top top',scrub:true}});
gsap.to('#heroVid video',{scale:1,ease:'none',scrollTrigger:{trigger:'#heroVid',start:'top bottom',end:'bottom top',scrub:true}});

/* why words light up */
const ws=why.querySelectorAll('.ww');
ScrollTrigger.create({trigger:why,start:'top 80%',end:'bottom 45%',scrub:true,onUpdate:s=>{
  const n=Math.round(s.progress*ws.length);ws.forEach((w,i)=>w.classList.toggle('lit',i<n))}});

/* drill */
const steps=gsap.utils.toArray('.dstep'),imgs=gsap.utils.toArray('.dimgs img'),bars=gsap.utils.toArray('.dprog b');
const depth=document.getElementById('depth'),dN=document.getElementById('dN');
gsap.set(steps,{autoAlpha:0,y:30});gsap.set(steps[0],{autoAlpha:1,y:0});
const MAXD=240;
const tl=gsap.timeline({defaults:{ease:'none'},scrollTrigger:{trigger:'#drillPin',start:'top top',end:'+=320%',pin:true,scrub:.6,
  onUpdate:s=>{depth.textContent=Math.round(s.progress*MAXD)+' m';const i=Math.min(3,Math.floor(s.progress*4));dN.textContent=`Korak ${i+1} od 4`}}});
const strataH=()=>document.querySelector('.strata').offsetHeight*.84-34;
tl.to('#bore',{scaleY:1,duration:4},0)
  .to('#bit',{y:()=>strataH(),duration:4},0)
  .to('#depth',{y:()=>strataH()+8,duration:4},0);
bars.forEach((b,i)=>tl.to(b,{scaleX:1,duration:1},i));tl.set({},{},4);
for(let i=1;i<4;i++){
  tl.to(steps[i-1],{autoAlpha:0,y:-30,duration:.25},i-.12)
    .to(steps[i],{autoAlpha:1,y:0,duration:.25},i+.02)
    .to(imgs[i],{opacity:1,duration:.3},i-.1)
    .fromTo(imgs[i],{scale:1.12},{scale:1,duration:.9},i-.1);
}

/* references horizontal scroll (desktop) */
mm.add('(min-width:761px)',()=>{
  const rail=document.getElementById('rail');
  const dist=()=>rail.scrollWidth-innerWidth;
  gsap.to(rail,{x:()=>-dist(),ease:'none',scrollTrigger:{trigger:'#refs',start:'top top',end:()=>'+='+dist(),pin:true,scrub:.8,invalidateOnRefresh:true}});
});
})();
