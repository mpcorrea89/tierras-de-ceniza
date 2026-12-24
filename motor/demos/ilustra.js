/* Capa ilustrada: casas, planos y objetos salen de un atlas pintado sobre la geometría del juego. Sin atlas, todo cae al dibujo de papel. */
const TOT=/*TOTAL*/null,TI=TOT?new Image():null;let ilus=1;if(TI)TI.src=TOT.img;
const hayTI=()=>ilus&&TI&&TI.complete&&TI.naturalWidth,QI=()=>TI.naturalWidth/TOT.W;
const POBRE={pan:'Cecina',frasco:'Poción de calor',capote:'Capa gruesa de ceniza',oro:'Monedas de oro'};
const nomObj=o=>o[0]==='oro'?'Monedas de oro':TOT&&TOT.obj[o[1]]?o[1]:!o[1]&&POBRE[o[0]]||'';
/* recorte a su tamaño, reducido por mitades para que de lejos no haga ruido */
const TC={};function recT(k,r,esc){const q=QI();let e=esc/q,n=0;while(e<.55&&n<4){e*=2;n++;}const id=k+n;if(TC[id])return TC[id];let c=cnv(Math.max(1,Math.round(r[2]*q)),Math.max(1,Math.round(r[3]*q)));c.getContext('2d').drawImage(TI,r[0]*q,r[1]*q,r[2]*q,r[3]*q,0,0,c.width,c.height);for(let i=0;i<n;i++){const d=cnv(Math.ceil(c.width/2),Math.ceil(c.height/2)),y=d.getContext('2d');y.imageSmoothingQuality='high';y.drawImage(c,0,0,d.width,d.height);c=d;}return TC[id]=c;}
const escX=x=>{const m=x.getTransform();return Math.hypot(m.a,m.b);};
/* un objeto dentro de una caja, sin deformarlo. Los largos se acuestan si la caja es ancha */
function pzObj(x,n,cx,cy,w,h,gira){if(!hayTI()||!n||!TOT.obj[n])return 0;const r=TOT.obj[n],g=gira&&r[3]>r[2]*2,a=g?r[3]:r[2],b=g?r[2]:r[3],f=Math.min(w/a,h/b),c=recT('o'+n,r,f*escX(x));x.save();x.translate(cx,cy);if(g)x.rotate(Math.PI/2);x.imageSmoothingQuality='high';x.drawImage(c,-r[2]*f/2,-r[3]*f/2,r[2]*f,r[3]*f);x.restore();return 1;}
/* casas por fuera */
const SOM={faro:[[-20,8],[18,10],[86,-34],[92,-44],[78,-46],[10,-12]],cuartel:[[-34,10],[34,10],[48,0],[36,-26],[-30,-26]],quilla:[[-32,8],[32,8],[42,-2],[30,-20],[-20,-20]],garita:[[-11,8],[12,8],[24,0],[12,-12],[-10,-12]],cueva:[[-28,9],[26,9],[40,-2],[24,-22]]},SOMX=[[-20,10],[20,10],[35,3],[35,-18],[0,-24]];
function casaIlus(x,tp,X,Y,k,o){if(!hayTI()||!TOT.ext[tp])return 0;const [a,b,w,h,ox,oy,f]=TOT.ext[tp],u=11/(tp==='faro'?95:110),ab=o.ab||0,t=o.t||0;x.save();x.translate(X,Y);x.scale(k/11,k/11);x.fillStyle='#24120838';x.beginPath();(SOM[tp]||SOMX).forEach(([p,q],i)=>i?x.lineTo(p,q):x.moveTo(p,q));x.fill();
 const L=(-8/f+ox-450)*u,T=(-8/f+oy-850)*u,A=w/f*u,H=h/f*u,b0=T+H,s=Math.sin(ab*Math.PI);x.save();x.translate(0,b0);x.scale(1-s*.05,1+s*.12);x.imageSmoothingQuality='high';x.drawImage(recT('e'+tp,TOT.ext[tp],A/w*escX(x)),L,-H,A,H);x.restore();
 if(ab){const g=x.createRadialGradient(0,2,0,0,2,30);g.addColorStop(0,'rgba(255,170,80,'+ab*.9+')');g.addColorStop(1,'rgba(255,150,60,0)');x.fillStyle=g;x.fillRect(-32,-30,64,64);}
 if((o.luz||o.rojo)&&tp==='faro'){x.save();x.globalCompositeOperation='lighter';const g=x.createRadialGradient(3,-66,0,3,-66,16);g.addColorStop(0,'#ffb04acc');g.addColorStop(1,'#ff7a1a00');x.fillStyle=g;x.fillRect(-14,-83,34,34);if(o.luz){const v=t*.5;for(const d of [0,Math.PI]){const c=Math.cos(v+d),q=Math.sin(v+d)*.5,z=x.createLinearGradient(3,-65,3+c*150,-65+q*150);z.addColorStop(0,'#ffb04a66');z.addColorStop(1,'#ffb04a00');x.fillStyle=z;x.beginPath();x.moveTo(3,-65);x.lineTo(3+c*150-q*30,-65+q*150+c*16);x.lineTo(3+c*150+q*30,-65+q*150-c*16);x.fill();}}x.restore();}
 if(o.hum&&!ab)for(let i=0;i<9;i++){const v=((t*.22+i/9)%1);x.fillStyle='rgba(60,42,32,'+(.42*(1-v))+')';x.beginPath();x.arc(({turba:0,quilla:20})[tp]+Math.sin(v*5+i)*3+v*13,({turba:-40,quilla:-31})[tp]-v*42,2+v*7,0,7);x.fill();}
 x.restore();return 1;}
