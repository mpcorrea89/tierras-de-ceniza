// Prueba del módulo «examinar» con el motor real en Node (lab52_examinar).
const {R,sets}=require('./harness.js');
let fails=0;const ok=(c,t)=>{console.log((c?'  ✓ ':'  ✗ ')+t);if(!c)fails++;};
const start=mode=>{R(`loadBundled('lab52_examinar');draft=newDraft();newGame({name:'B',gender:'f',stats:{fuerza:5,destreza:5,aguante:4,suerte:4},skill:RULES.skills[0].id,spells:[],bond:null,mode:'${mode}',diff:'Normal'});render();`);};
const html=()=>{sets.length=0;R('render()');return sets.filter(x=>typeof x==='string'&&x.includes('Examinar')).pop()||'';};
const read=()=>{sets.length=0;R('render()');return sets.filter(x=>typeof x==='string').join(' ');};
start('relato');
ok(R("exOn(book.nodes[2])"),'módulo encendido en el laboratorio');
ok(R('book.nodes[2].spots.length')===5,'5 puntos leídos en §2');
R('enterNode(2)');let h=html();
ok(h.includes('exLook(0)')&&!h.includes('exLook(4)'),'el punto oculto no se ve sin la pista');
R('exLook(0)');ok(R("'c_rayas' in G.clues"),'el Catre da la pista c_rayas');
ok(html().includes('exLook(4)'),'con la pista aparece «Nombre en la pared»');
ok(read().includes('muesca con tres rayas'),'lo encontrado queda escrito en la página');
const hp=R('G.hp');R('exLook(1)');ok(R('G.inv.some(i=>i.name==="Llave de hierro"&&i.type==="key")')&&R('G.hp')===hp,'Arcón: llave y la aguja se esquiva con la advertencia');
R('exLook(2)');ok(R('G.gold')>=4,'Relato: la Mesa da el oro sin prueba (oro '+R('G.gold')+')');
R('exLook(3)');ok(read().includes('enterNode(3)'),'la Grieta con Linterna abre el paso al 3');
R('exLook(0)');ok(R('Object.keys(G.spots[2]).length')===4,'cada punto se mira una sola vez');
ok(R('book.nodes[2].choices.map(c=>canTake(c))[1]')===true,'la llave abre la opción de la reja');
// trampa sin advertencia
start('relato');R("delete G.clues['c_aguja']");R('enterNode(2)');const hp2=R('G.hp');R('exLook(1)');ok(R('G.hp')===hp2-3,'sin la advertencia la aguja quita 3 ('+hp2+'→'+R('G.hp')+')');
R('G.hp=2');R('G.spots[2]={}');R('exLook(1)');ok(R('G.hp')===1,'la trampa nunca mata (queda en 1)');
// Táctico: prueba con dados
start('tactico');R('enterNode(2)');ok(html().includes('2d6'),'Táctico: la Mesa muestra 2d6 + Destreza ≥ 8');
// Ilustración de la escena
ok(R('book.nodes[2].scene')==='lab_celda'&&R("!(typeof SCENES==='object'&&SCENES['lab_celda'])"),'la celda declara @scene sin imagen: la lupa usa un fondo liso');
ok(R('book.nodes[2].spots[2].en')==='83,49','la Mesa dice dónde está en el dibujo (en=83,49)');
// Pulso: la lupa
start('pulso');R('enterNode(2)');ok(html().includes('búscalo con la lupa'),'Pulso: la Mesa pide buscar con la lupa');
sets.length=0;let thrown=null;try{R('globalThis._lp=exLupa(book.nodes[2].spots[2],5,8)');}catch(e){thrown=e;}
ok(!thrown&&sets.some(x=>typeof x==='string'&&x.includes('excv')&&x.includes('Dejarlo')),'Pulso: se abre la lupa con su vela y «Dejarlo»'+(thrown?' ('+thrown.message+')':''));
// sin linterna
start('relato');R('enterNode(4)');h=html();ok(h.includes('Está muy oscuro')&&h.includes('disabled'),'sin Linterna la Grieta queda bloqueada');
// guardado
ok(R('JSON.stringify(snapObj()).includes("spots")'),'lo examinado se guarda');
// apagado
start('relato');R("RULES.modules=['cerraduras']");R('enterNode(2)');ok(!html().includes('exLook('),'módulo apagado: no aparece Examinar');
console.log(fails?fails+' fallos':'examinar: todo bien');process.exitCode=fails?1:0;
