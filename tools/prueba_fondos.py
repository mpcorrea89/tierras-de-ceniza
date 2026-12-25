"""Una pelea en cada lugar: /tmp/fo.png"""
from playwright.sync_api import sync_playwright as P
from PIL import Image
import pathlib
U=(pathlib.Path(__file__).resolve().parent.parent/'dist/recorrer.html').as_uri()+'#prueba'
L=[('bosque',"yo.x=56;yo.y=46",'perro'),('pueblo',"yo.x=37;yo.y=50",'perro'),('costa',"yo.x=62;yo.y=80",'perro'),('risco',"yo.x=52;yo.y=31",'perro'),('hondonada',"yo.x=69;yo.y=49",'marana'),('faroext',"yo.x=46;yo.y=18",'ciego'),('chozaext',"yo.x=50;yo.y=74",'perro'),('choza',"entra('choza')",'perro'),('brena',"entra('brena')",'perro'),('ilmo',"entra('ilmo')",'perro'),('cuartel',"entra('cuartel')",'perro'),('cueva',"entra('cueva')",'perro'),('faro',"entra('faro')",'ciego'),('madriguera',"entra('madriguera')",'madre')]
o=Image.new('RGB',(3*640,5*455))
with P() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    for i,(n,j,e) in enumerate(L):
        g=b.new_context(viewport={'width':390,'height':800},device_scale_factor=2).new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto(U);g.wait_for_timeout(1300)
        g.evaluate("()=>{reinicia();jugando=1;toma(['x','Espada corta']);toma(['x','Escudo de la guarnición']);toma(['x','Capa gruesa de ceniza']);toma(['x','Yelmo abollado']);toma(['x','Botas de suela blanda']);}");g.evaluate("()=>{"+j+"}");r=g.evaluate("e=>{const l=lugarF();pelea(e,()=>{},0,{});return l;}",e);print(n,r);g.wait_for_timeout(2400);g.screenshot(path='/tmp/x.png');g.context.close()
        o.paste(Image.open('/tmp/x.png').convert('RGB').crop((0,0,780,555)).resize((640,455)),(i%3*640,i//3*455))
    b.close()
o.save('/tmp/fo.png')
