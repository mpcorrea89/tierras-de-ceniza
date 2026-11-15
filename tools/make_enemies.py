#!/usr/bin/env python3
"""Fichas de enemigos (nombre de archivo = nombre del enemigo sin tildes, con _): quita el papel crema que rodea la figura (relleno desde los bordes, así el crema
del interior de la capa se conserva) y guarda WebP con alfa. Entrada: assets/enemies_src/m.jpg y f.jpg"""
import pathlib, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
root=pathlib.Path(__file__).resolve().parent.parent
src=root/'assets/enemies_src'; dst=root/'assets/enemies'; dst.mkdir(exist_ok=True)
H=256
BIG_ONLY={'mastin_de_ceniza','carronero_de_casco'}  # solo estas quitan huecos internos
CLOSE=6   # px: cuánto se cierran las aberturas del trazo antes de buscar el fondo
BIG=14000   # px (a resolución original): huecos de papel internos mayores se vuelven transparentes
for f in sorted(src.glob('*.jpg')):
    im=Image.open(f).convert('RGB'); a=np.array(im).astype(float)
    pap=np.median(a[:50,:50].reshape(-1,3),axis=0)
    near=(np.abs(a-pap).max(axis=2)<38)             # parecido al papel
    ink=~near
    # cerrar pequeñas aberturas del trazo para que el fondo no se "cuele" y se coma los blancos del dibujo
    closed=ndimage.binary_dilation(ink,iterations=CLOSE)
    lab,_=ndimage.label(~closed)
    border=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    bg=np.isin(lab,list(border))
    bg=ndimage.binary_dilation(bg,iterations=CLOSE)&near     # devolver el borde del trazo
    if f.stem in BIG_ONLY:                          # huecos grandes internos (entre patas) también son fondo
        lab2,_=ndimage.label(near)
        sizes=ndimage.sum(near,lab2,range(1,lab2.max()+1))
        bg=bg|np.isin(lab2,[i+1 for i,s in enumerate(sizes) if s>BIG])
    bg=ndimage.binary_dilation(bg,iterations=1)&near
    alpha=Image.fromarray(((~bg)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.0))
    out=im.convert('RGBA'); out.putalpha(alpha)
    ys,xs=np.where(np.array(alpha)>40); out=out.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
    w=round(out.width*H/out.height); out=out.resize((w,H),Image.LANCZOS)
    out.save(dst/(f.stem+'.webp'),'WEBP',quality=85,method=6); print(f.stem,out.size,(dst/(f.stem+'.webp')).stat().st_size//1024,'KB')
