/* Encargos de Sorba según la palabra de la invocación (26-12, pedido de Marcelo; textos por aprobar).
   ceniza → un puñado de la ceniza del claro → Capucha de ceniza (haces menos ruido)
   página → leerle en voz alta una carta que guarda → Anillo de anzuelo (centro de la aguja más ancho)
   sangre → la raíz roja junto al agua negra de la Hondonada → Anillo de hueso (el veneno no te entra)
   La Turbera todavía no está en el capítulo: la raíz crece en la Hondonada mientras tanto.
   Estado en caso.enc = {p: palabra, t: 1 si ya tienes lo pedido, f: 1 si está cumplido}. */
const ENC={
 ceniza:{pide:'«Tráeme un puñado de la ceniza del claro donde despertaste. Es la única que no es de esta isla. Con ella te coso algo.»',obj:'Puñado de ceniza',ico:'sal',dale:'Dale el puñado de ceniza',
  premio:['capucha','Capucha de ceniza'],fin:'Sorba echa la ceniza en un cuenco y moja en ella una capucha de lana. La retuerce, la sacude y te la pone en las manos, todavía tibia. «Ahora la ceniza te conoce. Andarás sin que te oigan.»',vive:'Sorba me cosió una capucha con la ceniza del claro. Pesa menos de lo que debería.'},
 página:{pide:'«Yo no sé leer», dice, y saca del arcón una carta doblada muchas veces. «Léemela en voz alta. Te pago con algo que guardo.»',
  premio:['a','Anillo de anzuelo'],fin:'Sorba no dice nada durante un rato. Después se quita del dedo un anzuelo doblado en forma de anillo y te lo pone en la palma. «Para que no se te escape lo que importa.»',vive:'Le leí a Sorba una carta que no sabía leer. Me pagó con un anillo hecho de anzuelo.'},
 sangre:{pide:'«Tráeme sangre de la tierra: una raíz roja que crece junto al agua negra de la hondonada, al este. Con ella te tallo algo que te cuide.»',obj:'Raíz roja',ico:'raiz',dale:'Dale la raíz roja',
  premio:['a','Anillo de hueso'],fin:'Sorba muele la raíz hasta que el mortero queda rojo, y frota con la pasta un aro de hueso que saca de la despensa. «El veneno busca la sangre más débil. Esta ya no lo es.»',vive:'Sorba talló un anillo de hueso y lo frotó con la raíz roja. Lo llevo puesto.'}};
const CARTA='<p><i>Madre: la barcaza llegó a la otra costa sin hundirse. Aquí la ceniza no cae del cielo, sale de las chimeneas. Le pago al barquero lo que debo y le mando un poco más para ti. No taches esta muesca todavía. Volveré cuando el faro me deje pasar. R.</i></p>';
/* Sorba oye la palabra y da el encargo */
function encargo(){const p=PJ.pal,e=ENC[p];if(!e)return;caso.enc={p,t:p==='página'?1:0,f:0};
 panel(()=>hoja('<h2>Sorba</h2><p>'+gen(SORBA_PAL[p])+'</p><p>'+e.pide+'</p>')+(p==='página'?ops(op('Léele la carta',leeCarta,{c:'fuerte'})):''));}
function leeCarta(){panel(()=>hoja('<h2>La carta de Sorba</h2>'+CARTA+'<p>'+(OPC.voz?'Léela en voz alta: Sorba escucha con el mortero quieto.':'La lees en voz alta, despacio. Sorba escucha con el mortero quieto.')+'</p>')+ops(op('Termina de leérsela',()=>cumple(),{c:'fuerte'})));}
function cumple(){const e=ENC[caso.enc&&caso.enc.p];if(!e||caso.enc.f)return;if(e.obj)gasta(e.obj);toma(e.premio);caso.enc.f=1;usa1('carisma');vive('genc',e.vive,'gente');
 panel(()=>hoja('<h2>Sorba</h2><p>'+e.fin+'</p><p class="dim2">Recibes: '+e.premio[1]+'.</p>'));autosave();}
/* lo que se puede hacer en casa de Sorba con el encargo en curso */
function encExtras(g){const L=[];if(g.c!=='sorba'||!caso.enc||caso.enc.f)return L;const e=ENC[caso.enc.p];if(!e)return L;
 if(caso.enc.p==='página')L.push(op('Léele la carta',leeCarta));else if(tiene(e.obj))L.push(op(e.dale,cumple,{c:'fuerte'}));return L;}
/* dónde se junta lo pedido */
{const cl=SITIOS.find(s=>s.id==='claro'),m0=cl.mas;cl.mas=()=>[...(m0?m0():[]),...(caso.enc&&caso.enc.p==='ceniza'&&!caso.enc.t?[op('Junta un puñado de ceniza',()=>{toma([ENC.ceniza.ico,ENC.ceniza.obj]);caso.enc.t=1;vive('gceniza','Junté ceniza del claro donde desperté. Es más fina que la del resto del bosque.');panel(()=>hoja('<h2>El claro</h2><p>La ceniza de aquí es más fina, casi blanca, y no se pega a los dedos. La guardas en un paño.</p>'));})]:[])];
 const ho=SITIOS.find(s=>s.id==='hondonada'),h0=ho.mas;ho.mas=()=>[...(h0?h0():[]),...(caso.enc&&caso.enc.p==='sangre'&&!caso.enc.t?[op('Arranca la raíz roja',()=>{toma([ENC.sangre.ico,ENC.sangre.obj]);caso.enc.t=1;vive('graiz','Arranqué una raíz roja junto al agua negra. Mancha como si sangrara.');panel(()=>hoja('<h2>Hondonada</h2><p>Junto al agua negra, entre las piedras, asoma una raíz del color de la carne cruda. Tiras, y se rompe con un crujido húmedo. Te mancha las manos.</p>'));})]:[])];}
