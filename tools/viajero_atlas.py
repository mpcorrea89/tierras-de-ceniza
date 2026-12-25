"""Junta las capas del viajero (assets/viajero) en un atlas para el juego: assets/mapa/viajero_il.webp y .json.
p: capa -> [x,y,w,h, dónde va en el marco del cuerpo x,y]; a: arma -> [x,y,w,h, largo, agarre 0..1, eje 0..1]"""
from viajero_ropa import *
import json
base=lee(D/'cuerpo_base.png');F={};A={}
def mete(n,rgb,al):
    ys,xs=np.where(al>8)
    if len(ys)<20:return
    y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;F[n]=(np.dstack([rgb,al]).astype(np.uint8)[y0:y1,x0:x1],int(x0),int(y0))
for s in 'mf':
    x0,x1=MIT[s];b=base[:,x0:x1];d=dentro(b);mete('cuerpo_'+s,b,cv2.GaussianBlur(d*255,(0,0),.7))
    for q in ORD+['capa']:
        i=cv2.imread(str(D/f'{q}_{s}.png'),-1);mete(f'{q}_{s}',i[...,:3],i[...,3])
        if q!='capa':z=cv2.imread(str(D/f'{q}_{s}_borra.png'),0);z=cv2.morphologyEx(z,cv2.MORPH_OPEN,ker(1));mete(f'{q}_{s}_b',np.zeros_like(b),cv2.dilate(z,ker(1)))
        if q=='capa':al=i[...,3]*cv2.GaussianBlur(cv2.dilate(d,ker(5)).astype(np.float32),(0,0),1.);al[340:]=0;mete('hombros_'+s,i[...,:3],al)
        if q=='abrigo':
            k=np.zeros((H,x1-x0),np.uint8);cv2.fillPoly(k,[np.array({'m':[(255,290),(318,290),(320,340),(326,352),(327,386),(300,398),(255,398)],'f':[(925,290),(992,290),(993,335),(997,345),(999,380),(975,394),(925,394)]}[s])-[x0,0]],1);mete('manga_'+s,i[...,:3],i[...,3]*k)
for n,(l,pt) in LARGO.items():A[n]=(arma(n),l,pt,.93 if n=='Arco de caza' else .5)
A['Escudo de la guarnición']=(arma('Escudo de la guarnición'),205,.5,.5)
W2=1400;x=y=h=0;pos=[]
for n,o in sorted([(k,v[0]) for k,v in F.items()]+[(k,v[0]) for k,v in A.items()],key=lambda q:-q[1].shape[0]):
    if x+o.shape[1]+3>W2:x=0;y+=h+3;h=0
    pos.append((n,o,x,y));x+=o.shape[1]+3;h=max(h,o.shape[0])
T=np.zeros((y+h,W2,4),np.uint8);J={'p':{},'a':{},'puno':{s:PUNO[s] for s in 'mf'},'cad':{s:CAD[s] for s in 'mf'}}
for n,o,X,Y in pos:
    T[Y:Y+o.shape[0],X:X+o.shape[1]]=o;q=[X,Y,o.shape[1],o.shape[0]]
    if n in F:J['p'][n]=q+[F[n][1],F[n][2]]
    else:J['a'][n]=q+list(A[n][1:])
f=R/'assets/mapa/viajero_il.webp';cv2.imwrite(str(f),T,[cv2.IMWRITE_WEBP_QUALITY,88]);(R/'assets/mapa/viajero_il.json').write_text(json.dumps(J,ensure_ascii=False),encoding='utf-8');print(T.shape,f.stat().st_size)
