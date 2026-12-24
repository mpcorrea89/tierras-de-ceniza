"""Recorta a los personajes ilustrados de las láminas verdes. Uso: gente_piezas.py CARPETA_LAMINAS
Deja assets/mapa/gente.webp (atlas) y gente_il.json: nombre -> [x,y,w,h,pie]. Todas miran a la izquierda."""
import cv2,numpy as np,sys,json,pathlib,glob
D=sys.argv[1];R=pathlib.Path(__file__).resolve().parent.parent
LAM=[('93ccaf37',['mastin']),('26e0bb03',['orsa','sorba','contrabandista','hollin']),('b3de4593',['ilmo','sereno','tesa','brena','marinero']),('b4fee093',['perro','madre','ciego']),('74dd899c',['ember',None,None]),('5fe3bb08',[None,'marana','carronero']),('1929d25d',['ahogado','espantajo','sombra'])]
CR=np.array([0xc4,0xe0,0xf0],np.float32)
def corta(a,nom):
    a=a.copy()
    if 'marinero' in nom:
        cv2.polylines(a,[np.array([[1130,330],[1060,470],[1046,600],[1022,648],[1021,756]])],False,(0,255,0),4)
        cv2.polylines(a,[np.array([[908,193],[913,201],[912,208]])],False,(40,62,150),2,cv2.LINE_AA)
    if 'madre' in nom:cv2.fillPoly(a,[np.array([[640,268],[652,262],[650,276],[660,284],[655,300],[646,303],[648,290],[638,282]])],(22,26,30),cv2.LINE_AA)
    a=a.astype(np.float32);b,g,r=a[...,0],a[...,1],a[...,2];v=np.clip((g-np.maximum(b,r)-22)/150,0,1);al=np.clip((1-v)*1.4-.35,0,1)
    c=a.copy();n8,L,S,_=cv2.connectedComponentsWithStats((al>.5).astype(np.uint8),connectivity=4)
    gr=[i for i in range(1,n8) if S[i,4]>9000];gr.sort(key=lambda i:S[i,0]+S[i,2]/2)
    if len(gr)!=len(nom):print('OJO',nom,len(gr),[tuple(S[i]) for i in gr]);
    # las piezas sueltas se van con la figura más cercana si son grandes; el polvo se borra
    masc=[(L==i) for i in gr];dist=[cv2.distanceTransform((~m).astype(np.uint8),cv2.DIST_L2,3) for m in masc]
    for i in range(1,n8):
        if i in gr or S[i,4]<60:continue
        q=L==i;k=int(np.argmin([d[q].min() for d in dist]));masc[k]|=q
    for n,m in zip(nom,masc):
        if n is None:continue
        w=cv2.dilate(m.astype(np.uint8),np.ones((3,3)));A=al*w
        A=cv2.GaussianBlur(cv2.erode(A,np.ones((3,3))),(0,0),.6)
        # lo teñido de verde y el filo pasan a crema; luego se suma un contorno crema parejo
        tin=np.clip((g-np.maximum(b,r)+4)/14,0,1);cerca=cv2.dilate((v>.4).astype(np.uint8),np.ones((3,3)),iterations=4);tin=cv2.GaussianBlur((tin*cerca).astype(np.float32),(0,0),.5)[...,None]
        k=c*(1-tin)+CR*tin;k[...,1]=np.minimum(k[...,1],np.maximum(k[...,0],k[...,2]))
        k=cv2.copyMakeBorder(k,9,9,9,9,cv2.BORDER_CONSTANT,value=CR.tolist());A=cv2.copyMakeBorder(A,9,9,9,9,cv2.BORDER_CONSTANT,value=0)
        q=0 if n=='mastin' else 3
        if q:B=cv2.GaussianBlur(cv2.dilate(A,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*q+1,)*2)),(0,0),.6);t=A[...,None];k=k*t+CR*(1-t);A=np.maximum(A,B)
        ys,xs=np.where(A>.1);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
        o=np.dstack([k,A*255])[y0:y1,x0:x1];p=np.where(o[-24:,:,3]>128)[1];yield n,np.clip(o,0,255).astype(np.uint8),float((p.min()+p.max())/2)
F={}
for f,nom in LAM:
    a=cv2.imread(glob.glob(f'{D}/{f}*')[0])
    for n,o,p in corta(a,nom):F[n]=(o,p)
W=2048;x=y=h=0;J={};pos=[]
for n in sorted(F,key=lambda n:-F[n][0].shape[0]):
    o,p=F[n]
    if x+o.shape[1]+4>W:x=0;y+=h+4;h=0
    pos.append((n,x,y));J[n]=[x,y,o.shape[1],o.shape[0],round(p,1)];x+=o.shape[1]+4;h=max(h,o.shape[0])
A=np.zeros((y+h,W,4),np.uint8)
for n,X,Y in pos:o=F[n][0];A[Y:Y+o.shape[0],X:X+o.shape[1]]=o
s=R/'assets/mapa/gente.webp';cv2.imwrite(str(s),A,[cv2.IMWRITE_WEBP_QUALITY,86]);(R/'assets/mapa/gente_il.json').write_text(json.dumps(J));print(A.shape,s.stat().st_size,len(F))
f=np.zeros(A.shape[:2]+(3,),np.float32);f[:]=(90,140,205);t=A[...,3:]/255.;cv2.imwrite('/tmp/gente.png',(f*(1-t)+A[...,:3]*t).astype(np.uint8))
