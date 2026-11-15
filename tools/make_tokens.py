#!/usr/bin/env python3
"""Fichas de personaje: quita el papel crema que rodea la figura (relleno desde los bordes, así el crema
del interior de la capa se conserva) y guarda WebP con alfa. Entrada: assets/tokens_src/m.jpg y f.jpg"""
import pathlib, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
root=pathlib.Path(__file__).resolve().parent.parent
src=root/'assets/tokens_src'; dst=root/'assets/tokens'; dst.mkdir(exist_ok=True)
H=256
for f in sorted(src.glob('*.jpg')):
    im=Image.open(f).convert('RGB'); a=np.array(im).astype(float)
    pap=np.median(a[:50,:50].reshape(-1,3),axis=0)
    near=(np.abs(a-pap).max(axis=2)<38)             # parecido al papel
    lab,_=ndimage.label(near)
    border=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    bg=np.isin(lab,list(border))
    bg=ndimage.binary_dilation(bg,iterations=1)
    alpha=Image.fromarray(((~bg)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.0))
    out=im.convert('RGBA'); out.putalpha(alpha)
    ys,xs=np.where(np.array(alpha)>40); out=out.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
    w=round(out.width*H/out.height); out=out.resize((w,H),Image.LANCZOS)
    out.save(dst/(f.stem+'.webp'),'WEBP',quality=85,method=6); print(f.stem,out.size,(dst/(f.stem+'.webp')).stat().st_size//1024,'KB')
