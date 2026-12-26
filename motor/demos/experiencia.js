/* Experiencia y niveles (decidido el 26-12, motor/REGLAS_OMNI_BOOK.md). Dormir ya no da puntos: se crece por experiencia.
   - Leer: 1 cada 500 palabras nuevas. Cada página cuenta una vez, y solo si estuvo en pantalla un tiempo mínimo.
   - Comprender (1 a 3): acertijos, ideas que se sostienen, ideas descosidas, la frase del juicio.
   - Descubrir y decidir (1 a 2): notas nuevas en «Lo que sé», runas, la vista desde el árbol, la barcaza sellada, la luz.
   - Pelear: 2 la primera vez con cada enemigo, 1 la segunda, nada después. La Madre da 4.
   Niveles al juntar 5, 12, 21, 32 y 45 (la misma tabla del motor, rulesets/ashlands.json): +2 de vida máxima y 1 punto de aptitud.
   Tope de aptitud: 8 al crear, 10 en total. Se sube en el momento; si hay pelea, al terminarla.
   Todo se guarda en caso (xp, nv, pts, pal, lei, xk), así que guardar y cargar no cambian. */
const XP_NIV=[5,12,21,32,45],TOPE=10,PAL_XP=500;
const XPV={arbol:1,canto:2,cara:2,cava:2,clave:2,comp:2,dor:2,barca:1,luz:2,fin:3};
const XPENE={perro:2,ciego:2,marana:2,madre:4};
const nivelDe=x=>1+XP_NIV.filter(n=>x>=n).length,sigNiv=()=>XP_NIV.find(n=>n>(caso.xp||0));
function ganaXP(n){if(!caso)return;caso.xp=(caso.xp||0)+(n||0);subeSi();}
/* sube de nivel si toca; en plena pelea espera a que termine */
function subeSi(){if(BA||!caso)return;caso.nv=caso.nv||1;const nv=nivelDe(caso.xp||0);let t='';while(caso.nv<nv){caso.nv++;caso.pts=(caso.pts||0)+1;caso.vx=(caso.vx||0)+2;VMAX+=2;vida+=2;t='Subes a nivel '+caso.nv+'. Tu vida máxima llega a '+VMAX+'. '+(caso.pts===1?'Tienes un punto de aptitud: ponlo en tu ficha.':'Tienes '+caso.pts+' puntos de aptitud: ponlos en tu ficha.');vive('nv'+caso.nv,'Algo en mí se acomodó. Ya no soy quien despertó en el bosque.');}
  if(t){pend.push('#'+t);U[1].max=VMAX;if(typeof barra==='function')barra();}}
/* un punto de aptitud, gastado en la ficha */
function subeApt(k){if(!caso.pts||A[k]>=TOPE)return 0;A[k]++;caso.pts--;if(k==='aguante'){VMAX+=2;vida+=2;U[1].max=VMAX;barra();}vive('pt'+k+A[k],'Escribí en mi ficha que tengo más '+APT[k][0].toLowerCase()+'. Lo noté antes de escribirlo.');return 1;}
/* lo que ya pasó y todavía no dio experiencia: notas, runas, ideas y vivencias con premio */
function revisaXP(){if(!caso||!jugando)return;const k=caso.xk||(caso.xk=[]);let n=0;
  const nn=Object.keys(NOT).length;if(nn>(caso.xn||0)){n+=nn-(caso.xn||0);caso.xn=nn;}
  VID.forEach(v=>{if(k.includes(v.k))return;let p=XPV[v.k]||0;if(v.k.startsWith('ap'))p=1;else if(v.k.startsWith('des'))p=1;else if(v.k[0]==='c'&&typeof datoC==='function'&&datoC(v.k.slice(1)))p=datoC(v.k.slice(1))[2]?2:0;if(p){k.push(v.k);n+=p;}});
  ganaXP(n);}
/* leer: cada página nueva suma sus palabras si se quedó en pantalla lo bastante */
const minPag=w=>Math.min(15000,1200+w*120);let pagAct=null;
function cuentaPagina(){const b=ultimo();if(!b||!caso||!jugando)return;const ps=[...b.querySelectorAll('.pz>div>p,.pz>div>h2')].filter(p=>!p.closest('.nt'));const t=ps.map(p=>p.textContent).join(' ').replace(/\s+/g,' ').trim();if(!t)return;
  const w=t.split(' ').length,h=t.length+':'+t.slice(0,48);if((caso.lei||(caso.lei=[])).includes(h))return;const yo_={h,w};pagAct=yo_;setTimeout(()=>{if(pagAct===yo_)leePagina(h,w);},baTest?0:minPag(w));}
function leePagina(h,w){const L=caso.lei||(caso.lei=[]);if(L.includes(h))return;L.push(h);if(L.length>1500)L.splice(0,L.length-1500);const a=caso.pal||0;caso.pal=a+w;ganaXP(Math.floor(caso.pal/PAL_XP)-Math.floor(a/PAL_XP));}
/* se engancha a panel, a la victoria y al cierre de la pelea */
{const p0=panel;panel=function(f){revisaXP();p0(f);cuentaPagina();};}
{const g0=gana;gana=function(t){const c=BA;if(c){const q='xpg'+c.id,v=caso[q]||0;caso[q]=v+1;if(v<2)caso.xp=(caso.xp||0)+(v?1:XPENE[c.id]||2);}g0(t);};}
{const c0=cierraP;cierraP=function(){c0();subeSi();};}
