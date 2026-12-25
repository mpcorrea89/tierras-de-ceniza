"""Capturas de fichas y mecánicas: /tmp/mc.png"""
from playwright.sync_api import sync_playwright as P
from PIL import Image
import pathlib
U=(pathlib.Path(__file__).resolve().parent.parent/'dist/recorrer.html').as_uri()+'#prueba';S={}
with P() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    def N(js):
        g=b.new_context(viewport={'width':390,'height':800},device_scale_factor=2).new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto(U);g.wait_for_timeout(1300);g.evaluate("()=>{reinicia();jugando=1;toma(['arpon','Arpón del náufrago']);toma(['ganzua','Ganzúa']);}");g.evaluate(js);return g
    def C(g,n):g.screenshot(path=f'/tmp/mc_{n}.png');S[n]=1
    g=N("()=>{toma(['x','Capa gruesa de ceniza']);toma(['x','Yelmo abollado']);yo.x=36.5;yo.y=50.5;ISLA.perro.x=41;ISLA.perro.y=53;for(const p of [[33,48],[40,52],[36,58],[46,50]])destapa(ISLA,...p,9);cam={x:36.5,y:50.5};}");g.wait_for_timeout(900);C(g,'isla')
    g=N("()=>{modo='tactico';pelea('perro',()=>{},1,{});setTimeout(()=>ataca({}),300)}");g.wait_for_timeout(700);
    for i,t in enumerate([250,300,900]):g.wait_for_timeout(t);C(g,f'd20_{i}')
    g=N("()=>{panel(hoja('<h2>Prueba</h2><div id=\"bw\" class=\"gz\"></div>'));dados('Destreza: 2 dados + 5. Necesitas 12.',[6,6]);}");g.wait_for_timeout(1500);C(g,'d6')
    g=N("()=>{panel(hoja('<h2>Su turno</h2><div id=\"bw\" class=\"gz\"></div>'));dados('Su d20 + 2 contra tu Defensa 13',[20]);}");g.wait_for_timeout(1500);C(g,'d20e')
    g=N("()=>{panel(hoja('<h2>Pulso</h2><div id=\"bw\" class=\"gz\"></div>'));aguja('Toca cuando la aguja cruce la zona.',[70,24],4,['Fallas','Certero','¡Justo en el centro!']);}");g.wait_for_timeout(700);C(g,'dial')
    g=N("()=>{modo='pulso';ganzua({niv:1,n:'Arcón'},()=>{});gz.a=gz.pto+30;gz.on=1;}");g.wait_for_timeout(900);C(g,'gz')
    g=N("()=>{discos({clave:'472',n:'Puerta de la armería'},()=>{});}");g.wait_for_timeout(300);g.click('.dis [data-v=\"1\"]');g.click('.dis [data-v=\"1\"]');g.click('.dis div:nth-child(2) [data-v=\"-1\"]');g.wait_for_timeout(900);C(g,'disc')
    g=N("()=>{compuertas();}");g.wait_for_timeout(300);g.click('[data-p=\"1\"]');g.wait_for_timeout(500);C(g,'pal')
    b.close()
L=list(S);o=Image.new('RGB',(5*390,2*800))
for i,n in enumerate(L):o.paste(Image.open(f'/tmp/mc_{n}.png').convert('RGB').resize((390,800)),(i%5*390,i//5*800))
o.save('/tmp/mc.png');print(L)
