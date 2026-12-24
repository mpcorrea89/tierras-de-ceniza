"""Borra serpiente y brújula de la lámina ilustrada reconstruyendo las olas con trozos del mismo mar."""
import cv2,numpy as np,sys
a=cv2.imread(sys.argv[1]);H,W=a.shape[:2];m=np.zeros((H,W),np.uint8)
def P(L):cv2.fillPoly(m,[np.array([[325+x/3,50+y/3] for x,y in L],np.int32)],255)
P([(345,250),(345,150),(480,60),(545,40),(615,40),(615,15),(745,30),(745,90),(820,140),(815,190),(700,212),(610,192),(560,192),(450,250)])
cv2.circle(m,(791,89),27,255,-1)
P([(335,295),(410,295),(410,360),(390,405),(335,405)]);P([(262,425),(315,425),(315,480),(262,480)])
o=a.copy();sea=np.zeros((H,W),np.uint8)
sea[762:836,334:818]=1;sea[640:836,334:436]=1;sea[560:836,734:818]=1;sea[120:250,765:818]=1
S=46;F=a.astype(np.float32);m[:56]=0;todo=m>0;ok0=cv2.erode(sea,np.ones((S,S)),anchor=(0,0),borderValue=0)[:H-S+1,:W-S+1]
while todo.any():
    ys,xs=np.where(todo);best=None
    for y in range(max(56,ys.min()-S+4),ys.max()+1,5):
        for x in range(max(331,xs.min()-S+4),xs.max()+1,5):
            y0=min(y,H-S);x0=min(x,821-S);n=todo[y0:y0+S,x0:x0+S].sum()
            if n:
                s=min(n,600)-.5*max(0,n-600)
                if best is None or s>best[0]:best=(s,y0,x0)
    _,y0,x0=best;t=todo[y0:y0+S,x0:x0+S].copy();cur=o[y0:y0+S,x0:x0+S].astype(np.float32)
    w=cv2.erode((~t).astype(np.uint8),np.ones((3,3)),borderValue=1).astype(np.float32)
    w[cv2.blur(((cur.max(2)-cur.min(2))<75).astype(np.float32),(9,9))>.95]=0
    r=cv2.matchTemplate(F,cur,cv2.TM_SQDIFF,mask=cv2.merge([w]*3));r[ok0==0]=1e18
    _,_,(sx,sy),_=cv2.minMaxLoc(r);src=F[sy:sy+S,sx:sx+S].copy();k=w>0
    if k.sum()>50:src+=np.clip(cur[k].mean(0)-src[k].mean(0),-14,14)
    al=cv2.GaussianBlur(cv2.dilate(t.astype(np.float32),np.ones((3,3))),(5,5),0)[...,None];al[t]=1
    o[y0:y0+S,x0:x0+S]=np.clip(cur*(1-al)+src*al,0,255);todo[y0:y0+S,x0:x0+S]=False
cv2.imwrite(sys.argv[2],o)
