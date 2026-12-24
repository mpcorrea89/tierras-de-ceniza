"""Objetos_Prompts.xlsx y Objetos_Referencia.png: cada objeto del juego, con su prompt para generarlo."""
import base64,io,json,pathlib,sys
from playwright.sync_api import sync_playwright as P
from openpyxl import Workbook
from openpyxl.styles import Font,Alignment,PatternFill,Border,Side
from openpyxl.drawing.image import Image as XI
from PIL import Image
R=pathlib.Path(__file__).resolve().parent.parent;OUT=pathlib.Path(sys.argv[1])
# nombre en el juego, icono, ancho x alto en casillas, dónde está, qué se dibuja
G=[('Armas',[
('Arpón del náufrago','arpon',1,4,'Lo llevas al empezar; hay otro en el Armero del cuartel','un arpón largo de marinero, asta de madera gastada con vueltas de cuerda y punta de hierro con dos barbas'),
('Hacha corta','hacha',1,3,'Claro del muerto','un hacha de mano, mango de madera con dos clavos y una sola hoja curva mellada'),
('Hacha de guerra','hacha',2,4,'Aún sin colocar','un hacha grande de dos manos, mango largo y hoja doble, una a cada lado'),
('Espada corta','espada',1,3,'Armero del cuartel','una espada corta de hoja ancha y recta, guarda sencilla y puño envuelto en cuero'),
('Espada larga','espada',1,4,'Armero del cuartel','una espada larga de hoja recta y fina, guarda en cruz y pomo redondo'),
('Maza de hierro','maza',1,3,'Armero del cuartel','una maza de mango grueso y cabeza redonda de hierro con púas cortas'),
('Daga curva','daga',1,2,'Banco de trabajo del astillero','una daga pequeña de hoja curva, con mango de hueso'),
('Colmillo de la Madre','daga',1,2,'La Madriguera','un cuchillo hecho con un colmillo enorme, negro y curvo, con grietas naranjas encendidas y mango de cuero atado'),
('Arco de caza','arco',2,4,'Cama de Brena','un arco de caza de madera oscura con la cuerda tensa, sin flecha'),
('Rama quemada','maza',1,3,'Bosque Quemado','una rama gruesa carbonizada, con un brote lateral corto y una veta naranja de brasa'),
]),('Ropa y defensa',[
('Escudo de la guarnición','escudo',2,2,'Zaguán del cuartel','un escudo redondo de madera hinchada por la humedad, borde y centro de hierro'),
('Capa gruesa de ceniza','capote',2,3,'Armario del faro y Refugio','una capa larga y gruesa con capucha caída, extendida, bordes gastados y polvo de ceniza'),
('Capote de soldado','capote',2,3,'Baúl del cuartel','un abrigo militar largo, extendido, cuello alto, doble fila de botones y cinturón'),
('Cota de malla','cota',2,3,'Refugio','una camisa de malla de anillos, manga corta, extendida y vacía'),
('Capucha de ceniza','capucha',2,1,'Refugio','una capucha de tela suelta, vacía, con un cordón al cuello'),
('Yelmo abollado','yelmo',2,2,'Baúl del cuartel','un yelmo de hierro con ranura para los ojos y una abolladura en un costado, vacío'),
('Guantes de pescador','guantes',2,1,'Arcón de Ilmo','un par de guantes gruesos de cuero encerado, uno al lado del otro'),
('Manoplas de hierro','guantes',2,1,'Aún sin colocar','un par de manoplas de placas de hierro, una al lado de la otra'),
('Cinto de raicera','cinto',2,1,'Refugio','un cinturón de cuero con tres bolsitas y un frasco pequeño colgando'),
('Botas de suela blanda','botas',2,2,'Manta de la Madriguera','un par de botas bajas de cuero blando, con cordones y suela fina'),
]),('Joyas y papeles',[
('Medallón de latón','medallon',1,1,'Premio de un acertijo','un medallón redondo de latón con cadena corta y una llama apagada grabada'),
('Chapa de la guarnición','medallon',1,1,'Mesa redonda del faro','una chapa ovalada de estaño con cordón, rayada, sin letras legibles'),
('Collar de farero','medallon',1,1,'La Madriguera','un collar de cuero con un faro pequeño de metal como colgante'),
('Anillo de pluma','anillo',1,1,'Refugio','un anillo de metal con forma de pluma enrollada'),
('Anillo de hueso','anillo',1,1,'Aún sin colocar','un anillo ancho de hueso claro, tallado con rayas sencillas'),
('Anillo de anzuelo','anillo',1,1,'Cofre de náufrago','un anillo hecho con un anzuelo de hierro doblado, la barba a la vista'),
('Parte de guardia','cuaderno',1,1,'Mesa del guardián, faro','un cuaderno de cuero hinchado por la humedad, cerrado con una correa'),
('Despacho de la guarnición','cuaderno',1,1,'Baúl del cuartel','una carta doblada con sello de lacre rojo roto, sin letras legibles'),
]),('Comida y remedios',[
('Pan del viajero','pan',2,1,'Choza de Sorba','una hogaza ovalada de corteza dura con tres cortes'),
('Cecina','pan',1,1,'Cuartel y Refugio','tres tiras de carne seca atadas con un cordel'),
('Pescado fresco','pescado',2,1,'Mesa de Brena','un pescado entero de perfil, con escamas y cola abierta'),
('Raíz pálida','raiz',1,2,'Despensa de Sorba y Madriguera','una raíz blanca y gruesa, puntiaguda, con pelos finos y dos hojas secas arriba'),
('Tisana de raíz','tisana',1,1,'Choza y cuartel','una taza de barro con infusión, un hilo de vapor y un trozo de raíz dentro'),
('Poción de calor','frasco',1,1,'Refugio','un frasco redondo de vidrio con corcho y líquido naranja que brilla'),
('Aceite de ámbar','frasco',1,1,'Despensa del faro','un frasco alto y cuadrado de vidrio oscuro con tapón de cera y aceite dorado'),
]),('Útiles 1',[
('Linterna','linterna',1,2,'La llevas al empezar','una linterna de barco, de hierro y vidrio, con asa arriba y una llama pequeña'),
('Ganzúa','ganzua',1,1,'La llevas; faro y astillero','dos ganzúas finas de hierro unidas por un aro'),
('Llave de latón','llave',1,1,'Armario del faro','una llave antigua grande de latón, con anillo redondo y dos dientes'),
('Silbato de hueso','silbato',1,1,'Premio de un acertijo','un silbato corto de hueso con un agujero y un cordel'),
('Caracola grande','raiz',1,1,'Premio de un acertijo','una caracola marina grande en espiral, con la abertura a la vista'),
('Pinza de trampero','ganzua',1,1,'La Madriguera','una pinza de hierro de trampero, abierta, con un muelle'),
('Tablón','tablon',1,5,'Hondonada','un tablón largo y grueso de madera, con vetas, dos clavos y extremos astillados'),
('Cabo trenzado','trenza',1,1,'Arcón de Ilmo','un rollo de cuerda marinera trenzada'),
]),('Útiles 2',[
('Monedas de oro','oro',1,1,'Varios cofres','un montón pequeño de cinco monedas de oro gastadas, sin caras ni letras'),
('Sal negra','sal',1,1,'Choza y Fogón','un saquito de tela abierto con cristales de sal negra'),
('Sebo rancio','sebo',1,1,'La Madriguera','un trozo de grasa blanquecina envuelto a medias en tela sucia'),
('Cebo blanco','cebo',1,1,'Se fabrica: raíz con sebo','una bola blanca de grasa con trozos de raíz, atada con hilo'),
('Resina de ámbar','frasco',1,1,'Refugio','un trozo irregular de ámbar naranja, translúcido, con burbujas'),
('Brea','frasco',1,1,'Banco de trabajo del astillero','un cubo pequeño de madera lleno de brea negra y una brocha'),
('Trenza rubia','trenza',1,1,'Arcón de Sorba','una trenza de cabello rubio cortada, atada con hilo rojo'),
('Esquirla de lente','frasco',1,1,'Aún sin colocar','un trozo curvo de vidrio grueso de faro, con un reflejo naranja'),
]),('Sobre el mapa',[
('Piedra de runa','*piedra',1,1,'Isla, faro y Madriguera; el signo lo pone el juego','una piedra negra vertical de punta redondeada, con la cara lisa y VACÍA, sin ningún signo'),
('Cofre cerrado','*cofre0',2,1,'Todas las casas','un cofre bajo de madera con dos bandas de hierro, cerrado, visto desde arriba'),
('Cofre abierto','*cofre1',2,1,'Todas las casas','el mismo cofre bajo con dos bandas de hierro, abierto y VACÍO, visto desde arriba'),
('Armario cerrado','*ropero0',1,3,'Faro','un armario estrecho de madera, cerrado, visto desde arriba'),
('Armario abierto','*ropero1',1,3,'Faro','un armario estrecho de madera, sin tapa y VACÍO, visto desde arriba'),
('Candado','*candado',1,1,'Puertas y cofres con llave','un candado antiguo de hierro, cerrado, con el ojo de la llave a la vista'),
('Hoguera','*fuego',2,2,'Choza, Fogón y Refugio','un círculo de diez piedras con fuego bajo en el centro, visto desde arriba'),
('Cepo','*cepo',1,1,'Paso de los Cepos','un cepo de hierro abierto, con dientes, visto desde arriba, con una cadena corta'),
])]
EST=('Estilo de cerámica griega de figuras negras mezclada con papel recortado: figura en tinta negra, detalles interiores en líneas crema y pocos toques de terracota y naranja brasa. '
'Contorno crema grueso y parejo alrededor de toda la figura, como papel recortado, para que se vea bien sobre madera rojiza y sobre fondo oscuro. '
'Pocos detalles y grandes: se tiene que reconocer a 40 píxeles. Fondo liso verde puro #00FF00, sin sombra en el suelo, sin degradados, sin aspecto de foto, sin texto ni números.')
def forma(w,h):
    if w==h:return 'Cabe en un cuadrado.'
    return f'Colocado en vertical, en proporción {w} de ancho por {h} de alto.' if h>w else f'Colocado en horizontal, en proporción {w} de ancho por {h} de alto.'
