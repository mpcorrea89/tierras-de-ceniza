/* La invocación del inicio, leída en voz alta (26-12, pedido de Marcelo).
   «Léela en voz alta» abre el micrófono: cada palabra que dices se entinta. Al terminar, el micrófono se reinicia
   (así el «sangre» del último verso no cuenta como elección) y la palabra que digas, «ceniza», «página» o «sangre»,
   es la que te llevas. Sin micrófono o con el visor que lo bloquea, se sigue con toques como siempre.
   Usa Oido y Micro de voz.js y los avisos de lectura.js. No toca la opción «Leer en voz alta» del juego. */
const VI={on:0,fin:0,E:[],msg:'',oido:null,mic:null,
 W:()=>RULES.portada.invocacion.join(' ').split(' '),
 vista(){return VI.on||VI.E.some(Boolean);},
 /* vuelve a escribir la página de la invocación, sea el libro 3D o la de papel */
 re(){if(typeof iPag==='undefined'||iPag!=='invoca'||I.hidden)return;if(L3.est().L)L3.inv();else ini('invoca',1);},
 empieza(){if(!(VI.R||RecVoz)){VI.msg=NOVOZ;VI.re();return;}VI.on=1;VI.fin=0;VI.E=[];VI.msg='Te escucho. Lee la invocación en voz alta.';
  VI.oido=Oido(VI.W(),{marca(i,k){VI.E[i]=k;VI.re();},fin(){VI.fin=1;VI.msg='Ahora di la palabra que quieras llevarte, o tócala.';if(typeof vibra==='function')vibra(40);
   /* micrófono nuevo: lo que oiga desde aquí es solo la elección */VI.mic.apaga();setTimeout(()=>{if(VI.on)VI.mic.enciende();},450);VI.re();}});
  VI.mic=VI.mic||Micro({oye:VI.oye,estado:VI.estado});
  VI.mic.enciende();VI.re();},
 /* lo que oye el micrófono: primero la invocación, después solo la elección */
 oye(t,d){if(!VI.on)return;if(!VI.fin){VI.oido.oye(t,d);return;}const H=limpiaP(t).split(/\s+/).filter(Boolean);for(let i=H.length-1;i>=Math.max(0,H.length-3);i--){const p=['ceniza','pagina','sangre'].find(x=>{const g=igualP(x,H[i]);return g===1||(d&&g);});if(p){VI.elige(p==='pagina'?'página':p);return;}}},
 estado(e,x){if(e==='error'&&VI.on){VI.on=0;VI.msg=(ERRV[x]||'La voz falló.')+' Sigue con toques.';VI.re();}},
 elige(p){VI.para();PJ.pal=p;cae();},
 para(){VI.on=0;VI.mic&&VI.mic.apaga();},
 /* al salir de la página, todo queda como antes */
 olvida(){VI.para();VI.fin=0;VI.E=[];VI.msg='';}};
