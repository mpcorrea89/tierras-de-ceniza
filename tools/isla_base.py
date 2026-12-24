from playwright.sync_api import sync_playwright as P
import base64
with P() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':390,'height':800});g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/tierras-de-ceniza/dist/recorrer.html#prueba');g.wait_for_timeout(1500)
    d=g.evaluate("""()=>{CV=[];fondoIsla=null;marFondo=(x,X,Y,w,h)=>{x.fillStyle='#00ff00';x.fillRect(X,Y,w,h);};const n=pintaIsla(),c=cnv(1080,1920),x=c.getContext('2d'),S=1080/66,ox=540-51*S,oy=960-48*S;x.fillStyle='#00ff00';x.fillRect(0,0,1080,1920);x.imageSmoothingQuality='high';x.drawImage(n,ox,oy,100*S,100*S);return c.toDataURL();}""")
    open('/tmp/out/Isla_Base.png','wb').write(base64.b64decode(d.split(',')[1]));b.close()
