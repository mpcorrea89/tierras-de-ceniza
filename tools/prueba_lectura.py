"""Leer en voz alta dentro del capítulo, con un reconocimiento de voz de mentira."""
import os,sys
from playwright.sync_api import sync_playwright
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'..'));S='/tmp/lectura';os.makedirs(S,exist_ok=True);mal=0
def ok(t,v,x=''):
    global mal;mal+=not v;print('✓' if v else '✗',t,x if not v else '')
FALSO="window.VIVOS=new Set();window.NIEGA=0;window.SpeechRecognition=window.webkitSpeechRecognition=class{start(){setTimeout(()=>{if(NIEGA){this.onerror({error:'not-allowed'});this.onend();return;}VIVOS.add(this);this.onstart();},20);}stop(){setTimeout(()=>{VIVOS.delete(this);this.onend();},20);}};window.DI=t=>VIVOS.forEach(r=>r.onresult({resultIndex:0,results:[Object.assign([{transcript:t}],{isFinal:true})]}));"
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    def abre(pre,hs='#prueba',w=390,h=800):
        g=b.new_context(viewport={'width':w,'height':h},has_touch=True).new_page();g.err=[];g.on('pageerror',lambda e:g.err.append(str(e)));g.add_init_script(pre);g.goto('file://'+R+'/dist/recorrer.html'+hs);g.wait_for_timeout(1500);return g
    INI="()=>{reinicia();jugando=1;PJ.n='Mateo';PJ.pal='ceniza';OPC.txt=1;ini(null);despierta();}"
    CAMBIA="()=>I.querySelector('[aria-label=\"Leer en voz alta\"]').click()"
    g=abre(FALSO);g.evaluate(INI);g.wait_for_timeout(700);ok('apagada al principio',g.evaluate("$('#voz').hidden&&!VIVOS.size"))
    g.evaluate("()=>ini('opciones')");g.evaluate("NIEGA=1");g.evaluate(CAMBIA);g.wait_for_timeout(300);ok('sin permiso avisa y queda apagada',g.evaluate("!OPC.voz&&/permiso/.test(I.innerText)"))
    g.evaluate("NIEGA=0");g.evaluate(CAMBIA);g.wait_for_timeout(300);ok('se activa desde Opciones y explica la voz',g.evaluate("!!OPC.voz&&/no la guarda/.test(I.innerText)"));g.evaluate("()=>I.querySelector('[aria-label=\"Leer en voz alta\"]').scrollIntoView({block:'center'})");g.screenshot(path=S+'/menu.png')
    g.wait_for_timeout(700);ok('en el menú no escucha',g.evaluate("VIVOS.size===0"));g.evaluate("()=>ini(null)");g.wait_for_timeout(900);ok('un solo micrófono al jugar',g.evaluate("VIVOS.size")==1,g.evaluate("VIVOS.size"))
    T=g.evaluate("()=>[...ultimo().querySelectorAll('.pz>div>p')].map(p=>p.textContent).join(' ')").split()
    g.evaluate("t=>DI(t)",' '.join(T[:12]));g.wait_for_timeout(200);e=g.evaluate("Lectura.est()");ok('marca lo leído',e['r']['oidas']>=11 and e['p']==12,e);g.screenshot(path=S+'/juego.png')
    g.evaluate("()=>$('#dbo').click()");g.wait_for_timeout(700);ok('el diario lo calla',g.evaluate("VIVOS.size===0"));g.evaluate("()=>$('#dx').click()");g.wait_for_timeout(700)
    for i in range(12,len(T),10):g.evaluate("t=>DI(t)",' '.join(T[max(0,i-4):i+10]));g.wait_for_timeout(30)
    e=g.evaluate("Lectura.est()");ok('termina la página',e['p']==e['n'],e)
    g.evaluate("()=>panel(hoja('<p>Otra página más corta para leer ahora.</p>'))");g.wait_for_timeout(300);ok('pasa a la página nueva',g.evaluate("Lectura.est().p")==0)
    g.evaluate("()=>pelea('perro')");g.wait_for_timeout(800);ok('en pelea no escucha',g.evaluate("VIVOS.size===0&&$('#voz').hidden"));g.evaluate("()=>{cierraP();panel(hoja('<p>Sigue el camino hacia el mar.</p>'));}");g.wait_for_timeout(800);ok('vuelve tras la pelea',g.evaluate("VIVOS.size===1&&!$('#voz').hidden"))
    g.click('#voz');g.wait_for_timeout(300);ok('el botón la pausa',g.evaluate("VIVOS.size===0&&$('#voz').getAttribute('aria-pressed')==='false'"));g.click('#voz');g.wait_for_timeout(300);ok('y la reanuda',g.evaluate("VIVOS.size===1"))
    g.evaluate("()=>ini('opciones')");g.evaluate(CAMBIA);g.wait_for_timeout(300);g.evaluate("()=>ini(null)");g.wait_for_timeout(600);ok('se apaga del todo',g.evaluate("!OPC.voz&&VIVOS.size===0&&$('#voz').hidden"));ok('sin errores',not g.err,g.err)
    g=abre(FALSO.replace('window.SpeechRecognition=window.webkitSpeechRecognition=','window.NADA=')+"delete window.webkitSpeechRecognition;delete window.SpeechRecognition;");g.evaluate(INI);g.evaluate("()=>ini('opciones')");g.evaluate(CAMBIA);ok('sin reconocimiento lo dice',g.evaluate("!OPC.voz&&/no reconoce la voz/.test(I.innerText)") and not g.err,g.err)
    for w,h in((390,800),(360,640)):
        g=abre(FALSO,'',w,h);g.wait_for_timeout(3000);g.evaluate("()=>ini('opciones')");g.wait_for_timeout(9000);g.evaluate("()=>[...document.querySelectorAll('#l3 button')].find(b=>/voz alta/.test(b.textContent)).click()");g.wait_for_timeout(1500)
        ok(f'opción en el libro 3D {w}',g.evaluate("!!OPC.voz&&[...document.querySelectorAll('#l3 button')].find(b=>/voz alta/.test(b.textContent)).getAttribute('aria-pressed')==='true'") and not g.err,g.err);g.screenshot(path=f'{S}/libro{w}.png')
    b.close()
print('TODO BIEN' if not mal else f'{mal} MAL');sys.exit(bool(mal))
