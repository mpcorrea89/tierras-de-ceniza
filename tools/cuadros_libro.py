"""Pasa los videos del libro a cuadros WebP con transparencia: se ven igual en iPhone, Android y computador. Sale assets/omnibook/cuadros.json"""
import base64,glob,io,json,pathlib,subprocess,tempfile
import numpy as np,cv2
from PIL import Image
R=pathlib.Path(__file__).resolve().parent.parent/'assets/omnibook';T=pathlib.Path(tempfile.mkdtemp())
for f in ('libro','abrir'):subprocess.run(['ffmpeg','-v','error','-c:v','libvpx-vp9','-i',str(R/f'{f}.webm'),'-pix_fmt','rgba',str(T/f'{f}%03d.png')],check=True)
def cua(p,q):
    i=np.array(Image.open(p).convert('RGBA'));a=i[...,3];m=cv2.morphologyEx((a>70).astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9)));ys,xs=np.where(m);x0,x1,y0,y1=max(0,xs.min()-26),min(1240,xs.max()+27),max(0,ys.min()-14),min(720,ys.max()+15)
    c=i[y0:y1,x0:x1].copy();h,w=c.shape[:2];f=min(1,(330000/(w*h))**.5);im=Image.fromarray(c)
    # borde suave: lo que toca el corte se desvanece
    A=np.array(im)[...,3].astype(float);r=np.minimum.outer(np.minimum(np.arange(h),np.arange(h)[::-1]),np.full(w,99));s=np.minimum(np.minimum(np.arange(w),np.arange(w)[::-1])[None,:],r);A*=np.clip(s/10,0,1);b_=np.array(im);b_[...,3]=A;im=Image.fromarray(b_)
    if f<1:im=im.resize((round(w*f),round(h*f)),1)
    o=io.BytesIO();im.save(o,'WEBP',quality=q,method=6,alpha_quality=70);return [int(x0),int(y0),int(w),int(h),base64.b64encode(o.getvalue()).decode()]
L=sorted(glob.glob(str(T/'libro*')));A=sorted(glob.glob(str(T/'abrir*')))
ia=[0]+list(range(20,60,2))+list(range(60,106))+list(range(106,129,2))+[129]
J={'flota':[cua(L[k],52) for k in range(0,117,3)],'abre':[cua(A[k],50) for k in ia],'ia':ia}
(R/'cuadros.json').write_text(json.dumps(J,separators=(',',':')));print(len(J['flota']),len(ia),(R/'cuadros.json').stat().st_size//1024,'KB')
