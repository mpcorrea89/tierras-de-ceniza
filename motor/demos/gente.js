/* Personajes ilustrados: mandan sobre los dibujos de personajes.js en la isla, las conversaciones y las peleas. Todos miran a la izquierda. */
const GEN=/*GENTE*/null,GI=GEN?new Image():null;if(GI)GI.src=GEN.img;
const hayG=id=>!!(ilus&&GI&&GI.complete&&GI.naturalWidth&&GEN.p[id]);
/* retrato: centro x, arriba y ancho del busto, en partes de la pieza */
const RET={orsa:[.56,0,.95],sorba:[.42,0,1.05],contrabandista:[.5,0,.95],hollin:[.5,0,1.05],ilmo:[.55,0,.95],sereno:[.55,.05,.9],tesa:[.5,0,1],brena:[.42,0,.72],marinero:[.5,0,.85],perro:[.2,0,.5],mastin:[.22,0,.5],madre:[.25,0,.5],ciego:[.25,0,.65],ember:[.45,.12,.9],marana:[.5,.15,.85],carronero:[.25,0,.7],ahogado:[.45,0,.95],espantajo:[.5,0,.6],sombra:[.5,0,.85]};
const recorte0=recorte,render0=render,RIL={};
recorte=id=>{if(!hayG(id))return recorte0(id);if(RIL[id])return RIL[id];const [X,Y,w,h,p]=GEN.p[id],K=Math.min(1,300/h),W2=Math.round(w*K),H2=Math.round(h*K),c=cnv(W2,H2),z=c.getContext('2d');z.imageSmoothingQuality='high';z.drawImage(GI,X,Y,w,h,0,0,W2,H2);
  const so=cnv(W2,H2),q=so.getContext('2d');q.drawImage(c,0,0);q.globalCompositeOperation='source-in';q.fillStyle='#000';q.fillRect(0,0,W2,H2);return RIL[id]={c,so,w:W2,h:H2,pie:p*K,izq:1};};
render=(c,k)=>{if(!hayG(c.id))return render0(c,k);const [X,Y,w,h,p]=GEN.p[c.id],b=k==='busto',o=cnv(900,b?900:1200),x=o.getContext('2d');x.imageSmoothingQuality='high';x.fillStyle=W;x.fillRect(0,0,900,o.height);
  if(b){const [cx,cy,an]=RET[c.id],l=an*w,s=828/l;x.save();x.beginPath();x.rect(36,36,828,828);x.clip();x.drawImage(GI,X,Y,w,h,450-cx*w*s,70-cy*h*s,w*s,h*s);x.restore();x.strokeStyle=INK;x.lineWidth=9;x.strokeRect(22,22,856,856);x.lineWidth=4;x.strokeRect(36,36,828,828);}
  else{const e=Math.min(1,.62+.38*h/600),s=Math.min(840/w,Math.min(740,920*Math.max(.72,e))/h)*(c.id==='ciego'?.72:1),px=Math.max(20,Math.min(880-w*s,450-w*s/2));frame(x);x.drawImage(GI,X,Y,w,h,px,1012-h*s,w*s,h*s);/* media transparencia: así la hoja de pelea sabe qué es figura */x.globalCompositeOperation='destination-out';x.globalAlpha=.5;x.drawImage(GI,X,Y,w,h,px,1012-h*s,w*s,h*s);}
  return o;};
