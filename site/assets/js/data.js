window.PALIR = {
  refs: [
    {s:'kamnik', t:'Sistem za ogrevanje z geosondo in toplotno črpalko v okolici Kamnika', c:'ogrevanje', img:'Sistem-za-ogrevanje-z-geosondo-in-toplotno-crpalko-v-okolici-Kamnika.webp'},
    {s:'geotermalna', t:'Sistem za ogrevanje s pomočjo geotermalne energije', c:'ogrevanje', img:'Sistem-za-ogrevanje-s-pomocjo-geotermalne-energije-1.webp'},
    {s:'kranj', t:'Sistem za ogrevanje novogradnje v okolici Kranja', c:'ogrevanje', img:'Sistem-za-ogrevanje-novogradnje-v-okolici-Kranja.webp'},
    {s:'eurosad', t:'Sistem za namakanje sadovnjaka Eurosad', c:'voda', img:'Sistem-za-namakanje-sadovnjaka-Eurosad.webp',
      srv:'Vodnjaška vrtina za potrebe namakanja sadovnjaka',
      d:'Izvedli smo vrtanje vodnjaške črpalne vrtine za potrebe namakanja sadovnjaka. S pomočjo lastnega dostopa do podzemne vode se je nato izvedel velik namakalni sistem na lokaciji Kostanjevica pri Krki podjetja Eurosad d.o.o.'},
    {s:'sadovnjak', t:'Sistem za namakanje sadovnjaka', c:'voda', img:'Sistem-za-namakanje-sadovnjaka.webp'},
    {s:'miholic', t:'Sistem za namakanje Miholič', c:'voda', img:'Sistem-za-namakanje-Miholic.webp'},
    {s:'arja-vas', t:'Sistem za namakanje hmelja v Arji vasi', c:'voda', img:'Sistem-za-namakanje-hmelja-v-Arji-vasi.webp'},
    {s:'stanovanjska', t:'Sistem za izrabo geotermalne energije za novo stanovanjsko hišo in obstoječi objekt', c:'ogrevanje', img:'Sistem-za-izrabo-geotermalne-energije-za-novo-stanovanjsko-hiso-in-obstojeci-objekt.webp'},
    {s:'vrtac', t:'Sistem vrtin za toplotno črpalko voda-voda za Avtohišo Vrtač iz Kranja', c:'ogrevanje', img:'Sistem-vrtin-za-toplotno-crpalko-voda-voda-za-Avtohiso-Vrtac-iz-Kranja.webp'},
    {s:'preddvor', t:'Sistem vrtin za ogrevanje voda-voda v okolici Preddvora', c:'ogrevanje', img:'Sistem-vrtin-za-ogrevanje-voda-voda-v-okolici-Preddvora.webp'},
    {s:'kasaze', t:'Sistem vrtin v Kasazah za namen ureditve oroševalnega sistema', c:'voda', img:'Sistem-vrtin-v-Kasazah-za-namen-ureditve-orosevalnega-sistema.webp',
      srv:'Izvedba 15 vrtin za Mirosan d.o.o.',
      d:'Izvedli smo 15 črpalnih vrtin za namen ureditve oroševalnega sistema podjetja Mirosan d.o.o.'},
    {s:'dornava', t:'Sistem namakalnega sistema za Hmelj Dornava', c:'voda', img:'Sistem-namakalnega-sistema-za-Hmelj-Dornava.webp', img2:'Sistem-namakalnega-sistema-za-Hmelj-Dornava-2.webp',
      srv:'Izvedba vodnjaških vrtin za vodo',
      d:'Izvedene so bile tri vodnjaške črpalne vrtine premera fi 180 mm za namen ureditve namakalnega sistema na hmeljišču.'},
    {s:'dve-geosondi', t:'Izvedba vrtanja in vgradnja dveh geosond', c:'ogrevanje', img:'Izvedba-vrtanja-in-vgradnja-dveh-geosond.webp'}
  ],
  cat:{voda:'Vrtine za vodo', ogrevanje:'Vrtine za ogrevanje'},
  gains:{
    voda:['Namakanje zemljišč iz lastnega zajetja','Hitra povrnitev investicije','Lastna oskrba z vodo'],
    ogrevanje:['Do 80 % nižji stroški ogrevanja','Uporaba obnovljivih virov energije','Celoletno samostojno ogrevanje']
  },
  pk:{
    geo:{name:'Geotermalni paket', sys:'Sistem zemlja-voda', items:[
      {n:'ETERA S', kw:'2 do 9 kW', boost:'10 kW', probe:'180 do 240 m', hp:'KRONOTERM ETERA S-1 HT/HK UF E'},
      {n:'ETERA M', kw:'3 do 12 kW', boost:'13 kW', probe:'320 do 360 m', hp:'KRONOTERM ETERA M-1 HT/HK 3F E', shaft:true},
      {n:'ETERA L', kw:'5 do 18 kW', boost:'20 kW', probe:'400 do 480 m', hp:'KRONOTERM ETERA L-1 HT/HK 3F E', shaft:true}]},
    hyd:{name:'Hidrotermalni paket', sys:'Sistem voda-voda', items:[
      {n:'ETERA S', kw:'2 do 9 kW', boost:'10 kW', probe:'do 30 m', hp:'KRONOTERM ETERA S-1 HT/HK UF E'},
      {n:'ETERA M', kw:'3 do 12 kW', boost:'13 kW', probe:'do 30 m', hp:'KRONOTERM ETERA M-1 HT/HK 3F E'},
      {n:'ETERA L', kw:'5 do 18 kW', boost:'20 kW', probe:'do 30 m', hp:'KRONOTERM ETERA L-1 HT/HK 3F E'}]}
  }
};
