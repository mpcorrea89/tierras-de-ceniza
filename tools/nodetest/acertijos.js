// Prueba de los diez acertijos (labs 54 a 63) con el motor real en Node.
const {R,sets}=require('./harness.js');
let fails=0;const ok=(c,t)=>{console.log((c?'  ✓ ':'  ✗ ')+t);if(!c)fails++;};
let MODS=null;const start=(lab,mode,st)=>{R(`loadBundled('${lab}');`);if(!MODS)MODS=R('JSON.stringify(RULES.modules)');R(`RULES.modules=${MODS};draft=newDraft();newGame({name:'B',gender:'f',stats:${JSON.stringify(st||{fuerza:5,destreza:5,aguante:4,suerte:4})},skill:RULES.skills[0].id,spells:[],bond:null,mode:'${mode}',diff:'Normal'});render();`);};
const page=()=>{sets.length=0;R('render()');return sets.filter(x=>typeof x==='string').join(' ');};
const S=k=>R(`JSON.stringify(pzSt('${k}'))`);
(async()=>{
// 1 secuencia
console.log('— Ordenar una secuencia');
start('lab54_secuencia','relato');R('enterNode(2)');ok(page().includes('sqTap('),'Relato: botones para tocar las piezas');
ok(R("sqPieces(book.nodes[2].sequence).join()")!=='Flor,Sol,Hoja seca,Copo de nieve','las piezas aparecen desordenadas');
R("sqTap('Flor');sqTap('Hoja seca')");ok(/acertaste 1 de 4/.test(R("pzSt('sequence').last")),'al equivocarse dice cuántas acertó');
R("['Flor','Sol','Hoja seca','Copo de nieve'].forEach(sqTap)");ok(R("pzSt('sequence').res")==='win','orden correcto: se abre');R("pzGo('sequence')");ok(R('G.node')===5,'lleva a win (§5)');
start('lab54_secuencia','tactico');R("delete G.clues['c_estaciones']");R('enterNode(2)');const h0=R('G.hp');R("sqTap('Sol')");ok(R('G.hp')===h0-2,'Táctico: fallar dispara la trampa (−2)');
R("sqTap('Sol');sqTap('Sol')");ok(R("pzSt('sequence').res")==='lose','tres fallos: se cierra');R("pzGo('sequence')");ok(R('G.node')===6,'lleva a lose (§6), otro camino');
start('lab54_secuencia','tactico');R('enterNode(4);enterNode(2)');ok(page().includes('sqHint()'),'con la pista aparece «Seguir la pista»');R('sqHint()');ok(R("pzSt('sequence').res")==='win','la pista lo resuelve');
start('lab54_secuencia','pulso');R('enterNode(2)');ok(page().includes('sqPanel()'),'Pulso sin repetidas: repisa para arrastrar');
R('enterNode(3)');ok(page().includes('sqTap(')&&!page().includes('sqPanel()'),'Pulso con notas repetidas: se tocan en orden');
R("['Grave','Aguda','Media','Aguda'].forEach(sqTap)");ok(R("pzSt('sequence').res")==='win','las campanas con repetición se resuelven');
// 2 descifrar
console.log('— Descifrar un mensaje');
start('lab55_descifrar','relato');R('enterNode(2)');const enc=R('ciEnc(book.nodes[2].cipher)');ok(enc.startsWith('ÑD ÑÑDYH'),'el texto se ve cifrado: '+enc);
R('ciShift(1)');R('ciRead(pzSt("cipher").s)');ok(R("pzSt('cipher').res")===null&&/sentido/.test(R("pzSt('cipher').last")),'clave equivocada: no tiene sentido');
R('ciRead(3)');ok(R("pzSt('cipher').res")==='win'&&R("!!G.clues['c_carta']"),'clave correcta: ganas la pista con el mensaje');
start('lab55_descifrar','relato');R('enterNode(4);enterNode(2)');ok(page().includes('Usar la clave'),'con la nota aparece «Usar la clave»');
R('enterNode(3)');ok(R("ciMap(ciEnc(book.nodes[3].cipher),-1,true)")==='QUIEN LEE AL REVES ENTRA','el espejo se lee al revés');R('ciRead(-1)');ok(R("pzSt('cipher').res")==='win','espejo resuelto');
start('lab55_descifrar','pulso');R('enterNode(2)');ok(page().includes('ciPanel()'),'Pulso: girar la rueda de letras');
start('lab55_descifrar','tactico');R('enterNode(2)');ok(page().includes('ciStudy()'),'Táctico: estudiar el patrón con una tirada');
R('rollGroups=async()=>[[6,6]]');await R('ciStudy()');ok(/corrida 3 lugares/.test(R("pzSt('cipher').last")),'estudiar bien revela la clave');
// 3 mapa
console.log('— Instrucciones de un mapa');
start('lab56_mapa','relato');R('enterNode(2)');ok(page().includes('trMove(0,-1)'),'Relato: flechas para moverse');
R('trMove(0,-1);trDig()');ok(/Tibio|Caliente|Frío/i.test(R("pzSt('treasure').last")),'cavar mal da frío, tibio o caliente: '+R("pzSt('treasure').last"));
R('trMove(0,-1);trMove(0,-1);trMove(1,0);trMove(1,0)');ok(R("pzSt('treasure').at.join()")==='4,3','se llega a la casilla del mapa');const g0=R('G.gold');R('trDig()');ok(R("pzSt('treasure').res")==='win'&&R('G.gold')===g0+20,'cavar en el lugar correcto: cofre y 20 monedas');
start('lab56_mapa','pulso');R('enterNode(2)');ok(page().includes('trPanel()'),'Pulso: seguir el mapa con el dedo');
start('lab56_mapa','tactico');R('enterNode(2)');R('trDig();trDig();trDig()');ok(R("pzSt('treasure').res")==='lose','tres pozos vacíos: sube la marea');
// 4 contrarreloj
console.log('— Contrarreloj por turnos');
start('lab57_contrarreloj','tactico');R('enterNode(2)');ok(R('G.cd&&G.cd.left')===4,'al entrar empieza la cuenta (4 turnos)');ok(page().includes('El agua sube'),'se ve la barra de tiempo');
R('enterNode(4);enterNode(5);enterNode(6)');ok(R('G.cd')===null&&R('G.node')===6,'llegar a la escotilla detiene la cuenta');
start('lab57_contrarreloj','tactico');R('enterNode(2);enterNode(3);enterNode(2);enterNode(3)');ok(R('G.cd.left')===1,'cada paso gasta un turno');R('enterNode(2)');ok(R('G.node')===7&&R('G.cd')===null,'se acaba el tiempo: te lleva al 7 (otro camino)');
start('lab57_contrarreloj','relato');R('enterNode(2)');ok(R('G.cd.left')===6,'Relato: dos turnos más');
start('lab57_contrarreloj','tactico');R("RULES.modules=[]");R('enterNode(2)');ok(R('G.cd')==null,'módulo apagado: sin cuenta');
// 5 pistas
console.log('— Pistas graduales');
start('lab58_pistas','tactico');R('enterNode(2)');ok(page().includes('Pedir una pista (1 de 3)'),'botón de pista 1 de 3');R('hnShow()');ok(page().includes('Piensa en algo')&&page().includes('2 de 3')&&page().includes('1 monedas'),'muestra la primera y ofrece la segunda con costo');
const gg=R('G.gold');R('hnShow()');ok(R('G.gold')===gg-1,'la segunda cuesta 1 moneda');
start('lab58_pistas','relato');R('enterNode(2)');const g2=R('G.gold');R('hnShow();hnShow();hnShow()');ok(R('G.gold')===g2&&page().includes('Es de metal'),'Relato: gratis y llegan todas');
// 6 juicio
console.log('— Presentar una prueba');
start('lab59_juicio','tactico');R('enterNode(4)');ok(page().includes('Afirmación 1 de 3'),'se ve la primera afirmación');
R("tlCheck('c:c_sacos')");ok(R("pzSt('trial').tries")===1,'prueba equivocada gasta un intento');
R('enterNode(2);enterNode(3);enterNode(4)');ok(page().includes('Recibo sellado')&&page().includes('tlCheck'),'las pruebas juntadas aparecen como opciones');
R("tlCheck('c:c_balanza');tlCheck('c:c_sacos');tlCheck('i:recibo sellado')");ok(R("pzSt('trial').res")==='win','tres pruebas correctas: ganas el juicio');R("pzGo('trial')");ok(R('G.node')===5,'lleva al veredicto');
start('lab59_juicio','pulso');R('enterNode(4)');ok(page().includes('tlPanel()'),'Pulso: arrastrar la prueba');
// 7 deducción
console.log('— Deducción y acusación');
start('lab60_deduccion','tactico');R('enterNode(4)');ok(page().includes('ddCycle('),'huecos que se tocan para cambiar');
R("pzSt('deduce').f={culpable:'La criada',objeto:'el vino',lugar:'la cocina'};ddAccuse()");ok(/Casi/.test(R("pzSt('deduce').last")),'una pieza mal: «Casi»');
R("pzSt('deduce').f={culpable:'El mozo',objeto:'el pan',lugar:'la bodega'};ddAccuse()");ok(/Algo no encaja/.test(R("pzSt('deduce').last")),'dos mal: «Algo no encaja»');
R("pzSt('deduce').f={culpable:'La criada',objeto:'el vino',lugar:'la bodega'};ddAccuse()");ok(R("pzSt('deduce').res")==='win','acusación correcta');
R("ddCycle('culpable')");ok(R("pzSt('deduce').f.culpable")==='La criada','ya resuelta, no se cambia');
start('lab60_deduccion','pulso');R('enterNode(4)');ok(page().includes('ddPanel()'),'Pulso: arrastrar fichas');
// 8 trampa
console.log('— Desactivar una trampa');
start('lab61_trampa','relato');R('enterNode(2)');ok(page().includes('Desarmar con cuidado'),'Relato: se desarma sola');
start('lab61_trampa','tactico');R("delete G.clues['c_hilo']");R('enterNode(2)');ok(page().includes('3 pasos de 2d6'),'Táctico: tres pasos de tirada');
R('rollGroups=async()=>[[6,6]]');await R('dsTac()');ok(R("pzSt('disarm').res")==='win','tiradas buenas: desarmada');
start('lab61_trampa','tactico');R("delete G.clues['c_hilo']");R('enterNode(2)');const h3=R('G.hp');R('rollGroups=async()=>[[1,1]]');await R('dsTac()');ok(R('G.hp')===h3-3,'falla un paso: salta la trampa (−3)');
await R('dsTac()');ok(R("pzSt('disarm').res")==='lose','dos fallos: se traba y hay otro camino');
start('lab61_trampa','pulso');R('enterNode(2)');ok(page().includes('dsPanel()'),'Pulso: pulso firme por el canal');
// 9 oficio
console.log('— Forja o pesca');
start('lab62_oficio','relato');R('enterNode(2)');R("pzWin('craft','ok')");ok(R("G.inv.some(i=>i.name==='Hoja templada')"),'Relato: sale la hoja templada');
start('lab62_oficio','tactico');R('enterNode(2)');R('rollGroups=async()=>[[6,6]]');await R('crTac()');ok(R("G.inv.some(i=>i.name==='Hoja maestra')"),'Táctico con 4 de más: hoja maestra');
start('lab62_oficio','tactico');R('enterNode(3);G.stats.destreza=0');R('rollGroups=async()=>[[1,1]]');await R('crTac()');ok(R("pzSt('craft').res")==='lose','Táctico fallido: no sale, otro camino');
start('lab62_oficio','pulso');R('enterNode(3)');ok(page().includes('crPanel()')&&page().includes('Pescar'),'Pulso: pesca al ritmo');
// 10 dados
console.log('— Dados de taberna');
start('lab63_dados','tactico',{fuerza:5,destreza:5,aguante:4,suerte:4});R('enterNode(2)');ok(page().includes('Jugar con El barquero'),'se puede jugar teniendo la apuesta');
R('dcStart()');ok(R("pzSt('dice').me.length")===3&&R("pzSt('dice').re")===1,'tres dados y una nueva tirada con Suerte 4');
R('dcKeep(0)');const kept=R("pzSt('dice').me[0]");R('dcReroll()');ok(R("pzSt('dice').me[0]")===kept&&R("pzSt('dice').re")===0,'el dado guardado no cambia');
const gd=R('G.gold');R('dcStand()');const res=R("pzSt('dice').res");ok(['win','lose','tie'].includes(res)&&(res==='win'?R('G.gold')===gd+5:res==='lose'?R('G.gold')===gd-5:R('G.gold')===gd),'al plantarse se paga la apuesta ('+res+')');
start('lab63_dados','tactico',{fuerza:5,destreza:5,aguante:4,suerte:6});R('enterNode(2);dcStart()');ok(R("pzSt('dice').re")===2,'Suerte 6: dos nuevas tiradas');
start('lab63_dados','tactico');R('G.gold=2;enterNode(2)');ok(page().includes('disabled'),'sin oro para la apuesta no se puede jugar');
start('lab63_dados','pulso');R('enterNode(2)');ok(page().includes('dcPanel()'),'Pulso: agitar el cubilete');
// guardado y módulos apagados
ok(R('JSON.stringify(snapObj()).includes("\\"pz\\"")'),'el estado de los acertijos se guarda');
start('lab54_secuencia','relato');R("RULES.modules=['palancas']");R('enterNode(2)');ok(!page().includes('sqTap('),'módulo apagado: no aparece la secuencia');
console.log(fails?fails+' fallos':'acertijos: todo bien');process.exitCode=fails?1:0;
})().catch(e=>{console.log('ERR',e.stack.slice(0,800));process.exitCode=1;});
