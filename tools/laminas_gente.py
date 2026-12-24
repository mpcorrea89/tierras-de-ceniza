"""Personajes_Base.png y Viajero_Base.png: figuras sobre verde para calcar. El viajero va en capas que comparten el mismo marco de 900x1200.
Las posiciones quedan en assets/mapa/gente.json y viajero.json para recortar e integrar lo que vuelva."""
import base64,json,pathlib,sys
import cv2,numpy as np
from playwright.sync_api import sync_playwright as P
R=pathlib.Path(__file__).resolve().parent.parent;OUT=pathlib.Path(sys.argv[1]);W,H=3840,2160;CR=np.array([0xcb,0xe6,0xf3],np.float32)
JS=r"""()=>{ilus=0;const lien=f=>{const c=cnv(900,1200),x=c.getContext('2d');f(x);return c.toDataURL();},G={},V={};
CH.filter(c=>c.id!=='viajero').forEach(c=>{G[c.id]=lien(x=>{if(!c.r){x.translate(900,0);x.scale(-1,1);}c.full?c.full(x):person(x,c.p);});});
const corto=(x,L)=>{sh(x,[[112,-128],[92,-206],[0,-246],[-104,-214],[-146,-120],[-128,-10],[-96,50],[-72,40],[-62,-40],[-30,-104],[40,-138]]);arcs(x,L,[[[80,-180],[-10,-206],[-96,-150],[-116,-50]],[[40,-150],[-40,-130],[-84,-50]]]);},
trenza=(x,L)=>{sh(x,[[112,-132],[84,-212],[-10,-246],[-116,-206],[-156,-100],[-150,30],[-190,150],[-176,290],[-140,330],[-112,280],[-96,150],[-76,40],[-64,-40],[-20,-104],[50,-140]]);arcs(x,L,[[[80,-186],[-20,-206],[-108,-130],[-116,20]],[[-168,120],[-120,150]],[[-176,180],[-118,206]],[[-174,240],[-122,262]]]);};
const brazoL=x=>limb(x,[[446,404],[420,500],[440,600]],46),tdeco=(x,P)=>{band(x,P,596,38,'olas');folds(x,[[[540,420],[552,500],[548,580]],[[430,430],[424,520],[432,580]]]);};
V.hombre=lien(x=>person(x,{step:50,H:{hair:corto,mood:.4},torsoD:tdeco,far:brazoL}));
V.mujer=lien(x=>person(x,{step:50,H:{hair:trenza,mood:.4,nose:-6,chin:-10},torso:[[404,352],[496,338],[548,380],[568,470],[552,560],[580,650],[480,668],[388,650],[402,560],[386,470]],torsoD:tdeco,far:brazoL}));
V.brazo=lien(x=>{limb(x,[[530,400],[610,480],[684,486]],50);hand(x,690,488,24);});
V.alto=lien(x=>{limb(x,[[530,400],[624,372],[690,300]],50);hand(x,698,292,24);});
const cab=f=>lien(x=>{x.translate(470,232);x.scale(.6,.6);f(x);});
V.capucha=cab(x=>{HAIR.capucha(x,1.25);});
V.yelmo=cab(x=>{sh(x,[[128,-60],[120,-170],[60,-250],[-30,-268],[-120,-220],[-160,-110],[-158,30],[-130,110],[-60,96],[-56,10],[-20,-56],[60,-66]]);arcs(x,1.25,[[[122,-96],[20,-104],[-80,-60],[-104,60]],[[20,-262],[-10,-180],[-20,-108]]]);[[90,-84],[30,-92],[-40,-76],[-88,-24],[-108,44]].forEach(([a,b])=>circ(x,a,b,8,W));poly(x,[[118,-80],[134,-70],[136,20],[116,8]]);arcs(x,1.25,[[[-120,-150],[-90,-170],[-76,-140]]]);});
V.capa=lien(x=>{const c=CH.find(q=>q.id==='viajero').p;sh(x,c.cape);c.capeD(x);sh(x,[[398,336],[470,360],[552,352],[584,400],[520,440],[430,452],[366,430],[352,380]],INK,6);folds(x,[[[380,392],[440,420],[520,408],[566,386]]]);circ(x,540,392,13,EMB,3);});
V.capote=lien(x=>{const P=[[392,344],[500,330],[572,376],[602,480],[596,640],[632,800],[622,868],[480,884],[352,866],[352,780],[376,640],[366,480]];sh(x,P);band(x,P,818,40,'zig');folds(x,[[[486,350],[500,520],[496,640],[510,870]],[[400,440],[396,560],[388,640]]]);[[524,430],[526,500],[526,570]].forEach(([a,b])=>circ(x,a,b,9,W));line(x,[[372,640],[596,640]],16,W);line(x,[[372,640],[596,640]],6,INK);sh(x,[[420,330],[510,318],[552,352],[520,400],[440,396],[404,366]],INK,5);});
V.cota=lien(x=>{const P=[[392,346],[500,332],[568,378],[598,480],[590,640],[604,742],[486,762],[366,742],[380,640],[370,480]];sh(x,P);x.save();blob(x,P);x.clip();x.strokeStyle=W;x.lineWidth=5;for(let j=0;j<17;j++)for(let i=0;i<10;i++){x.beginPath();x.arc(360+i*28+(j%2)*14,352+j*25,13,.15,Math.PI-.15);x.stroke();}x.restore();line(x,[[374,644],[594,644]],16,INK);});
V.guantes=lien(x=>{limb(x,[[624,484],[690,488]],56);circ(x,694,488,34);arcs(x,1,[[[634,456],[640,484],[634,514]],[[650,456],[656,486],[650,516]],[[700,470],[716,482]],[[700,488],[718,494]]],6);});
V.botas=lien(x=>{const b=(a,p)=>{sh(x,[[a-40,800],[a+40,800],[a+34,900],[a+40,965],[a+98,986],[a+98,1006],[a-42,1006],[a-34,920]]);arcs(x,1,[[[a-38,824],[a+38,824]],[[a-30,960],[a+30,960]]],6);[850,880,910].forEach(q=>line(x,[[a-10,q],[a+18,q+10]],5));};b(350);b(574);});
V.cinto=lien(x=>{limb(x,[[378,628],[480,640],[584,626]],26);[[410,650],[540,648]].forEach(([a,b])=>{sh(x,[[a-26,b],[a+26,b],[a+30,b+56],[a,b+70],[a-30,b+56]],INK,4);line(x,[[a-20,b+22],[a+20,b+22]],5);});x.strokeStyle=W;x.lineWidth=6;x.strokeRect(462,626,36,28);x.fillStyle=INK;x.fillRect(478,662,18,14);circ(x,487,694,17,EMB,3);});
const A={};for(const [n,l,w] of [['Arpón del náufrago',960,.25],['Hacha corta',420,.34],['Hacha de guerra',640,.5],['Espada corta',470,.33],['Espada larga',620,.25],['Maza de hierro',430,.34],['Daga curva',300,.5],['Colmillo de la Madre',320,.5],['Rama quemada',520,.34]]){const H=l*1.5,W_=H*w,c=cnv(W_+20,H+20),x=c.getContext('2d');x.translate(10,10);largoD[n](x,W_,H);A[n]=[c.toDataURL(),l];}
{const c=cnv(420,980),x=c.getContext('2d');x.lineCap='round';x.strokeStyle=INK;x.lineWidth=30;x.beginPath();x.moveTo(50,30);x.bezierCurveTo(470,220,470,740,50,930);x.stroke();x.strokeStyle=W;x.lineWidth=6;[380,412,548,580].forEach(q=>{x.beginPath();x.moveTo(338,q);x.lineTo(388,q);x.stroke();});x.strokeStyle=INK;x.lineWidth=7;x.beginPath();x.moveTo(50,30);x.lineTo(50,930);x.stroke();A['Arco de caza']=[c.toDataURL(),620];}
{const c=cnv(420,420),x=c.getContext('2d');x.drawImage(objImg('escudo'),10,10,400,400);A['Escudo de la guarnición']=[c.toDataURL(),280];}
return [G,V,A];}"""
im=lambda d:cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),cv2.IMREAD_UNCHANGED)
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':390,'height':800});g.on('pageerror',lambda e:print('ERR',e));g.goto((R/'dist/recorrer.html').as_uri()+'#prueba');g.wait_for_timeout(1500);G,V,AR=g.evaluate(JS);b.close()
def lim(a):
    a=a.copy();w=(a[...,:3].min(2)>225)&(a[...,3]>120);a[w,:3]=CR;return a