/* planos: el dibujo pone pisos y muebles; los muros se repasan para que queden nítidos */
const plano=id=>hayTI()&&TOT.casas[id];
function pisoIlus(x,m,S){const r=plano(m.id);if(!r)return 0;const C=m.C;x.save();x.beginPath();C.salas.forEach((q,i)=>m.salaV[i]&&x.rect((q.x-1)*S,(q.y-1)*S,(q.w+2)*S,(q.h+2)*S));x.clip();x.imageSmoothingQuality='high';x.drawImage(recT('c'+m.id,r,1),0,0,C.w*S,C.h*S);x.fillStyle=INK;
 for(let y=0;y<m.h;y++)for(let c=0;c<m.w;){const k=y*m.w+c;if(m.suelo[k]>=0||m.pu[k]>=0){c++;continue;}let e=c;while(e<m.w&&m.suelo[y*m.w+e]<0&&m.pu[y*m.w+e]<0)e++;x.fillRect(c*S-.4,y*S-.4,(e-c)*S+.8,S+.8);c=e;}x.restore();return 1;}
const LLAMA=(x,X,Y,w,h)=>{const f=calma?.5:Math.sin(performance.now()/140)*.5+.5,g=x.createRadialGradient(X+w/2,Y+h/2,0,X+w/2,Y+h/2,w*1.3);g.addColorStop(0,'rgba(255,150,60,'+(.3+f*.12)+')');g.addColorStop(1,'rgba(255,130,40,0)');x.fillStyle=g;x.fillRect(X-w,Y-h,w*3,h*3);sh(x,[[X+w/2,Y+h*.18-f*3],[X+w*.68,Y+h*.45],[X+w*.6,Y+h*.7],[X+w*.38,Y+h*.7],[X+w*.32,Y+h*.45]],EMB);sh(x,[[X+w/2,Y+h*.38+f*2],[X+w*.59,Y+h*.55],[X+w/2,Y+h*.66],[X+w*.41,Y+h*.55]],'#ffd27a');};
function muebleIlus(x,m,S,pone){if(!MU||!MU.casa||!plano(MU.id)||['madre','palancas','cenizas'].includes(m.k)||m.nuevo)return 0;const X=m.x*S,Y=m.y*S,w=m.w*S,h=m.h*S;
 if(m.k==='fuego'){LLAMA(x,X,Y,w,h);return 1;}if((m.k==='cofre'||m.k==='ropero')&&m.ab)return 0;
 if(m.k==='tronco'){if(!caso?.cor)circ(x,X+w/2+Math.min(w,h)*.5,Y+h/2-Math.min(w,h)*.25,7,'#fff6e2');return 1;}
 if(['mesa','estante'].includes(m.k))pone();if(m.niv&&!m.ab&&['cofre','ropero'].includes(m.k)&&!pzObj(x,'Candado',X+w/2,Y+h/2,S*.85,S*.85))candado(x,X+w/2,Y+h/2);return 1;}
