"""Generates the Vrtine Palir subpages into site/. Run: python3 build_pages.py"""
import json, os, glob
ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(ROOT, 'site')
AR = '<svg viewBox="0 0 18 18" fill="none"><path d="M2 9h13M10 4l5 5-5 5" stroke="currentColor" stroke-width="1.8"/></svg>'
PLUS = '<svg viewBox="0 0 14 14" fill="none"><path d="M7 0v14M0 7h14" stroke="currentColor" stroke-width="1.8"/></svg>'
SNIPPET = '''<script>
(function () {
  if (!/[?&]r=/.test(location.search)) return;
  var s = document.createElement('script');
  s.async = true;
  s.referrerPolicy = 'no-referrer';
  s.setAttribute('data-landing', location.href);
  s.src = 'https://phplaravel-758037-6569212.cloudwaysapps.com/v/script.js';
  document.head.appendChild(s);
})();
</script>'''

def page(slug, key, title, desc, body, pinned=False):
    html = f'''<!doctype html>
<html lang="sl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title} | Vrtine Palir</title>
<meta name="description" content="{desc}">
<link rel="icon" href="assets/img/cropped-favicon.png">
<link rel="preload" href="assets/fonts/ABCWhyte-Medium.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/style.css">
<link rel="stylesheet" href="assets/css/home.css">
<link rel="stylesheet" href="assets/css/pages.css">
{SNIPPET}
</head>
<body data-page="{key}">
<main>
{body}
</main>
<script src="assets/vendor/gsap.min.js"></script>
<script src="assets/vendor/ScrollTrigger.min.js"></script>
<script src="assets/vendor/lenis.min.js"></script>
<script src="assets/js/data.js"></script>
<script src="assets/js/site.js"></script>
<script src="assets/js/pages.js"></script>
</body>
</html>
'''
    open(os.path.join(SITE, slug), 'w', encoding='utf-8').write(html)

def hero(crumb, h1, lead, ctas='', media=''):
    return f'''<section class="phero">
  <p class="crumbs"><a href="index.html">Domov</a><span>/</span><span>{crumb}</span></p>
  <div class="phero-row">
    <h1 class="d1">{h1}</h1>
    <div><p class="lead">{lead}</p>{f'<div class="phero-ctas">{ctas}</div>' if ctas else ''}</div>
  </div>
</section>
{f'<div class="phero-media">{media}</div>' if media else ''}'''

def btn(href, txt, cls='btn-blue'):
    return f'<a class="btn {cls}" href="{href}">{txt} {AR}</a>'

def proc(steps):
    out = '<div class="proc">'
    for i, (t, body, img) in enumerate(steps):
        out += f'''<div class="pstep{' open' if i == 0 else ''}"><span class="n">{i+1:02d}</span><h4>{t}</h4>
  <div class="body"><div>{body}{f'<img src="assets/img/{img}" alt="{t}">' if img else ''}</div></div><span class="pm">{PLUS}</span></div>'''
    return out + '</div>'

def refs_block(title, cat=None, limit=3):
    return f'''<section class="sec wrap" style="padding-top:0">
  <div class="sec-head"><h2 class="d2" data-split>{title}</h2>{'<a class="link" href="reference.html">Vse reference ' + AR + '</a>'}</div>
  <div class="rgrid" id="rgrid" data-limit="{limit}" {f'data-cat="{cat}"' if cat else ''}></div>
</section>'''

ICON = {
 'drop': '<svg viewBox="0 0 44 44" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 5C22 5 9 19 9 28a13 13 0 0 0 26 0C35 19 22 5 22 5z"/></svg>',
 'field': '<svg viewBox="0 0 44 44" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 36h36M8 36c2-8 6-12 14-14M36 36c-2-8-6-12-14-14M22 22V8M22 14c-4 0-7-3-7-6 4 0 7 3 7 6zM22 12c4 0 7-3 7-6-4 0-7 3-7 6z"/></svg>',
 'down': '<svg viewBox="0 0 44 44" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 14h32M22 14v22M14 28l8 8 8-8M10 8h24"/></svg>',
 'coin': '<svg viewBox="0 0 44 44" fill="none" stroke="currentColor" stroke-width="2"><circle cx="22" cy="22" r="15"/><path d="M27 15c-6-2-11 0-11 4s11 3 11 7-6 6-11 4M22 10v24"/></svg>',
 'gear': '<svg viewBox="0 0 44 44" fill="none" stroke="currentColor" stroke-width="2"><circle cx="22" cy="22" r="6"/><path d="M22 4v6M22 34v6M4 22h6M34 22h6M9 9l4 4M31 31l4 4M9 35l4-4M31 13l4-4"/></svg>',
 'leaf': '<svg viewBox="0 0 44 44" fill="none" stroke="currentColor" stroke-width="2"><path d="M8 36C8 18 20 8 38 6c0 18-10 30-28 30zM8 36l16-16"/></svg>',
 'sun': '<svg viewBox="0 0 44 44" fill="none" stroke="currentColor" stroke-width="2"><circle cx="22" cy="22" r="8"/><path d="M22 4v5M22 35v5M4 22h5M35 22h5M9 9l3.5 3.5M31.5 31.5L35 35M9 35l3.5-3.5M31.5 12.5L35 9"/></svg>',
 'home': '<svg viewBox="0 0 44 44" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 20L22 7l16 13M10 17v20h24V17M18 37V26h8v11"/></svg>',
 'down80': '<svg viewBox="0 0 44 44" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 10l12 12 7-7 13 13M38 20v8h-8"/></svg>',
}
def bens(items):
    return '<div class="bens">' + ''.join(f'<div class="ben" data-fade="{i*0.06:.2f}">{ICON[ic]}<p>{t}</p></div>' for i, (ic, t) in enumerate(items)) + '</div>'

