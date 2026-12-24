"""Recorta las piezas de la serpiente: quita el verde y las deja mirando a la derecha, con la aleta hacia atrás."""
import cv2,numpy as np,sys,pathlib
a=cv2.imread(sys.argv[1]).astype(np.float32);D=pathlib.Path(__file__).resolve().parent.parent/'assets/mapa/sierpe';H,W=a.shape[:2]
b,g,r=a[...,0],a[...,1],a[...,2];v=np.clip((g-np.maximum(b,r))/200,0,1);al=np.clip((1-v)*1.35-.3,0,1)
col=a.copy();col[...,1]=np.minimum(g,np.maximum(b,r));
# borde: el color viene de adentro, para que no quede halo oscuro
s=(al>.97).astype(np.float32);n=cv2.GaussianBlur(col*s[...,None],(0,0),2);d=cv2.GaussianBlur(s,(0,0),2)[...,None];col=np.where((s[...,None]==0)&(d>.01),n/np.maximum(d,.01),col)
for i,(k,fl) in enumerate((('cabeza',0),('boca',0),('cuerpo',1),('aleta',1),('cola',1),('espuma',0))):
    x0,x1=W*(i%3)//3,W*(i%3+1)//3;y0,y1=H*(i//3)//2,H*(i//3+1)//2;A=al[y0:y1,x0:x1];ys,xs=np.where(A>.5);c=[max(0,ys.min()-3),ys.max()+4,max(0,xs.min()-3),xs.max()+4]
    q=np.dstack([col[y0:y1,x0:x1],A*255])[c[0]:c[1],c[2]:c[3]];q=q[:,::-1] if fl else q
    cv2.imwrite(str(D/f'{k}.webp'),np.clip(q,0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,88]);print(k,q.shape)
