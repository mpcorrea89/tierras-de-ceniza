"""Recorta una ilustración sobre fondo claro liso: python3 cutout.py origen.png destino.webp [tolerancia] [min_frac]"""
import sys, os, numpy as np
from PIL import Image
from scipy import ndimage
src,dst=sys.argv[1],sys.argv[2];tol=int(sys.argv[3]) if len(sys.argv)>3 else 38;mf=float(sys.argv[4]) if len(sys.argv)>4 else .02
im=Image.open(src).convert('RGB');a=np.array(im).astype(int)
bg=np.median(np.concatenate([a[0],a[-1],a[:,0],a[:,-1]]),axis=0)
cand=(np.abs(a-bg).sum(2)<tol)|((a.min(2)>bg.min()-12)&((a.max(2)-a.min(2))<34))  # fondo: color del borde o papel claro (viñeta)
lab,_=ndimage.label(cand);edge=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
sz0=ndimage.sum(cand,lab,range(1,lab.max()+1))
hole=[i+1 for i,v in enumerate(sz0) if v>cand.size*float(os.environ.get("HOLE","0.0015"))]  # huecos interiores grandes del color del fondo
fg=~np.isin(lab,list(edge)+hole)
lab2,k=ndimage.label(fg);sz=ndimage.sum(fg,lab2,range(1,k+1));fg=np.isin(lab2,[i+1 for i,v in enumerate(sz) if v>=sz.max()*mf])
alpha=(ndimage.gaussian_filter(fg.astype(float),0.8)*255).astype(np.uint8)
out=np.dstack([np.array(im),alpha]);ys,xs=np.where(fg);out=out[ys.min():ys.max()+1,xs.min():xs.max()+1]
import os;M=int(os.environ.get("MAXPX","600"));r=Image.fromarray(out);r.thumbnail((M*2//3*2,M));r.save(dst,quality=85,method=6);print(dst,r.size)