# ------------------------------------------------------------------ VODA
types = [
 ('pitna', 'Vrtine za vodo', 'Potrebujete vrtino za samooskrbo s pitno vodo?', 'Pri tovrstnih sistemih je še posebej pomembno, da je vrtina izdelana strokovno in kvalitetno, saj je od tega odvisno zdravje ljudi. Prav tako je bistvenega pomena ohranjanje neoporečne podtalnice, ki nam omogoča črpanje vode iz globin do sistema.', 'vrtine-palir-voda.webp'),
 ('namakanje', 'Vrtine za namakanje', 'Imate sadovnjak, v katerem bi želeli urediti namakalni sistem?', 'Priporočamo sistem za kapljično namakanje, ki je odlična investicija za dolgotrajne rezultate. Izvedba vrtine za namakanje vam omogoča izrabo lastne vode.', 'breskev.webp'),
 ('kmetijstvo', 'Vrtine za kmetijstvo', 'Se ukvarjate s pridelavo hrane, a vam zmanjkuje vode za zalivanje kmetijskih površin?', 'Priporočamo vrtine za kmetijstvo, ki so odlična investicija za dolgotrajne rezultate. Izvedba vrtine vam omogoča izrabo lastne vode.', 'Sistem-namakalnega-sistema-za-Hmelj-Dornava-2.webp'),
 ('ponikanje', 'Vrtine za ponikanje', 'Iščete rešitev za odtekanje meteornih voda z vaše strehe?', 'Se voda nabira na vašem parkirišču in ne odteka v podtalnico? Priporočamo vrtine za ponikanje, ki preprečijo zadrževanje vode na površju vodoneprepustnih slojev zemlje. Ustreznost vrtine preverimo z nalivalnim preizkusom.', 'Vrtanje-vrtin-1.webp'),
 ('tehnoloska', 'Vrtine za tehnološko vodo', 'Iščete ugodno rešitev za hlajenje ali čiščenje strojev v proizvodnji?', 'Priporočamo vrtine za tehnološko vodo. Tovrstne vrtine največkrat izvajamo v proizvodnih obratih, kjer ni potrebno, da voda ustreza normativom pitne vode.', 'Sistem-vrtin-za-toplotno-crpalko-voda-voda-za-Avtohiso-Vrtac-iz-Kranja.webp'),
 ('strukturne', 'Strukturne vrtine', 'Vas zanima, kakšna je zaloga mineralnih snovi v kamnolomu?', 'Želite opraviti predhodne raziskave pred izgradnjo predora ali tunela? Priporočamo strukturne vrtine oziroma vrtanje na jedro, ki omogoča preiskovanje izbranega območja pred nadaljnjimi postopki.', 'Sistem-namakalnega-sistema-za-Hmelj-Dornava.webp'),
]
tnav = ''.join(f'<a href="#{s}"{" class=on" if i==0 else ""}>{t}</a>' for i,(s,t,*_ ) in enumerate(types))
tblocks = ''.join(f'''<article class="type" id="{s}">
  <div class="frame" data-par><img src="assets/img/{img}" alt="{t}"></div>
  <div><h3>{t}</h3><p class="q">{q}</p><p>{p}</p>{btn('povprasevanje.html?tip=voda','Pošlji povpraševanje','btn-ink')}</div>
</article>''' for s,t,q,p,img in types)

doc_list = '<ul><li>izkoriščanje toplotne energije iz podtalnice s toplotno črpalko voda-voda,</li><li>lastno oskrbo s pitno vodo,</li><li>namakanje zemljišč in drugih površin,</li><li>izkoriščanje tehnološke vode.</li></ul>'
voda = hero('Vrtine za vodo', 'Vrtine <span class="blue">za vodo.</span>',
  'Dostop do lastnega vodnega vira iz podzemlja. Za pitno vodo, namakanje, kmetijstvo, ponikanje, tehnološko vodo in strukturne raziskave.',
  btn('povprasevanje.html?tip=voda','Pošlji povpraševanje') + '<a class="btn btn-ghost" href="#vrste">Vrste vrtin</a>',
  '<video src="assets/video/voda.mp4" poster="assets/img/vrtine-za-vodo.webp" autoplay muted loop playsinline></video>')
