"""Retoques a mano de los fondos de Gemini antes de achicarlos. Uso: fondos_retoques.py CARPETA_UPLOADS"""
import cv2,numpy as np,sys,glob,pathlib
R=pathlib.Path(__file__).resolve().parent.parent;D=R/'assets/fondos/gemini';U=sys.argv[1]
L={'chozaext':'4ddb8751','choza':'ac88ad4d','brena':'f097aa8d','ilmo':'bb77ef22','cuartel':'a0f14bbe','cueva':'5cf57496','farodentro':'2f8a34f1','madriguera':'6fd3c5fb'}
def tapa(a,P,dx,dy):
    """copia un trozo vecino sobre el polígono P (en partes de la imagen), fundido"""
    h,w=a.shape[:2];m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[np.int32([(x*w,y*h) for x,y in P])],255);k=max(3,w//300);m=cv2.dilate(m,np.ones((k,k)));s=np.roll(a,(int(dy*h),int(dx*w)),(0,1));t=cv2.GaussianBlur(m,(0,0),w/900)[...,None]/255.;return (a*(1-t)+s*t).astype(np.uint8)
for n,f in L.items():
    a=cv2.imread(glob.glob(f'{U}/{f}*')[0]);h,w=a.shape[:2];y,x=np.mgrid[0:h,0:w].astype(np.float32);x/=w;y/=h
    if n=='brena':a=tapa(a,[(.878,.595),(.902,.595),(.896,.634),(.876,.634)],.030,.004);a=tapa(a,[(.873,.518),(.912,.518),(.914,.597),(.893,.604),(.868,.590)],.070,0)
    if n=='cuartel':a=tapa(a,[(.096,.868),(.10,.842),(.225,.788),(.234,.800),(.162,.850),(.160,.868),(.128,.870)],-.25,-.05)
    if n=='choza':# manda el fuego: tiñe de naranja y apaga la luz de la ventana
        g=np.exp(-(((x-.365)/.30)**2+((y-.62)/.42)**2));b=a.astype(np.float32);b*=np.stack([.80-.34*g,.84-.02*g,.88+.42*g],2);v=np.exp(-(((x-.645)/.05)**2+((y-.45)/.10)**2));b*=(1-.35*v)[...,None];a=np.clip(b,0,255).astype(np.uint8)
    cv2.imwrite(str(D/f'{n}.webp'),a,[cv2.IMWRITE_WEBP_QUALITY,92]);cv2.imwrite(f'/tmp/r_{n}.png',a);print(n,a.shape)
