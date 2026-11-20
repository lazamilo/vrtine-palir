(function(){
const D=window.PALIR,A=window.ARROW;
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];

/* explain tabs */
$$('.xp').forEach(x=>{const bs=$$('.xp-tabs button',x),ps=$$('.xp-panel',x);
  bs.forEach((b,i)=>b.addEventListener('click',()=>{bs.forEach(y=>y.classList.toggle('on',y===b));ps.forEach((p,j)=>p.classList.toggle('on',j===i))}))});

/* process accordion */
$$('.proc').forEach(p=>{const st=$$('.pstep',p);st.forEach(s=>s.addEventListener('click',()=>{const o=s.classList.contains('open');st.forEach(x=>x.classList.remove('open'));if(!o)s.classList.add('open');setTimeout(()=>window.ScrollTrigger&&ScrollTrigger.refresh(),650)}))});

/* water types nav highlight */
const tnav=$$('.types-nav a');
if(tnav.length){const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){tnav.forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id))}}),{rootMargin:'-40% 0px -55% 0px'});
  $$('.type').forEach(t=>io.observe(t));
  tnav.forEach(a=>a.addEventListener('click',e=>{e.preventDefault();const t=$(a.getAttribute('href'));window.lenis?lenis.scrollTo(t,{offset:-120}):t.scrollIntoView({behavior:'smooth'})}));}

/* packages */
const pks=$('#pks');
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
  $$('.incl-k').forEach(el=>el.hidden=el.dataset.k!==k);
  if(window.gsap) gsap.from(pks.children,{y:40,opacity:0,duration:.9,ease:'expo.out',stagger:.08});
}
if(pks){
  const seg=$('#seg'),pill=$('.pill',seg);
  const move=b=>{pill.style.width=b.offsetWidth+'px';pill.style.transform=`translateX(${b.offsetLeft-6}px)`};
  const start=location.hash==='#voda-voda'?'hyd':'geo';
  $$('button',seg).forEach(b=>{b.classList.toggle('on',b.dataset.k===start);b.addEventListener('click',()=>{$$('button',seg).forEach(x=>x.classList.toggle('on',x===b));move(b);renderPk(b.dataset.k)})});
  renderPk(start);document.fonts.ready.then(()=>move($('.on',seg)));
}

/* references */
const rg=$('#rgrid');
if(rg){
  const lim=+rg.dataset.limit||99, only=rg.dataset.cat, skip=new URLSearchParams(location.search).get('p');
  let list=D.refs.filter(r=>(!only||r.c===only)&&r.s!==skip).slice(0,lim);
  rg.innerHTML=list.map(r=>`<a class="rcard" data-c="${r.c}" href="projekt.html?p=${r.s}">
    <div class="frame"><img src="assets/img/${r.img}" alt="${r.t}"></div><p class="cat">${D.cat[r.c]}</p><h4>${r.t}</h4></a>`).join('');
  const f=$('#filters');
  if(f){const n=c=>D.refs.filter(r=>!c||r.c===c).length;
    f.innerHTML=`<button class="on" data-c="">Vse <sup>${n()}</sup></button><button data-c="ogrevanje">Vrtine za ogrevanje <sup>${n('ogrevanje')}</sup></button><button data-c="voda">Vrtine za vodo <sup>${n('voda')}</sup></button>`;
    $$('button',f).forEach(b=>b.addEventListener('click',()=>{$$('button',f).forEach(x=>x.classList.toggle('on',x===b));
      $$('.rcard',rg).forEach(c=>c.classList.toggle('hide',!!b.dataset.c&&c.dataset.c!==b.dataset.c));
      if(window.gsap)gsap.from($$('.rcard:not(.hide)',rg),{y:30,opacity:0,duration:.8,ease:'expo.out',stagger:.05});ScrollTrigger&&ScrollTrigger.refresh()}))}
}

/* project detail */
const pj=$('#proj');
if(pj){
  const s=new URLSearchParams(location.search).get('p');const r=D.refs.find(x=>x.s===s)||D.refs[11];
  document.title=r.t+' | Vrtine Palir';
  $('#pjCat').textContent=D.cat[r.c];$('#pjT').textContent=r.t;$('#pjImg').src='assets/img/'+r.img;$('#pjImg').alt=r.t;
  $('#pjSrv').textContent=r.srv||(r.c==='voda'?'Izvedba vrtin za vodo':'Izvedba vrtin za ogrevanje');
  $('#pjSys').textContent=r.c==='voda'?'Vodnjaška črpalna vrtina':(/voda-voda/.test(r.t)?'Sistem voda-voda':'Sistem zemlja-voda');
  $('#pjD').textContent=r.d||(r.c==='voda'?'Na lokaciji smo izvedli vrtanje vodnjaške črpalne vrtine in naročniku omogočili lasten dostop do podzemne vode. Celoten projekt, od ogleda terena in dokumentacije do izvedbe, smo uredili na enem mestu.':'Na podlagi ogleda parcele in potreb objekta smo izvedli vrtanje in vgradnjo geotermalnega sistema, ki ga skupaj s toplotno črpalko povežemo v objekt in zaženemo.');
  $('#pjGain').innerHTML=D.gains[r.c].map(g=>`<div>${g}</div>`).join('');
  $('#pjCatLink').href=r.c==='voda'?'vrtine-za-vodo.html':'vrtine-za-ogrevanje.html';$('#pjCatLink').textContent=D.cat[r.c];
}

