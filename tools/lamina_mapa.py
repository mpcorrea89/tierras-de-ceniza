"""Lámina con la isla entera, sin niebla, y las siete casas abiertas con sus muebles. Sale de los datos del juego."""
import base64,pathlib,sys
from playwright.sync_api import sync_playwright as P
R=pathlib.Path(__file__).resolve().parent.parent
JS=r"""async()=>{await document.fonts.ready;const W=3560,H=2640,c=cnv(W,H),x=c.getContext('2d');x.fillStyle='#ead9bd';x.fillRect(0,0,W,H);
const F=(z,b)=>x.font=(b||'')+z+'px "IM Fell English",Georgia,serif',tx=(s,X,Y,z,al='left',co=INK)=>{F(z);x.textAlign=al;x.textBaseline='middle';x.fillStyle=co;x.fillText(s,X,Y);};
const num=(n,X,Y,r,co='#b1341c')=>{x.fillStyle='#f6e8cd';x.beginPath();x.arc(X,Y,r+3,0,7);x.fill();x.fillStyle=co;x.beginPath();x.arc(X,Y,r,0,7);x.fill();tx(n,X,Y+1,r*1.3,'center','#fff6e2');};
tx('Tierras de Ceniza · El último faro',W/2,62,66,'center');tx('La isla y sus casas por dentro',W/2,122,36,'center','#8c2a14');
/* isla */const S=23,mx=1015,my=165,mw=1530,mh=2420,cx=51,cy=48,ox=mx+mw/2-cx*S,oy=my+mh/2-cy*S;x.save();x.beginPath();x.rect(mx,my,mw,mh);x.clip();x.fillStyle='#bda57e';x.fillRect(mx,my,mw,mh);x.drawImage(pintaIsla(),ox,oy,100*S,100*S);sierpe(x,ISLA.mar0,3,S,ox,oy);
x.save();x.translate(ox+PASO_TABLON.x*S,oy+PASO_TABLON.y*S);x.rotate(-1.45);x.fillStyle=INK;x.fillRect(-19,-6,38,12);x.fillStyle='#c79a63';x.fillRect(-17.5,-4.5,35,4);x.fillRect(-17.5,.8,35,3.8);x.restore();
PIEDRAS.forEach(q=>piedra(x,ox+q.x*S,oy+q.y*S,17,q.k));
const O=['faro','cueva','madriguera','cuartel','brena','ilmo','choza'];
SITIOS.concat(GENTE).filter(q=>q.tp||q.c).sort((a,b)=>a.y-b.y).forEach(q=>{const X=ox+q.x*S,Y=oy+q.y*S;q.c?ficha(x,q.c,X,Y,q.c==='tesa'?36:47,q.d,0,{quieto:1}):casaPapel(x,q.tp,X,Y,S*1.12,{hum:q.hum,vis:1});});
SITIOS.forEach(s=>{const X=ox+s.x*S,Y=oy+s.y*S;if(s.id==='madri'){circ(x,X,Y,15,'#6a5138',2);circ(x,X,Y+1,10,'#120c08');}else if(!s.tp&&s.id!=='pozo')circ(x,X,Y,6,INK,2);const n=s.id==='madri'?'La Madriguera':(s.r||s.n);rotulo(x,n,X,Y+(s.tp==='faro'?34:s.tp?26:24),23);const k=O.indexOf(s.casa);if(k>=0)num(k+1,X+(s.tp?46:32),Y-(s.tp?34:14),17);});
rosa(x,mx+mw-100,my+110,68,0);x.restore();x.strokeStyle=INK;x.lineWidth=6;x.strokeRect(mx,my,mw,mh);
/* casas */const casa=(id,X,Y,S,ancho)=>{const C=CASAS[id],k=O.indexOf(id)+1;num(k,X+24,Y+26,22);tx(C.n+(id==='madriguera'?', bajo tierra':''),X+60,Y+26,36);Y+=54;x.save();x.translate(X,Y);
C.salas.forEach(r=>{x.fillStyle=INK;x.fillRect((r.x-1)*S,(r.y-1)*S,(r.w+2)*S,(r.h+2)*S);});C.salas.forEach(r=>piso(x,r,S,C));C.puertas.forEach(p=>puerta(x,p,S));C.muebles.forEach(f=>mueble(x,{...f,ab:f.niv?1:f.ab},S));(C.gente||[]).forEach(g=>g.c&&genteTop(x,g.c,g.x*S,g.y*S,S*.55,g.d));(C.runas||[]).forEach(q=>piedra(x,q.x*S,q.y*S,S*.62,q.k));if(C.perro){const q=C.perro.ronda[0];perroTop(x,q[0]*S,q[1]*S,S*.42,.4,0,1);}
C.salas.forEach(r=>{/* el nombre va en el tramo de muro sin puerta más ancho */let H=[[r.x-.7,r.x+r.w+.7]];C.puertas.filter(p=>p.y<r.y&&p.y+p.h>r.y-1).forEach(p=>H=H.flatMap(([a,b])=>p.x>=b||p.x+p.w<=a?[[a,b]]:[[a,p.x-.2],[p.x+p.w+.2,b]]));const [a,b]=H.sort((u,v)=>v[1]-v[0]-u[1]+u[0])[0];let z=S*.66;F(z);while(x.measureText(r.n).width>(b-a)*S&&z>13)F(--z);x.textAlign='center';x.textBaseline='middle';x.fillStyle='#ead9bd';x.fillText(r.n,(a+b)/2*S,(r.y-.5)*S);});
const L=[],ix={};C.muebles.forEach(f=>{const n=f.n;if(!ix[n]){L.push(n);ix[n]=L.length;}});C.muebles.forEach(f=>num(ix[f.n],(f.x+f.w)*S-9,f.y*S+9,12,'#1a1310'));x.restore();
let yy=Y+C.h*S+22,xx=X;L.forEach((n,i)=>{F(25);const w=x.measureText(n).width+52;if(xx+w>X+ancho&&xx>X){xx=X;yy+=33;}num(i+1,xx+13,yy,12,'#1a1310');tx(n,xx+31,yy+1,25);xx+=w;});return yy+34;};
let y=165;const lx=45;[['cuartel',36.5],['brena',38],['ilmo',38],['choza',38]].forEach(([k,s])=>y=casa(k,lx,y,s,930)+(k==='choza'?0:14));const fi=y;y=165;[['faro',34],['cueva',34],['madriguera',31.5]].forEach(([k,s])=>y=casa(k,2585,y,s,945)+14);
return [c.toDataURL('image/png'),fi,y,H];}"""
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':390,'height':800});g.on('pageerror',lambda e:print('ERR',e))
    g.goto((R/'dist/recorrer.html').as_uri()+'#prueba');g.wait_for_timeout(2000);d,*r=g.evaluate(JS);print(r)
    s=sys.argv[1] if len(sys.argv)>1 else str(R/'dist/mapa_completo.png');open(s,'wb').write(base64.b64decode(d.split(',')[1]));b.close()
