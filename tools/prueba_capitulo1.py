#!/usr/bin/env python3
"""Pruebas del capítulo jugable (dist/recorrer.html). Antes: python3 tools/build_hojas.py. Necesita playwright para Python."""
import pathlib, sys
from playwright.sync_api import sync_playwright as P
U = (pathlib.Path(__file__).resolve().parent.parent / "dist/recorrer.html").as_uri() + "#prueba"
C = [
 ("el equipo está en la isla", "['Espada corta','Espada larga','Arco de caza','Maza de hierro','Daga curva','Escudo de la guarnición','Yelmo abollado','Botas de suela blanda','Arpón del náufrago','Cota de malla'].every(n=>JSON.stringify(CASAS).includes(n))"),
 ("el equipo sigue tras reiniciar", "(reinicia(),jugando=1,JSON.stringify(CASAS).includes('Espada corta'))"),
 ("la luz se decide una vez", "(caso.luz='luz',eligeLuz('suelta'),caso.luz==='luz')"),
 ("el menú pausa el mapa", "(ini('ficha'),pausado()&&(ini(null),!pausado()))"),
 ("el tablón se necesita", "(reinicia(),jugando=1,ISLA.sabeTablon=1,!tiene('Tablón'))"),
 ("lo soltado no cruza", "(toma(['p','Pan del viajero']),fard=[inv.find(i=>i[1]==='Pan del viajero')],sueltaM(fard[0]),fard=fard.filter(i=>inv.includes(i)),fard.length===0)"),
 ("dos anillos iguales", "(toma(['a','Anillo de pluma']),toma(['a','Anillo de pluma']),sueltaM(inv.find(i=>i[1]==='Anillo de pluma')),inv.filter(i=>i[1]==='Anillo de pluma').length===1&&Object.values(eq).filter(n=>n==='Anillo de pluma').length===1)"),
 ("dormir no da puntos", "typeof crece==='undefined'&&!document.body.innerHTML.includes('Despiertas con más')"),
 ("la experiencia sube de nivel", "(reinicia(),jugando=1,caso.xp=0,ganaXP(5),caso.nv===2&&caso.pts===1&&VMAX===20)"),
 ("en pelea se sube al terminar", "(reinicia(),jugando=1,BA={id:'x'},ganaXP(12),caso.nv==null&&(BA=null,cierraP(),caso.nv===3&&caso.pts===2))"),
 ("ninguna aptitud pasa de 10", "(caso.pts=1,A.fuerza=10,!subeApt('fuerza')&&A.fuerza===10&&subeApt('aguante')&&A.aguante===5)"),
 ("500 palabras leídas dan 1", "(reinicia(),jugando=1,leePagina('a',300),leePagina('b',300),leePagina('b',300),caso.xp===1&&caso.pal===600)"),
 ("una nota nueva da experiencia", "(reinicia(),jugando=1,anota('viga'),dice('Una prueba.'),caso.xp===1)"),
 ("la losa del archivo está en los cimientos", "CASAS.faro.muebles.some(m=>m.k==='losa')"),
 ("la biblioteca da cinco clases", "(reinicia(),jugando=1,mesaTubos(),document.querySelectorAll('.blq:last-child .op').length>=7&&(tomaDisco('Bárbaro'),PJ.cl==='Bárbaro'&&A.fuerza===6&&A.temple===6&&tiene('Disco del hacha de mango corto')&&caso.mov===3))"),
 ("el cambio de clase mueve 3 puntos como máximo", "(mueveP('suerte'),document.querySelectorAll('.blq:last-child .op').length>2)"),
 ("el legado lleva nivel, experiencia y clase", "(caso.xp=13,ganaXP(0),cruza(),(o=>o.clase==='Bárbaro'&&o.nv===3&&o.xp===13&&o.A.fuerza===6)(JSON.parse(localStorage.getItem('omni:legado'))))"),
 ("recorrido de la biblioteca sin errores", "(reinicia(),jugando=1,umbral(),nave(),censo(),mapaPiedra(),sabe.voz=1,nave(),escriba(),bibGrieta(),cierraEmber('sello'),mesaTubos(),ORD_ORDEN.forEach(leeTubo),cajon(),tomaDisco('Mago'),mueveP(null),mueveP('fuerza'),(()=>{const b=[...document.querySelectorAll('.blq:last-child .op')];return b.length>0})()&&caso.ember==='sello'&&!tiene('Sello de plomo')&&tiene('Carta de pizarra')&&oro===4&&A.inteligencia===6&&A.temple===6)"),
 ("la ficha muestra nivel y puntos", "(caso.xp=6,ganaXP(0),ini('ficha'),document.querySelector('#ini').textContent.includes('Nivel 2')&&document.querySelectorAll('#ini .fmas').length===7)"),
 ("poner un punto desde la ficha", "(document.querySelector('#ini .fmas').click(),A.fuerza===5&&!caso.pts)"),
 ("Ilmo no regala la brea", "(reinicia(),jugando=1,!JSON.stringify(CASAS.ilmo).includes('Brea'))"),
 ("Ilmo cambia pescado por brea", "(()=>{const g={c:'ilmo',n:'Ilmo el calafate'};toma(['pescado','Pescado fresco']);const L=extras(g).join('');document.body.insertAdjacentHTML('beforeend','');const i=accion.length-1;accion[i]();return tiene('Brea')&&!tiene('Pescado fresco')&&L.includes('Trueque')})()"),
 ("Brena cambia leña por cecina", "(()=>{mete('maza','Rama quemada');const g={c:'brena',n:'Brena la fogonera'};extras(g);accion[accion.length-1]();return tiene('Cecina')&&!tiene('Rama quemada')})()"),
 ("el farero también cruza", "(reinicia(),jugando=1,caso.jui='ambas',eligeLuz('farero'),caso.barca=1,cruza(),JSON.parse(localStorage.getItem('omni:legado')).luz==='farero'&&document.body.textContent.includes('Lo que cruza contigo'))"),
 ("el papel solo está junto al muerto", "!document.querySelector('script')||!llegada.toString().includes('La letra es tuya')"),
 ("con arco, esquivar sirve contra una mordida", "(mete('arco','Arco de caza'),eq.arma='Arco de caza',sinc(),!armaD().pm)"),
 ("guarda y carga igual", "(()=>{caso.jui='ambas';oro=7;ISLA.perro.x=50;lento=true;const a=foto();localStorage.setItem('omni:cenizas:auto',JSON.stringify(a));carga('auto');const b=foto();['A','oro','inv','eq','caso','NOT','VID','pe','lento','yo'].forEach(k=>{if(JSON.stringify(a[k])!==JSON.stringify(b[k]))throw k;});return true})()"),
 ("una partida rota no rompe nada", "(localStorage.setItem('omni:cenizas:r1','{\"v\":1}'),carga('r1'),true)"),
 ("las 7 runas se reconocen", "Object.keys(RUNAS).every(k=>lee(remu(RUNAS[k].p,40).map(([x,y])=>[x*150,y*150]))?.k===k)"),
 ("el tesoro y las piedras se pueden pisar", "[TESORO,...PIEDRAS.map(q=>({x:q.x,y:q.y+1.6}))].every(p=>ISLA.costo(p.x|0,p.y|0))"),
 ("atrás cierra el diario", "(reinicia(),jugando=1,BA=null,abreDiario(),atras()&&document.querySelector('#dia').hidden)"),
 ("atrás abre y cierra el menú", "(ini(null),atras()&&iPag==='menu'&&!document.querySelector('#ini').hidden&&atras()&&document.querySelector('#ini').hidden)"),
 ("atrás desde opciones vuelve al menú", "(ini('opciones'),atras(),iPag==='menu'&&(ini(null),true))"),
 ("Escape también vuelve", "(ini('ayuda'),document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true})),iPag==='menu'&&(ini(null),true))"),
 ("mis notas se guardan en la partida", "(abreDiario('mias'),(t=>{t.value='Hollin miente';t.oninput();return caso.mis==='Hollin miente'})(document.querySelector('#mis'))&&JSON.stringify(foto().caso).includes('Hollin miente')&&(document.querySelector('#dx').click(),true))"),
 ("ajustes rápidos de lectura", "(ajusta('Lectura cómoda'),OPC.letra===23&&OPC.con===1&&document.body.classList.contains('contraste')&&(ajusta('Como viene'),!document.body.classList.contains('contraste')&&OPC.letra===19))"),
 ("la partida guardada dice cuándo", "(localStorage.setItem('omni:cenizas:auto',JSON.stringify(foto())),resumen(jlee('auto',null)).startsWith('hace un momento'))"),
 ("el menú muestra nivel y sellos", "(ini('menu'),(t=>t.includes('Nivel')&&t.includes('Sellos:'))(document.querySelector('#ini').textContent)&&(ini(null),true))"),
 ("la portada ofrece seguir leyendo", "(L3.no=1,jugando=0,ini('portada'),!!document.querySelector('#ini .ocont')&&(jugando=1,ini(null),true))"),
 ("poner un sello desde la carta táctica", "(reinicia(),jugando=1,BA=null,abreSel({x:yo.x,y:yo.y}),!document.querySelector('#sel').hidden&&(document.querySelector('#sel [data-k=peligro]').click(),document.querySelector('#sel').hidden&&caso.sel.length===1&&caso.sel[0].k==='peligro'&&caso.sel[0].en==='isla'))"),
 ("el sello se guarda con la partida", "JSON.stringify(foto().caso.sel)===JSON.stringify(caso.sel)"),
 ("un toque largo sobre el sello lo raspa", "(abreSel({x:caso.sel[0].x,y:caso.sel[0].y}),caso.sel.length===0&&document.querySelector('#sel').hidden)"),
 ("atrás cierra la caja de sellos", "(abreSel({x:yo.x+20,y:yo.y}),atras()&&document.querySelector('#sel').hidden)"),
 ("acercar cambia la escala y tiene tope", "(ZM=1,zoom(9),ISLA.S===11*2.2&&(zoom(.1),Math.abs(ISLA.S-11*.7)<1e-9)&&(zoom(1),ISLA.S===11))"),
 ("el punto bajo los dedos no se mueve al acercar", "(()=>{const b=mapa.getBoundingClientRect(),cx=b.left+b.width/2,cy=b.top+b.height/2,mx=cx+40,my=cy-30,w0={x:(mx-cx)/MU.S+cam.x,y:(my-cy)/MU.S+cam.y};zoom(1.6,mx,my,1);const w1={x:(mx-cx)/MU.S+cam.x,y:(my-cy)/MU.S+cam.y};zoom(1);libre=0;return Math.abs(w0.x-w1.x)<1e-6&&Math.abs(w0.y-w1.y)<1e-6})()"),
 ("la invocación se sigue eligiendo con toques", "(L3.no=1,jugando=0,PJ.n='Prueba',PJ.pal='',ini('invoca'),['ceniza','página','sangre'].every(w=>[...document.querySelectorAll('#ini .op')].some(b=>b.textContent.trim()===w))&&document.querySelectorAll('#ini .inv em').length===3)"),
 ("leer la invocación entinta las palabras", "(VI.R=function(){},VI.mic={enciende(){},apaga(){}},VI.empieza(),VI.on===1&&!!document.querySelector('#ini .inv.voz')&&(VI.oye('ceniza que cubres lo que fue abre la página al que te lee',true),document.querySelectorAll('#ini .w.vo').length>=10)&&[...document.querySelectorAll('#ini .op')].some(b=>b.textContent.includes('Dejar de escuchar')))"),
 ("el sangre del último verso no elige; la palabra dicha después sí", "(VI.oye('lo que olvide guárdalo tú lo que pague lo pago en sangre',true),VI.fin===1&&PJ.pal===''&&(VI.oye('página',true),PJ.pal==='página'&&!VI.on))"),
 ("Sorba reconoce la palabra de la invocación", "(reinicia(),jugando=1,PJ.pal='sangre',(()=>{const L=extras({c:'sorba',n:'Sorba'});accion[accion.length-1]();return caso.palS===1&&VID.some(v=>v.k==='gpal'&&v.t.includes('sangre'))&&document.body.textContent.includes('lo más caro')&&caso.enc.p==='sangre'&&!extras({c:'sorba',n:'Sorba'}).join('').includes('palabra que trajiste')})())"),
 ("sangre: la raíz roja de la hondonada se cambia por el anillo de hueso", "(()=>{const h=SITIOS.find(s=>s.id==='hondonada');const L=h.mas().join('');accion[accion.length-1]();if(!tiene('Raíz roja')||!L.includes('raíz roja'))return false;const E=extras({c:'sorba',n:'Sorba'}).join('');accion[accion.length-1]();return E.includes('Dale la raíz roja')&&!tiene('Raíz roja')&&tiene('Anillo de hueso')&&caso.enc.f===1&&extras({c:'sorba',n:'Sorba'}).join('').indexOf('raíz')<0})()"),
 ("ceniza: el puñado del claro se cambia por la capucha", "(reinicia(),jugando=1,PJ.pal='ceniza',caso.palS=1,encargo(),(()=>{SITIOS.find(s=>s.id==='claro').mas();accion[accion.length-1]();extras({c:'sorba',n:'Sorba'});accion[accion.length-1]();return tiene('Capucha de ceniza')&&!tiene('Puñado de ceniza')&&caso.enc.f===1})())"),
 ("página: leerle la carta da el anillo de anzuelo", "(reinicia(),jugando=1,PJ.pal='página',caso.palS=1,encargo(),(()=>{leeCarta();accion[accion.length-1]();return tiene('Anillo de anzuelo')&&caso.enc.f===1&&document.body.textContent.includes('Madre:')})())"),
 ("los encargos se guardan con la partida", "JSON.stringify(foto().caso.enc)===JSON.stringify({p:'página',t:1,f:1})"),
 ("la palabra queda en el diario al despertar", "(reinicia(),jugando=1,PJ.pal='ceniza',despierta(),VID.some(v=>v.k==='ini'&&v.t.includes('«ceniza»')))"),
]
mal = 0
with P() as p:
    b = p.chromium.launch(); g = b.new_context(viewport={"width": 360, "height": 640}, reduced_motion="reduce").new_page(); E = []
    g.on("pageerror", lambda e: E.append(str(e))); g.goto(U); g.wait_for_timeout(900)
    for n, j in C:
        try: ok = g.evaluate(j) is True
        except Exception as e: ok = False; n += " · " + str(e)[:160]
        mal += not ok; print("✓" if ok else "✗", n)
    if E: mal += 1; print("✗ errores:", E[:3])
    b.close()
sys.exit(1 if mal else 0)
