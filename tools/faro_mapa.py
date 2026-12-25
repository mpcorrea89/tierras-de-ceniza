"""Faro del mapa: negro y torcido, sin franjas. Uso: faro_mapa.py ATLAS_ORIGINAL.webp"""
import cv2,numpy as np,json,sys
J=json.load(open('assets/mapa/total.json'));a=cv2.imread(sys.argv[1],-1);q=a.shape[1]/J['W'];x,y,w,h=[int(v*q) for v in J['ext']['faro'][:4]]
p=a[y:y+h,x:x+w].astype(np.float32);t=np.clip((p[...,:3]@np.array([.114,.587,.299],np.float32))/255,0,1);rojo=cv2.GaussianBlur(np.clip((p[...,2]-p[...,0]-45)/45,0,1),(0,0),1)
t=np.where(t>.16,t*(1-rojo)+rojo*np.clip(t*1.9,0,.86),t);n=(20+t**1.3*66)[...,None]*np.array([.90,.95,1.0],np.float32)
r=np.dstack([n,p[...,3]]).astype(np.float32);u=np.clip((.8-np.arange(h)/h)/.8,0,1);yy,xx=np.mgrid[0:h,0:w].astype(np.float32);d=(u**1.2*.12*w)[:,None].astype(np.float32)
r[...,:3]*=r[...,3:]/255;r=cv2.remap(r,xx+d,yy,cv2.INTER_LINEAR,borderValue=0);r[...,:3]/=np.maximum(r[...,3:],1)/255
a[y:y+h,x:x+w]=np.clip(r,0,255).astype(np.uint8);cv2.imwrite('assets/mapa/total.webp',a,[cv2.IMWRITE_WEBP_QUALITY,90])
