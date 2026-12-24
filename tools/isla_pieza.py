"""Isla pintada sobre Isla_Base: quita el verde y la deja a 1512 de ancho. Cubre x 18..84, y -10,67..106,67 del mundo."""
import cv2,numpy as np,sys,pathlib
a=cv2.imread(sys.argv[1]);W=max(1512,min(2160,a.shape[1]));a=cv2.resize(a,(W,round(W*16/9)),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
a=np.clip(a+.55*(a-cv2.GaussianBlur(a,(0,0),1.6)),0,255) if W==1512 else a
b,g,r=a[...,0],a[...,1],a[...,2];v=np.clip((g-np.maximum(b,r)-25)/170,0,1);al=np.clip((1-v)*1.35-.3,0,1);c=a.copy();c[...,1]=np.minimum(g,np.maximum(b,r)+12)
# cerca del verde: se limpia el tinte y se come un pelo de borde
v8=(v>.5).astype(np.uint8);cerca=cv2.dilate(v8,np.ones((3,3)),iterations=9)>0;tope=.45*c[...,2]+.5*c[...,0];c[...,1]=np.where(cerca,np.minimum(c[...,1],tope),c[...,1])
al=cv2.GaussianBlur(cv2.erode(al,np.ones((3,3)),iterations=2),(0,0),.8)
s=(cv2.erode(al,np.ones((3,3)))>.97).astype(np.float32);n=cv2.GaussianBlur(c*s[...,None],(0,0),3);d=cv2.GaussianBlur(s,(0,0),3)[...,None];c=np.where((s[...,None]==0)&(d>.01),n/np.maximum(d,.01),c)
o=pathlib.Path(__file__).resolve().parent.parent/'assets/mapa/isla.webp';cv2.imwrite(str(o),np.clip(np.dstack([c,al*255]),0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,84]);print(W,o.stat().st_size)
