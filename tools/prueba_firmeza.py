"""Fallos que ya encontramos una vez: bucles, sin WebGL, pérdida del dibujo, caída, runa doble, aguja en pausa, recarga en pelea, pantallas chicas."""
import os,sys
from playwright.sync_api import sync_playwright
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'..'));U='file://'+R+'/dist/recorrer.html#prueba';S='/tmp/firmeza';os.makedirs(S,exist_ok=True)
GL=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'];mal=0
def ok(t,v,x=''):
    global mal;mal+=not v;print('✓' if v else '✗',t,x if not v else '')
IN="([m,n])=>{reinicia();jugando=1;modo=m;nivel=n;PJ.n='Mateo';PJ.pal='ceniza';ini(null);despierta();}"
def nueva(b,w=390,h=800,m='pulso',n='Normal',pre=''):
    c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=1,has_touch=True);g=c.new_page();g.err=[];g.on('pageerror',lambda e:g.err.append(str(e)))
    if pre:g.add_init_script(pre)
    g.goto(U);g.wait_for_timeout(1500);g.evaluate(IN,[m,n]);g.wait_for_timeout(1200);return g
TOCA="t=>{const b=[...document.querySelectorAll('#pg button')].reverse().find(b=>!b.disabled&&b.innerText.trim().startsWith(t));if(!b)return 0;b.click();return 1;}"
with sync_playwright() as p:
    b=p.chromium.launch(args=GL)
    g=nueva(b,pre="(()=>{const r=requestAnimationFrame;window.nD=0;window.requestAnimationFrame=f=>r(f.name==='draw'?t=>{nD++;f(t);}:f);window.nC=0;const q=()=>{nC++;r(q)};r(q);})()")
    for i in range(3):g.evaluate("()=>{pelea('perro');}");g.wait_for_timeout(300);g.evaluate("()=>cierraP()");g.wait_for_timeout(150)
    g.evaluate("()=>{pelea('perro');nD=0;nC=0;}");g.wait_for_timeout(1500);n,c=g.evaluate("[nD,nC]");ok('un solo bucle de dibujo tras 4 peleas',0<n<=c+1,(n,c))
    g.evaluate("()=>cierraP()");g.wait_for_timeout(300);g.evaluate("()=>{nD=0}");g.wait_for_timeout(500);ok('sin pelea no se dibuja la escena',g.evaluate('nD')<=1)
    g.evaluate("()=>pelea('perro')");g.wait_for_timeout(500)
    g.evaluate("()=>{window.X=gl.getExtension('WEBGL_lose_context');X.loseContext();}");g.wait_for_timeout(400);g.evaluate("()=>X.restoreContext()");g.wait_for_timeout(900)
    v=g.evaluate("()=>{draw(performance.now(),1);const q=new Uint8Array(4*400);gl.readPixels(100,100,20,20,gl.RGBA,gl.UNSIGNED_BYTE,q);return [gl.isContextLost(),new Set(q).size];}");ok('la escena vuelve tras perder el dibujo',not v[0] and v[1]>5,v);g.screenshot(path=S+'/vuelve.png')
    # aguja en pausa
    g.evaluate("()=>{BA.sk=5;}");g.evaluate(TOCA,'Ataca');g.wait_for_timeout(500);g.evaluate("()=>{$('#dia').hidden=false}");g.wait_for_timeout(5000);ok('con el diario abierto la aguja espera',g.evaluate("!!document.querySelector('#pg .agu')&&!document.querySelector('#pg .gz button').disabled"))
    g.evaluate("()=>{$('#dia').hidden=true}");g.wait_for_timeout(5500)
    # runa: Déjalo antes de que prenda
    g.evaluate("()=>{cierraP();sabe.brasa=1;vida=VMAX;pelea('perro');traza('Trazas:');pad.fin=1;const P=pad;}")
    r=g.evaluate("""()=>{const G=GLI?0:0;return 0;}""") if 0 else None
    g.evaluate("()=>{window.V0=vida;window.R0_=BA.r;}")
    ok('dejar la runa la cancela',g.evaluate("()=>{const a=pad;[...document.querySelectorAll('#pg button')].find(b=>b.innerText.startsWith('Déjalo')).click();return pad===null;}"))
    # recarga en pelea
    g.evaluate("()=>{cierraP();const P=MU.perro;pelea('perro');hurt(U[0],5);vida=9;abrePag('x');sigue('',turno());}");g.wait_for_timeout(1300)
    hp=g.evaluate("U[0].hp");s=g.evaluate("alm.lee('auto')");g.reload();g.wait_for_timeout(1500);g.evaluate("s=>alm.pon('auto',s)",s);g.evaluate("()=>carga('auto')");g.wait_for_timeout(500)
    v=g.evaluate("[vida,HERI&&HERI.hp,HERI&&HERI.id]");ok('recargar no borra la pelea',v==[9,hp,'perro'],v);g.evaluate("()=>{BA||pelea('perro')}");ok('el enemigo conserva su herida',g.evaluate("U[0].hp")==hp)
    # caída
    g.evaluate("()=>{cierraP();window.Q=[yo.x,yo.y];despiertaChoza();}");g.wait_for_timeout(200);g.mouse.click(300,120);g.wait_for_timeout(1500);ok('caído no se camina',g.evaluate("yo.x===Q[0]&&yo.y===Q[1]&&!ruta"));g.evaluate(TOCA,'Despierta');g.wait_for_timeout(800);ok('despiertas en la choza',g.evaluate("MU.id==='choza'&&!muerto"))
    # tienda
    v=g.evaluate("()=>{entra('cueva');oro=99;const f=MU.C.muebles.find(m=>m.tienda),n=f.tienda.length;usa(f);const i=f.tienda.findIndex(t=>t[1]==='Cota de malla');[...document.querySelectorAll('#pg .op')].filter(b=>b.innerText.startsWith('Cota')).pop().click();window.QF=[n,f];}");g.wait_for_timeout(900);v=g.evaluate("()=>{const [n,f]=QF;return [n,f.tienda.length,f.tienda.some(t=>t[1]==='Cota de malla')];}");ok('la tienda vende cada prenda una vez',v[0]-1==v[1] and not v[2],v)
    ok('sin errores',not g.err,g.err);g.context.close()
    # pantallas chicas
    for w,h in((360,640),(390,800),(800,390),(320,568)):
        g=nueva(b,w,h,'tactico')
        for nom,js,sel in(('discos',"discos({clave:'417'},()=>{})",'.ab'),('compuertas',"compuertas()",'.ab')):
            g.evaluate("()=>{%s}"%js);g.wait_for_timeout(1500);v=g.evaluate("s=>{const e=[...pg.querySelectorAll(s)].pop().getBoundingClientRect(),q=pg.getBoundingClientRect();return [e.top>=q.top-1&&e.bottom<=q.bottom+1,e.height>=48,e.bottom,q.bottom];}",sel);ok(f'{w}×{h} {nom}: botón final a la vista',v[0] and v[1],v);g.screenshot(path=f'{S}/{nom}_{w}.png')
        g.evaluate("()=>{sabe.brasa=1;pelea('perro')}");g.wait_for_timeout(1500);g.screenshot(path=f'{S}/turno_{w}.png')
        v=g.evaluate("()=>[document.documentElement.scrollWidth<=innerWidth,[...pg.querySelectorAll('.op')].every(b=>b.scrollWidth<=b.clientWidth+1&&b.offsetHeight>=48)]");ok(f'{w}×{h} turno táctico cabe a lo ancho',all(v),v)
        g.evaluate("()=>{modo='pulso';}");g.evaluate(TOCA,'Ataca');g.wait_for_timeout(700)
        v=g.evaluate("()=>{const q=pg.getBoundingClientRect(),c=pg.querySelector('.agu').getBoundingClientRect(),b=pg.querySelector('.agu+button').getBoundingClientRect();return [c.top>=q.top-1,b.bottom<=q.bottom+1,c.top,q.top,b.bottom,q.bottom];}");ok(f'{w}×{h} aguja y «¡Ahora!» completos',v[0] and v[1],v);g.screenshot(path=f'{S}/aguja_{w}.png')
        ok(f'{w}×{h} sin errores',not g.err,g.err);g.context.close()
    b.close()
    b=p.chromium.launch(args=GL);g=nueva(b,pre="(()=>{const o=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,...a){return /webgl/.test(t)?null:o.call(this,t,...a);};})()")
    g.evaluate("()=>pelea('perro')");g.wait_for_timeout(1200);g.screenshot(path=S+'/singl.png');ok('sin WebGL se pelea igual',g.evaluate("()=>{const c=$('#c2');if(!c)return 0;const d=c.getContext('2d').getImageData(200,300,40,40).data;return new Set(d).size>5;}") and not g.err,g.err);b.close()
print('TODO BIEN' if not mal else f'{mal} MAL');sys.exit(bool(mal))