voda += f'''
<section class="sec wrap" id="vrste">
  <div class="types"><nav class="types-nav">{tnav}</nav><div>{tblocks}</div></div>
</section>
<section class="sec-s wrap" style="padding-top:0">
  {bens([('drop','Lastna oskrba s pitno vodo'),('field','Namakanje zemljišč iz lastnega zajetja'),('down','Ureditev ponikanja vode'),('coin','Hitra povrnitev investicije'),('gear','Tehnološka voda v proizvodnih procesih')])}
</section>
<section class="sec wrap">
  <div class="xp">
    <div>
      <div class="xp-tabs"><button class="on">Kaj so vrtine za vodo?</button><button>Kako delujejo?</button></div>
      <div class="xp-body">
        <div class="xp-panel on"><p>Vrtine za vodo so rešitev za dostop do lastnega vodnega vira iz podzemlja. Namenjene so različnim potrebam, od lastne oskrbe s pitno vodo do namakanja, kmetijske uporabe, tehnološke vode in drugih specifičnih namenov.</p><p>Njihova glavna prednost je, da omogočajo zanesljivo in dolgoročno izrabo vode tam, kjer je tak vir na lokaciji mogoče ustrezno zajeti. Za uporabnika to pomeni večjo neodvisnost in dolgoročno rešitev, ki je pomembna tako za dom kot za kmetijsko ali poslovno dejavnost.</p></div>
        <div class="xp-panel"><p>Vrtina za vodo omogoča zajem podzemne vode iz ustrezne globine, kjer je na lokaciji mogoče dostopati do vodnega vira. Voda se nato s pomočjo ustrezne opreme, na primer potopne črpalke, vodi do sistema, kjer jo uporabljamo za izbran namen.</p><p>Od kakovosti izvedbe so odvisni delovanje sistema, zanesljivost zajema vode in življenjska doba rešitve, pri pitni vodi pa tudi varnost uporabnikov ter ohranjanje neoporečne podtalnice.</p></div>
      </div>
    </div>
    <div class="frame" data-par><img src="assets/img/Vrtanje-vrtin-2.webp" alt="Vrtalno orodje"></div>
  </div>
</section>
<section class="sec wrap" style="padding-top:0">
  <div class="sec-head"><h2 class="d2" data-split>Kako poteka delo?</h2><p class="lead" data-fade>Pet korakov od prvega razgovora do vrtine, ki deluje.</p></div>
  {proc([
   ('Razgovor in svetovanje','<p>Na področju, kjer bo izvrtana vrtina, s pomočjo geoloških kart najprej izvedemo geološko analizo. Upoštevamo hidrološko in geološko sestavo ter ocenimo verjetnost, da na parceli obstaja dostop do podzemne vode.</p>','Razgovor-in-svetovanje-1.webp'),
   ('Ogled terena','<p>Po razgovoru sledi ogled na lokaciji predvidenega vrtanja. Glede na izrabo vodnega vira in hidrogeološko prognozo predlagamo ustrezno globino vrtanja, v katero lahko vstavimo tudi potopno črpalko.</p>','Ogled-parcele-na-terenu.webp'),
   ('Priprava ponudbe','<p>Glede na pridobljene informacije in ogled na terenu izdelamo informativno ponudbo, ki je popolnoma prilagojena vašim željam in potrebam.</p>','priprava-ponudbe.webp'),
   ('Načrtovanje in dokumentacija','<p>Na podlagi večletnih izkušenj pripravimo ustrezno dokumentacijo, izpolnimo vlogo in vodimo upravni postopek za:</p>'+doc_list,'dokumentacija.webp'),
   ('Vrtanje vrtin','<p>V skladu z dogovorom in naročilom poskrbimo za profesionalno izvedbo del.</p>','Vrtanje-vrtin-4.webp')])}
</section>
{refs_block('Projekti, ki so za nami.','voda')}
'''
page('vrtine-za-vodo.html','voda','Vrtine za vodo','Vrtine za pitno vodo, namakanje, kmetijstvo, ponikanje in tehnološko vodo. Od svetovanja do izvedbe.', voda)

# ------------------------------------------------------------------ OGREVANJE
DIA_OPEN = '''<svg class="dia" viewBox="0 0 520 300" fill="none" stroke-linecap="round">
<rect x="0" y="0" width="520" height="92" fill="#0b3346"/><rect x="0" y="92" width="520" height="70" fill="#3b2c22"/><rect x="0" y="162" width="520" height="58" fill="#6a5a49"/><rect x="0" y="220" width="520" height="80" fill="#0a5e7e"/>
<path d="M60 92V52l50-34 50 34v40" stroke="#fff" stroke-width="2.4"/><rect x="92" y="62" width="34" height="30" stroke="#fff" stroke-width="2"/>
<path d="M126 78h214v192M126 84h294v186" stroke="#fff" stroke-width="3"/>
<path class="flowline" d="M340 270V78H126" stroke="#00A3DA" stroke-width="3"/><path class="flowline" d="M126 84h294v186" stroke="#5fd3f5" stroke-width="3" style="animation-direction:reverse"/>
<text x="300" y="292" fill="#fff" font-size="13" font-family="Whyte">Črpalna</text><text x="400" y="292" fill="#fff" font-size="13" font-family="Whyte">Ponorna</text>
<text x="14" y="252" fill="#fff" fill-opacity=".8" font-size="13" font-family="Whyte">Podtalnica</text></svg>'''
DIA_CLOSED = '''<svg class="dia" viewBox="0 0 520 300" fill="none" stroke-linecap="round">
<rect x="0" y="0" width="520" height="92" fill="#0b3346"/><rect x="0" y="92" width="520" height="50" fill="#3b2c22"/><rect x="0" y="142" width="520" height="60" fill="#8b5a40"/><rect x="0" y="202" width="520" height="98" fill="#3a3d42"/>
<path d="M60 92V52l50-34 50 34v40" stroke="#fff" stroke-width="2.4"/><rect x="92" y="62" width="34" height="30" stroke="#fff" stroke-width="2"/>
<path d="M126 76h240v200a12 12 0 0 0 24 0V84H126" stroke="#fff" stroke-width="3"/>
<path class="flowline" d="M126 76h240v200a12 12 0 0 0 24 0V84H126" stroke="#00A3DA" stroke-width="3"/>
<text x="400" y="230" fill="#fff" font-size="13" font-family="Whyte">Geosonda</text><text x="400" y="248" fill="#fff" fill-opacity=".7" font-size="13" font-family="Whyte">do 240 m</text>
<text x="14" y="250" fill="#fff" fill-opacity=".8" font-size="13" font-family="Whyte">Kamnina</text></svg>'''

