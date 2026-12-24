"""Vacía la lámina: borra objetos, runas, criaturas, figuras, números y letras falsas. Relleno por trozos vecinos (Criminisi)."""
import cv2,numpy as np,sys
a=cv2.imread(sys.argv[1]);H,W=a.shape[:2]
V={'A':(5,60,4),'B':(5,490,4),'C':(828,62,4),'D':(828,550,5),'E':(350,300,6),'F':(440,160,3.5)}
b=27
L={'A':[(168,104,b,b),(310,104,b,b),(450,104,b,b),(546,344,b,b),(829,198,b,b),(686,344,b,b),(1160,152,b,b),(700,237,28,22),(800,240,34,20),(1149,212,16,20),(1149,262,14,24),(1152,312,14,26),(1152,345,13,20),(1080,450,54,40),(357,577,24,24),(1018,625,24,24),(1113,720,26,24),(1077,727,20,20),(157,733,72,36),(174,1116,b,b),(566,1116,b,b),(861,1116,24,24),(468,1153,32,20),(543,1156,28,26),(372,1262,18,18),(244,1381,32,32),(725,1277,46,28)],
'B':[(172,98,b,b),(567,98,b,b),(861,100,20,20),(410,140,30,30),(481,138,24,28),(543,138,18,24),(469,246,24,24),(736,361,34,34),(764,444,b,b),(174,846,b,b),(519,846,b,b),(762,846,b,b),(418,884,28,28),(494,884,30,22),(321,991,16,14),(407,1029,34,34),(813,1090,b,b),(801,1125,16,26),(801,1232,22,24)],
'C':[(152,96,20,20),(373,94,b,b),(288,126,24,26),(342,128,34,20),(549,138,b,b),(516,175,20,22),(417,226,b,b),(405,322,14,18),(842,208,66,60),(462,626,b,b),(480,678,58,34),(811,623,b,b),(108,711,b,b),(100,805,16,24),(326,846,16,16),(593,800,b,b),(765,820,86,72),(990,535,22,22),(1167,623,22,22),(1024,856,32,38),(152,1266,24,24),(273,1305,30,26),(373,1354,24,24),(201,1389,26,20),(275,1388,24,24),(347,1390,24,26),(462,1488,18,18),(487,1604,26,24),(152,1575,24,24),(128,1543,16,18)],
'D':[(235,262,118,110),(688,206,26,24),(786,416,38,44),(587,563,30,28),(803,568,40,28),(1046,565,30,28),(280,616,28,24),(212,629,58,18),(177,717,24,24),(791,712,318,142),(680,800,52,64),(1368,722,146,124),(1300,610,80,52)],
'E':[(606,725,142,17),(1018,706,70,16),(548,957,62,20),(790,976,40,26),(568,1220,90,20),(846,1218,122,16),(1125,1020,76,13),(1088,566,34,32),(762,820,30,46),(680,1215,32,76),(468,878,24,40),(626,894,20,26),(1044,366,40,46)],
'F':[(397,75,24,24),(631,218,26,28),(892,714,25,27),(775,1040,24,28),(168,1675,25,28),(640,1497,58,102)]}

# suelo liso: tono local + grano, sin copiar formas
LISA={'D':[(235,262,118,110),(791,712,318,146),(680,800,52,64),(1368,722,150,128),(1300,610,80,52),(587,563,30,30),(803,568,40,28),(972,428,66,34)],
'E':[(606,725,142,14),(1018,707,70,13),(548,955,62,16),(790,978,40,22),(568,1221,90,18),(850,1219,118,14),(1125,1020,76,12),(762,820,30,46),(682,1214,36,78),(466,872,24,42),(628,894,17,28)],
'F':[(640,1497,58,102)]}
# muebles: caja y modo. mesa/repisa = se vacía entera; cama/arcón = solo se borra el número. c = tablas verticales
MU={'A':[(88,93,180,281,'r'),(228,93,322,281,'r'),(371,93,463,281,'r'),(465,330,557,375,'r'),(655,190,840,280,'R'),(1127,140,1172,378,'C'),(1032,708,1127,757,'R'),(90,1103,184,1300,'r'),(433,1104,580,1202,'R'),(778,1104,872,1250,'r')],
'B':[(385,90,580,185,'R'),(778,90,870,280,'r'),(682,432,777,482,'r'),(90,835,184,1028,'r'),(385,835,530,930,'R'),(680,835,776,882,'r'),(777,1083,826,1277,'C')],
'C':[(80,83,164,257,'r'),(256,82,386,168,'R'),(387,215,430,345,'c'),(78,700,120,917,'C'),(386,611,474,656,'r'),(166,1344,385,1428,'R')],
'D':[(145,603,300,650,'R'),(97,705,190,847,'r')]}
# piezas simétricas: centro, y número a tapar con su reflejo
ES={'A':[(301,613,357,577,26),(960,660,1018,625,26),(331,1300,374,1262,22)],'B':[(334,308,469,246,26),(284,1031,323,991,22)],
'C':[(782,640,812,623,26),(516,832,595,802,27),(960,567,990,535,24),(1135,655,1167,623,24),(121,1297,152,1266,26),(121,1628,152,1575,26),(431,1518,462,1488,24)],'D':[(1010,575,1046,565,32),(624,268,688,206,28)]}
CO={'A':[(629,357,683,352,25)],'B':[(115,115,166,108,25)],'C':[(283,858,325,850,24)]}
PU={'C':[(866,655,824,168,46,90)],'A':[(700,423,1030,423,95,49)]}
P_=lambda k,x,y:(V[k][0]+x/V[k][2],V[k][1]+y/V[k][2])
def elip(M,k,x,y,rx,ry):
    s=V[k][2];c=P_(k,x,y);cv2.ellipse(M,(int(round(c[0]*8)),int(round(c[1]*8))),(int((rx/s+.6)*8),int((ry/s+.6)*8)),0,0,360,255,-1,shift=3)
