"""Cuerpo base del viajero: alarga torso y piernas (la cabeza y los pies no cambian) y lo deja en 3840x2160 sobre verde. Uso: viajero_cuerpo.py LAMINA SALIDA"""
import cv2,numpy as np,sys
a=cv2.imread(sys.argv[1]);h,w=a.shape[:2]
# factor vertical por altura, con cambios suaves
k=np.interp(np.arange(h),[0,262,300,440,480,640,682,h],[1,1,1.10,1.12,1.30,1.30,1.0,1.0]);Y=np.concatenate([[0],np.cumsum(k)])[:h]
E=2160/756;esc=.93;y0=np.interp(118,np.arange(h),Y);yy=(np.arange(2160)/E-22)/esc+y0;sy=np.interp(yy,Y,np.arange(h),left=0,right=h-1).astype(np.float32)
# a lo ancho, cada figura se encoge desde su eje para no cambiar de sitio
sx=np.zeros(3840,np.float32)
for i in range(3840):
    X=i/3840*w;c=350 if X<w/2 else 1020;sx[i]=c+(X-c)/esc
mx,my=np.meshgrid(sx,sy);o=cv2.remap(a,mx,my,cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,255,0)).astype(np.float32)
b,g,r=o[...,0],o[...,1],o[...,2];v=np.clip((g-np.maximum(b,r)-90)/80,0,1)[...,None];o=o*(1-v)+np.array([0,255,0],np.float32)*v
o[:, :][my<=0]=(0,255,0);cv2.imwrite(sys.argv[2],np.clip(o,0,255).astype(np.uint8))
