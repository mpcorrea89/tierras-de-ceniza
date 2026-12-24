"""Recorta la lámina del viajero (calcada de Viajero_Base) y lleva cada pieza al marco común de 900x1200. Uso: viajero_piezas.py LAMINA SALIDA.png"""
import cv2,numpy as np,json,sys,pathlib
R=pathlib.Path(__file__).resolve().parent.parent;J=json.loads((R/'assets/mapa/viajero.json').read_text());a=cv2.imread(sys.argv[1]).astype(np.float32);q=a.shape[1]/J['W'];CR=np.array([0xc4,0xe0,0xf0],np.float32)
b,g,r=a[...,0],a[...,1],a[...,2];v=np.clip((g-np.maximum(b,r)-22)/150,0,1);A=np.clip((1-v)*1.4-.35,0,1)
tin=np.clip((g-np.maximum(b,r)+4)/14,0,1)*cv2.dilate((v>.4).astype(np.uint8),np.ones((3,3)),iterations=3);k=a*(1-tin[...,None])+CR*tin[...,None];k[...,1]=np.minimum(k[...,1],np.maximum(k[...,0],k[...,2]));I=np.dstack([k,A*255])
n,L,S,C=cv2.connectedComponentsWithStats((A>.5).astype(np.uint8));P={}
for i in range(1,n):
    if S[i,4]<250:continue
    c=C[i]/q;d={m:max(abs(c[0]-(p[0]+p[2]/2))/p[2],abs(c[1]-(p[1]+p[3]/2))/p[3]) for m,p in J['p'].items()};P.setdefault(min(d,key=d.get),[]).append(i)
print('faltan',[m for m in J['p'] if m not in P])
Z={}
for m,ids in P.items():
    w=cv2.dilate(np.isin(L,ids).astype(np.uint8),np.ones((3,3)));x0=min(S[i,0] for i in ids)-1;y0=min(S[i,1] for i in ids)-1;x1=max(S[i,0]+S[i,2] for i in ids)+1;y1=max(S[i,1]+S[i,3] for i in ids)+1
    o=I[y0:y1,x0:x1].copy();o[...,3]*=w[y0:y1,x0:x1];p=J['p'][m];Z[m]=(o,(x0/q-p[0]-9),(y0/q-p[1]-9),p)
def pega(C_,o,x,y,e):
    z=o.copy();z[...,:3]*=z[...,3:]/255;M=np.float32([[e,0,x],[0,e,y]]);z=cv2.warpAffine(z,M,(C_.shape[1],C_.shape[0]),flags=cv2.INTER_CUBIC);t=np.clip(z[...,3:]/255,0,1);C_[:]=C_*(1-t)+z
def viste(base,ropa,arma=None,esc=0,br='brazo',mano=1):
    C_=np.zeros((1360,900,4),np.float32);oy=160
    def cp(m,dx=0,dy=0):o,x,y,p=Z[m];e=1/(q*p[6]);pega(C_,o,p[4]+x/p[6]+dx,p[5]+y/p[6]+oy+dy,e)
    def pz(m,cx,cy,alto,rot=1):
        o=Z[m][0];o=cv2.rotate(o,cv2.ROTATE_90_COUNTERCLOCKWISE) if rot else o;e=alto/o.shape[0];pega(C_,o,cx-o.shape[1]*e/2,cy+oy,e)
    if 'capa' in ropa:cp('capa')
    cp(base)
    for m in ('botas','cota','capote','cinto','capucha','yelmo'):
        if m in ropa:cp(m)
    if esc:pz('Escudo de la guarnición',610,440,270,0)
    hx,hy=(692,488) if br=='brazo' else (700,292)
    if arma:n_,al,sub=arma;pz(n_,hx-(68 if n_=='Arco de caza' else 0),hy-sub,al)
    cp(br)
    if mano:cp('guantes',*((0,0) if br=='brazo' else (4,-192)))
    return C_
if __name__=='__main__':
    M=[viste('hombre',[],('Arpón del náufrago',960,520)),viste('mujer',['capa','capucha'],('Hacha corta',420,330)),viste('hombre',['cota','yelmo','botas','cinto'],('Espada corta',470,410),1),viste('mujer',['capote'],('Arco de caza',480,240)),viste('hombre',['capucha','capa'],('Maza de hierro',430,340)),viste('mujer',['cota','yelmo','botas'],('Espada larga',600,540))]
    o=np.zeros((1220,6*760,3),np.float32);o[:]=(0x9a,0xcf,0xea)
    for i,c in enumerate(M):c=c[20:1240,100:860];t=c[...,3:]/255;o[:,i*760:i*760+760]=o[:,i*760:i*760+760]*(1-t)+c[...,:3]
    cv2.imwrite(sys.argv[2],cv2.resize(np.clip(o,0,255).astype(np.uint8),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
