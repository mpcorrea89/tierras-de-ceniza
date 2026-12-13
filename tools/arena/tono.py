"""Iguala el tono de una figura al del fondo (tinta y papel del páramo): python3 tono.py figura.webp [contraste]"""
import sys, numpy as np
from PIL import Image
bg=np.array(Image.open('tools/arena/art/fondo.webp').convert('RGB')).reshape(-1,3).astype(float)
L=bg@[.299,.587,.114];o=np.argsort(L);dark=bg[o[:len(o)//50]].mean(0);light=bg[o[-len(o)//5:]].mean(0)
p=sys.argv[1];k=float(sys.argv[2]) if len(sys.argv)>2 else 1.0
a=np.array(Image.open(p).convert('RGBA')).astype(float);rgb=a[:,:,:3];l=(rgb@[.299,.587,.114])/255
lo,hi=np.percentile(l[a[:,:,3]>128],[1,99]);t=np.clip((l-lo)/(hi-lo),0,1);t=np.clip(.5+(t-.5)*k,0,1)
a[:,:,:3]=.85*(dark+(light-dark)*t[...,None])+.15*rgb
Image.fromarray(a.clip(0,255).astype(np.uint8)).save(p,quality=90,method=6)