og = hero('Vrtine za ogrevanje', 'Vrtine za <span class="blue">ogrevanje.</span>',
  'Glede na potrebe vašega objekta in možnosti izkoriščanja geotermalne energije na vaši parceli vam svetujemo in izvedemo vgradnjo geotermalnega ogrevalnega sistema. Za stanovanjske hiše in poslovne stavbe.',
  btn('povprasevanje.html?tip=ogrevanje','Pošlji povpraševanje') + '<a class="btn btn-ghost" href="paketi.html">Paketi na ključ</a>',
  '<video src="assets/video/ogrevanje.mp4" poster="assets/img/Vrtine-za-ogrevanje.webp" autoplay muted loop playsinline></video>')
og += f'''
<section class="sec wrap">
  <div class="xp">
    <div>
      <div class="xp-tabs"><button class="on">Kaj so vrtine za ogrevanje?</button><button>Kako delujejo?</button><button>Kako globoke so?</button></div>
      <div class="xp-body">
        <div class="xp-panel on"><p>Vrtine za ogrevanje so del geotermalnega sistema, s katerim izkoriščamo naravno toploto iz podzemlja za ogrevanje objekta in pripravo sanitarne vode. Gre za sodobno, učinkovito in dolgoročno rešitev, ki uporablja obnovljiv vir energije iz zemlje oziroma podtalnice.</p><p>Namesto klasičnih energentov izkoristimo toploto, ki je že naravno prisotna v podzemlju, in jo s pomočjo toplotne črpalke pretvorimo v prijetno toploto za dom ali poslovni objekt.</p></div>
        <div class="xp-panel"><p>Vrtina za ogrevanje omogoča dostop do energije, ki je shranjena v zemlji, kamninah ali podtalnici. Ta energija se preko ustreznega sistema prenese do toplotne črpalke, ki jo uporabi za ogrevanje prostorov in sanitarne vode.</p><p>Vrtina ni namenjena črpanju vode za gospodinjstvo, ampak izrabi energije iz podzemlja. Zato je odlična izbira za vse, ki iščejo zanesljiv, varčen in okolju prijaznejši način ogrevanja.</p></div>
        <div class="xp-panel"><p>Vrtine za ogrevanje so lahko različno globoke, saj je vsaka lokacija zgodba zase. Na globino vplivajo teren, geološka sestava, vrsta sistema in potrebe objekta.</p><p>Univerzalnega odgovora ni. Prava rešitev se določi šele po ogledu parcele in strokovni analizi, s katero ocenimo, kako na vaši lokaciji najbolj učinkovito izkoristiti geotermalno energijo.</p></div>
      </div>
      <div style="margin-top:34px">{btn('povprasevanje.html?tip=ogrevanje','Pošlji povpraševanje','btn-ink')}</div>
    </div>
    <div class="frame" data-par><img src="assets/img/vrtine-palir-ogrevanje2.webp" alt="Vrtanje za geotermalno ogrevanje"></div>
  </div>
</section>
<section class="sec-s wrap" style="padding-top:0">
  {bens([('down80','Tudi do 80 % nižji stroški ogrevanja'),('leaf','Delovanje brez škodljivih vplivov na okolje'),('sun','Uporaba obnovljivih virov energije'),('coin','Hitro povrnjena investicija'),('home','Celoletno samostojno ogrevanje')])}
</section>
<section class="sec wrap" id="sistemi">
  <div class="sec-head"><h2 class="d2" data-split>Dva sistema, ena toplota.</h2><p class="lead" data-fade>Kateri sistem je najprimernejši, svetujemo po ogledu parcele, glede na lokacijo, velikost hiše ter geološke in hidrogeološke posebnosti.</p></div>
  <div class="sys">
    <div class="sys-card" data-fade><span class="tag">Odprti sistem</span><h3>Voda-voda</h3>{DIA_OPEN}<p>Kot vir toplote se uporablja podtalnica. Iz prve, črpalne vrtine jo potopna črpalka črpa do toplotne črpalke, kjer ji odvzame del toplote, nato se ohlajena vrača v drugo, ponorno vrtino.</p><a class="link" href="paketi.html#voda-voda" style="color:#fff">Hidrotermalni paketi {AR}</a></div>
    <div class="sys-card" data-fade=".1"><span class="tag">Zaprti sistem</span><h3>Zemlja-voda</h3>{DIA_CLOSED}<p>Ena ali več v vrtino vstavljenih geosond je preko razdelilca povezanih v objekt. Toplotna črpalka izkorišča energijo, shranjeno v kamninah in zemlji, kjer je uskladiščena velika količina sončne energije.</p><a class="link" href="paketi.html" style="color:#fff">Geotermalni paketi {AR}</a></div>
  </div>
</section>
<section class="sec wrap" style="padding-top:0">
  <div class="sec-head"><h2 class="d2" data-split>Kako poteka delo?</h2><p class="lead" data-fade>Šest korakov, ena ekipa. Od geološke analize do zagona toplotne črpalke.</p></div>
  {proc([
   ('Razgovor in svetovanje','<p>Na predvideni lokaciji vrtanja s pomočjo geoloških kart ter internih in eksternih baz podatkov izvedemo geološko analizo in poiščemo najbolj optimalno možnost koriščenja geotermalne energije.</p>','Razgovor-in-svetovanje-2.webp'),
   ('Ogled parcele na terenu','<p>Glede na lokacijo, velikost hiše ter geološke oziroma hidrogeološke posebnosti svetujemo, kateri sistem je za dano lokacijo in objekt najprimernejši.</p>','Ogled-parcele-na-terenu.webp'),
   ('Priprava ponudbe','<p>Na podlagi ogleda izdelamo informativno ponudbo, ki je popolnoma prilagojena vašim željam in potrebam.</p>','priprava-ponudbe.webp'),
   ('Načrtovanje in dokumentacija','<p>Pripravimo ustrezno dokumentacijo, izpolnimo vlogo in vodimo upravni postopek za:</p>'+doc_list,'dokumentacija.webp'),
   ('Vrtanje vrtin','<p>Glede na izbran sistem izvrtamo vrtine za sistem voda-voda ali sistem zemlja-voda.</p>','Vrtanje-vrtin-3.webp'),
   ('Montaža toplotne črpalke in zagon','<p>Po potrebi nudimo pomoč pri tehnični zasnovi kotlovnice ali ogrevalnega sistema, montaži toplotne črpalke in zagonu sistema.</p>','montaza2.webp')])}
</section>
{refs_block('Projekti, ki so za nami.','ogrevanje')}
'''
page('vrtine-za-ogrevanje.html','ogrevanje','Vrtine za ogrevanje','Geotermalno ogrevanje z geosondo ali sistemom voda-voda. Do 80 % nižji stroški ogrevanja.', og)

