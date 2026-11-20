/* Vrtine Palir — shared chrome + motion */
(function(){
const arrow='<svg viewBox="0 0 18 18" fill="none"><path d="M2 9h13M10 4l5 5-5 5" stroke="currentColor" stroke-width="1.8"/></svg>';
window.ARROW=arrow;
const page=document.body.dataset.page||'';
const on=p=>page===p?'class="on"':'';

const header=`
<header class="hdr" id="hdr">
  <a href="index.html" class="logo" aria-label="Vrtine Palir, domov"><img src="assets/img/vrtine-palir-logo.svg" alt="Vrtine Palir"></a>
  <nav class="nav">
    <button id="megaBtn" aria-expanded="false">Storitve <svg viewBox="0 0 12 8" fill="none"><path d="M1 1.5l5 5 5-5" stroke="currentColor" stroke-width="1.6"/></svg></button>
    <a href="paketi.html" ${on('paketi')}>Paketi</a>
    <a href="reference.html" ${on('reference')}>Reference</a>
    <a href="o-nas.html" ${on('o-nas')}>O nas</a>
    <a href="galerija.html" ${on('galerija')}>Galerija</a>
    <a href="pogosta-vprasanja.html" ${on('faq')}>Vprašanja</a>
  </nav>
  <div class="hdr-r">
    <a class="hdr-tel" href="tel:+38631383668">031 383 668</a>
    <a class="btn btn-blue" href="povprasevanje.html">Pošlji povpraševanje ${arrow}</a>
    <button class="burger" id="burger" aria-label="Meni"><span></span><span></span></button>
  </div>
</header>
<div class="mega" id="mega">
  <a class="mega-card" href="vrtine-za-vodo.html"><img src="assets/img/Vrtanje-vrtin-3.webp" alt=""><div><h4>Vrtine za vodo</h4><p>Pitna voda, namakanje, kmetijstvo, ponikanje</p></div></a>
  <a class="mega-card" href="vrtine-za-ogrevanje.html"><img src="assets/img/Izvedba-vrtanja-in-vgradnja-dveh-geosond.webp" alt=""><div><h4>Vrtine za ogrevanje</h4><p>Geosonde in sistemi voda-voda</p></div></a>
  <div class="mega-list">
    <h5>Vrtine za vodo</h5>
    <a href="vrtine-za-vodo.html#pitna">Pitna voda</a><a href="vrtine-za-vodo.html#namakanje">Namakanje</a>
    <a href="vrtine-za-vodo.html#kmetijstvo">Kmetijstvo</a><a href="vrtine-za-vodo.html#ponikanje">Ponikanje</a>
    <a href="vrtine-za-vodo.html#tehnoloska">Tehnološka voda</a><a href="vrtine-za-vodo.html#strukturne">Strukturne vrtine</a>
    <h5 style="margin-top:22px">Vrtine za ogrevanje</h5>
    <a href="vrtine-za-ogrevanje.html#sistemi">Zemlja-voda</a><a href="vrtine-za-ogrevanje.html#sistemi">Voda-voda</a>
    <a href="paketi.html">Paketi na ključ</a><a href="povprasevanje.html">Svetujemo vam</a>
  </div>
</div>
<div class="scrim" id="scrim"></div>
<nav class="mnav" id="mnav">
  <a href="vrtine-za-vodo.html">Vrtine za vodo</a>
  <a href="vrtine-za-ogrevanje.html">Vrtine za ogrevanje</a>
  <a href="paketi.html">Paketi</a>
  <a href="reference.html">Reference</a>
  <a href="o-nas.html">O nas</a>
  <a href="galerija.html">Galerija</a>
  <a href="pogosta-vprasanja.html">Pogosta vprašanja</a>
  <a class="btn btn-blue" href="povprasevanje.html">Pošlji povpraševanje ${arrow}</a>
</nav>`;

const footer=`
<footer class="ftr">
  <div class="ftr-cta">
    <h2 class="d2">Začnimo z ogledom vašega terena.</h2>
    <div style="display:flex;gap:14px;flex-wrap:wrap">
      <a class="btn btn-blue" href="povprasevanje.html">Pošlji povpraševanje ${arrow}</a>
      <a class="btn btn-white" href="tel:+38631383668">031 383 668</a>
    </div>
  </div>
  <div class="ftr-grid">
    <div>
      <a class="ftr-logo" href="index.html"><img src="assets/img/vrtine-palir-logo.svg" alt="Vrtine Palir"></a>
      <p style="margin-top:26px">Vrtine Palir d.o.o.<br>Zgornje Grušovlje 12<br>3311 Šempeter v Savinjski dolini</p>
    </div>
    <div><h6>Storitve</h6><a href="vrtine-za-vodo.html">Vrtine za vodo</a><a href="vrtine-za-ogrevanje.html">Vrtine za ogrevanje</a><a href="paketi.html">Paketi</a><a href="reference.html">Reference</a></div>
    <div><h6>Info</h6><a href="o-nas.html">O nas</a><a href="galerija.html">Galerija</a><a href="pogosta-vprasanja.html">Pogosta vprašanja</a><a href="https://www.ekosklad.si" target="_blank" rel="noopener">Eko sklad</a></div>
    <div><h6>Kontakt</h6><a href="tel:+38631383668">031 383 668</a><a href="mailto:info@vrtine-palir.si">info@vrtine-palir.si</a><p>pon do pet<br>07.00 do 15.00</p></div>
    <div><h6>Prijava na e-novice</h6><p>Bodite na tekočem z našimi novicami.</p>
      <form class="news" onsubmit="event.preventDefault();this.querySelector('button').textContent='Hvala';"><input type="email" placeholder="Vaš e-naslov" required><button>Prijava</button></form></div>
  </div>
  <div class="ftr-big">Voda je energija</div>
  <div class="ftr-bot"><span>© Vrtine Palir 2026</span><span><a href="#">Politika zasebnosti</a></span></div>
</footer>`;

if('scrollRestoration' in history){history.scrollRestoration='manual'}
if(!location.hash) scrollTo(0,0);
document.body.insertAdjacentHTML('afterbegin',header);
document.body.insertAdjacentHTML('beforeend',footer);

/* mega */
const megaBtn=document.getElementById('megaBtn'),mega=document.getElementById('mega'),scrim=document.getElementById('scrim');
const setMega=o=>{mega.classList.toggle('open',o);scrim.classList.toggle('on',o);megaBtn.classList.toggle('open',o);megaBtn.setAttribute('aria-expanded',o)};
megaBtn.addEventListener('click',()=>setMega(!mega.classList.contains('open')));
scrim.addEventListener('click',()=>setMega(false));
document.addEventListener('keydown',e=>{if(e.key==='Escape')setMega(false)});
document.getElementById('burger').addEventListener('click',()=>document.body.classList.toggle('menu-open'));

/* smooth scroll */
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
let lenis=null;
if(window.Lenis&&!reduce){
  lenis=new Lenis({lerp:.1,smoothWheel:true});
  window.lenis=lenis;
  if(window.gsap){lenis.on('scroll',ScrollTrigger.update);gsap.ticker.add(t=>lenis.raf(t*1000));gsap.ticker.lagSmoothing(0)}
  else{const r=t=>{lenis.raf(t);requestAnimationFrame(r)};requestAnimationFrame(r)}
}

/* header hide on scroll */
const hdr=document.getElementById('hdr');let lastY=0;
addEventListener('scroll',()=>{const y=scrollY;hdr.classList.toggle('scrolled',y>10);
  if(!mega.classList.contains('open')&&!document.body.classList.contains('menu-open'))hdr.classList.toggle('hide',y>lastY&&y>300);lastY=y},{passive:true});

if(!window.gsap){document.documentElement.classList.add('no-js');return}
gsap.registerPlugin(ScrollTrigger);

/* split headings into line masks */
window.splitLines=function(el){
  const parts=[];
  el.childNodes.forEach(n=>{
    if(n.nodeType===3){n.textContent.split(/\s+/).filter(Boolean).forEach(w=>parts.push(w))}
    else if(n.nodeName==='BR'){parts.push('<br>')}
    else if(n.nodeType===1){n.textContent.split(/\s+/).filter(Boolean).forEach(w=>parts.push(`<span class="${n.className}">${w}</span>`))}
  });
  el.innerHTML=parts.map(w=>w==='<br>'?'<br>':`<span class="w" style="display:inline-block">${w}</span>`).join(' ');
  const ws=[...el.querySelectorAll('.w')];const lines=[];let top=null;
  ws.forEach(w=>{const t=Math.round(w.getBoundingClientRect().top);if(top===null||Math.abs(t-top)>4){lines.push([]);top=t}lines[lines.length-1].push(w.innerHTML)});
  el.innerHTML=lines.map(l=>`<span class="line-mask"><span>${l.join(' ')}</span></span>`).join('');
  return el.querySelectorAll('.line-mask>span');
};

function reveals(){
  document.querySelectorAll('[data-split]').forEach(el=>{
    const ls=splitLines(el);
    gsap.from(ls,{yPercent:110,duration:1.15,ease:'expo.out',stagger:.09,scrollTrigger:{trigger:el,start:'top 88%'}});
  });
  document.querySelectorAll('[data-fade]').forEach(el=>{
    gsap.to(el,{opacity:1,y:0,duration:1.1,ease:'expo.out',delay:+(el.dataset.fade||0),scrollTrigger:{trigger:el,start:'top 90%'}});
  });
  document.querySelectorAll('.frame[data-par]').forEach(f=>{
    const m=f.querySelector('img,video');
    gsap.fromTo(m,{yPercent:-6},{yPercent:6,ease:'none',scrollTrigger:{trigger:f,start:'top bottom',end:'bottom top',scrub:true}});
  });
  document.querySelectorAll('[data-count]').forEach(el=>{
    const end=+el.dataset.count,o={v:0};
    gsap.to(o,{v:end,duration:2,ease:'power3.out',scrollTrigger:{trigger:el,start:'top 85%'},onUpdate:()=>el.textContent=Math.round(o.v)});
  });
}
document.fonts.ready.then(()=>{ if(!document.body.dataset.loader) reveals(); ScrollTrigger.refresh() });
window.addEventListener('load',()=>ScrollTrigger.refresh());
window.runReveals=reveals;
})();
