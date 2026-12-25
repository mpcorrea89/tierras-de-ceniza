"""Piezas de Sculta (assets/sculta/piezas.sculta) -> láminas en grabado para el juego. Uso: piezas_sculta.py ESCENA.obj
Deja assets/mapa/mecanica.webp + mecanica.json (piezas planas) y las mallas de los dados dentro del json."""
import numpy as np,cv2,ctypes,json,sys,pathlib
R=pathlib.Path(__file__).resolve().parent.parent;lib=ctypes.CDLL('/tmp/ras.so');fp=np.ctypeslib.ndpointer(np.float32,flags='C')
lib.ras.argtypes=[fp,ctypes.c_int,ctypes.c_int,ctypes.c_int]+[ctypes.c_float]*3+[fp,fp]
V=[];O={};c=None
for l in open(sys.argv[1]):
    p=l.split()
    if not p:continue
    if p[0]=='v':V.append([float(q) for q in p[1:4]])
    elif p[0]=='o':c=O.setdefault(p[1],[])
    elif p[0]=='f':c.append([int(q.split('/')[0])-1 for q in p[1:]])
V=np.array(V,np.float32)
if V[:,1].min()>-.2 and 0:pass
def tris(F):
    T=np.array([[f[0],f[i],f[i+1]] for f in F for i in range(1,len(f)-1)]);P=V[T];n=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]);a=np.linalg.norm(n,axis=1,keepdims=True);u=n/np.maximum(a,1e-12);at={}
    for i,t in enumerate(T):
        for v in t:at.setdefault(tuple(np.round(V[v],4)),[]).append(i)
    N=np.zeros_like(P)
    for i,t in enumerate(T):
        for k,v in enumerate(t):
            L=at[tuple(np.round(V[v],4))];w=n[L]*((u[L]@u[i])>.80)[:,None];s=w.sum(0);N[i,k]=s/max(np.linalg.norm(s),1e-12)
    return np.concatenate([P,N],2).astype(np.float32).reshape(-1,18)