/* timeline horizontal */
if(window.gsap&&$('#tlTrack')){
  gsap.matchMedia().add('(min-width:761px)',()=>{const t=$('#tlTrack'),d=()=>t.scrollWidth-innerWidth;
    gsap.to(t,{x:()=>-d(),ease:'none',scrollTrigger:{trigger:'#tl',start:'top top',end:()=>'+='+d(),pin:true,scrub:.8,invalidateOnRefresh:true}})});
}

/* gallery + lightbox */
const gal=$('#gal');
if(gal){
  const ims=JSON.parse(gal.dataset.imgs);
  gal.innerHTML=ims.map((s,i)=>`<button data-i="${i}" aria-label="Povečaj fotografijo"><img src="assets/img/${s}" alt="Izvedba Vrtine Palir" loading="lazy"></button>`).join('');
  const lb=document.createElement('div');lb.className='lb';lb.innerHTML='<button class="x" aria-label="Zapri">✕</button><button class="pv" aria-label="Nazaj">←</button><img alt=""><button class="nx" aria-label="Naprej">→</button>';document.body.appendChild(lb);
  let cur=0;const show=i=>{cur=(i+ims.length)%ims.length;$('img',lb).src='assets/img/'+ims[cur];lb.classList.add('on');window.lenis&&lenis.stop()};
  const hide=()=>{lb.classList.remove('on');window.lenis&&lenis.start()};
  gal.addEventListener('click',e=>{const b=e.target.closest('button');if(b)show(+b.dataset.i)});
  $('.x',lb).onclick=hide;$('.pv',lb).onclick=()=>show(cur-1);$('.nx',lb).onclick=()=>show(cur+1);
  lb.addEventListener('click',e=>{if(e.target===lb)hide()});
  addEventListener('keydown',e=>{if(!lb.classList.contains('on'))return;if(e.key==='Escape')hide();if(e.key==='ArrowRight')show(cur+1);if(e.key==='ArrowLeft')show(cur-1)});
}

/* faq */
const faq=$('#faqList');
if(faq){
  $$('.qa',faq).forEach(q=>$('button',q).addEventListener('click',()=>{q.classList.toggle('open');setTimeout(()=>window.ScrollTrigger&&ScrollTrigger.refresh(),600)}));
  const cats=$$('.faq-cats button');
  cats.forEach(b=>b.addEventListener('click',()=>{cats.forEach(x=>x.classList.toggle('on',x===b));
    $$('.qa',faq).forEach(q=>q.classList.toggle('hide',!!b.dataset.c&&!q.dataset.c.split(' ').includes(b.dataset.c)));window.ScrollTrigger&&ScrollTrigger.refresh()}));
}

/* inquiry form */
const fm=$('#inq');
if(fm){
  const steps=$$('.fstep',fm),bars=$$('.fprog i');let i=0;
  const go=n=>{i=n;steps.forEach((s,j)=>s.classList.toggle('on',j===i));bars.forEach((b,j)=>b.classList.toggle('on',j<=i));$('#fBack').style.visibility=i?'visible':'hidden';$('#fNext').innerHTML=i===steps.length-1?'Pošlji povpraševanje '+A:'Naprej '+A;
    const sv=$('[name=tip]:checked',fm);$$('[data-for]',fm).forEach(el=>el.hidden=sv&&el.dataset.for!==sv.value)};
  const pre=new URLSearchParams(location.search).get('tip');if(pre){const r=$(`[name=tip][value=${pre}]`,fm);if(r)r.checked=true}
  $('#fNext').addEventListener('click',()=>{
    const cur=steps[i];const req=$$('[required]',cur).filter(x=>!x.closest('[hidden]'));
    for(const r of req){if(r.type==='radio'){if(!$(`[name=${r.name}]:checked`,cur)){r.closest('.opts').animate([{transform:'translateX(-6px)'},{transform:'translateX(6px)'},{transform:'none'}],{duration:300});return}}else if(!r.value.trim()){r.focus();return}}
    if(i<steps.length-1)go(i+1);else{fm.innerHTML=$('#fDone').innerHTML}
  });
  $('#fBack').addEventListener('click',()=>go(Math.max(0,i-1)));
  go(0);
}

/* page hero intro */
if(window.gsap){const h=$('.phero h1');if(h&&!h.hasAttribute('data-split')){document.fonts.ready.then(()=>{gsap.from(splitLines(h),{yPercent:110,duration:1.2,ease:'expo.out',stagger:.09});gsap.from('.phero .crumbs,.phero .lead,.phero-ctas',{y:24,opacity:0,duration:1,ease:'expo.out',stagger:.08,delay:.2});gsap.from('.phero-media',{clipPath:'inset(12% 0 0 0 round 10px)',duration:1.4,ease:'expo.out',delay:.1})})}}
})();
