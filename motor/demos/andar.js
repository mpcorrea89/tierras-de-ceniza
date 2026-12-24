/* Andar libre visto desde arriba: camino, bloqueos, línea segmentada, luz y ruido. Sirve igual para la isla y para una casa. */
const D8=[[1,0,1],[-1,0,1],[0,1,1],[0,-1,1],[1,1,1.414],[1,-1,1.414],[-1,1,1.414],[-1,-1,1.414]];
/* costo(x,y): 0 = bloqueado, 1 = normal, >1 = se puede pero cuesta */
function camino(m,a,b){const w=m.w,h=m.h,I=(x,y)=>y*w+x,sx=a.x|0,sy=a.y|0,tx=b.x|0,ty=b.y|0;if(!m.costo(tx,ty))return null;const g=new Float32Array(w*h).fill(1e9),de=new Int32Array(w*h).fill(-1),Q=[];
  const push=(i,f)=>{let k=Q.length;Q.push([f,i]);while(k){const p=(k-1)>>1;if(Q[p][0]<=Q[k][0])break;[Q[p],Q[k]]=[Q[k],Q[p]];k=p;}},pop=()=>{const r=Q[0],l=Q.pop();if(Q.length){Q[0]=l;let k=0;for(;;){let c=2*k+1;if(c>=Q.length)break;if(c+1<Q.length&&Q[c+1][0]<Q[c][0])c++;if(Q[k][0]<=Q[c][0])break;[Q[c],Q[k]]=[Q[k],Q[c]];k=c;}}return r[1];};
  g[I(sx,sy)]=0;push(I(sx,sy),0);const fin=I(tx,ty);let ok=0;while(Q.length){const i=pop();if(i===fin){ok=1;break;}const x=i%w,y=(i/w)|0;for(const [u,v,d] of D8){const nx=x+u,ny=y+v;if(nx<0||ny<0||nx>=w||ny>=h)continue;const c=m.costo(nx,ny);if(!c)continue;if(u&&v&&(!m.costo(x+u,y)||!m.costo(x,y+v)))continue;const q=g[i]+d*c,j=I(nx,ny);if(q<g[j]-1e-4){g[j]=q;de[j]=i;push(j,q+Math.hypot(nx-tx,ny-ty));}}}
  if(!ok)return null;const P=[];for(let i=fin;i!==-1;i=de[i])P.push({x:i%w+.5,y:((i/w)|0)+.5});P.reverse();P[0]={x:a.x,y:a.y};P[P.length-1]={x:b.x,y:b.y};
  const ve=(p,q)=>{const d=Math.hypot(q.x-p.x,q.y-p.y),k=Math.ceil(d/.2),r=m.radio||.3;for(let i=0;i<=k;i++){const x=p.x+(q.x-p.x)*i/k,y=p.y+(q.y-p.y)*i/k;for(const [u,v] of [[0,0],[r,0],[-r,0],[0,r],[0,-r]])if(m.costo((x+u)|0,(y+v)|0)!==1)return false;}return true;};
  const S=[P[0]];let i=0;while(i<P.length-1){let j=Math.min(P.length-1,i+60);while(j>i+1&&!ve(P[i],P[j]))j--;S.push(P[j]);i=j;}return S;}