def mask(D):
    M=np.zeros((H,W),np.uint8)
    for k,l in D.items():
        for q in l:elip(M,k,*q)
    return M
m=mask(L);ml=mask(LISA);mt=m.copy();fur=np.zeros((H,W),bool);cajas=[]
for k,l in MU.items():
    for x0,y0,x1,y1,t in l:
        u,v=P_(k,x0,y0);u2,v2=P_(k,x1,y1);b=[int(round(q)) for q in (u,v,u2,v2)];cajas.append((b,t));fur[b[1]:b[3],b[0]:b[2]]=True
sim=mask({k:[(x,y,r,r) for _,_,x,y,r in l] for k,l in ES.items()})|mask({k:[(x,y,r,r) for _,_,x,y,r in l] for k,l in CO.items()})
for k,l in PU.items():
    for x,y,X,Y,w,h in l:
        u,v=P_(k,X,Y);fur[int(v):int(v+h/V[k][2]+1),int(u):int(u+w/V[k][2]+1)]=True
fur|=sim>0;m[fur]=0;m[ml>0]=0
R=5;o=a.copy().astype(np.float32);m0=m>0;todo=m0.copy();veda=fur|(mt>0)|(ml>0);conf=(~todo).astype(np.float32);nb=cv2.erode((~veda).astype(np.uint8),np.ones((2*R+1,)*2))
while todo.any():
    e=todo&(cv2.erode(todo.astype(np.uint8),np.ones((3,3)))==0);ys,xs=np.where(e)
    g=cv2.cvtColor(o.astype(np.uint8),6).astype(np.float32);gx=cv2.Sobel(g,5,1,0);gy=cv2.Sobel(g,5,0,1);mg=np.hypot(gx,gy);mg[cv2.dilate(todo.astype(np.uint8),np.ones((3,3)))>0]=0
    C=cv2.blur(conf,(2*R+1,)*2);G=cv2.dilate(mg,np.ones((7,7)));p=C*(G+60);p[~e]=-1;y,x=np.unravel_index(p.argmax(),p.shape)
    T=o[y-R:y+R+1,x-R:x+R+1];w=(~(todo|(veda&~m0))[y-R:y+R+1,x-R:x+R+1]).astype(np.float32);Z=75
    ya,yb,xa,xb=max(0,y-Z),min(H,y+Z),max(0,x-Z),min(W,x+Z)
    r=cv2.matchTemplate(o[ya:yb,xa:xb],T,cv2.TM_SQDIFF,mask=cv2.merge([w]*3));ok=nb[ya+R:yb-R,xa+R:xb-R]
    yy,xx=np.mgrid[ya+R:yb-R,xa+R:xb-R];r=r/max(1,w.sum())+.06*np.hypot(yy-y,xx-x);r[ok==0]=1e12;i,j=np.unravel_index(r.argmin(),r.shape)
    S=o[ya+i:ya+i+2*R+1,xa+j:xa+j+2*R+1];t=todo[y-R:y+R+1,x-R:x+R+1].copy();T[t]=S[t];conf[y-R:y+R+1,x-R:x+R+1][t]=C[y,x];todo[y-R:y+R+1,x-R:x+R+1]=False

rng=np.random.default_rng(3)
REF={'D':(560,430,40,30),'F':(760,1690,50,30)}
# liso
for k,l in LISA.items():
    for q in l:
        M=np.zeros((H,W),np.uint8);elip(M,k,*q);M=M>0;an=cv2.dilate(M.astype(np.uint8),np.ones((25,25)))>0;an&=~M&(ml==0);px=o[an];lum=px.sum(1);hi=px[lum>np.percentile(lum,45)];md=np.median(hi,0)
        if k in REF:
            X,Y,rw,rh=REF[k];u,v=P_(k,X,Y);md=np.median(o[int(v):int(v+rh/V[k][2]),int(u):int(u+rw/V[k][2])].reshape(-1,3),0)
        w=(an&(np.abs(o-md).max(2)<28)).astype(np.float32);n=cv2.GaussianBlur(o*w[...,None],(0,0),9);d=cv2.GaussianBlur(w,(0,0),9)[...,None];base=np.where(d>1e-3,n/np.maximum(d,1e-3),md);far=np.clip(d*8,0,1);base=base*far+md*(1-far)
        g=cv2.GaussianBlur(rng.normal(0,9,(H,W)).astype(np.float32),(0,0),.8)[...,None];al=cv2.GaussianBlur(M.astype(np.float32),(3,3),0)[...,None];o=o*(1-al)+(base+g)*al
