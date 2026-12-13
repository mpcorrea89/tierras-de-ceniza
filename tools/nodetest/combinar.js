// Prueba del módulo «combinar» con el motor real en Node (lab51_combinar). Uso: desde tools/nodetest, tras run.sh.
const {R,sets}=require('./harness.js');const vm=require('vm'),fs=require('fs');
let fails=0;const ok=(c,t)=>{console.log((c?'  ✓ ':'  ✗ ')+t);if(!c)fails++;};
const inv=()=>JSON.parse(R('JSON.stringify(G.inv.map(i=>i.name+(i.qty>1?"×"+i.qty:"")))'));
const idx=n=>R(`G.inv.findIndex(i=>i.name===${JSON.stringify(n)})`);
R(`loadBundled('lab51_combinar');draft=newDraft();newGame({name:'B',gender:'f',stats:{fuerza:5,destreza:5,aguante:4,suerte:4},skill:RULES.skills[0].id,spells:[],bond:null,mode:'pulso',diff:'Normal'});`);
R('render()');R('RULES.inventoryLimit=20');ok(R('book.nodes[1].choices.map(c=>canTake(c))[2]')===false,'sin garfio no se puede subir al risco');console.log('  · sección',R('G.node'),'mochila',inv().join(', '));
ok(R('cmbOn()'),'módulo encendido en el laboratorio');
ok(R('book.recipes.length')===6,'6 recetas leídas ('+R('book.recipes.length')+')');
ok(R('cmbKnown(0)')&&!R('cmbKnown(1)'),'la Cataplasma se conoce por la pista; el Polvo no');
// mezcla que no existe
R(`cmbSel=[${idx('Venda')},${idx('Mortero')}];cmbDo()`);ok(/No encajan/.test(R('cmbMsg')),'mezcla inexistente: «No encajan» ('+R('cmbMsg')+')');
// polvo: dos hierbas + mortero, conserva mortero
R(`cmbSel=[${idx('Raíz amarga')},${idx('Salvia')},${idx('Mortero')}];cmbDo()`);ok(inv().includes('Polvo calmante')&&inv().includes('Mortero'),'Polvo calmante y el Mortero se conserva');
// antorcha por descubrimiento en el patio
R('enterNode(2)');R(`cmbSel=[${idx('Aceite')},${idx('Trapo')},${idx('Palo')}];cmbDo()`);ok(inv().includes('Antorcha')&&/Descubres/.test(R('cmbMsg')),'Antorcha descubierta: '+R('cmbMsg'));
ok(!inv().includes('Aceite')&&!inv().includes('Palo'),'los ingredientes se gastan');
// cataplasma con #hierba (salvia), usos=2 → qty 2
R(`cmbPrep(0)`);ok(inv().some(x=>x.startsWith('Cataplasma×2')),'Cataplasma con cualquier #hierba, 2 usos: '+inv().join(', '));
// garfio y separar
R('enterNode(5)');R(`cmbSel=[${idx('Gancho de hierro')},${idx('Cuerda')}];cmbDo()`);ok(inv().includes('Garfio con cuerda'),'Garfio en cualquier orden');
ok(R('book.nodes[1].choices.map(c=>canTake(c))[2]')===true,'con el garfio se abre la opción del risco');
R(`cmbSplit(${idx('Garfio con cuerda')})`);ok(inv().includes('Cuerda')&&inv().includes('Gancho de hierro')&&!inv().includes('Garfio con cuerda'),'separar devuelve Cuerda y Gancho');
// estación: tisana fuera del fuego quema, en §2 funciona
R('enterNode(1)');R(`G.inv=G.inv.filter(i=>i.name!=='Raíz amarga');G.inv.push({type:'material',name:'Raíz amarga',tags:['hierba'],qty:2})`);const hp0=R('G.hp');
R(`cmbSel=[${idx('Raíz amarga')},${idx('Raíz amarga')}];cmbDo()`);ok(/necesitas fuego/.test(R('cmbMsg'))&&R('G.hp')===hp0-1,'sin fuego: necesitas fuego y quema 1 ('+hp0+'→'+R('G.hp')+')');
R('enterNode(2)');sets.length=0;R('render()');const st=sets.filter(x=>typeof x==='string'&&x.includes('Tisana amarga')).pop()||'';
ok(st.includes('cmbPrep('),'en el fogón aparece «Preparar Tisana amarga»');
R(`cmbPrep(${R("book.recipes.findIndex(r=>r.out.name==='Tisana amarga')")})`);ok(inv().includes('Tisana amarga'),'Tisana amarga hecha junto al fuego');
// frasco de aceite deja frasco vacío al gastarse: usar como poción no aplica; probamos deja con useItem en una poción con deja
R(`G.inv=G.inv.filter(i=>i.type!=='material');G.inv.push({type:'potion',name:'Prueba',heal:1,deja:'Frasco vacío'});G.hp=G.maxHp-2;useItem(G.inv.length-1)`);ok(inv().includes('Frasco vacío'),'al gastarse deja Frasco vacío');
// guardado
ok(R('typeof snapObj()')==='object'&&R('JSON.stringify(snapObj()).includes("cmbKnown")'),'el recetario se guarda (cmbKnown)');
// apagado: Cenizas sin módulo no cambia
R(`loadBundled('lab51_combinar');RULES.modules=['cerraduras'];draft=newDraft();newGame({name:'B',gender:'f',stats:{fuerza:5,destreza:5,aguante:4,suerte:4},skill:RULES.skills[0].id,spells:[],bond:null,mode:'pulso',diff:'Normal'});`);
R("sheet='mochila';");sets.length=0;R('renderSheet()');ok(!sets.some(x=>typeof x==='string'&&x.includes('🧪 Combinar')),'módulo apagado: no aparece el botón Combinar');
console.log(fails?fails+' fallos':'combinar: todo bien');process.exitCode=fails?1:0;
