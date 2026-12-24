"""Todo_Base.png: casas por dentro, casas por fuera y objetos sobre verde, para calcar. Las posiciones quedan en assets/mapa/total.json para recortar lo que vuelva."""
import base64,io,json,pathlib,re,sys
import numpy as np,cv2
from playwright.sync_api import sync_playwright as P
R=pathlib.Path(__file__).resolve().parent.parent;W,H=3840,2160;S=36
src=(R/'tools/objetos_gemini.py').read_text('utf-8');ns={};exec(src[src.index('G=['):src.index('EST=')],ns);OB=[o for _,L in ns['G'] for o in L]
JS=r"""async ([OB,S])=>{await document.fonts.ready;calma=1;ilus=0;const out={casas:{},ext:{},obj:[]};const u=c=>c.toDataURL();
const _f=mueble;const mu=(x,m)=>{if(m.k==='madre')return;if(m.k==='fuego'){const X=m.x*S,Y=m.y*S,w=m.w*S,h=m.h*S;for(let k=0;k<10;k++)circ(x,X+w/2+Math.cos(k*.63)*w*.42,Y+h/2+Math.sin(k*.63)*h*.42,S*.24,k%2?'#6d5c4c':INK);circ(x,X+w/2,Y+h/2,w*.27,'#4a3a30');return;}_f(x,{...m,o:[],niv:0,ab:undefined},S);};
for(const k in CASAS){const C=CASAS[k],c=cnv(C.w*S,C.h*S),x=c.getContext('2d');C.salas.forEach(r=>{x.fillStyle=INK;x.fillRect((r.x-1)*S,(r.y-1)*S,(r.w+2)*S,(r.h+2)*S);});C.salas.forEach(r=>piso(x,r,S,C));C.puertas.forEach(p=>{x.fillStyle=p.grieta||p.paso?'#8d6f4c':'#d8c4a2';x.fillRect(p.x*S,p.y*S,p.w*S,p.h*S);});C.muebles.forEach(m=>mu(x,m));out.casas[k]=[u(c),C.w,C.h];}
['faro','turba','quilla','astillero','garita','cuartel','cerrada','cueva'].forEach(tp=>{const c=cnv(900,1100),x=c.getContext('2d');x.fillStyle='#0f0';x.fillRect(0,0,900,1100);casaPapel(x,tp,450,850,tp==='faro'?95:110,{vis:1});out.ext[tp]=u(c);});
OB.forEach(o=>{const [n,k,w,h]=o;let c;if(k[0]==='*'){c=cnv(400,400);const y=c.getContext('2d'),q=k.slice(1);y.translate(200,200);if(q==='piedra'){y.scale(3,3);sh(y,[[0,-55],[36,-31],[42,22],[22,44],[-26,44],[-42,15],[-33,-33]],INK);}else if(q==='candado'){y.scale(13,13);candado(y,0,0);}else if(q==='cepo'){y.scale(3.4,3.4);y.strokeStyle=INK;y.lineWidth=8;y.beginPath();y.arc(0,0,42,0,7);y.stroke();for(let a=0;a<12;a++){const t=a*.5236;poly(y,[[Math.cos(t-.12)*40,Math.sin(t-.12)*40],[Math.cos(t+.12)*40,Math.sin(t+.12)*40],[Math.cos(t)*20,Math.sin(t)*20]]);}circ(y,0,0,11);}
  else{const f=q.slice(-1),kk=/\d/.test(f)?q.slice(0,-1):q,Z=Math.min(380/w,380/h);y.translate(-w*Z/2,-h*Z/2);if(kk==='fuego'){for(let i=0;i<10;i++)circ(y,w*Z/2+Math.cos(i*.63)*w*Z*.42,h*Z/2+Math.sin(i*.63)*h*Z*.42,Z*.24,i%2?'#6d5c4c':INK);sh(y,[[w*Z*.5,h*Z*.2],[w*Z*.7,h*Z*.45],[w*Z*.62,h*Z*.72],[w*Z*.36,h*Z*.72],[w*Z*.3,h*Z*.45]],EMB);}else _f(y,{k:kk,x:0,y:0,w,h,ab:f==='1'?1:undefined,o:[]},Z);}out.obj.push(['a',u(c)]);}
 else if(largoD[n]){const Z=400/h;c=cnv(w*Z,400);const y=c.getContext('2d');largoD[n](y,w*Z,400);out.obj.push(['a',u(c)]);}
 else out.obj.push(['b',u(icono(icoDe([k,n])))]);});return out;}"""
