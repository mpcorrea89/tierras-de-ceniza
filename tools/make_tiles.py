#!/usr/bin/env python3
"""Convierte ilustraciones de hexágono (fondo crema) en baldosas WebP con alfa, punta arriba, 256x296.
Nombre de archivo: <bioma>_<n>.png. Si el hexágono viene con lado plano arriba, se rota 90 grados
(ver ROTATE). Uso: make_tiles.py"""
import pathlib, math
from PIL import Image, ImageDraw
import numpy as np
root=pathlib.Path(__file__).resolve().parent.parent
src=root/'assets/tiles_src'; dst=root/'assets/tiles'; dst.mkdir(exist_ok=True)
W=256; H=round(W*2/math.sqrt(3))
def runs(v):
    r=[];i=0
    while i<len(v):
        if v[i]:
            j=i
            while j<len(v) and v[j]: j+=1
            r.append((i,j-1)); i=j
        else: i+=1
    return r
def inner(a,x0,x1,y0,y1):
    """Detecta borde doble (línea fina, franja crema limpia, segunda línea recta) y devuelve el borde interior.
    Exige que la franja caiga en la misma columna en tres filas distintas, para no confundirse con el dibujo."""
    w,h=x1-x0,y1-y0
    gaps=[]
    for f in (0.40,0.50,0.60):
        y=int(y0+h*f); row=a[y,x0:x0+int(w*0.14)]
        r=runs(row<110)
        if not r or r[0][1]-r[0][0]>8: return x0,x1,y0,y1
        g0=r[0][1]+1
        if len(r)<2: return x0,x1,y0,y1
        g1=r[1][0]
        if g1-g0<8 or row[g0+2:g1-2].min()<160: return x0,x1,y0,y1
        gaps.append((g0,g1))
    if max(g[1] for g in gaps)-min(g[1] for g in gaps)>3: return x0,x1,y0,y1
    inset=gaps[0][1]
    print('  borde doble detectado, margen',inset)
    return x0+inset,x1-inset,y0+round(inset*1.1547),y1-round(inset*1.1547)
ROTATE=set()   # nombres (sin extensión) de baldosas con lado plano arriba que hay que girar 90°
TARGET=(246,239,226) # color de papel común
for f in sorted(list(src.glob('*.png'))+list(src.glob('*.jpg'))):
    im=Image.open(f).convert('RGB')
    if f.stem in ROTATE: im=im.rotate(90,expand=True)
    a=np.array(im.convert('L')); ys,xs=np.where(a<110)
    x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
    x0,x1,y0,y1=inner(a,x0,x1,y0,y1)
    # balance de blancos: el papel de cada ilustración se lleva al mismo crema
    arr=np.array(im).astype(float); pap=np.median(arr[:40,:40].reshape(-1,3),axis=0)
    arr=np.clip(arr*(np.array(TARGET)/pap),0,255).astype('uint8'); im=Image.fromarray(arr)
    im=im.crop((x0,y0,x1+1,y1+1)).resize((W,H),Image.LANCZOS)
    mask=Image.new('L',(W*4,H*4),0); d=ImageDraw.Draw(mask)
    pts=[(W/2,0),(W,H/4),(W,3*H/4),(W/2,H),(0,3*H/4),(0,H/4)]
    d.polygon([(x*4,y*4) for x,y in pts],fill=255)
    mask=mask.resize((W,H),Image.LANCZOS)
    im=im.convert('RGBA'); im.putalpha(mask)
    out=dst/(f.stem+'.webp'); im.save(out,'WEBP',quality=82,method=6)
    print(out.name,im.size,out.stat().st_size//1024,'KB')