const largo=P=>P?P.reduce((s,p,i)=>i?s+Math.hypot(p.x-P[i-1].x,p.y-P[i-1].y):0,0):0;
/* zona que alumbra la linterna: rayos hasta la pared */
function luz(m,p,R){const V=[];for(let k=0;k<200;k++){const a=k/200*6.2832,c=Math.cos(a),s=Math.sin(a);let d=.2;while(d<R&&!m.tapa((p.x+c*d)|0,(p.y+s*d)|0))d+=.12;d=Math.min(R,d+.35);V.push([p.x+c*d,p.y+s*d]);}return V;}
const enLuz=(m,p,q,R)=>{const d=Math.hypot(q.x-p.x,q.y-p.y);if(d>R)return false;for(let t=.3;t<d;t+=.2)if(m.tapa((p.x+(q.x-p.x)*t/d)|0,(p.y+(q.y-p.y)*t/d)|0))return false;return true;};
/* ---------- figuras desde arriba. r = medio ancho de hombros en px; mira hacia +x ---------- */
function viajeroTop(x,X,Y,r,dir,f,o={}){x.save();x.translate(X,Y);x.rotate(dir);x.lineJoin='round';const s=Math.sin(f),k=r/10;x.scale(k,k);
  x.fillStyle='#0004';x.beginPath();x.ellipse(-1,2,11,11,0,0,7);x.fill();
  /* pies */x.fillStyle=INK;[[s*5,-4],[-s*5,4]].forEach(([a,b])=>{x.beginPath();x.ellipse(a+1,b,4.4,2.3,0,0,7);x.fill();});
  /* capa */const c=P=>{blob(x,P);x.fillStyle=INK;x.fill();x.strokeStyle='#ead9bd';x.lineWidth=1.1;x.stroke();};c([[3,-9.5],[5,-4],[5,4],[3,9.5],[-6,9+s],[-14,5+s*1.6],[-15.5,s*2],[-14,-5+s*1.6],[-6,-9+s]]);
  x.strokeStyle='#ead9bd';x.lineWidth=.9;[[-4,-6],[0,0],[4,6]].forEach(([b,e])=>{x.beginPath();x.moveTo(-1,b);x.quadraticCurveTo(-7,b*1.1+s,-13,e*.8+s*1.6);x.stroke();});
  /* arpón y farol */x.strokeStyle='#ead9bd';x.lineWidth=3;x.lineCap='round';x.beginPath();x.moveTo(-13,10.5);x.lineTo(17,10.5);x.stroke();x.strokeStyle=INK;x.lineWidth=1.7;x.stroke();x.fillStyle=INK;x.beginPath();x.moveTo(24,10.5);x.lineTo(16,7.6);x.lineTo(17.5,10.5);x.lineTo(16,13.4);x.fill();
  x.fillStyle='#ead9bd';x.strokeStyle=INK;x.lineWidth=1.3;[[7,9.6],[8,-9]].forEach(([a,b])=>{x.beginPath();x.arc(a,b,2.3,0,7);x.fill();x.stroke();});
  if(o.farol!==0){x.fillStyle=INK;x.fillRect(9.5,-12.4,6,6);x.fillStyle='#ff8a3a';x.fillRect(11,-10.9,3,3);}
  /* capucha */x.fillStyle=INK;x.strokeStyle='#ead9bd';x.lineWidth=1.2;blob(x,[[6.4,0],[4,4.8],[-1,6],[-6,3.6],[-8.6,0],[-6,-3.6],[-1,-6],[4,-4.8]]);x.fill();x.stroke();x.fillStyle='#ead9bd';blob(x,[[6.6,0],[5,3],[3.4,2.4],[2.8,0],[3.4,-2.4],[5,-3]]);x.fill();x.beginPath();x.moveTo(-1,0);x.lineTo(-7.6,0);x.stroke();x.restore();}
function perroTop(x,X,Y,r,dir,f,ciego){x.save();x.translate(X,Y);x.rotate(dir);const k=r/8,s=Math.sin(f);x.scale(k,k);x.fillStyle='#0004';x.beginPath();x.ellipse(0,2,17,7,0,0,7);x.fill();x.fillStyle=INK;[[9,-5,s],[9,5,-s],[-9,-5,-s],[-9,5,s]].forEach(([a,b,q])=>{x.beginPath();x.ellipse(a+q*3,b,3.6,2,0,0,7);x.fill();});
  blob(x,[[13,0],[10,5],[2,5.6],[-8,5],[-14,2.4],[-14,-2.4],[-8,-5],[2,-5.6],[10,-5]]);x.fill();x.strokeStyle=INK;x.lineWidth=2.4;x.lineCap='round';x.beginPath();x.moveTo(-13,0);x.quadraticCurveTo(-20,s*4,-25,s*7);x.stroke();
  blob(x,[[27,0],[24,2.4],[18,4],[12,3.6],[11,0],[12,-3.6],[18,-4],[24,-2.4]]);x.fill();poly(x,[[14,3],[9,8],[12,2]]);poly(x,[[14,-3],[9,-8],[12,-2]]);
  x.strokeStyle='#ff6a1c';x.lineWidth=1.7;x.beginPath();x.moveTo(8,0);for(let i=1;i<9;i++)x.lineTo(8-i*2.4,i%2?1.5:-1.5);x.stroke();if(!ciego){x.fillStyle='#ff6a1c';[1.8,-1.8].forEach(b=>{x.beginPath();x.arc(19,b,.9,0,7);x.fill();});}x.restore();}
