// Motor de texto sin ilustraciones: ninguna mecánica dibuja láminas ni imágenes; usan icono y nombre.
const {R,sets}=require('./harness.js');
let fails=0;const ok=(c,t)=>{console.log((c?'  ✓ ':'  ✗ ')+t);if(!c)fails++;};
let MODS=null;const start=(lab,mode)=>{R(`loadBundled('${lab}');`);if(!MODS)MODS=R('JSON.stringify(RULES.modules)');R(`RULES.modules=${MODS};draft=newDraft();newGame({name:'B',gender:'f',stats:{fuerza:5,destreza:5,aguante:4,suerte:4},skill:RULES.skills[0].id,spells:[],bond:null,mode:'${mode}',diff:'Normal'});render();`);};
const page=()=>{sets.length=0;R('render()');return sets.filter(x=>typeof x==='string').join(' ');};
console.log('— Sin ilustraciones');
ok(R('Object.keys(PZART).length')===0&&R("pzArt('dice')")==='','no hay láminas');
const cases=[['lab50_candado',3],['lab51_combinar',2],['lab52_examinar',2],['lab53_palancas',2],['lab54_secuencia',2],['lab55_descifrar',2],['lab56_mapa',2],['lab57_contrarreloj',2],['lab58_pistas',2],['lab59_juicio',4],['lab60_deduccion',4],['lab61_trampa',2],['lab62_oficio',2],['lab62_oficio',3],['lab63_dados',2]];
for(const [lab,node] of cases){for(const m of ['tactico','relato']){start(lab,m);R('enterNode('+node+')');const p=page();ok(!/<img\b/.test(p)&&!p.includes('class="pzart'),lab+' §'+node+' ('+m+'): sin imágenes');}}
start('lab63_dados','tactico');R('Math.random=()=>0;enterNode(2);fkStart()');ok(page().includes('class="pzdie'),'los dados siguen con sus puntos');
start('lab56_mapa','relato');R('enterNode(2)');ok(R("trGrid(book.nodes[2].treasure,trPos(),'x')").includes('<polygon points="3,20'),'el mapa del tesoro conserva sus iconos');
ok(R("foeIco('Perro de ceniza')")==='🐺'&&R("foeIco('Nadie')")==='👤','enemigos con icono');
console.log(fails?fails+' fallos':'sin imágenes: todo bien');process.exitCode=fails?1:0;
