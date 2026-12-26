/* Comercio (decidido el 26-12): además de la tienda del contrabandista, trueque con la gente de la Rada.
   Ilmo cambia brea por pescado fresco o por un cabo trenzado; Brena cambia comida por leña (una rama quemada).
   La brea ya no está suelta en el banco de Ilmo: se gana con el trueque. Nadie queda sin salida: hay pescado en casa de Brena. */
const TRUEQUE={ilmo:{da:['frasco','Brea'],pide:['Pescado fresco','Cabo trenzado'],si:()=>!tiene('Brea')&&!caso.barca,
  t:'«Brea tengo», dice Ilmo sin dejar la tabla. «Regalada, no. Tráeme pescado fresco o un cabo bueno, y el cubo es tuyo.»',
  ok:'Ilmo sopesa lo que le das, asiente una vez y te pone en las manos un cubo pequeño de brea tibia. «Calienta la juntura antes de untarla», dice. «Si no, no agarra.»'},
 brena:{da:['pan','Cecina'],pide:['Rama quemada'],si:()=>!caso.trBrena,
  t:'«Comida no me sobra», dice Brena, removiendo las brasas. «Leña sí me falta. Tráeme una rama seca y te doy cecina.»',
  ok:'Brena parte la rama contra la rodilla y la echa al fuego. Te da una tira de cecina envuelta en un trapo. «Para el camino», dice.'}};
{const e0=extras;extras=function(g){const L=e0(g),T=TRUEQUE[g.c];if(T&&T.si()){const h=T.pide.find(tiene);L.push(h?op('Cámbiale '+h.toLowerCase()+' por '+T.da[1].toLowerCase(),()=>{gasta(h);toma(T.da);if(g.c==='brena')caso.trBrena=1;caso.trueques=(caso.trueques||0)+1;vive('cambio'+g.c,g.c==='ilmo'?'Le cambié a Ilmo lo que traía por un cubo de brea.':'Le llevé leña a Brena. Me dio de comer.','gente');panel(()=>hoja('<h2>'+g.n+'</h2><p>'+T.ok+'</p>'));},{c:'fuerte',s:'Trueque'}):op('Pregúntale si cambia algo',()=>panel(()=>hoja('<h2>'+g.n+'</h2><p>'+T.t+'</p>'))));}return L;};}