# ------------------------------------------------------------------ PAKETI
pk = hero('Paketi', 'Geotermalni in hidrotermalni paketi <span class="blue">na ključ.</span>',
  'Toplotna črpalka Kronoterm ETERA, vrtina Palir, montaža in zagon v enem paketu. Za pasivne, nizkoenergetske in klasične gradnje.',
  btn('povprasevanje.html?tip=ogrevanje','Oddaj povpraševanje'))
pk += f'''
<section class="sec-s wrap pk-page" style="padding-top:0">
  <div class="pk-head"><p class="lead" style="max-width:40ch">Izberite sistem, nato velikost paketa glede na toplotne izgube objekta.</p>
  <div class="seg" id="seg"><span class="pill"></span><button class="on" data-k="geo">Zemlja-voda</button><button data-k="hyd">Voda-voda</button></div></div>
  <div class="pks" id="pks"></div>
  <div class="incl">
    <div><h3>Vsak paket vsebuje</h3><ul>
      <li>Invertersko toplotno črpalko Kronoterm ETERA s prigradnim 200 l bojlerjem Hydro B</li><li>Pametni upravljalnik KT-2A</li><li>Varčni obtočni črpalki Wilo A++ za toplotni vir in ogrevalni sistem</li><li>8-sekundni 3-potni preklopni ventil ogrevanje/sanitarna voda</li><li>Strojno montažo in ožičenje, zagon sistema</li><li>Predajo navodil za uporabo in garancijskega lista</li></ul></div>
    <div class="incl-k" data-k="geo"><h3>Izvedba vrtine za zemlja-voda</h3><ul>
      <li>Vertikalni TURBO KOLEKTOR švedskega proizvajalca Muovitech, ki prenese do 25 % več geotermalne energije</li><li>Geosonda 2 x fi 45 mm v dolžini glede na paket</li><li>Tekočina proti zmrzovanju Melaled Solar za toplotni vir</li><li>Izkop, preboj in cevna povezava od toplotnega vira do kotlovnice</li><li>Tlačni preizkus ter zasutje in poravnava izkopa</li><li>Geotermalni jašek pri paketih M in L</li></ul></div>
    <div class="incl-k" data-k="hyd" hidden><h3>Izvedba vrtine za voda-voda</h3><ul>
      <li>Sesalna in ponorna vrtina skupno do 30 m</li><li>Predizmenjevalec Modul PIL Etera, ki ščiti toplotno črpalko pred onesnaženostjo podtalnice</li><li>Potopna črpalka A++ in vodni filter (500 mic)</li><li>Pohodna jaška fi 600 in fi 300 na ponoru, cevna in elektro povezava do kotlovnice</li><li>Aktiviranje vrtine z air liftom in strokovni črpalni preizkus, ki ga izvede naš geolog</li><li>Zasutje in poravnava izkopa</li></ul></div>
  </div>
  <p class="pk-note">V ceno ni zajeto urejanje zelenice, ponovno tlakovanje, betoniranje ali asfaltiranje tal. Možnost subvencije in ekokredita Eko sklada.</p>
</section>
<section class="sec-s" style="padding-bottom:clamp(90px,10vw,200px)">
  <div class="eko" data-fade><img class="drop-bg" src="assets/img/water-drop.svg" alt=""><h2 class="d2">Ne veste, kateri paket?</h2>
  <div><p>Povejte nam, kakšne so vaše toplotne potrebe ali letna poraba kurilnega olja, in predlagali bomo pravo velikost.</p>{btn('povprasevanje.html?tip=ogrevanje','Svetujte mi','btn-white')}</div></div>
</section>'''
page('paketi.html','paketi','Paketi na ključ','Geotermalni in hidrotermalni paketi ETERA S, M in L s toplotno črpalko Kronoterm.', pk)

