"""Saca cada prenda comparando «cuerpo vestido» con «cuerpo limpio» y la guarda como capa. Uso: viajero_ropa.py PRENDA=lamina.png ... ; muestra en /tmp/ropa.png"""
import cv2,numpy as np,sys,pathlib
R=pathlib.Path(__file__).resolve().parent.parent;D=R/'assets/viajero';W,H=1344,756;MIT={'m':(40,560),'f':(712,1232)}
ker=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*n+1,)*2)
def lee(f):a=cv2.imread(str(f));return cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA) if a.shape[1]!=W else a
def dentro(a,mn=2500):
    """alfa de la figura sin su contorno crema"""
    f=a.astype(np.int32);b,g,r=f[...,0],f[...,1],f[...,2];ver=(g-np.maximum(b,r)>28);cre=(f.min(2)>135)&(f.max(2)-f.min(2)<95)
    fuera=ver.astype(np.uint8);lim=cv2.dilate(fuera,ker(13))
    while 1:
        n=cv2.dilate(fuera,np.ones((3,3),np.uint8))&((cre|ver)&(lim>0)).astype(np.uint8)|fuera
        if (n==fuera).all():break
        fuera=n
    m=cv2.morphologyEx((1-fuera).astype(np.uint8),cv2.MORPH_OPEN,ker(1));n,L,S,_=cv2.connectedComponentsWithStats(m)
    m=np.isin(L,[i for i in range(1,n) if S[i,4]>mn]).astype(np.uint8);return m
def alinea(a,base):
    ga,gb=[cv2.cvtColor(q,cv2.COLOR_BGR2GRAY) for q in (a,base)];M=np.eye(2,3,dtype=np.float32)
    try:_,M=cv2.findTransformECC(gb,ga,M,cv2.MOTION_AFFINE,(3,120,1e-6),None,5)
    except cv2.error:print('sin alinear')
    print('corrimiento',np.round(M[:,2]+M[:,:2]@[200,380]-[200,380],2));return cv2.warpAffine(a,M,(a.shape[1],a.shape[0]),flags=cv2.INTER_LANCZOS4|cv2.WARP_INVERSE_MAP,borderValue=(0,255,0))
def saca(f,s,base,quita=None):
    x0,x1=MIT[s];b=base[:,x0:x1];a=alinea(lee(f)[:,x0:x1],b);mb,ma=dentro(b),dentro(a)
    la,lb=[cv2.GaussianBlur(cv2.cvtColor(q,cv2.COLOR_BGR2LAB).astype(np.float32),(0,0),2.2) for q in (a,b)];d=np.sqrt((((la-lb)*[.8,1.6,1.6])**2).sum(2))
    m=((d>17)&(ma>0)|((ma>0)&(mb==0))).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,ker(6));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,ker(3))&ma
    n,L,S,_=cv2.connectedComponentsWithStats(m);print(f,s,[int(S[i,4]) for i in range(1,n) if S[i,4]>150]);m=np.isin(L,[i for i in range(1,n) if S[i,4]>700]).astype(np.uint8)
    # huecos de adentro
    c,h=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    for i,q in enumerate(c):
        if h[0][i][3]>=0 and cv2.contourArea(q)<400:cv2.drawContours(m,c,i,1,-1)
    # la orilla que sigue igual al cuerpo no es prenda: se pela
    fi=np.sqrt(((cv2.GaussianBlur(a,(0,0),.8).astype(np.float32)-cv2.GaussianBlur(b,(0,0),.8))**2).sum(2))
    for _ in range(9):
        o=m&(1-cv2.erode(m,np.ones((3,3),np.uint8)));m=m&(1-(o&((fi<38)&(b.max(2)>60)).astype(np.uint8)))
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,ker(2))
    if quita=='capa':# rasgones: se ve lo de atrás
        cl=((a.min(2)>140)&(m>0)).astype(np.uint8);m=m&(1-cv2.dilate(cv2.morphologyEx(cl,cv2.MORPH_OPEN,ker(2)),ker(1)))
        ig=((cv2.GaussianBlur(fi,(0,0),1.6)<26)&(mb>0)).astype(np.uint8);m=m&(1-cv2.dilate(cv2.morphologyEx(ig,cv2.MORPH_OPEN,ker(3)),ker(2)));n,L,S,_=cv2.connectedComponentsWithStats(m);m=np.isin(L,[i for i in range(1,n) if S[i,4]>500]).astype(np.uint8)
    if 'cinto' in str(quita):# el cuero se confunde con la pretina: contorno puesto a mano
        Q={'m':[(310,335),(336,338),(344,341),(365,340),(370,337),(392,336),(393,357),(384,361),(360,361),(360,400),(352,410),(337,412),(334,403),(330,395),(318,385),(316,373),(314,357)],'f':[(980,325),(1005,329),(1014,331),(1031,331),(1038,328),(1055,326),(1055,347),(1046,351),(1028,351),(1028,392),(1020,401),(1005,404),(1002,393),(998,386),(986,376),(985,364),(983,350)]}[s]
        m=np.zeros_like(m);cv2.fillPoly(m,[np.array([(x-x0,y) for x,y in Q])],1)
    if quita=='cota':# la malla se confunde con el pantalón junto a la mano
        Q={'m':[(312,325),(402,325),(412,445),(400,457),(372,469),(340,471),(310,467),(280,458),(266,448),(276,384),(318,372)],'f':[(980,325),(1060,325),(1076,442),(1060,454),(1030,463),(1000,464),(970,461),(952,455),(939,444),(950,378),(985,370)]}[s];k=np.zeros_like(m);cv2.fillPoly(k,[np.array([(x-x0,y) for x,y in Q])],1);m=m|(k&ma)
    borra=((mb>0)&(ma==0)).astype(np.uint8);return a,m,borra
