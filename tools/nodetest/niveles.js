// Atributos fijos en 4, experiencia, niveles y el diario de la noche.
const {R}=require('./harness.js');let fails=0;
const ok=(c,m)=>{console.log((c?'  ✓ ':'  ✗ ')+m);if(!c)fails++;};
R('G=null;draft=newDraft()');
ok(R('Object.values(draft.stats).every(v=>v===4)'),'la ficha trae los siete atributos en 4');
R('randStats()');ok(R('Object.values(draft.stats).every(v=>v===4)')&&R('poolLeft()')===0,'no se pueden repartir ni tirar al crear');
R("draft.gender='m';startGame()");ok(R('G.maxHp')===18&&R('G.gold')===0&&R('G.inv.length')===0,'empiezas con 18 de vida, sin oro y sin objetos');
ok(R('weapon().name')==='Puños','sin arma: puños');
ok(R('dS("destreza")')===6,'en combate, Destreza 4 cuenta como el punto normal');
R('G.msgs=[];gainXp(4)');ok(R('G.lvl')===1,'4 de experiencia: sigues en nivel 1');
R('gainXp(1)');ok(R('G.lvl')===2&&R('G.maxHp')===20&&R('G.pts')===1,'5 de experiencia: nivel 2, +2 de vida y un punto');
ok(!R('canSpend()'),'el punto no se gasta hasta dormir');
R('spendPt("fuerza")');ok(R('G.stats.fuerza')===4,'gastar sin dormir no hace nada');
const safe=R('Object.values(book.nodes).find(n=>n.safe&&!n.test&&!n.combat&&!n.end&&(!n.events||!n.events.length)).id');
R('enterNode('+safe+');G.phase=2;sleepNight()');ok(R('canSpend()'),'al dormir a salvo se abre el diario');
ok(R('diaryHTML()').includes('spendPt'),'el diario muestra los atributos para elegir');
R('spendPt("aguante")');ok(R('G.stats.aguante')===5&&R('G.maxHp')===22&&R('G.pts')===0,'Aguante sube a 5 y la vida máxima a 22');
ok(!R('canSpend()')&&R('diaryHTML()')==='','sin puntos, el diario se cierra');
R('gainXp(100)');ok(R('G.lvl')===6&&R('G.pts')===4,'con mucha experiencia llegas al nivel 6 y no más');
R('G.stats.temple=10');R('G.diaryOpen=true');R('spendPt("temple")');ok(R('G.stats.temple')===10,'ningún atributo pasa de 10');
// experiencia por pelear y por pistas
R("newGame({name:'B',gender:'f',stats:{...draft.stats},skill:null,spells:[],bond:null,mode:'pulso',diff:'Normal'})");
const hn=R('Object.values(book.nodes).find(n=>n.combat&&n.combat.name==="Hollin").id');
R('enterNode('+hn+')');let x0=R('G.xp||0'),cl0=R('Object.keys(G.clues).filter(k=>k.startsWith("m_")).length');R('G.combat.done="win";afterCombat()');
let cl1=R('Object.keys(G.clues).filter(k=>k.startsWith("m_")).length');ok(R('G.xp')-x0>=5&&R('G.xp')-x0===5+(cl1-cl0),'vencer a Hollin da 5 de experiencia');
ok(R('xpCombat("Perro de ceniza")')===2,'cualquier otra pelea da 2');
x0=R('G.xp');R('applyEffect({type:"clue",id:"m_prueba",text:"x"});applyEffect({type:"clue",id:"m_prueba",text:"x"})');ok(R('G.xp')-x0===1,'un misterio nuevo da 1, y repetido no da nada');
x0=R('G.xp');R('applyEffect({type:"clue",id:"q_prueba_ok",text:"x"})');ok(R('G.xp')-x0===2,'una misión cumplida da 2');
console.log(fails?fails+' fallos':'todo bien');process.exit(fails?1:0);