fl=[(g,*o) for g,L in G for o in L];N=len(fl)
JS=r"""async L=>{await document.fonts.ready;ilus=0;const C=8,W=300,H=330,M=60,D=2,rows=Math.ceil(L.length/C);const c=cnv(C*W*1+40,rows*H+M+120),x=c.getContext('2d');x.fillStyle='#ead9bd';x.fillRect(0,0,c.width,c.height);x.fillStyle=INK;x.textAlign='center';x.textBaseline='middle';x.font='48px Georgia,serif';x.fillText('Tierras de Ceniza · objetos',c.width/2,55);const T=[];
L.forEach((o,i)=>{const X=20+(i%C)*W,Y=110+(i/C|0)*H,[n,k,w,h]=o,b=cnv(260,240),y=b.getContext('2d'),cel=Math.min(230/w,220/h,110);y.translate(130-w*cel/2,120-h*cel/2);
if(k[0]==='*'){const q=k.slice(1);if(q==='piedra'){y.translate(cel/2,cel/2);y.fillStyle='#ff8a4a';sh(y,[[0,-55],[36,-31],[42,22],[22,44],[-26,44],[-42,15],[-33,-33]],INK,2.5);}else if(q==='candado'){y.translate(cel/2,cel/2);y.scale(4,4);candado(y,0,0);}else if(q==='cepo'){y.translate(cel/2,cel/2);y.strokeStyle=INK;y.lineWidth=8;y.beginPath();y.arc(0,0,42,0,7);y.stroke();for(let a=0;a<12;a++){const t=a*.5236;poly(y,[[Math.cos(t-.12)*40,Math.sin(t-.12)*40],[Math.cos(t+.12)*40,Math.sin(t+.12)*40],[Math.cos(t)*22,Math.sin(t)*22]]);}circ(y,0,0,11);}
else{const f=q.slice(-1),kk=/\d/.test(f)?q.slice(0,-1):q;calma=1;mueble(y,{k:kk,x:0,y:0,w,h,ab:f==='1'?1:undefined,o:[]},cel);}}
else{const d=cnv(10,10);dibObj(d,[k,n,1,0,0,0],cel);y.drawImage(d,0,0,w*cel,h*cel);}
x.fillStyle='#f6e8cd';x.fillRect(X+8,Y,W-16,H-14);x.strokeStyle='#b79a72';x.lineWidth=2;x.strokeRect(X+8,Y,W-16,H-14);x.drawImage(b,X+20,Y+14);T.push(b.toDataURL());x.fillStyle='#b1341c';x.beginPath();x.arc(X+34,Y+26,20,0,7);x.fill();x.fillStyle='#fff6e2';x.font='bold 22px Georgia,serif';x.fillText(i+1,X+34,Y+27);x.fillStyle=INK;let z=23;x.font=z+'px Georgia,serif';while(x.measureText(n).width>W-30)x.font=(--z)+'px Georgia,serif';x.fillText(n,X+W/2,Y+H-42);});
return [c.toDataURL(),T];}"""
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':390,'height':800});g.on('pageerror',lambda e:print('ERR',e));g.goto((R/'dist/recorrer.html').as_uri()+'#prueba');g.wait_for_timeout(1500)
    I,T=g.evaluate(JS,[[o[1],o[2],o[3],o[4]] for o in fl]);b.close()