ARMAS=None
def arma(n):
    global ARMAS
    import json
    if ARMAS is None:
        a=lee(D/'lamina_armas.png');ARMAS=(a,dentro(a,150),json.loads((R/'assets/mapa/viajero.json').read_text()))
    a,m,J=ARMAS;x,y,w,h=[int(v*W/J['W']) for v in J['p'][n][:4]];g=8;x=max(0,x-g);y=max(0,y-g);a=a[y:y+h+2*g,x:x+w+2*g];m=m[y:y+h+2*g,x:x+w+2*g].copy()
    k,L,S,C=cv2.connectedComponentsWithStats(m);i=1+int(np.argmax(S[1:,4]));m=(L==i).astype(np.uint8) if n!='Arco de caza' else m
    o=np.dstack([a,cv2.GaussianBlur(m*255,(0,0),.6)]);o=o if n.startswith('Escudo') else cv2.rotate(o,cv2.ROTATE_90_COUNTERCLOCKWISE).copy()
    if n=='Arco de caza':
        ys,xs=np.where(o[...,3]>128);p1=(int(xs[ys<ys.min()+6].mean()),int(ys.min()+5));p2=(int(xs[ys>ys.max()-6].mean()),int(ys.max()-5));o=np.ascontiguousarray(o);cv2.line(o,p1,p2,(38,48,60,255),2,cv2.LINE_AA)
    return o