# muebles
for (x0,y0,x1,y1),t in cajas:
    B=o[y0:y1,x0:x1].copy();Q=mt[y0:y1,x0:x1]>0
    if t in 'cC':B=B.transpose(1,0,2)[:, :];Q=Q.T
    h,w=Q.shape
    for y in range(h):
        z=~Q[y];z[:2]=z[-2:]=False
        if z.sum()<3:z=np.zeros(w,bool);z[3:w-3]=True
        md=np.median(B[y][z],0) if t in 'rc' else np.percentile(B[y][z],60,axis=0)
        q=Q[y] if t in 'rc' else Q[y]|(np.abs(B[y]-md).max(1)>26)
        q=q.copy();q[:2]=False;ed=q[-2:].copy();q[-2:]=False
        B[y][q]=md+rng.normal(0,3,(q.sum(),1))
        for e in (0,1):
            if ed[e] or Q[y][w-2+e]:B[y][w-2+e]=B[y][1-e]
    if t in 'cC':
        for y in (0,h-1):
            B[y]=np.median(B[y],0)
        if t=='C':
            n=max(2,round(w/ (h*1.0)));
            for i in range(1,n):B[1:-1,int(w*i/n)]*=.45
        B=B.transpose(1,0,2)
    o[y0:y1,x0:x1]=B
# reflejos, copias y puertas
def pega(cx,cy,r,f):
    n=np.zeros((H,W),np.uint8);cv2.circle(n,(int(cx*8),int(cy*8)),int(r*8),255,-1,shift=3);al=cv2.GaussianBlur((n>0).astype(np.float32),(3,3),0)[...,None]
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32);u,v=f(xx,yy);return o*(1-al)+cv2.remap(o,u.astype(np.float32),v.astype(np.float32),1)*al
for k,l in ES.items():
    for x,y,X,Y,r in l:
        c=P_(k,x,y);d=P_(k,X,Y);o=pega(*d,r/V[k][2]+.6,lambda a,b:(2*c[0]-a,b))
for k,l in CO.items():
    for x,y,X,Y,r in l:
        c=P_(k,x,y);d=P_(k,X,Y);o=pega(*d,r/V[k][2]+.4,lambda a,b:(a-d[0]+c[0],b-d[1]+c[1]))
def corre(k,x0,y0,x1,y1,dx):
    s_=V[k][2];u,v=P_(k,x0,y0);U,Z=P_(k,x1,y1);u,v,U,Z=[int(round(q)) for q in (u,v,U,Z)];d=int(round(dx/s_));o[v:Z,u:U]=o[v:Z,u+d:U+d].copy()
corre('C',778,150,826,268,-88);corre('C',870,150,906,268,44);corre('C',547,108,584,168,88);corre('A',1030,395,1126,424,-94);corre('A',1030,474,1126,512,-200)
for y0,y1 in ((148,168),(258,270)):
    u,v=P_('C',826,y0);U,Z=P_('C',870,y1);o[int(round(v)):int(round(Z)),int(round(u)):int(round(U))]=o[int(P_('C',848,330)[1]),int(P_('C',848,330)[0])]
for y0,y1,x0,x1 in ((502,546,452,1164),(859,903,452,748)):
    u,v=P_('D',x0,y0);U,Z=P_('D',x1,y1);o[int(round(v)):int(round(Z)),int(round(u)):int(round(U))]=o[int(P_('D',500,524)[1]),int(P_('D',420,524)[0])]
u0=int(P_('C',688,0)[0]);u1=int(P_('C',862,0)[0]);v0,v1=int(P_('C',0,748)[1]),int(P_('C',0,914)[1])
for x in range(u0,u1):o[v0:v1,x]=o[v0:v1,u0-20+(x-u0)%20]
for k,l in PU.items():
    for x,y,X,Y,w,h in l:
        s_=V[k][2];u,v=map(int,map(round,P_(k,x,y)));U,Z=map(int,map(round,P_(k,X,Y)));w=round(w/s_);h=round(h/s_);o[Z:Z+h,U:U+w]=o[v:v+h,u:u+w]
# mesa redonda
c=P_('C',518,170);yy,xx=np.mgrid[0:H,0:W];d=np.hypot(xx-c[0],yy-c[1]);D=d<8.6;md=np.median(o[D&(mt==0)],0);o[D]=md+rng.normal(0,3,(D.sum(),1));E_=(d<11.2)&(mt>0)&(xx>c[0]);yq,xq=np.where(E_);o[yq,xq]=o[yq,np.clip(np.round(2*c[0]-xq).astype(int),int(P_('C',474,0)[0])+1,W-1)]
o=np.clip(o,0,255)
cv2.imwrite(sys.argv[2],o.astype(np.uint8))
