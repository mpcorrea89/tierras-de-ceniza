"""Atlas ilustrado (assets/mapa/total.webp, 2688x1512) a partir de la lámina pintada sobre Todo_Base."""
import cv2,json,numpy as np,pathlib,sys
R=pathlib.Path(__file__).resolve().parent.parent/'assets/mapa';a=cv2.imread(sys.argv[1]);base=cv2.imread(sys.argv[2]);J=json.loads((R/'total.json').read_text('utf-8'))
if a.shape[1]==1344:  # restos que no están en el juego: charco del Nido y tela del Paso de los Cepos
    a[113:148,387:432]=a[48:83,387:432][::-1];a[191:236,694:739]=a[191:236,664:709][:,::-1]
W,H=2688,1512;q=W/3840;a=cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4 if a.shape[1]<W else cv2.INTER_AREA).astype(np.float32)
a=np.clip(a+.7*(a-cv2.GaussianBlur(a,(0,0),1.7)),0,255);B=cv2.resize(base,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)
# objetos mal entendidos: queda el dibujo del juego
for n in ('Anillo de anzuelo','Candado','Piedra de runa','Hoguera','Colmillo de la Madre','Resina de ámbar','Raíz pálida','Cofre abierto','Armario abierto'):
    x,y,w,h=[int(v*q) for v in J['obj'][n]];s=np.s_[y-5:y+h+6,x-5:x+w+6];a[s]=B[s]
b,g,r=a[...,0],a[...,1],a[...,2];v=np.clip((g-np.maximum(b,r)-25)/170,0,1);al=np.clip((1-v)*1.35-.3,0,1);c=a.copy()
ce=cv2.dilate((v>.5).astype(np.uint8),np.ones((3,3)),iterations=6)>0;c[...,1]=np.where(ce,np.minimum(g,.55*r+.45*b),g)
al=cv2.GaussianBlur(cv2.erode(al,np.ones((3,3))),(0,0),.7);s=(cv2.erode(al,np.ones((3,3)))>.97).astype(np.float32);n=cv2.GaussianBlur(c*s[...,None],(0,0),2.5);d=cv2.GaussianBlur(s,(0,0),2.5)[...,None];c=np.where((s[...,None]==0)&(d>.01),n/np.maximum(d,.01),c)
cv2.imwrite(str(R/'total.webp'),np.clip(np.dstack([c,al*255]),0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,82]);print((R/'total.webp').stat().st_size)