# ------------------------------------------------------------------ REFERENCE
rf = hero('Reference', 'Vsak projekt <span class="blue">individualno.</span>',
  'Vsakega projekta se lotimo individualno in strokovno. Poskrbimo za celostno storitev, z več kot 25 leti delovnih izkušenj.')
rf += '''
<section class="sec-s wrap" style="padding-top:0"><div class="filters" id="filters"></div><div class="rgrid" id="rgrid"></div></section>
<section class="sec-s" style="padding-bottom:clamp(90px,10vw,200px)"><div class="eko" data-fade><img class="drop-bg" src="assets/img/water-drop.svg" alt=""><h2 class="d2">Naslednji projekt je lahko vaš.</h2><div><p>Oddajte povpraševanje in dogovorili se bomo za termin ogleda terena.</p>''' + btn('povprasevanje.html','Pošlji povpraševanje','btn-white') + '</div></div></section>'
page('reference.html','reference','Reference','Izvedeni projekti vrtin za vodo in ogrevanje po vsej Sloveniji.', rf)

# ------------------------------------------------------------------ PROJEKT
pj = f'''<section class="phero" id="proj">
  <p class="crumbs"><a href="index.html">Domov</a><span>/</span><a href="reference.html">Reference</a></p>
  <p class="lead blue" id="pjCat" style="font-weight:500;margin-bottom:14px"></p>
  <h1 class="d2" id="pjT" style="max-width:20ch"></h1>
</section>
<div class="phero-media" style="height:clamp(360px,70vh,820px)"><img id="pjImg" src="" alt=""></div>
<section class="sec wrap">
  <div class="proj">
    <div><h2 class="d3" style="margin-bottom:26px">Kaj smo naredili?</h2><p class="lead" id="pjD"></p></div>
    <div><dl><div><dt>Storitev</dt><dd id="pjSrv"></dd></div><div><dt>Sistem</dt><dd id="pjSys"></dd></div><div><dt>Področje</dt><dd><a id="pjCatLink" class="blue" href="#"></a></dd></div></dl>
    <div style="margin-top:30px">{btn('povprasevanje.html','Pošlji povpraševanje')}</div></div>
  </div>
</section>
<section class="sec-s wrap" style="padding-top:0"><h2 class="d3" style="margin-bottom:34px">Kaj je stranka pridobila?</h2><div class="gain" id="pjGain"></div></section>
{refs_block('Ostali projekti.')}'''
page('projekt.html','reference','Projekt','Referenčni projekt Vrtine Palir.', pj)

# ------------------------------------------------------------------ O NAS
tl = [('1989','Ljubezen do vode že od malih nog','Iztok Palir je kot majhen deček za zabavo spremljal očeta pri vrtanju vodnjakov. Z leti je ljubezen prerasla v dopolnilno dejavnost, nato v tržno nišo.','vrtine-palir-1989.webp'),
 ('2005','Prvi stroj','Zamisel, kako si olajšati težaško delo in zabijanje štepihov, se je razvila v prvi stroj, narejen iz kosilnice.','vrtine-palir-2005.webp'),
 ('2008','Prva dva večja stroja','Iztok Palir je izdelal prva večja stroja na podvozjih UNIMOG in TAM 150 in ustanovil lastno podjetje.','vrtine-palir-2008.webp'),
 ('2010','Prvi stroj na gosenicah','Izdelali smo prvi stroj na gosenicah, ki nam je odprl pot k poslovnim uspehom v geotermiji.','vrtine-palir-2010-1.webp'),
 ('2011','Zaposlitev sanjske ekipe','Kupili smo prvi stroj Comacchio 450-P1 in zaposlili prvo sanjsko ekipo.','vrtine-palir-2011.webp'),
 ('2013','Preboj na trg','Nov stroj nam je omogočil preboj na trg in doseganje večjih poslovnih uspehov.','vrtine-palir-2013.webp'),
 ('2017','Prvi v Sloveniji','Nakup najzmogljivejšega stroja za geotermijo nas je postavil v sam vrh te dejavnosti v Sloveniji.','vrtine-palir-2017.webp'),
 ('2019','Posodobitev voznega parka','V želji po še večjem napredku smo kupili nova stroja in posodobili vozni park.','vrtine-palir-2019-2.webp'),
 ('2021','Visokotlačne črpalke','Nabava visokotlačnih črpalk za vrtanje z izplako na terenih z vsipnimi materiali, kot so prod, pesek, mivka in glinaste plasti.','vrtine-palir-2021.webp'),
 ('2024','Novi kompresorji','Novi kompresorji pri vseh ekipah ter dva večja bagra, tudi za vpenjanje orodja za vrtine premera fi 500 mm.','vrtine-palir-2024.webp')]
