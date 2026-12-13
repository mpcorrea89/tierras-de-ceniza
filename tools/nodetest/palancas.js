// Prueba del módulo «palancas» con el motor real en Node (lab53_palancas).
const {R,sets}=require('./harness.js');
let fails=0;const ok=(c,t)=>{console.log((c?'  ✓ ':'  ✗ ')+t);if(!c)fails++;};
const start=mode=>{R(`loadBundled('lab53_palancas');draft=newDraft();newGame({name:'B',gender:'f',stats:{fuerza:5,destreza:5,aguante:4,suerte:4},skill:RULES.skills[0].id,spells:[],bond:null,mode:'${mode}',diff:'Normal'});render();`);};
const page=()=>{sets.length=0;R('render()');return sets.filter(x=>typeof x==='string').join(' ');};
const st=()=>R('JSON.stringify(G.lv[2])');
start('relato');
ok(R('lvOn(book.nodes[2])'),'módulo encendido en el laboratorio');
ok(R('lvNames(book.nodes[2]).join()')==='Sol,Luna,Estrella,Ola','4 palancas con nombre');
R('enterNode(2)');ok(R('G.lv[2].pos.join()')==='0,1,0,0','posición inicial (Luna arriba)');
ok(!page().includes('Colocar según la pista'),'sin la pista no aparece «Colocar según la pista»');
R('lvPull()');ok(/oyes 1 chasquido de 4/.test(R('G.lv[2].last')),'al accionar mal: cuántas están en su sitio ('+R('G.lv[2].last')+')');
const hp=R('G.hp');ok(R('G.hp')===hp&&!R('G.lv[2].res'),'Relato: sin trampa y sin límite');
R('lvFlip(0);lvFlip(1);lvFlip(2)');ok(R('G.lv[2].pos.join()')==='1,0,1,0','Relato: las palancas (también la dura) se mueven con un toque');
R('lvPull()');ok(R('G.lv[2].res')==='win'&&page().includes('lvGo()'),'combinación correcta: se abre');
R('lvGo()');ok(R('G.node')===3,'pasar lleva a win (§3)');
// pista
start('relato');R('enterNode(5)');R('enterNode(2)');ok(page().includes('Colocar según la pista'),'con la pista aparece «Colocar según la pista»');
R('lvHint();lvPull()');ok(R('G.lv[2].res')==='win','la pista coloca bien las palancas');
// Táctico: trampa, intentos y lose
start('tactico');R("delete G.clues['c_dardos']");R('enterNode(2)');const h0=R('G.hp');R('lvPull()');ok(R('G.hp')===h0-2,'Táctico: fallar lanza dardos (−2)');
ok(page().includes('2d6'),'Táctico: la Estrella dura muestra 2d6 + Fuerza ≥ 9');
R('lvPull();lvPull()');ok(R('G.lv[2].res')==='lose','tres fallos traban el mecanismo');R('lvGo()');ok(R('G.node')===4,'trabado lleva a lose (§4), que sigue a otro camino');
start('tactico');R('enterNode(2)');const h1=R('G.hp');R('lvPull()');ok(R('G.hp')===h1&&/esquivas/.test(R('G.lv[2].last')),'con la advertencia esquivas los dardos');
R('G.hp=1;lvPull()');ok(R('G.hp')===1,'la trampa nunca mata');
// Pulso: el botón lleva al muro
start('pulso');R('enterNode(2)');ok(page().includes('lvPanel()'),'Pulso: «Ir al muro de las palancas»');
ok(R('JSON.stringify(snapObj()).includes("\\"lv\\"")'),'las palancas se guardan');
start('relato');R("RULES.modules=['cerraduras']");R('enterNode(2)');ok(!page().includes('lvPull()'),'módulo apagado: no aparecen las palancas');
console.log(fails?fails+' fallos':'palancas: todo bien');process.exitCode=fails?1:0;
// Explicación de la palanca dura (pide, tienes, ritmo)
try{const t=R("lvHardTxt(book.nodes[2],lvNames(book.nodes[2]))");console.log((/pide .+ 9 y tú tienes/.test(t)&&/despacio/.test(t)?'  ✓ ':'  ✗ ')+'la palanca dura explica cuánto pide y a qué ritmo: '+t);if(!(/pide .+ 9 y tú tienes/.test(t)))process.exitCode=1;}catch(e){console.log('  ✗ lvHardTxt: '+e.message);process.exitCode=1;}
