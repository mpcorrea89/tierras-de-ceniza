/* Runas de un solo trazo. Los poderes, costes y textos salen de rulesets/ashlands.json */
const esp=(()=>{const P=[];for(let i=0;i<=40;i++){const t=i/40*3.6*Math.PI,r=.04+.43*i/40;P.push([.5+Math.cos(t)*r,.5+Math.sin(t)*r]);}return P;})(),onda=(()=>{const P=[];for(let i=0;i<=36;i++)P.push([i/36,.5-Math.sin(i/36*4*Math.PI)*.24]);return P;})();
const RUNAS={
 brasa:{n:'Brasa',c:3,d:'Un fuego vivo. Quema zarzas y espanta a los perros.',p:[[.12,.92],[.5,.05],[.88,.92],[.5,.58],[.12,.92]],cer:1},
 velo:{n:'Velo de humo',c:1,d:'Un humo espeso te esconde: durante un rato nada te oye.',p:onda},
 aliento:{n:'Aliento cálido',c:2,d:'Recuperas 6 de vida. Cuatro veces por partida.',p:esp},
 llama:{n:'Llama guía',c:1,d:'Una llama te muestra lo que hay alrededor.',p:[[.3,.95],[.3,.05],[.85,.28],[.3,.5]]},
 voz:{n:'Voz de las cenizas',c:1,d:'La ceniza recuerda dónde cayeron otros: marca los peligros.',p:[[.08,.08],[.5,.52],[.5,.95],[.5,.52],[.92,.08]]},
 pulso:{n:'Pulso de brasa',c:2,d:'Tres rondas de pelea con más Destreza. Fuera, caminas sin ruido un rato.',p:[[.1,.1],[.9,.1],[.1,.9],[.9,.9]]},
 piel:{n:'Piel de ceniza',c:2,d:'El próximo daño se queda en la ceniza.',p:[[.5,.04],[.94,.5],[.5,.96],[.06,.5],[.5,.04]],cer:1},
};
function remu(P,n=48){let L=0;for(let i=1;i<P.length;i++)L+=Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]);const st=L/(n-1),R=[P[0].slice()];let ac=0,a=P[0];for(let i=1;i<P.length;){const b=P[i],d=Math.hypot(b[0]-a[0],b[1]-a[1]);if(ac+d>=st&&d>0){const t=(st-ac)/d;a=[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t];R.push(a);ac=0;}else{ac+=d;a=b;i++;}}while(R.length<n)R.push(P[P.length-1].slice());return R.slice(0,n);}
function norma(P){const X=P.map(p=>p[0]),Y=P.map(p=>p[1]),a=Math.min(...X),b=Math.min(...Y),w=Math.max(...X)-a,h=Math.max(...Y)-b,s=Math.max(w,h)||1;/* conserva la forma: solo estira un poco el lado corto */const f=(v,l)=>(v-l/2)/s;return P.map(([x,y])=>[f(x-a,w),f(y-b,h)]);}
const PL={};for(const k in RUNAS)PL[k]=norma(remu(RUNAS[k].p));
/* devuelve {k,q}: runa y calidad 0..1. Acepta el trazo al revés y, si la forma es cerrada, desde cualquier punta */
function lee(P,entre){if(P.length<6)return null;const Q=norma(remu(P)),n=Q.length;let m=null,seg=0;const d=(A,B,o)=>{let s=0;for(let i=0;i<n;i++){const b=B[(i+o)%n];s+=Math.hypot(A[i][0]-b[0],A[i][1]-b[1]);}return s/n;};
  const inv=Q.slice().reverse(),R=[];(entre||Object.keys(RUNAS)).forEach(k=>{let v=9;for(const A of [Q,inv])for(let o=0;o<(RUNAS[k].cer?n:1);o+=2)v=Math.min(v,d(A,PL[k],o));R.push([v,k]);});R.sort((a,b)=>a[0]-b[0]);const [v,k]=R[0],dos=R[1]?R[1][0]:1;if(v>.185||dos-v<.025)return null;return {k,q:Math.max(0,Math.min(1,1-(v-.03)/.155))};}
function glifo(x,k,X,Y,s,col=INK,w=5,n=1){const P=remu(RUNAS[k].p,RUNAS[k].p.length>10?48:97);x.strokeStyle=col;x.lineWidth=w;x.lineCap=x.lineJoin='round';x.beginPath();P.slice(0,Math.max(2,Math.ceil(P.length*n))).forEach(([a,b],i)=>i?x.lineTo(X+a*s,Y+b*s):x.moveTo(X+a*s,Y+b*s));x.stroke();}