function mujerTop(x,X,Y,r,dir){x.save();x.translate(X,Y);x.rotate(dir);x.scale(r/10,r/10);x.fillStyle=INK;x.strokeStyle='#ead9bd';x.lineWidth=1.2;blob(x,[[5,-8],[7,0],[5,8],[-4,9],[-10,0],[-4,-9]]);x.fill();x.stroke();blob(x,[[6,0],[3,5],[-3,5.6],[-8,0],[-3,-5.6],[3,-5]]);x.fill();x.stroke();x.fillStyle='#ead9bd';for(const [a,b] of [[0,0],[-3,2.4],[-3,-2.4],[2,2.6],[2,-2.6],[-6,0]]){x.beginPath();x.arc(a,b,.8,0,7);x.fill();}x.restore();}
/* ---------- serpiente de papel plegado ---------- */
function plieg(x,P,a,b,h){/* figura simétrica doblada al medio: una cara clara y otra en sombra */x.save();x.translate(h*.55,h*.9);x.fillStyle='#0003';x.beginPath();P.forEach(([u,v],i)=>i?x.lineTo(u,v):x.moveTo(u,v));P.slice().reverse().forEach(([u,v])=>x.lineTo(u,-v));x.fill();x.restore();for(const [s,c] of [[-1,a],[1,b]]){x.beginPath();x.moveTo(P[0][0],0);P.forEach(([u,v])=>x.lineTo(u,v*s));x.lineTo(P[P.length-1][0],0);x.closePath();x.fillStyle=c;x.fill();x.strokeStyle='#5a2a14';x.lineWidth=.9;x.lineJoin='round';x.stroke();}}
/* serpiente ilustrada: piezas sueltas en cadena. abre: 0 a 1, boca abierta. Sin piezas cae al dibujo de papel. */
const SPZ=/*SIERPE*/null,SPI={};if(SPZ)for(const k in SPZ){SPI[k]=new Image();SPI[k].src=SPZ[k];}
/* versiones a mitad de tamaño para que las escamas no hagan ruido de lejos */
const SPM={};function piezaA(k,e){let n=0;while(e<.6&&n<4){e*=2;n++;}if(!n)return SPI[k];const id=k+n;if(!SPM[id]){let a=SPI[k],w=a.naturalWidth,h=a.naturalHeight;for(let i=0;i<n;i++){const c=cnv(Math.ceil(w/2),Math.ceil(h/2)),y=c.getContext('2d');y.imageSmoothingQuality='high';y.drawImage(a,0,0,c.width,c.height);a=c;w=c.width;h=c.height;}SPM[id]=a;}return SPM[id];}
function sierpe(x,ruta,t,S,ox,oy,abre=0,gr=1){if(!SPZ||!Object.values(SPI).every(i=>i.complete&&i.naturalWidth)){sierpePapel(x,ruta,t,S,ox,oy);return;}
  const L=ruta.length,N=9,q=2.7*gr*S/205,esc=Math.hypot(x.getTransform().a,x.getTransform().b),en=s=>{s=((s%L)+L)%L;const i=s|0,f=s-i,a=ruta[i],b=ruta[(i+1)%L];return [a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f];},pt=s=>{const a=en(s-1.6),b=en(s+1.6),g=Math.atan2(b[1]-a[1],b[0]-a[0]),c=en(s),o=Math.sin(s*.42)*.75;return [(a[0]+b[0]+2*c[0])/4-Math.sin(g)*o,(a[1]+b[1]+2*c[1])/4+Math.cos(g)*o];},su=(a,b,v)=>{v=Math.max(0,Math.min(1,(v-a)/(b-a)));return v*v*(3-2*v);};
  const pon=(k,X,Y,a,z,al,dx=0)=>{const i=SPI[k];if(al<=.01)return;x.save();x.globalAlpha*=al;x.translate(X,Y);x.rotate(a);x.scale(q*z,q*z);x.drawImage(piezaA(k,q*z*esc),-i.naturalWidth/2+dx,-i.naturalHeight/2,i.naturalWidth,i.naturalHeight);x.restore();};
  for(let i=N;i>=0;i--){const s=t-i*3*gr,p=pt(s),a0=pt(s-1.1),b0=pt(s+1.1),a=Math.atan2(b0[1]-a0[1],b0[0]-a0[0]),X=ox+p[0]*S,Y=oy+p[1]*S,m=6*S;if(X<-m||Y<-m||X>4000||Y>4000)continue;
    const h=i?Math.sin(s*.36)*.5+.5:1,f=su(.2,.46,h),z=(i?1-i*.035:1)*(.9+.1*f),e=su(.08,.24,h)*(1-su(.4,.66,h));
    pon('espuma',X,Y,a,.95*z*(1+Math.sin(s*2)*.04),e*.95);
    if(f>.3){x.save();x.fillStyle='rgba(36,18,8,'+.28*f+')';x.translate(X+S*.35*f,Y+S*.5*f);x.rotate(a);x.beginPath();x.ellipse(0,0,170*q*z,95*q*z,0,0,7);x.fill();x.restore();}
    const al=.15+.85*f;
    if(i===N)pon('cola',X,Y,a,z,al,-20);else if(i)pon(i%3===1?'aleta':'cuerpo',X,Y,a,z,al);
    else{pon('cabeza',X,Y,a,1.12,1,70);if(abre>0)pon('boca',X,Y,a,1.12,abre,70);}}}
