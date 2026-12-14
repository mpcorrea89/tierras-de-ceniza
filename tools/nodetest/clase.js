// La clase en la biblioteca: +2 a sus dos atributos y un cambio único de hasta 3 puntos.
const {R}=require('./harness.js');let fails=0;
const ok=(c,m)=>{console.log((c?'  ✓ ':'  ✗ ')+m);if(!c)fails++;};
R("G=null;draft=newDraft();draft.gender='f';startGame()");
ok(R('clsList().length')===4,'hay cuatro clases');
ok(R('[329,334,335,336,337,338].every(i=>book.nodes[i])'),'la mesa de los tubos y los cuatro discos existen');
ok(R('book.nodes[321].choices.some(c=>c.to===329)'),'se llega a la mesa desde la nave de la biblioteca');
R('enterNode(336)');ok(R('G.clase')==='arquero','tomar el disco de la hoja de sauce te hace arquero');
ok(R('G.stats.destreza')===6&&R('G.stats.inteligencia')===6&&R('G.stats.fuerza')===4,'arquero: Destreza e Inteligencia suben de 4 a 6');
ok(R('lvTxt()').startsWith('Arquero'),'la ficha muestra la clase');
ok(R('canMove()')&&R('G.moveLeft')===3,'puedes mover hasta 3 puntos');
ok(R('moveHTML()').includes('moveStat'),'aparece el panel para mover puntos');
R('moveStat("carisma");moveStat("destreza")');ok(R('G.stats.carisma')===3&&R('G.stats.destreza')===7&&R('G.moveLeft')===2,'mover un punto de Carisma a Destreza');
R('moveStat("suerte");moveStat("suerte")');ok(R('G.stats.suerte')===4&&R('G.moveLeft')===2&&!R('G.moveFrom'),'tocar dos veces el mismo atributo cancela');
const hp0=R('G.maxHp');R('moveStat("temple");moveStat("aguante")');ok(R('G.stats.aguante')===5&&R('G.maxHp')===hp0+2,'subir Aguante sube la vida máxima');
R('moveDone()');ok(!R('canMove()')&&R('moveHTML()')==='','«Así me quedo» cierra el cambio para siempre');
R('enterNode(335)');ok(R('G.clase')==='arquero'&&R('G.stats.fuerza')===4,'un segundo disco no cambia la clase');
ok(R('book.nodes[329].choices.filter(c=>c.to===334).every(c=>c.req&&c.req.some(q=>q.not&&q.item==="v_sello_tomado"))'),'el cajón solo se abre si no tomaste un disco');
// tope de atributos
R("G=null;draft=newDraft();draft.gender='m';startGame();G.stats.fuerza=statCap()-1");R('enterNode(335)');
ok(R('G.stats.fuerza')===R('statCap()')&&R('G.stats.aguante')===6,'el bono no pasa del tope');
R('G.moveFrom=null;moveStat("aguante");moveStat("fuerza")');ok(R('G.stats.fuerza')===R('statCap()')&&R('G.moveLeft')===3,'no se mueve un punto a un atributo en el tope');
R('G.stats.carisma=1;G.moveFrom=null;moveStat("carisma")');ok(!R('G.moveFrom'),'no se quita de un atributo en 1');
console.log(fails?fails+' fallos':'todo bien');process.exit(fails?1:0);