PUNO={'m':(465-40,277),'f':(1136-712,277)};CAD={'m':(318-40,372),'f':(988-712,372)}
LARGO={'Arpón del náufrago':(660,.55),'Espada corta':(330,.86),'Espada larga':(440,.88),'Hacha corta':(290,.78),'Hacha de guerra':(350,.74),'Maza de hierro':(310,.80),'Daga curva':(190,.80),'Colmillo de la Madre':(200,.82),'Arco de caza':(340,.41),'Rama quemada':(330,.86)}
ORD=['botas','cota','abrigo','cinto','guantes','capucha','yelmo']
def viste(s,ropa=(),n=None,esc=0,marg=(40,110)):
    base=lee(D/'cuerpo_base.png');x0,x1=MIT[s];b=base[:,x0:x1];mx,my=marg;HH,WW=H+my+20,x1-x0+2*mx;C=np.zeros((HH,WW,4),np.float32)
    def cap(rgb,al,x,y,e=1.):
        z=np.dstack([rgb.astype(np.float32)*(al[...,None]/255.),al.astype(np.float32)]);z=cv2.warpAffine(z,np.float32([[e,0,x+mx],[0,e,y+my]]),(WW,HH),flags=cv2.INTER_AREA if e<1 else cv2.INTER_CUBIC);t=np.clip(z[...,3:]/255,0,1);C[:]=C*(1-t)+z
    cuerpo=dentro(b).astype(np.float32);P={q:cv2.imread(str(D/f'{q}_{s}.png'),-1) for q in ropa};pinta=b.copy()
    for q in ropa:
        if q!='capa':cuerpo*=1-cv2.imread(str(D/f'{q}_{s}_borra.png'),0)/255.
    if 'capa' in P:cap(P['capa'][...,:3],P['capa'][...,3],0,0)# la capa entera va detrás; lo que cruza los hombros se repite delante
    if n:# el arma va en la mano del fondo: detrás del cuerpo, y el puño queda encima solo
        o=arma(n);l,pt=LARGO[n];e=l/o.shape[0];cx=o.shape[1]*e*(.5 if n!='Arco de caza' else .93);cap(o[...,:3],o[...,3],PUNO[s][0]-cx,PUNO[s][1]-l*pt,e)
    cap(b,cv2.GaussianBlur(cuerpo*255,(0,0),.7),0,0)
    for q in ORD:
        if q=='capucha' and 'capa' in P:al=P['capa'][...,3]*cv2.GaussianBlur(cv2.dilate(dentro(b),ker(5)).astype(np.float32),(0,0),1.);al[340:]=0;cap(P['capa'][...,:3],al,0,0)
        if q in P:cap(P[q][...,:3],P[q][...,3],0,0)
        if q=='cinto' and q in P and 'abrigo' in P:# el puño ancho del abrigo pasa por delante del cinturón
            k=np.zeros((H,x1-x0),np.uint8);cv2.fillPoly(k,[np.array({'m':[(255,290),(318,290),(320,340),(326,352),(327,386),(300,398),(255,398)],'f':[(925,290),(992,290),(993,335),(997,345),(999,380),(975,394),(925,394)]}[s])-[x0,0]],1);cap(P['abrigo'][...,:3],P['abrigo'][...,3]*k,0,0)
    if esc:o=arma('Escudo de la guarnición');e=205/o.shape[0];cap(o[...,:3],o[...,3],CAD[s][0]-o.shape[1]*e/2+12,CAD[s][1]-102,e)
    A=C[...,3];B=cv2.GaussianBlur(cv2.dilate(A,ker(5)),(0,0),.9);t=A[...,None]/255;return np.dstack([C[...,:3]+np.array([0xc4,0xe0,0xf0],np.float32)*(1-t)*(B[...,None]/255),np.maximum(A,B)])
def lamina(L,f):
    o=[]
    for c in L:t=c[...,3:]/255;o.append(c[...,:3]+np.array([0x9a,0xcf,0xea],np.float32)*(1-t))
    cv2.imwrite(f,np.clip(np.hstack(o),0,255).astype(np.uint8))
if __name__=='__main__':
    base=lee(D/'cuerpo_base.png')
    for arg in sys.argv[1:]:
        n,f=arg.split('=',1);v=[]
        for s in 'mf':
            a,m,bo=saca(f,s,base,n);t=cv2.GaussianBlur(m*255,(0,0),.7);cv2.imwrite(str(D/f'{n}_{s}.png'),np.dstack([a,t]));cv2.imwrite(str(D/f'{n}_{s}_borra.png'),bo*255)
            x0,x1=MIT[s];o=np.full(a.shape,(190,120,190),np.float32);k=(m>0)[...,None];v+=[np.where(k,a,o).astype(np.uint8)]
        cv2.imwrite('/tmp/ropa.png',np.hstack(v))