SS=2
def pinta(n,px,col,cx=0,cy=0,an=2.4,al=None,met=.8,hue=None,semilla=1):
    """px: ancho final; an: ancho en unidades"""
    al=al or an;W=px*SS;H=int(round(px*al/an))*SS;s=W/an;T=tris(O[n]);z=np.full((H,W),-9,np.float32);N=np.zeros((H,W,3),np.float32);lib.ras(np.ascontiguousarray(T),len(T),W,H,cx,cy,s,z,N)
    m=z>-8;N/=np.maximum(np.linalg.norm(N,axis=2,keepdims=True),1e-6);L=np.array([-.50,.55,.67],np.float32);L/=np.linalg.norm(L);h=np.where(m,z,z[m].min());rng=np.random.default_rng(semilla)
    gr=cv2.GaussianBlur(rng.standard_normal((H,W)).astype(np.float32),(0,0),2.2);gr/=gr.std();man=cv2.resize(rng.standard_normal((max(3,H//70),max(3,W//70))).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
    N2=N+np.dstack([cv2.Sobel(gr,-1,1,0),cv2.Sobel(gr,-1,0,1),0*gr])*.021;N2/=np.linalg.norm(N2,axis=2,keepdims=True)+1e-6
    d=np.clip((N2*L).sum(2),0,1);hv=L+np.array([0,0,1],np.float32);hv/=np.linalg.norm(hv);e=np.clip((N2*hv).sum(2),0,1)**22
    so=np.zeros((H,W),np.float32)
    for k in range(1,26):# sombra: se camina hacia la luz sobre las alturas
        q=k*s*.011;M=np.float32([[1,0,-L[0]*q],[0,1,L[1]*q]]);g=cv2.warpAffine(h,M,(W,H),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP*0,borderValue=float(h.min()));so=np.maximum(so,np.clip((g-h-L[2]*q/s)*14,0,1))
    so=cv2.GaussianBlur(so,(0,0),1.6);ao=sum(np.clip((cv2.GaussianBlur(h,(0,0),s*r)-h)/r*.55,0,1) for r in (.02,.05,.11))/3
    t=(.30+.78*d*(1-.72*so))*(1-.75*ao)+.05*man+.02*gr;c_=np.array(col[::-1],np.float32)*(hue(cx,cy,s,W,H) if hue else 1)
    # tinta: canto donde cambian la normal o la altura
    dn=sum(np.abs(np.roll(N,k,ax)-N).sum(2) for ax in (0,1) for k in (1,-1));dh=sum(np.abs(np.roll(h,k,ax)-h) for ax in (0,1) for k in (1,-1))*s
    ed=cv2.GaussianBlur((np.clip((dn-.55)*1.6,0,1)+np.clip((dh-9)*.12,0,1)).clip(0,1),(0,0),1.0);ed=np.clip(ed*1.5,0,1)*m
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32);ond=gr*.9
    def ray(an_,p):u=(xx*np.cos(an_)+yy*np.sin(an_)+ond)/p%1;return np.abs(u-.5)*2
    f1=np.clip((.60-t)*1.5,0,.85);f2=np.clip((.36-t)*1.8,0,.8);k1=np.clip((ray(.78,9.)-(1-f1))*4,0,1);k2=np.clip((ray(-.7,9.)-(1-f2))*4,0,1);tr=np.maximum(k1*.75,k2*.85)
    br=np.clip((ray(.78,13.)-.62)*5,0,1)*np.clip((t-.93)*3,0,.7)
    o=c_*np.clip(t,0,1.25)[...,None]+np.array([190,225,250],np.float32)*(e*(1-so)*met*.75)[...,None]+np.array([170,210,235],np.float32)*(br*.35)[...,None]
    ink=np.array([14,19,26],np.float32);q=np.maximum(tr*.8,ed*.92)[...,None];o=o*(1-q)+ink*q
    A=cv2.dilate(m.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*SS*2+1,)*2)).astype(np.float32);o=np.where(m[...,None],o,ink);A=cv2.GaussianBlur(A,(0,0),.8)*255
    r=np.dstack([o*(A[...,None]/255),A]);r=cv2.resize(r,(W//SS,H//SS),interpolation=cv2.INTER_AREA);r[...,:3]/=np.maximum(r[...,3:],1)/255;return np.clip(r,0,255).astype(np.uint8)
def anillo(cx,cy,s,W,H):
    y,x=np.mgrid[0:H,0:W].astype(np.float32);r=np.hypot(x-W/2,y-H/2)/s;k=np.ones((H,W,1),np.float32)*np.array([1,1,1],np.float32);k[(r>.6)&(r<.885)]=[.36,.33,.34];k[r<.34]=[.62,.66,.72];return k
if __name__=='__main__':
    B=(176,122,66);FE=(124,114,102);LA=(196,150,84);AC=(196,190,178);X={}
    X['aro']=pinta('aro',520,B,an=2.14,hue=anillo);X['aguja']=pinta('aguja',74,AC,cy=.29,an=.26,al=1.34);X['placa']=pinta('placa',520,FE,an=2.34);X['bombin']=pinta('bombin',290,LA,an=1.24);X['ganzua']=pinta('ganzua',56,AC,cy=.63,an=.24,al=1.46);X['rodillo']=pinta('rodillo',330,(150,104,66),an=1.54,al=1.6)
    X['palanca_a']=pinta('palanca_a',200,FE,an=.96,al=2.16);X['palanca_b']=pinta('palanca_b',200,FE,an=.96,al=2.16)
    W=1100;x=y=h=0;J={'p':{}};pos=[]
    for n in sorted(X,key=lambda n:-X[n].shape[0]):
        o=X[n]
        if x+o.shape[1]+3>W:x=0;y+=h+3;h=0
        pos.append((o,x,y));J['p'][n]=[x,y,o.shape[1],o.shape[0]];x+=o.shape[1]+3;h=max(h,o.shape[0])
    A=np.zeros((y+h,W,4),np.uint8)
    for o,a,b in pos:A[b:b+o.shape[0],a:a+o.shape[1]]=o
    f=R/'assets/mapa/mecanica.webp';cv2.imwrite(str(f),A,[cv2.IMWRITE_WEBP_QUALITY,88])
    for n in ('d6','d20'):
        F=O[n];K={};v=[];G=[]
        for q in F:
            g=[]
            for i in q:
                k=tuple(np.round(V[i],4).tolist())
                if k not in K:K[k]=len(v);v.append(k)
                g.append(K[k])
            G.append(g)
        J[n]={'v':v,'f':G};print(n,len(v),len(G),{len(q) for q in G})
    (R/'assets/mapa/mecanica.json').write_text(json.dumps(J));print(A.shape,f.stat().st_size)
    bg=np.full(A.shape[:2]+(3,),(190,216,234),np.float32);t=A[...,3:]/255.;cv2.imwrite('/tmp/mec.png',(bg*(1-t)+A[...,:3]*t).astype(np.uint8))