function sierpePapel(x,ruta,t,S,ox,oy){const L=ruta.length,en=s=>{s=((s%L)+L)%L;const i=s|0,f=s-i,a=ruta[i],b=ruta[(i+1)%L];return [a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f];},N=13;
  for(let i=N;i>=0;i--){const s=t-i*2.15,on=Math.sin(s*.55)*1.1,p=en(s),q=en(s+.8),a=Math.atan2(q[1]-p[1],q[0]-p[0]),X=ox+(p[0]-Math.sin(a)*on)*S,Y=oy+(p[1]+Math.cos(a)*on)*S,al=Math.sin(s*.9)*.5+.5,h=i===0?9:al*9,g=(i===0?1:1-i*.052)*S*.17;if(X<-60||Y<-60||X>2000||Y>2000)continue;
    x.save();x.translate(X,Y);x.rotate(a);x.scale(g,g);
    if(i&&al<.16){x.strokeStyle='#8d7350';x.lineWidth=1.4;x.beginPath();x.ellipse(0,0,10,6,0,0,7);x.stroke();x.restore();continue;}
    if(!i){[-1,1].forEach(m=>{x.save();x.scale(1,m);x.fillStyle='#8f3a17';x.beginPath();x.moveTo(-3,6);x.lineTo(-13,17);x.lineTo(-5,13);x.lineTo(-1,19);x.lineTo(3,8);x.fill();x.strokeStyle='#5a2a14';x.lineWidth=.9;x.stroke();x.restore();});plieg(x,[[-10,0],[-8,7],[0,9.5],[9,7],[14,4],[23,3.6],[26,0]],'#e8915a','#b9552a',h);x.fillStyle='#fff0d8';[-1,1].forEach(m=>{x.beginPath();x.moveTo(3,4.2*m);x.lineTo(10,2.6*m);x.lineTo(9,6*m);x.fill();x.fillStyle=INK;x.beginPath();x.arc(7.6,4.2*m,1.1,0,7);x.fill();x.fillStyle='#fff0d8';});x.strokeStyle='#5a2a14';[-1,1].forEach(m=>{x.beginPath();x.moveTo(22,1.6*m);x.lineTo(24.4,1.4*m);x.stroke();});}
    else if(i===N)plieg(x,[[8,0],[2,3],[-8,11],[-6,3],[-12,0]],'#d97e48','#a4481f',h);
    else{if(i%3===1)[-1,1].forEach(m=>{x.fillStyle=m<0?'#c96a37':'#8f3a17';x.beginPath();x.moveTo(5,7*m);x.lineTo(-10,20*m);x.lineTo(-6,6*m);x.fill();x.strokeStyle='#5a2a14';x.lineWidth=.9;x.stroke();});plieg(x,[[11,0],[5,8.5],[-6,8],[-11,0]],i%2?'#e8915a':'#efa06a',i%2?'#b9552a':'#c46232',h);x.fillStyle='#8f3a17';x.beginPath();x.moveTo(5,0);x.lineTo(-7,3);x.lineTo(-7,-3);x.fill();}
    x.restore();}}
