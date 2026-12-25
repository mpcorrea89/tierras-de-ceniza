from playwright.sync_api import sync_playwright as P
from PIL import Image
U='file://'+str(__import__('pathlib').Path(__file__).resolve().parent.parent/'dist/recorrer.html')+'#prueba';S=[]
EQ=[('m',['Hacha corta']),('f',['Arco de caza','Capucha de ceniza','Capote de soldado','Botas de suela blanda','Cinto de raicera']),('m',['Espada larga','Yelmo abollado','Cota de malla','Guantes de pescador','Botas de suela blanda','Cinto de raicera']),('f',['Espada corta','Escudo de la guarnición','Capa gruesa de ceniza','Yelmo abollado','Botas de suela blanda']),('m',['Hacha de guerra','Cota de malla'])]
with P() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    for i,(s,L) in enumerate(EQ):
        g=b.new_context(viewport={'width':390,'height':800},device_scale_factor=2).new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto(U);g.wait_for_timeout(1200)
        g.evaluate("([s,L])=>{reinicia();jugando=1;PJ.g=s;L.forEach(n=>toma([PIEZA[n]?PIEZA[n].i:'hacha',n]));yo.x=36.5;yo.y=50.5;ISLA.perro.x=41;ISLA.perro.y=53;for(const p of [[33,48],[40,52],[36,58],[46,50]])destapa(ISLA,...p,9);cam={x:36.5,y:50.5};}",[s,L]);g.wait_for_timeout(900);print(g.evaluate("vesKey()"))
        if i<2:g.screenshot(path=f'/tmp/v_i{i}.png')
        if i in(1,2):g.click('#moc');g.wait_for_timeout(600);g.screenshot(path=f'/tmp/v_m{i}.png');g.evaluate("MO.hidden=true")
        g.evaluate("()=>pelea('perro',()=>{},0,{})");g.wait_for_timeout(2200);g.screenshot(path=f'/tmp/v_p{i}.png')
        if i==0:g.evaluate("()=>{toma(['yelmo','Yelmo abollado']);hurt(U[1],7)}");g.wait_for_timeout(1500);g.screenshot(path='/tmp/v_p9.png')
    b.close()
o=Image.new('RGB',(1950,1240))
for i,n in enumerate(['i0','i1','m1','m2']):o.paste(Image.open(f'/tmp/v_{n}.png').convert('RGB').resize((390,800)),(i*390,0))
for i,n in enumerate([0,9]):o.paste(Image.open(f'/tmp/v_p{n}.png').convert('RGB').crop((0,0,780,555)).resize((390,278)),(1560,i*280))
for i,n in enumerate([1,2,3,4]):o.paste(Image.open(f'/tmp/v_p{n}.png').convert('RGB').crop((0,0,780,555)).resize((480,341)),(i*487,810))
o.save('/tmp/v.png')
