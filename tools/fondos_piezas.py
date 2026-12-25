"""Fondos de lugar -> assets/fondos/<lugar>.webp (1280x720). Uso: fondos_piezas.py lugar=imagen ...  o  fondos_piezas.py CARPETA (toma Fondo_NN_lugar.png)"""
import cv2,sys,pathlib,re
R=pathlib.Path(__file__).resolve().parent.parent/'assets/fondos'
L=[a.split('=',1) for a in sys.argv[1:] if '=' in a] or [(re.sub(r'Fondo_\d+_','',f.stem),str(f)) for f in sorted(pathlib.Path(sys.argv[1]).glob('Fondo_*.png'))]
t=0
for n,f in L:
    a=cv2.imread(f);h,w=a.shape[:2];k=min(w/16,h/9);cw,ch=int(16*k),int(9*k);a=a[(h-ch)//2:(h-ch)//2+ch,(w-cw)//2:(w-cw)//2+cw];o=R/f'{n}.webp';cv2.imwrite(str(o),cv2.resize(a,(1280,720),interpolation=cv2.INTER_AREA if cw>1280 else cv2.INTER_CUBIC),[cv2.IMWRITE_WEBP_QUALITY,74]);t+=o.stat().st_size
print(len(L),t//1024,'KB')
