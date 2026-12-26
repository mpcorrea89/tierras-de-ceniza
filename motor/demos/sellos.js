/* Sellos propios en el mapa y acercar con dos dedos (26-12, del catastro de mapas).
   Mantén apretado el mapa para poner un sello de tinta sin texto; otro toque largo sobre él lo quita.
   También desde la carta táctica («Pon un sello donde estás»), para quien no pueda mantener apretado.
   Acercar: dos dedos, la rueda del ratón o los botones + y −. Los nombres menores solo se leen de cerca.
   Los sellos viven en caso.sel, así que se guardan con la partida: {en:'isla'|id de casa, x, y, k}. */
const SELLOS=[['peligro','Peligro'],['misterio','Misterio'],['volver','Volver aquí'],['gente','Gente'],['recurso','Recurso'],['camino','Camino']];
const ZMIN=.7,ZMAX=2.2;
/* un sello: disco de papel con borde de tinta y su figura negra dentro */
function glifoSello(x,k,X,Y,r){x.save();x.translate(X,Y);x.fillStyle='#0007';x.beginPath();x.arc(1.5,2,r,0,7);x.fill();x.fillStyle='#ead9bd';x.strokeStyle=INK;x.lineWidth=r*.2;x.beginPath();x.arc(0,0,r,0,7);x.fill();x.stroke();
  x.lineWidth=r*.07;x.beginPath();x.arc(0,0,r*.78,0,7);x.stroke();x.fillStyle=INK;x.strokeStyle=INK;x.lineCap=x.lineJoin='round';const u=r/12;x.lineWidth=2.6*u;
  if(k==='peligro'){x.beginPath();x.moveTo(-5*u,-5*u);x.lineTo(5*u,5*u);x.moveTo(5*u,-5*u);x.lineTo(-5*u,5*u);x.stroke();}
  else if(k==='misterio'){x.beginPath();x.arc(0,-2.6*u,3.6*u,Math.PI*1.05,Math.PI*2.3);x.quadraticCurveTo(0,.6*u,0,2.2*u);x.stroke();x.beginPath();x.arc(0,5.4*u,1.4*u,0,7);x.fill();}
  else if(k==='volver'){x.beginPath();x.arc(0,0,5*u,-.4,Math.PI*1.45);x.stroke();x.beginPath();x.moveTo(5.4*u,-5*u);x.lineTo(4.7*u,-1.2*u);x.lineTo(1.2*u,-2.6*u);x.closePath();x.fill();}
  else if(k==='gente'){x.beginPath();x.arc(0,-3*u,2.6*u,0,7);x.fill();x.beginPath();x.moveTo(-5.4*u,6*u);x.quadraticCurveTo(-5*u,.6*u,0,.6*u);x.quadraticCurveTo(5*u,.6*u,5.4*u,6*u);x.closePath();x.fill();}
  else if(k==='recurso'){x.beginPath();x.moveTo(0,-6*u);x.lineTo(5*u,0);x.lineTo(0,6*u);x.lineTo(-5*u,0);x.closePath();x.fill();}
  else{x.beginPath();x.moveTo(-6*u,3*u);x.lineTo(4*u,-3*u);x.stroke();x.beginPath();x.moveTo(6*u,-4.4*u);x.lineTo(1.2*u,-4.6*u);x.lineTo(3.8*u,-.6*u);x.closePath();x.fill();[[-6,-1],[-2.6,-3.8]].forEach(([a,b])=>{x.beginPath();x.arc(a*u,b*u,1.1*u,0,7);x.fill();});}
  x.restore();}
const aquiEn=()=>MU.casa?MU.id:'isla',misSellos=()=>caso&&(caso.sel||(caso.sel=[]));
function dibSellos(x,VW,VH){if(ub||!caso||!caso.sel||!caso.sel.length)return;const S=MU.S,ox=VW/2-cam.x*S,oy=VH/2-cam.y*S,en=aquiEn(),r=Math.max(9,Math.min(15,10.5*Math.sqrt(ZM)));
  caso.sel.forEach(s=>{if(s.en!==en)return;const X=ox+s.x*S,Y=oy+s.y*S;if(X<-30||Y<-30||X>VW+30||Y>VH+30)return;glifoSello(x,s.k,X,Y-r-4,r);x.fillStyle=INK;x.beginPath();x.moveTo(X-3,Y-6);x.lineTo(X+3,Y-6);x.lineTo(X,Y);x.closePath();x.fill();});}
/* el sello más cercano a un punto del mundo, a menos de 22 píxeles en pantalla */
function selCerca(p){const L=misSellos();if(!L)return -1;const S=MU.S,r=Math.max(9,Math.min(15,10.5*Math.sqrt(ZM)));let m=-1,d=24;L.forEach((s,i)=>{if(s.en!==aquiEn())return;const dx=(s.x-p.x)*S,dy=(p.y-s.y)*S,q=Math.min(Math.hypot(dx,dy),Math.hypot(dx,dy+r+4));if(q<d){d=q;m=i;}});return m;}
/* la caja de sellos, encima del mapa */
const SEL=document.createElement('div');SEL.id='sel';SEL.setAttribute('role','dialog');SEL.setAttribute('aria-label','Poner un sello en el mapa');SEL.hidden=true;
SEL.innerHTML='<p>Pon un sello aquí</p><div class="sels">'+SELLOS.map(([k,t])=>'<button data-k="'+k+'"><canvas width="96" height="96" aria-hidden="true"></canvas><span>'+t+'</span></button>').join('')+'</div><button class="selno">Cancelar</button>';
$('#mw').append(SEL);SEL.querySelectorAll('canvas').forEach(c=>{const k=c.parentNode.dataset.k,x=c.getContext('2d');x.clearRect(0,0,96,96);glifoSello(x,k,48,48,36);});
let selP=null;
function abreSel(p){if(muerto||BA||!jugando||!caso)return;const i=selCerca(p);if(i>=0){const s=caso.sel.splice(i,1)[0];dice('Raspas el sello de '+SELLOS.find(q=>q[0]===s.k)[1].toLowerCase()+'.');autosave();return;}
  selP={x:p.x,y:p.y,en:aquiEn()};SEL.hidden=false;SEL.querySelector('button').focus({preventScroll:true});}
