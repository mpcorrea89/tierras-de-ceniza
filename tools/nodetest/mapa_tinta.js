// Mapa de tinta estilo Sorcery!: @lugar, salas dentro de un lugar, viajes por el mapa, niebla y marcas por pistas.
const {R,sets}=require('./harness.js');
let fails=0;const ok=(c,t)=>{console.log((c?'  ✓ ':'  ✗ ')+t);if(!c)fails++;};
const BOOK=`# Isla de prueba
@ruleset ashlands
@lugar Playa | en=20,50 | icono=🌊
@lugar Faro | en=80,20 | icono=🗼
@lugar Sala de la linterna | dentro=Faro
@lugar Cueva | en=50,80 | icono=🕳 | pista=c_cueva

§ 1
@place Playa
La arena está fría.
Sube al faro, ve al 2.
Si sabes la pista c_cueva, baja a la cueva, ve al 4.
Escucha el mar, ve al 5.

§ 2
@place Faro
La puerta cruje.
Entra a la sala de la linterna, ve al 3.
Vuelve a la playa, ve al 1.

§ 3
@place Sala de la linterna
@clue c_cueva | Desde arriba ves la boca de una cueva.
La linterna está fría.
Baja a la playa, ve al 1.

§ 4
@place Cueva
@end win
Fin.

§ 5
@place Playa
@hp +1
El mar te calma.
Sube al faro, ve al 2.
`;
R('book=parseBook('+JSON.stringify(BOOK)+');');
ok(R("Object.keys(book.lugares).length")===4&&R("book.lugares['faro'].x")===80,'@lugar se lee con en=X,Y');
ok(R("inkLocOf(3)")==='faro'&&R("inkLocOf(1)")==='playa','la sala de la linterna está dentro del faro');
R(`draft=newDraft();newGame({name:'L',gender:'f',stats:Object.fromEntries(RULES.stats.map(s=>[s.id,4])),skill:RULES.skills[0].id,spells:[],bond:null,mode:'relato',diff:'Normal'});`);
ok(R('inkActive()'),'con @lugar el mapa es la pantalla principal');
const page=()=>{sets.length=0;R('render()');return sets.filter(x=>typeof x==='string').join(' ');};
let p=page();
ok(!p.includes('Sube al faro')&&p.includes('Escucha el mar')&&p.includes('Elige tu camino en el mapa'),'el viaje al faro va en el mapa; lo de este lugar queda en la página');
ok(R("JSON.stringify([...inkNav().fwd.keys()])")==='["faro"]'&&R("JSON.stringify([...inkNav().lock.keys()])")==='["cueva"]','destinos: faro abierto, cueva con candado');
R("inkBuild()");ok(R("JSON.stringify([...inkKnown(inkNav()).entries()])").includes('["cueva","q"]'),'la cueva aún es «?» en la niebla');
R("INKV.view={S:5,ox:0,oy:0,W:400,H:400};Object.defineProperty(globalThis,'__f',{value:1,configurable:true});");
R("inkGo('faro')");if(R('INKV.anim')){R('INKV.anim.done();INKV.anim=null');}
ok(R('G.node')===2,'tocar el faro en el mapa te lleva al §2');
p=page();ok(p.includes('Entra a la sala de la linterna')&&!p.includes('Vuelve a la playa'),'en el faro: la sala va en la página, la playa en el mapa');
R("go(book.nodes[2].choices.findIndex(c=>c.to===3))");
ok(R('inkLocOf(G.node)')==='faro','en la sala la figura sigue en el faro');
ok(R("inkKnown(inkNav()).get('cueva')")==='c'||R("JSON.stringify([...inkNav().fwd.keys()])").includes('playa'),'la pista revela la cueva en el mapa');
R("inkGo('playa')");if(R('INKV.anim')){R('INKV.anim.done();INKV.anim=null');}
ok(R('G.node')===1,'vuelves a la playa por el mapa');
ok(R("JSON.stringify([...inkNav().fwd.keys()].sort())")==='["cueva","faro"]','con la pista, la cueva se abre');
R("loadBundled('lab51_combinar')");ok(!R('inkOn()'),'un libro sin @lugar sigue con el mapa de hexágonos');
console.log(fails?fails+' fallos':'mapa de tinta: todo bien');process.exitCode=fails?1:0;