png=lambda d:base64.b64decode(d.split(',')[1]);(OUT/'Objetos_Referencia.png').write_bytes(png(I))
wb=Workbook();F=lambda **k:Font(name='Arial',size=k.pop('size',10),**k);hd=PatternFill('solid',fgColor='1A1310');th=Side(style='thin',color='D9C7A3');bo=Border(top=th,bottom=th,left=th,right=th);al=lambda h='left':Alignment(wrap_text=True,vertical='center',horizontal=h)
def cab(ws,H,A):
    for i,(h,a) in enumerate(zip(H,A),1):
        c=ws.cell(1,i,h);c.font=F(bold=True,color='FFFFFF');c.fill=hd;c.alignment=al('center');ws.column_dimensions[c.column_letter].width=a
    ws.row_dimensions[1].height=26;ws.freeze_panes='A2'
w1=wb.active;w1.title='Por grupo';cab(w1,['Grupo','Objetos','Cantidad','Prompt para Gemini (adjunta Objetos_Referencia.png)','Hecho'],[20,34,10,120,10])
n=1
for r,(g_,L) in enumerate(G,2):
    lis='\n'.join(f'{i+1}. {o[0]}: {o[5]}. {forma(o[2],o[3])}' for i,o in enumerate(L));rg=f'{n} al {n+len(L)-1}';cel=12-len(L)
    pr=(f'Usa la imagen adjunta solo como referencia: son los objetos {rg}. Varios comparten hoy el mismo dibujo; si el dibujo y la descripción no coinciden, sigue la descripción. Dibújalos de nuevo, mejores, en una sola imagen horizontal 4:3, ordenados en una cuadrícula de 4 columnas por 3 filas, uno por casilla, de izquierda a derecha y de arriba abajo.'
    +(f' Deja vacías las últimas {cel} casillas.' if cel>1 else ' Deja vacía la última casilla.' if cel else '')+f'\n\nOBJETOS, en este orden:\n{lis}\n\nCada objeto centrado en su casilla, entero, sin tocar a otro y con mucho margen. No dibujes líneas de cuadrícula ni marcos. Todos con el mismo grosor de línea.\n\n{EST}')
    for c,v in enumerate([g_,f'{rg}\n'+', '.join(o[0] for o in L),len(L),pr,'No'],1):
        k=w1.cell(r,c,v);k.font=F(bold=c==1);k.alignment=al('center' if c in(3,5) else 'left');k.border=bo
    w1.row_dimensions[r].height=min(409,15*(13+len(L)*1.3));n+=len(L)