tli = ''.join(f'<article class="tl-item"><div class="frame"><img src="assets/img/{img}" alt="{t}"></div><p class="yr">{y}</p><h4>{t}</h4><p>{p}</p></article>' for y,t,p,img in tl)
on = hero('O nas', 'Številka ena <span class="blue">v Sloveniji.</span>',
  'Podjetje Vrtine Palir temelji na dolgoletni povezanosti z vodo, terenom in tehnično dovršenostjo. Naša zgodba je nastala skozi več kot 25 let praktičnega dela, razvoja lastnih rešitev in stalnega vlaganja v opremo ter znanje.',
  '', '<img src="assets/img/palir-skupinska.webp" alt="Ekipa Vrtine Palir">')
on += f'''
<section class="tl tl-wrap" id="tl">
  <div class="sec-head wrap"><h2 class="d2" data-split>Že od leta 1989.</h2><p class="lead">Od stroja iz kosilnice do najzmogljivejše opreme za geotermijo v Sloveniji.</p></div>
  <div class="tl-track" id="tlTrack">{tli}</div>
</section>
<section class="sec wrap">
  <div class="sec-head"><h2 class="d2" data-split>Vsak projekt razumemo kot celoto.</h2><p class="lead" data-fade>Od prve ideje in svetovanja do končnega rezultata na terenu.</p></div>
  <div class="bento">
    <div class="b b-vid" data-fade><video src="assets/video/hero.mp4" autoplay muted loop playsinline preload="metadata"></video><div class="in"><h3 class="d3" style="max-width:12ch">Največje podjetje v Sloveniji za vrtanje.</h3></div></div>
    <div class="b" data-fade=".08"><span class="num"><span data-count="25">25</span><sup>+</sup></span><p>let delovnih izkušenj</p></div>
    <div class="b b-img" data-fade=".16"><img src="assets/img/Z80_1070_resize.jpg" alt="Monter pri delu"><p>Strokovno znanje in pristop</p></div>
    <div class="b b-blue" data-fade=".08"><span class="d3">Celovita, trajna in natančna storitev</span></div>
    <div class="b b-ink" data-fade=".16"><span class="d3">Najsodobnejša oprema v Sloveniji</span></div>
  </div>
</section>
<section class="sec-s" style="padding-top:0;padding-bottom:clamp(90px,10vw,200px)"><div class="eko" data-fade><img class="drop-bg" src="assets/img/water-drop.svg" alt=""><h2 class="d2">Potrebujete našo pomoč?</h2><div><p>Spoznajte ekipo, ki stoji za vrtinami. Pokličite nas ali oddajte povpraševanje.</p>{btn('povprasevanje.html','Pošlji povpraševanje','btn-white')}</div></div></section>'''
page('o-nas.html','o-nas','O nas','Vrtine Palir, največje podjetje za vrtanje vrtin v Sloveniji. Zgodba od leta 1989.', on)

# ------------------------------------------------------------------ GALERIJA
imgs = sorted(os.path.basename(p) for p in glob.glob(os.path.join(SITE,'assets/img/galerija/*.jpg')))
field = ['Vrtanje-vrtin-1.webp','Vrtanje-vrtin-3.webp','Vrtanje-vrtin-4.webp','Z80_0905_resize.jpg','Z80_1061_resize.jpg','Z80_1105_resize.jpg','Sistem-za-namakanje-Miholic.webp','montaza1.webp','montaza5.webp','Z80_1118_resize.jpg','vrtine-palir-ogrevanje2.webp','Z80_1007_resize.jpg']
allimgs = []
for i, f in enumerate(imgs):
    allimgs.append('galerija/' + f)
    if i % 5 == 2 and field: allimgs.append(field.pop(0))
allimgs += field
ga = hero('Galerija', 'Z <span class="blue">terena.</span>', 'Vrtine, geosonde in kotlovnice, ki smo jih izvedli po vsej Sloveniji.')
ga += f'<section class="sec-s wrap" style="padding-top:0;padding-bottom:clamp(90px,10vw,200px)"><div class="gal" id="gal" data-imgs=\'{json.dumps(allimgs)}\'></div></section>'
page('galerija.html','galerija','Galerija','Fotografije izvedenih vrtin in geotermalnih sistemov.', ga)

# ------------------------------------------------------------------ FAQ
faq = json.load(open(os.path.join(ROOT,'source/faq.json'), encoding='utf-8'))
qas = ''.join(f'<div class="qa" data-c="{q["c"] or "cena"}"><button>{q["q"]}<i>{PLUS}</i></button><div class="a"><div>{q["a"]}</div></div></div>' for q in faq)
fq = hero('Pogosta vprašanja', 'Pogosta <span class="blue">vprašanja.</span>', 'Zbrali smo vprašanja, ki najbolj zanimajo naše stranke. Če odgovora ne najdete, nas kontaktirajte, z veseljem vam bomo pomagali.', btn('povprasevanje.html','Vprašajte nas') + '<a class="btn btn-ghost" href="tel:+38631383668">031 383 668</a>')
fq += f'''<section class="sec-s wrap" style="padding-top:0;padding-bottom:clamp(90px,10vw,200px)"><div class="faq">
  <div class="faq-cats"><button class="on" data-c="">Vsa vprašanja</button><button data-c="cena">Cena, subvencije in paketi</button><button data-c="geo">Geotermalna energija</button><button data-c="potek">Potek dela in dokumentacija</button><button data-c="ogrevanje">Vrtine za ogrevanje</button></div>
  <div id="faqList">{qas}</div></div></section>'''