def caja(a):ys,xs=np.where(a[...,3]>20);return xs.min(),ys.min(),xs.max()+1,ys.max()+1
def esc(a,f):
    z=a.astype(np.float32);z[...,:3]*=z[...,3:]/255;z=cv2.resize(z,None,fx=f,fy=f,interpolation=cv2.INTER_AREA if f<1 else cv2.INTER_CUBIC);z[...,:3]/=np.maximum(z[...,3:],1)/255;return np.clip(z,0,255).astype(np.uint8)
def orla(a,r=7):
    a=cv2.copyMakeBorder(a,r+2,r+2,r+2,r+2,cv2.BORDER_CONSTANT,value=(0,0,0,0));m=a[...,3];e=cv2.GaussianBlur(cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2)),(3,3),0);t=m[...,None]/255.;return np.dstack([a[...,:3]*t+CR*(1-t),e]).astype(np.uint8)
def lienzo():L=np.zeros((H,W,3),np.float32);L[:]=(0,255,0);return L
def pon(L,z,x,y):h,w=z.shape[:2];a=z[...,3:].astype(np.float32)/255;L[y:y+h,x:x+w]=L[y:y+h,x:x+w]*(1-a)+z[...,:3]*a
# --- gente: tres filas, la escala más grande que cabe
FIL=[['orsa','sorba','contrabandista','hollin','ilmo','sereno','tesa','brena','marinero'],['perro','mastin','madre','ciego'],['ember','marana','carronero','ahogado','espantajo','sombra']]
A={};
for k,d in G.items():
    a=lim(im(d));x0,y0,x1,y1=caja(a);A[k]=(a[y0:y1,x0:x1],int(x0),int(y0))
