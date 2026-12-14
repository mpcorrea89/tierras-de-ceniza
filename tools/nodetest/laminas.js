// Las láminas de cada mecánica: se dibujan en cada laboratorio y un libro con @fondos usa sus imágenes.
const {R,sets}=require('./harness.js');
let fails=0;const ok=(c,t)=>{console.log((c?'  ✓ ':'  ✗ ')+t);if(!c)fails++;};
let MODS=null;const start=(lab,mode)=>{R(`loadBundled('${lab}');`);if(!MODS)MODS=R('JSON.stringify(RULES.modules)');R(`RULES.modules=${MODS};draft=newDraft();newGame({name:'B',gender:'f',stats:{fuerza:5,destreza:5,aguante:4,suerte:4},skill:RULES.skills[0].id,spells:[],bond:null,mode:'${mode}',diff:'Normal'});render();`);};
const page=()=>{sets.length=0;R('render()');return sets.filter(x=>typeof x==='string').join(' ');};
console.log('— Láminas de las mecánicas');
ok(R('Object.keys(PZART).length')===16,'hay 15 láminas y el candado');
const cases=[['lab50_candado',3,'candado'],['lab54_secuencia',2,'sequence'],['lab55_descifrar',2,'cipher'],['lab56_mapa',2,'treasure'],['lab58_pistas',2,'hints'],['lab59_juicio',4,'trial'],['lab60_deduccion',4,'deduce'],['lab61_trampa',2,'disarm'],['lab62_oficio',2,'forge'],['lab62_oficio',3,'fish'],['lab63_dados',2,'dice'],['lab53_palancas',2,'levers']];
for(const [lab,node,k] of cases){start(lab,'tactico');R('enterNode('+node+')');const p=page();const sig=R(`PZART['${k}'].slice(200,260)`);ok(p.includes('class="pzart')&&p.includes(sig),lab+' §'+node+': lámina «'+k+'»');}
start('lab57_contrarreloj','tactico');R('enterNode(2)');ok(page().includes('pzart thin'),'contrarreloj: lámina angosta');
start('lab63_dados','tactico');R('Math.random=()=>0;enterNode(2);fkStart()');ok(page().includes('class="pzdie')&&page().includes('<svg viewBox="0 0 40 40"'),'dados dibujados con sus puntos');
start('lab56_mapa','relato');R('enterNode(2)');ok(R("trGrid(book.nodes[2].treasure,trPos(),'x')").includes('<polygon points="3,20'),'el mapa dibuja la roca');
ok(R("pzArt('dice')").match(/pzP\d+/)[0]!==R("pzArt('dice')").match(/pzP\d+/)[0],'cada lámina tiene sus propios degradados');
R("FONDOS.prueba={taberna:'data:image/webp;base64,AAAA'};book.fondos='prueba'");ok(R("pzArt('dice')").includes('<img src="data:image/webp')&&!R("pzArt('dice')").includes('<svg'),'con @fondos usa la imagen del libro');
ok(R("pzArt('forge')").includes('<svg'),'si falta una imagen, usa la lámina dibujada');
console.log(fails?fails+' fallos':'láminas: todo bien');process.exitCode=fails?1:0;