page('pogosta-vprasanja.html','faq','Pogosta vprašanja','Odgovori na pogosta vprašanja o vrtinah, geotermalnem ogrevanju, paketih in dokumentaciji.', fq)

# ------------------------------------------------------------------ POVPRASEVANJE
def opt(name, val, txt, wide=False, req=True):
    return f'<label class="opt{" wide" if wide else ""}"><input type="radio" name="{name}" value="{val}"{" required" if req else ""}><span>{txt}</span></label>'
pv = f'''<section class="phero" style="padding-bottom:clamp(90px,10vw,200px)">
  <p class="crumbs"><a href="index.html">Domov</a><span>/</span><span>Povpraševanje</span></p>
  <div class="form-wrap">
    <div class="form-side">
      <h1 class="d1" style="font-size:clamp(48px,6vw,140px)">Kaj lahko storimo <span class="blue">za vas?</span></h1>
      <div class="frame"><img src="assets/img/Z80_1088_resize.jpg" alt="Svetovanje stranki"></div>
      <p class="lead">Vrtina za ogrevanje vam dolgoročno nudi cenovno najugodnejšo in energijsko izjemno učinkovito rešitev, ki lahko zniža stroške ogrevanja do 80 %. Vrtina za vodo pa lastno oskrbo s pitno vodo, namakanje iz lastnega zajetja, ponikanje ali tehnološko vodo.</p>
    </div>
    <form class="fcard" id="inq" novalidate onsubmit="return false">
      <div class="fprog"><i></i><i></i><i></i><i></i></div>
      <div class="fstep"><h3>Kakšno vrtino potrebujete?</h3><div class="opts">{opt('tip','ogrevanje','Vrtina za ogrevanje')}{opt('tip','voda','Vrtina za vodo')}</div></div>
      <div class="fstep">
        <div data-for="ogrevanje"><h3>Za kakšen objekt želite ogrevanje?</h3><div class="opts">{opt('objekt','stan','Stanovanjski objekt')}{opt('objekt','posl','Poslovna stavba')}{opt('objekt','drugo','Drugo',True)}</div>
        <h3>Kakšne so vaše toplotne potrebe?</h3><div class="opts">{opt('potrebe','17','Do 17.000 kWh/a ali do 2000 l kurilnega olja letno',True,False)}{opt('potrebe','20','Do 20.000 kWh/a ali do 2300 l kurilnega olja letno',True,False)}{opt('potrebe','21','Do 21.000 kWh/a ali do 2500 l kurilnega olja letno',True,False)}{opt('potrebe','drugo','Drugo ali ne vem',True,False)}</div></div>
        <div data-for="voda"><h3>Za kakšen namen želite vodo?</h3><div class="opts">{opt('namen','namakanje','Za namakanje',False,False)}{opt('namen','kmetijstvo','Za kmetijstvo',False,False)}{opt('namen','ponikanje','Za ponikanje',False,False)}{opt('namen','drugo','Drugo',False,False)}</div></div>
      </div>
      <div class="fstep"><h3>Za pregled terena</h3><div class="fields">
        <label>Lokacija vrtanja *<input name="lokacija" required placeholder="Kraj ali naslov"></label><label>Št. parcele<input name="parcela"></label>
        <label class="wide">Imate kakšno sporočilo za nas?<textarea name="sporocilo"></textarea></label>
        <label class="wide">Priponka (gif, jpeg, png, pdf, doc)<input type="file" name="priponka"></label></div></div>
      <div class="fstep"><h3>Kontaktni podatki</h3><div class="fields">
        <label class="wide">Ime in priimek *<input name="ime" required autocomplete="name"></label>
        <label>Telefonska številka *<input name="tel" required type="tel" autocomplete="tel"></label><label>E-mail naslov *<input name="email" required type="email" autocomplete="email"></label>
        <label>Naslov *<input name="naslov" required autocomplete="street-address"></label><label>Pošta *<input name="posta" required></label></div></div>
      <div class="fnav"><button type="button" class="btn btn-ghost" id="fBack">Nazaj</button><button type="button" class="btn btn-blue" id="fNext">Naprej</button></div>
    </form>
    <template id="fDone"><div class="fdone"><svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3"><circle cx="32" cy="32" r="29"/><path d="M20 33l8 8 16-17"/></svg><h3 class="d3">Uspešno ste poslali povpraševanje.</h3><p class="lead" style="margin-top:16px">Odgovorili vam bomo v najkrajšem možnem času.</p></div></template>
  </div>
</section>'''
page('povprasevanje.html','povprasevanje','Povpraševanje','Brezplačna ponudba za vrtino za vodo ali ogrevanje.', pv)
print('ok')