FIL=[[k for k in f if k in A] for f in FIL];falta=[k for k in A if k not in sum(FIL,[])];print('sin fila',falta);J={'W':W,'H':H,'p':{}};L=lienzo()
al=[(H-110)*q for q in (.40,.255,.345)];y=26
for f,hh in zip(FIL,al):
    e=min(hh/max(A[k][0].shape[0] for k in f),(W-40-len(f)*44)/sum(A[k][0].shape[1] for k in f));an=sum(A[k][0].shape[1]*e+18 for k in f);g_=(W-an)/(len(f)+1);x=g_
    for k in f:
        z=orla(esc(A[k][0],e));Y=int(y+hh-A[k][0].shape[0]*e);pon(L,z,int(x),Y);J['p'][k]=[int(x),Y,z.shape[1],z.shape[0],A[k][1],A[k][2],round(e,5)];x+=z.shape[1]+g_
    y+=hh+30
cv2.imwrite(str(OUT/'Personajes_Base.png'),np.clip(L,0,255).astype(np.uint8));(R/'assets/mapa/gente.json').write_text(json.dumps(J))
# --- viajero: mismo marco para todas las capas
L=lienzo();K=['hombre','mujer','capa','capote','cota','capucha','brazo','alto','guantes','botas','cinto','yelmo'];J={'W':W,'H':H,'p':{}};e=1.06
V={k:lim(im(d)) for k,d in V.items()};B={k:caja(a) for k,a in V.items()}
F1=['hombre','mujer','capa','capote','cota'];F2=['capucha','yelmo','brazo','alto','guantes','botas','cinto']
for f,yb,ee in ((F1,955,.95),(F2,1200,1.22)):
    an=sum((B[k][2]-B[k][0])*ee+18 for k in f);g_=(W-an)/(len(f)+1);x=g_
    for k in f:
        x0,y0,x1,y1=B[k];z=orla(esc(V[k][y0:y1,x0:x1],ee));Y=int(yb-(y1-y0)*ee-14) if f is F1 else int(yb-z.shape[0]/2);pon(L,z,int(x),Y);J['p'][k]=[int(x),Y,z.shape[1],z.shape[0],int(x0),int(y0),ee];x+=z.shape[1]+g_
# armas acostadas, con la punta a la derecha
ARM={}
for n,(d,l) in AR.items():
    a=lim(im(d));x0,y0,x1,y1=caja(a);a=a[y0:y1,x0:x1];ARM[n]=(a,l)