t=len(G)+2;w1.cell(t,1,'Total').font=F(bold=True);w1.cell(t,3,f'=SUM(C2:C{t-1})').font=F(bold=True);w1.cell(t,3).alignment=al('center')
w2=wb.create_sheet('Objetos');cab(w2,['N.º','Dibujo actual','Objeto','Grupo','Casillas (ancho x alto)','Dónde está','Prompt para Gemini','Archivo','Hecho'],[7,17,24,18,14,30,95,30,10])
import unicodedata,re
sl=lambda s:re.sub(r'\W+','_',unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower())
for i,(g_,nm,ic,w,h,d,de) in enumerate(fl):
    r=i+2;pr=f'Dibuja un solo objeto de videojuego: {de}. {forma(w,h)} Centrado, entero y con margen alrededor.\n\n{EST}'
    for c,v in enumerate([i+1,None,nm,g_,f'{w} x {h}',d,pr,f'{i+1:02d}_{sl(nm)}.png','No'],1):
        k=w2.cell(r,c,v);k.font=F(bold=c==3);k.alignment=al('center' if c in(1,5,9) else 'left');k.border=bo
    im=Image.open(io.BytesIO(png(T[i]))).convert('RGBA').resize((104,96));bf=io.BytesIO();im.save(bf,'PNG');bf.seek(0);x=XI(bf);x.width,x.height=104,96;w2.add_image(x,f'B{r}');w2.row_dimensions[r].height=112
w2.auto_filter.ref=f'A1:I{N+1}';w2.freeze_panes='D2'
from openpyxl.worksheet.datavalidation import DataValidation
for ws,q in ((w1,f'E2:E{t-1}'),(w2,f'I2:I{N+1}')):
    v=DataValidation(type='list',formula1='"No,Sí"');ws.add_data_validation(v);v.add(q);ws.page_setup.orientation='landscape';ws.page_setup.fitToHeight=0;ws.sheet_properties.pageSetUpPr.fitToPage=True
wb.save(OUT/'Objetos_Prompts.xlsx');print(N,[len(L) for _,L in G])
