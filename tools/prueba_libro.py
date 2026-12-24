"""Recorre con toques todas las páginas del libro 3D dentro de dist/recorrer.html y deja una lámina en /tmp/lib.png."""
from playwright.sync_api import sync_playwright as P
import pathlib
from PIL import Image
U=(pathlib.Path(__file__).resolve().parent.parent/'dist/recorrer.html').as_uri();S=[]
with P() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    g=b.new_context(viewport={'width':390,'height':800},device_scale_factor=1.5,has_touch=True).new_page();g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:print('LOG',m.text[:200]) if m.type=='error' else 0)
    g.goto(U)
    def quieto():
        g.wait_for_function("()=>{const e=L3.est();return e.L&&!e.ocu}",timeout=60000);g.wait_for_timeout(300)
    def cap(n):g.screenshot(path=f'/tmp/l_{n}.png');S.append(f'/tmp/l_{n}.png')
    def toca(t):
        r=g.evaluate("t=>{const k=[...document.querySelectorAll('#l3 button')].find(k=>k.textContent.startsWith(t));if(!k)return null;const r=k.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2,r.width|0,r.height|0]}",t)
        if not r:print('FALTA',t,g.evaluate("JSON.stringify(L3.est())"));return
        if r[3]<36 or r[2]<40:print('chico',t,r)
        g.touchscreen.tap(r[0],r[1]);g.wait_for_timeout(250);quieto()
    quieto();cap('portada');g.touchscreen.tap(195,400);g.wait_for_timeout(300);quieto();cap('indice')
    toca('Opciones');toca('Subir Tama');cap('opc');toca('Volver al');toca('Cómo se');cap('ayuda');toca('Volver al')
    toca('Nuevo');toca('Pasar');print('aviso',g.evaluate("document.querySelector('#l3 .lee').textContent"))
    q=g.evaluate("(()=>{const r=document.querySelector('#nom').getBoundingClientRect();return [r.x+60,r.y+20]})()");g.touchscreen.tap(*q);g.keyboard.type('Mateo');g.keyboard.press('Enter');g.wait_for_timeout(600);toca('Mujer');toca('Hombre');cap('quien')
    toca('Pasar');toca('Subir Fuerza');toca('Subir Fuerza');toca('Subir Suerte') ;toca('Qué es Aguante');cap('dones');toca('Al azar');toca('Pasar');toca('Táctico');toca('Fácil');cap('modo')
    toca('Leer');g.touchscreen.tap(195,250);g.wait_for_timeout(900);quieto();cap('invoca')
    r=g.evaluate("(()=>{const k=[...document.querySelectorAll('#l3 button')].find(k=>k.textContent==='sangre').getBoundingClientRect();return [k.x+80,k.y+20]})()");g.touchscreen.tap(*r);g.wait_for_timeout(1500);g.touchscreen.tap(195,300);g.wait_for_timeout(2500);cap('juego')
    print(g.evaluate("JSON.stringify([PJ,modo,nivel,jugando,L3.est(),document.querySelector('#l3')])"))
    g.evaluate("autosave()");g.wait_for_timeout(1200);g.click('#menu');g.wait_for_timeout(500);g.evaluate("[...document.querySelectorAll('#ini [data-i2]')].find(b=>b.textContent.startsWith('Volver a la portada')).click()");g.wait_for_timeout(300);quieto();cap('vuelta');toca('Cargar');cap('cargar');toca('Volver al');
    r=g.evaluate("(()=>{const k=[...document.querySelectorAll('#l3 button')].find(k=>k.textContent==='Continuar').getBoundingClientRect();return [k.x+80,k.y+20]})()");g.touchscreen.tap(*r);g.wait_for_timeout(1200);print(g.evaluate("JSON.stringify([jugando,I.hidden,PJ.n])"))
    b.close()
n=len(S);c=6;o=Image.new('RGB',(390*c,800*((n+c-1)//c)))
for i,f in enumerate(S):o.paste(Image.open(f).convert('RGB').resize((390,800)),(i%c*390,i//c*800))
o.save('/tmp/lib.png')