for f,yc in ((['Arpón del náufrago','Hacha de guerra','Espada larga','Espada corta'],1515),(['Hacha corta','Maza de hierro','Rama quemada','Daga curva','Colmillo de la Madre'],1790),(['Arco de caza'],2012),(['Escudo de la guarnición'],235)):
    ee=1.12;T_=[orla(cv2.rotate(esc(ARM[n][0],ARM[n][1]*ee/ARM[n][0].shape[0]),cv2.ROTATE_90_CLOCKWISE)) for n in f];g_=(W-sum(t.shape[1] for t in T_))/(len(f)+1);x=g_
    for n,t in zip(f,T_):
        x={'Arco de caza':1850,'Escudo de la guarnición':3170}.get(n,x)
        Y=int(yc-t.shape[0]/2);pon(L,t,int(x),Y);J['p'][n]=[int(x),Y,t.shape[1],t.shape[0],ARM[n][1],ee];x+=t.shape[1]+g_
q=list(J['p'].items())
for i,(a,A_) in enumerate(q):
    for b,B_ in q[i+1:]:
        if A_[0]<B_[0]+B_[2] and B_[0]<A_[0]+A_[2] and A_[1]<B_[1]+B_[3] and B_[1]<A_[1]+A_[3]:print('SE TOCAN',a,b)
    if A_[0]<0 or A_[1]<0 or A_[0]+A_[2]>W or A_[1]+A_[3]>H:print('FUERA',a)
cv2.imwrite(str(OUT/'Viajero_Base.png'),np.clip(L,0,255).astype(np.uint8));(R/'assets/mapa/viajero.json').write_text(json.dumps(J))
# --- muestra: el viajero vestido, con las armas ya ilustradas
def viste(base,ropa,arma,esc_=0,br='brazo'):
    C=np.zeros((1360,900,4),np.float32)
    def capa(a,x,y):
        y+=160;h,w=a.shape[:2];X0,Y0=max(0,x),max(0,y);X1,Y1=min(900,x+w),min(1360,y+h);s=a[Y0-y:Y1-y,X0-x:X1-x].astype(np.float32);t=s[...,3:]/255;D=C[Y0:Y1,X0:X1];D[...,:3]=D[...,:3]*(1-t)+s[...,:3]*t;D[...,3:]=np.maximum(D[...,3:],s[...,3:])
    def cp(k):x0,y0,x1,y1=B[k];capa(orla(V[k][y0:y1,x0:x1],5),x0-7,y0-7)
    def pz(n,cx,cy,alto):a=ARM[n][0];a=orla(esc(a,alto/a.shape[0]),5);capa(a,int(cx-a.shape[1]/2),int(cy))
    if 'capa' in ropa:cp('capa')
    cp(base)
    for k in ('botas','cota','capote','cinto'):
        if k in ropa:cp(k)
    for k in ('capucha','yelmo'):
        if k in ropa:cp(k)
    if esc_:pz('Escudo de la guarnición',610,440,270)
    if arma:n,al_,sub=arma;pz(n,(692 if br=='brazo' else 700)-(68 if n=='Arco de caza' else 0),(488 if br=='brazo' else 292)-sub,al_)
    cp(br)
    if 'guantes' in ropa and br=='brazo':cp('guantes')
    return C
M=[viste('hombre',[],('Arpón del náufrago',960,520)),viste('mujer',['capucha','capa'],('Hacha corta',420,330)),viste('hombre',['yelmo','cota','botas','cinto'],('Espada corta',470,410),1),viste('mujer',['capote','botas'],('Arco de caza',480,240)),viste('hombre',['capucha','capa','guantes'],('Maza de hierro',430,340),0,'alto'),viste('mujer',['yelmo','cota','guantes','botas'],('Espada larga',600,540),0)]
o=np.zeros((1150,6*640,3),np.float32);o[:]=(0x9a,0xcf,0xea)
for i,c in enumerate(M):
    c=c[40:1190,190:830];t=c[...,3:]/255;o[:,i*640:i*640+640]=o[:,i*640:i*640+640]*(1-t)+c[...,:3]*t
cv2.imwrite(str(OUT/'Viajero_Muestra.png'),cv2.resize(np.clip(o,0,255).astype(np.uint8),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
