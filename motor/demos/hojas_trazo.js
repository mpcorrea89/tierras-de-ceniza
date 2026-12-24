/* Trazo de figura negra: utilidades y fondo común */
const $=s=>document.querySelector(s),INK='#1a1310',EMB='#ff6a1c';
/* ---------- dibujos provisorios ---------- */
function cnv(w,h){const c=document.createElement('canvas');c.width=w;c.height=h;return c;}
function blob(x,P,close=true){x.beginPath();const n=P.length,g=i=>close?P[(i+n)%n]:P[Math.max(0,Math.min(n-1,i))];x.moveTo(...P[0]);for(let i=0;i<(close?n:n-1);i++){const a=g(i-1),b=g(i),c=g(i+1),d=g(i+2),k=6;x.bezierCurveTo(b[0]+(c[0]-a[0])/k,b[1]+(c[1]-a[1])/k,c[0]-(d[0]-b[0])/k,c[1]-(d[1]-b[1])/k,c[0],c[1]);}}
const fill=(x,P,c=INK)=>{blob(x,P);x.fillStyle=c;x.fill();},line=(x,P,w=5,c='#fff')=>{blob(x,P,false);x.strokeStyle=c;x.lineWidth=w;x.lineCap='round';x.stroke();},poly=(x,P,c=INK)=>{x.beginPath();P.forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p));x.closePath();x.fillStyle=c;x.fill();};
function frame(x){x.strokeStyle=INK;x.lineWidth=7;[1010,1096].forEach(y=>{x.beginPath();x.moveTo(50,y);x.lineTo(850,y);x.stroke();});
  x.lineWidth=8;for(let i=0;i<10;i++){const X=66+i*80;x.beginPath();x.moveTo(X,1080);x.bezierCurveTo(X+10,1025,X+62,1018,X+62,1052);x.bezierCurveTo(X+62,1074,X+34,1074,X+36,1056);x.stroke();}}
function fondo(){const c=cnv(1200,1200),x=c.getContext('2d');x.fillStyle='#d6c8ac';x.fillRect(0,0,1200,1200);
  x.strokeStyle='#8d7a62';x.lineWidth=5;for(let r=0;r<5;r++)for(let i=-1;i<13;i++){const X=i*100+(r%2)*50,Y=500+r*36;x.beginPath();x.moveTo(X,Y+20);x.bezierCurveTo(X+15,Y-14,X+75,Y-18,X+75,Y+6);x.bezierCurveTo(X+75,Y+20,X+48,Y+18,X+52,Y+6);x.stroke();}
  fill(x,[[-60,560],[60,470],[170,440],[300,476],[420,560],[470,640],[-60,660]],'#6d5c4c');
  poly(x,[[150,448],[164,220],[222,220],[236,450]],'#4b3d33');poly(x,[[152,222],[193,150],[234,222]],'#4b3d33');x.fillStyle='#d6c8ac';x.fillRect(176,232,34,30);x.fillRect(160,300,66,10);x.fillRect(157,360,72,10);
  fill(x,[[-80,760],[200,690],[520,716],[860,664],[1280,720],[1300,1300],[-80,1300]],'#b09a7a');
  x.strokeStyle='#8d7a62';x.lineWidth=5;for(let i=0;i<26;i++){const X=(i*197)%1200,Y=770+(i*83)%400;x.beginPath();x.moveTo(X,Y);x.lineTo(X+50,Y-6);x.stroke();}
  [[1010,690,1],[1110,710,.8],[590,712,.6]].forEach(([a,b,s])=>{x.strokeStyle='#4b3d33';x.lineCap='round';x.lineWidth=20*s;x.beginPath();x.moveTo(a,b+20);x.lineTo(a-8*s,b-220*s);x.stroke();x.lineWidth=10*s;[[-60,-250,-110],[54,-230,-90],[-40,-310,-190]].forEach(q=>{x.beginPath();x.moveTo(a-4*s,b+q[2]*s);x.lineTo(a+q[0]*s,b+q[1]*s);x.stroke();});});
  return c;}
