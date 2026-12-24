"""Tapa y papel del libro 3D en alta: color (webp) y relieve (R alto, G metal, B oclusión). Parte de los cuadros del video y rehace el detalle fino."""
import cv2,numpy as np,glob,pathlib,sys
from PIL import Image,ImageDraw,ImageFont
D=pathlib.Path(__file__).resolve().parent.parent/'assets/libro3d';W,H=1536,2048;rg=np.random.default_rng(7)
F=sorted(glob.glob(sys.argv[1]+'/a*.png'))[:8];src=np.mean([np.array(Image.open(f).convert('RGB')).astype(np.float32) for f in F],0)[...,::-1].copy()
q=np.float32([[400+x/2,60+y/2] for x,y in((66,108),(780,52),(782,1172),(66,1116))]);M=cv2.getPerspectiveTransform(q,np.float32([[0,0],[W,0],[W,H],[0,H]]));b=cv2.warpPerspective(src,M,(W,H),flags=cv2.INTER_LANCZOS4)
def ruido(c,s=1.):  # suma de octavas
    o=np.zeros((H,W),np.float32);a=1.;t=0
    while c<=1024:o+=a*cv2.resize(rg.normal(0,1,(int(c*H/W)+2,c+2)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);t+=a*a;c*=2;a*=s*.62
    return o/t**.5
def choque(i,n,sig=2.2,dt=.35):  # afila bordes sin halos, siguiendo la dirección de las líneas
    i=np.clip(i,0,255).astype(np.uint8)
    for _ in range(n):
        g=cv2.cvtColor(i,6);e=cv2.cornerEigenValsAndVecs(g,int(sig*6)|1,3).reshape(H,W,3,2);x,y=e[...,1,0],e[...,1,1];gx=cv2.Sobel(g,5,2,0,ksize=5);gy=cv2.Sobel(g,5,0,2,ksize=5);gxy=cv2.Sobel(g,5,1,1,ksize=5);v=x*x*gx+2*x*y*gxy+y*y*gy;m=v<0;er=cv2.erode(i,None);di=cv2.dilate(i,None);er[m]=di[m];i=(i*(1-dt)+er*dt).astype(np.uint8)
    return i.astype(np.float32)
c=choque(b,5);c=c+.5*(c-cv2.GaussianBlur(c,(0,0),3));c=np.clip(c,0,255)
hsv=cv2.cvtColor(np.clip(b,0,255).astype(np.uint8),40).astype(np.float32);lum=cv2.cvtColor(np.clip(b,0,255).astype(np.uint8),6).astype(np.float32)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
# --- metal: el oro del anillo y las letras, y el bronce de las esquinas
cl=np.clip(c,0,255).astype(np.uint8);lc=cv2.GaussianBlur(cv2.cvtColor(cl,6).astype(np.float32),(0,0),1.2);lb=cv2.GaussianBlur(lum,(0,0),3);nx,ny=(xx-W*.513)/W,(yy-H*.493)/W;rr=np.hypot(nx,ny*1.03)
anillo=np.clip((.268-rr)/.012,0,1)*np.clip((rr-.165)/.012,0,1);cabe=((xx>W*.42)&(xx<W*.60)&(yy>H*.295)&(yy<H*.40)).astype(np.float32);cabe=cv2.GaussianBlur(cabe,(0,0),8);zl=((xx>W*.27)&(xx<W*.75)&(((yy>H*.105)&(yy<H*.205))|((yy>H*.79)&(yy<H*.89)))).astype(np.float32);zl=cv2.GaussianBlur(zl,(0,0),6)
sol=np.clip((cv2.GaussianBlur(lum,(0,0),9)-62)/40,0,1);an=np.clip(np.maximum(anillo,cabe)*sol*1.2,0,1);L=np.clip((lc-68)/26,0,1)*zl
# --- cuero: poros y grano (celdas), más fuerte donde no hay metal
cel=np.full((H,W),255,np.uint8);n=26000;P=np.stack([rg.integers(0,W,n),rg.integers(0,H,n)],1);cel[P[:,1],P[:,0]]=0;d1=cv2.distanceTransform(cel,cv2.DIST_L2,5);gr=1-np.clip(d1/8.5,0,1)**1.5;gr=cv2.GaussianBlur(gr.astype(np.float32),(0,0),.8);var=ruido(6);gr=(gr-gr.mean())/gr.std()*np.clip(.65+.35*var,.2,1.3)
met=np.clip((cv2.GaussianBlur(cv2.cvtColor(np.clip(c,0,255).astype(np.uint8),6).astype(np.float32),(0,0),1.5)-74)/60,0,1);esq=np.minimum(xx,W-xx)/W+np.minimum(yy,H-yy)/W;met*=np.clip((.33-esq)/.05,0,1)
cuero=1-np.maximum(np.maximum(met,L),an);c*=(1+.115*gr*cuero+.05*ruido(256)*cuero)[...,None]
# contraste local en el metal, y rayas finas de uso
fino=c-cv2.GaussianBlur(c,(0,0),5);me=np.maximum.reduce([an,L,met]);c=c+fino*(.55*me)[...,None];ry=cv2.GaussianBlur(rg.normal(0,1,(H,W)).astype(np.float32),(0,0),sigmaX=9,sigmaY=.6);c*=(1+.32*ry*me)[...,None];c*=1+me[...,None]*np.array([-.10,.02,.10],np.float32)
# --- relieve
gl=cv2.cvtColor(np.clip(c,0,255).astype(np.uint8),6).astype(np.float32);alto=(gl-cv2.GaussianBlur(gl,(0,0),22))/255.
vol=cv2.GaussianBlur(np.clip(an,0,1),(0,0),14);h=.36+.52*alto+.030*gr*cuero+.22*vol*an+.10*L+.10*met
G=me;O=np.clip(1-.40*np.clip(-alto*3,0,1),0,1)
cv2.imwrite(str(D/'tapa.webp'),np.clip(c,0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,80]);cv2.imwrite(str(D/'tapa_r.webp'),np.clip(np.dstack([O,G,h])*255,0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,78])
# --- papel
base=np.array([158,201,231],np.float32);n1,n2,n3=ruido(3,.8),ruido(14),ruido(90);bo=np.minimum(np.minimum(xx,W-xx)/W,np.minimum(yy,H-yy)/W);p=np.ones((H,W,3),np.float32)*base
p*=(1+.022*n1+.010*n2+.014*n3)[...,None];vej=np.clip(1-bo/.2+.22*n2+.18*n1,0,1)**2;p=p*(1-.17*vej[...,None])+np.array([88,136,180],np.float32)*.17*vej[...,None]
fib=np.zeros((H,W),np.float32);fo=np.zeros((H,W),np.float32)
for i in range(9000):
    x,y,t,l=rg.uniform(0,W),rg.uniform(0,H),rg.normal(0,.7),rg.uniform(9,46);z=[]
    for k in range(6):z.append([x,y]);x+=np.cos(t)*l/5;y+=np.sin(t)*l/5;t+=rg.normal(0,.28)
    cv2.polylines(fib if i%3 else fo,[np.int32(np.array(z)*8)],False,float(rg.uniform(.3,1)),1,cv2.LINE_AA,3)
fib,fo=[cv2.GaussianBlur(q,(0,0),.7) for q in (fib,fo)];p*=(1+.075*fib-.13*fo)[...,None]
for i in range(240):
    x,y=rg.integers(0,W),rg.integers(0,H);R=int(abs(rg.normal(0,1))*5+2);k=.1+.25*rg.random()
    if min(x,W-x)>W*.13 and min(y,H-y)>W*.13 and rg.random()<.75:continue
    m=np.zeros((H,W),np.float32) if 0 else None;x0,x1,y0,y1=max(0,x-4*R),min(W,x+4*R),max(0,y-4*R),min(H,y+4*R);g=np.exp(-((xx[y0:y1,x0:x1]-x)**2+(yy[y0:y1,x0:x1]-y)**2)/(1.4*R*R));p[y0:y1,x0:x1]*=1-k*g[...,None]*np.array([1,.75,.5])
arr=np.abs(ruido(5,.75));ar=np.clip(1-arr/.035,0,1);ar=cv2.GaussianBlur(ar,(0,0),1.2)*np.clip(n1+.4,0,1);p*=(1-.07*ar)[...,None]
hp=.5+.10*n3*.4+.12*fib-.10*fo-.10*ar+.05*n2;cv2.imwrite(str(D/'papel.webp'),np.clip(p,0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,74]);cv2.imwrite(str(D/'papel_r.webp'),cv2.resize(np.clip(hp*255,0,255).astype(np.uint8),(768,1024),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,70])
v=np.hstack([cv2.resize(np.clip(b,0,255).astype(np.uint8),(768,1024)),cv2.resize(np.clip(c,0,255).astype(np.uint8),(768,1024),interpolation=3),cv2.resize(np.clip(p,0,255).astype(np.uint8),(768,1024),interpolation=3)]);cv2.imwrite('/tmp/b.png',v)
