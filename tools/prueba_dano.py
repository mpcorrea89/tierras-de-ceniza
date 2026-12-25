"""Daño sobre la propia figura, por etapas: /tmp/da.png"""
from playwright.sync_api import sync_playwright as P
from PIL import Image
import pathlib
U=(pathlib.Path(__file__).resolve().parent.parent/'dist/recorrer.html').as_uri()+'#prueba';o=Image.new('RGB',(3*640,3*455))
E=[('perro',"hurt(U[0],5);hurt(U[1],4)"),('perro',"hurt(U[0],5);hurt(U[0],5);hurt(U[1],5);hurt(U[1],4)"),('perro',"hurt(U[0],6);hurt(U[0],5);hurt(U[0],5);hurt(U[1],6);hurt(U[1],5);hurt(U[1],4)"),('marana',"hurt(U[0],9,'fuego');hurt(U[1],6,'veneno')"),('marana',"hurt(U[0],14);hurt(U[1],9,'fuego')"),('madre',"hurt(U[0],8);hurt(U[0],8);hurt(U[1],9)"),('perro',"hurt(U[0],99)"),('perro',"hurt(U[0],99);U[0].x9=1"),('perro',"hurt(U[1],17)")]
with P() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    for i,(e,j) in enumerate(E):
        g=b.new_context(viewport={'width':390,'height':800},device_scale_factor=2).new_page();g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:print('LOG',m.text[:300]) if m.type=='error' else 0);g.goto(U);g.wait_for_timeout(1300)
        g.evaluate("([e])=>{reinicia();jugando=1;['Espada corta','Escudo de la guarnición','Capa gruesa de ceniza','Yelmo abollado','Botas de suela blanda'].forEach(n=>toma(['x',n]));yo.x=56;yo.y=46;pelea(e,()=>{},0,{});bg=0;}",[e]);g.wait_for_timeout(1500);g.evaluate("()=>{"+j+"}");g.wait_for_timeout({6:1500,7:3200}.get(i,2600));g.screenshot(path='/tmp/x.png');o.paste(Image.open('/tmp/x.png').convert('RGB').crop((0,0,780,555)).resize((640,455)),(i%3*640,i//3*455));g.context.close()
    b.close()
o.save('/tmp/da.png')