im=lambda d:cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),cv2.IMREAD_UNCHANGED)
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':390,'height':800});g.on('pageerror',lambda e:print('ERR',e));g.goto((R/'dist/recorrer.html').as_uri()+'#prueba');g.wait_for_timeout(1500);D=g.evaluate(JS,[[list(o[:4]) for o in OB],S]);b.close()
L=np.zeros((H,W,3),np.float32);L[:]=(0,255,0);J={'W':W,'H':H,'S':S,'casas':{},'ext':{},'obj':{}}
def pon(rgba,x,y):
    h,w=rgba.shape[:2];a=rgba[...,3:].astype(np.float32)/255;L[y:y+h,x:x+w]=L[y:y+h,x:x+w]*(1-a)+rgba[...,:3]*a
g=S;x=24
for k in ('faro','madriguera','cuartel'):
    d,w,h=D['casas'][k];pon(im(d),x,24);J['casas'][k]=[x,24,w*S,h*S];x+=w*S+g
x=24;y=24+24*S+g
for k in ('brena','ilmo','choza','cueva'):
    d,w,h=D['casas'][k];pon(im(d),x,y);J['casas'][k]=[x,y,w*S,h*S];x+=w*S+g+14
CR=np.array([0xcb,0xe6,0xf3],np.float32)
def orla(a,r):  # contorno crema
    a=cv2.copyMakeBorder(a,r+2,r+2,r+2,r+2,cv2.BORDER_CONSTANT,value=(0,0,0,0));m=a[...,3];e=cv2.GaussianBlur(cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2)),(3,3),0);t=m[...,None]/255.;c=a[...,:3]*t+CR*(1-t);return np.dstack([c,e]).astype(np.uint8)
def cabe(a,w,h):
    ys,xs=np.where(a[...,3]>20);a=a[ys.min():ys.max()+1,xs.min():xs.max()+1];f=min(w/a.shape[1],h/a.shape[0]);z=a.astype(np.float32);z[...,:3]*=z[...,3:]/255;z=cv2.resize(z,None,fx=f,fy=f,interpolation=cv2.INTER_AREA if f<1 else cv2.INTER_CUBIC);z[...,:3]/=np.maximum(z[...,3:],1)/255;return np.clip(z,0,255).astype(np.uint8),(int(xs.min()),int(ys.min())),f
x0=24+83*S+3*g;cw=(W-x0-10)//2;ch=338
for i,(k,d) in enumerate(D['ext'].items()):
    a=im(d)[...,:3].astype(np.int32);v=(a[...,1]>a[...,2]*1.9+18)&(a[...,1]>a[...,0]*1.9+18);al=cv2.erode((~v).astype(np.uint8)*255,np.ones((2,2)));a=np.dstack([a.astype(np.uint8),al]);z,o,f=cabe(a,cw-46,ch-34);z=orla(z,6)
    X=x0+(i%2)*cw+(cw-z.shape[1])//2;Y=16+(i//2)*ch+(ch-z.shape[0])//2;pon(z,X,Y);J['ext'][k]=[X,Y,z.shape[1],z.shape[0],o[0],o[1],f]
N=len(OB);co=20;y0=y+12*S+20;cw=(W-20)/co;ch=(H-y0-6)/3
for i,(t,d) in enumerate(D['obj']):
    a=im(d)
    if t=='b':  # papel de afuera transparente, papel de adentro crema
        q=cv2.copyMakeBorder(a[...,:3],2,2,2,2,cv2.BORDER_CONSTANT,value=(255,255,255));n,lb=cv2.connectedComponents((q.min(2)>128).astype(np.uint8),connectivity=4);al=np.where(lb==lb[0,0],0,255).astype(np.uint8);a=np.dstack([q,cv2.GaussianBlur(al,(3,3),0)])
    else:a=a.copy()
    w=a[...,:3].min(2)>225;a[w,:3]=CR
    z,_,f=cabe(a,cw-44,ch-34);z=orla(z,6);X=int(10+(i%co)*cw+(cw-z.shape[1])/2);Y=int(y0+(i//co)*ch+(ch-z.shape[0])/2);pon(z,X,Y);J['obj'][OB[i][0]]=[X,Y,z.shape[1],z.shape[0]]
cv2.imwrite(sys.argv[1],np.clip(L,0,255).astype(np.uint8));(R/'assets/mapa/total.json').write_text(json.dumps(J,ensure_ascii=False),'utf-8');print(N,x0,y0,ch)
