#!/usr/bin/env python3
"""Iconos de objetos (nombre de archivo = nombre del objeto sin tildes, con _): quita el papel crema que rodea el objeto (relleno desde los bordes con cierre del trazo)
y guarda WebP con alfa, lado mayor 192 px. Entrada: assets/items_src/*.jpg  Salida: assets/items/*.webp"""
import pathlib, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
root=pathlib.Path(__file__).resolve().parent.parent
src=root/'assets/items_src'; dst=root/'assets/items'; dst.mkdir(exist_ok=True)
S=192; CLOSE=6
THR={'cana_improvisada_del_marinero':20,'arco_de_caza':20,'lanza_corta':20,'maza_de_hierro':20,'pocion_de_calor':26,'hacha_de_mano':26}      # trazo muy fino: se mide contra el papel LOCAL (el viñeteado oscurece los bordes)
HOLES={'cana_improvisada_del_marinero':3000,'arco_de_caza':1500,'lanza_corta':1500}  # huecos de papel internos mayores se vuelven transparentes
for f in sorted(src.glob('*.jpg')):
    im=Image.open(f).convert('RGB'); a=np.array(im).astype(float)
    pap=np.median(a[:50,:50].reshape(-1,3),axis=0)
    if f.stem in THR:
        g=a.mean(axis=2); loc=ndimage.gaussian_filter(ndimage.maximum_filter(g,size=45),15)
        near=((loc-g)<THR[f.stem])
    else:
        near=(np.abs(a-pap).max(axis=2)<38)
    if f.stem in THR:                               # quitar motas sueltas de papel (componentes de trazo pequeños)
        lk,_=ndimage.label(~near,structure=np.ones((3,3))); sk=ndimage.sum(~near,lk,range(1,lk.max()+1))
        near=near|np.isin(lk,[i+1 for i,v in enumerate(sk) if v<400])
    ink=~near
    closed=ndimage.binary_dilation(ink,iterations=CLOSE)
    lab,_=ndimage.label(~closed)
    border=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    bg=np.isin(lab,list(border)); bg=ndimage.binary_dilation(bg,iterations=CLOSE)&near
    if f.stem in HOLES:
        lab2,_=ndimage.label(near); sz=ndimage.sum(near,lab2,range(1,lab2.max()+1))
        bg=bg|np.isin(lab2,[i+1 for i,v in enumerate(sz) if v>HOLES[f.stem]])
    bg=ndimage.binary_dilation(bg,iterations=1)&near
    alpha=Image.fromarray(((~bg)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.0))
    am=np.array(alpha)>40; lb,nl=ndimage.label(ndimage.binary_dilation(am,iterations=14))      # conservar solo el objeto principal (fuera motas de papel)
    if nl>1:
        sz=ndimage.sum(am,lb,range(1,nl+1)); keep=lb==(1+int(np.argmax(sz)))
        alpha=Image.fromarray((np.array(alpha)*keep).astype('uint8'))
    out=im.convert('RGBA'); out.putalpha(alpha)
    ys,xs=np.where(np.array(alpha)>40); out=out.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
    k=S/max(out.size); out=out.resize((max(1,round(out.width*k)),max(1,round(out.height*k))),Image.LANCZOS)
    out.save(dst/(f.stem+'.webp'),'WEBP',quality=85,method=6); print(f.stem,out.size,(dst/(f.stem+'.webp')).stat().st_size//1024,'KB')