function cierraSel(){SEL.hidden=true;selP=null;mapa.focus({preventScroll:true});}
SEL.onclick=e=>{const b=e.target.closest('button');if(!b)return;if(b.classList.contains('selno')){cierraSel();return;}const k=b.dataset.k;if(selP&&caso){misSellos().push({...selP,x:+selP.x.toFixed(2),y:+selP.y.toFixed(2),k});dice('Pones un sello de '+SELLOS.find(q=>q[0]===k)[1].toLowerCase()+' en el mapa.');autosave();}cierraSel();};
/* acercar y alejar sin perder el punto que está bajo los dedos */
function zoom(z,mx,my,suelta){if(ub||BA)return;const b=mapa.getBoundingClientRect(),cx=b.left+b.width/2,cy=b.top+b.height/2;mx??=cx;my??=cy;const w={x:(mx-cx)/MU.S+cam.x,y:(my-cy)/MU.S+cam.y};ZM=Math.max(ZMIN,Math.min(ZMAX,z));
  cam={x:w.x-(mx-cx)/MU.S,y:w.y-(my-cy)/MU.S};if(!MU.casa){cam.x=Math.max(-12,Math.min(112,cam.x));cam.y=Math.max(-14,Math.min(116,cam.y));}if(suelta)libre=1;pintaZm();}
const ZB=document.createElement('div');ZB.id='zm';ZB.innerHTML='<button aria-label="Acercar el mapa">+</button><button aria-label="Alejar el mapa">−</button>';$('#mw').append(ZB);
const pintaZm=()=>{const [a,b]=ZB.children;a.disabled=ZM>=ZMAX-.001;b.disabled=ZM<=ZMIN+.001;};pintaZm();
ZB.children[0].onclick=()=>zoom(ZM*1.25);ZB.children[1].onclick=()=>zoom(ZM/1.25);
mapa.addEventListener('wheel',e=>{if(ub||BA)return;e.preventDefault();zoom(ZM*Math.exp(-e.deltaY*.0015),e.clientX,e.clientY,1);},{passive:false});
mapa.addEventListener('contextmenu',e=>e.preventDefault());
/* manos: un dedo camina o arrastra como siempre; dos dedos acercan; un dedo quieto 0,55 s pone un sello */
{const P=new Map(),D=new Map();let pin=null,lp=0,lpOk=0,tras=0;const d0=mapa.onpointerdown,m0=mapa.onpointermove,u0=mapa.onpointerup,c0=mapa.onpointercancel;
 const mundo=(cx,cy)=>{const b=mapa.getBoundingClientRect();return {x:(cx-b.left-b.width/2)/MU.S+cam.x,y:(cy-b.top-b.height/2)/MU.S+cam.y};};
 mapa.onpointerdown=e=>{P.set(e.pointerId,{x:e.clientX,y:e.clientY});D.set(e.pointerId,{x:e.clientX,y:e.clientY});
  if(P.size===2&&!ub&&!BA){clearTimeout(lp);lpOk=0;c0&&c0(e);const [a,b]=[...P.values()];pin={d:Math.hypot(a.x-b.x,a.y-b.y)||1,z:ZM};tras=1;return;}
  if(P.size>2||tras)return;lpOk=0;d0&&d0(e);clearTimeout(lp);
  if(!tac&&!ub&&!muerto&&!BA&&jugando)lp=setTimeout(()=>{lpOk=1;if(typeof vibra==='function')vibra(15);c0&&c0(e);abreSel(mundo(e.clientX,e.clientY));},550);};
 mapa.onpointermove=e=>{if(P.has(e.pointerId))P.set(e.pointerId,{x:e.clientX,y:e.clientY});
  if(pin&&P.size>=2){const [a,b]=[...P.values()],d=Math.hypot(a.x-b.x,a.y-b.y);zoom(pin.z*d/pin.d,(a.x+b.x)/2,(a.y+b.y)/2,1);return;}
  if(tras||lpOk)return;const s=D.get(e.pointerId);if(s&&Math.hypot(e.clientX-s.x,e.clientY-s.y)>9)clearTimeout(lp);m0&&m0(e);};
 mapa.onpointerup=e=>{P.delete(e.pointerId);D.delete(e.pointerId);clearTimeout(lp);if(pin){if(P.size<2)pin=null;if(!P.size)tras=0;return;}if(tras){if(!P.size)tras=0;return;}if(lpOk){lpOk=0;return;}u0&&u0(e);};
 mapa.onpointercancel=e=>{P.delete(e.pointerId);D.delete(e.pointerId);clearTimeout(lp);lpOk=0;if(P.size<2)pin=null;if(!P.size)tras=0;c0&&c0(e);};}
