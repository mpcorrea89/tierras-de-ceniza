"""dist/lamina.html: el mapa ilustrado con la serpiente y la brújula animadas por el motor."""
import base64,cv2,json,pathlib,re,sys
from playwright.sync_api import sync_playwright as P
R=pathlib.Path(__file__).resolve().parent.parent;D=R/'motor/demos'
with P() as p:
    b=p.chromium.launch();g=b.new_page();g.goto((R/'dist/recorrer.html').as_uri()+'#prueba');g.wait_for_timeout(1500);mar,cf=g.evaluate("[ISLA.mar0,CF]");b.close()
i=cv2.imread(str(R/'assets/mapa/lamina_vacia.png'));i=cv2.resize(i,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC);_,j=cv2.imencode('.webp',i,[cv2.IMWRITE_WEBP_QUALITY,88])
rd=lambda L:json.dumps([[round(a,2),round(b,2)] for a,b in L],separators=(',',':'))
s=(D/'lamina.html').read_text('utf-8').replace('/*MAR*/[]',rd(mar)).replace('/*CF*/[]',rd(cf)).replace('/*IMG*/','data:image/webp;base64,'+base64.b64encode(j).decode())
s=re.sub(r'<script src="(\w+\.js)"></script>',lambda m:'<script>'+(D/m[1]).read_text('utf-8')+'</script>',s);s=s.replace('/*SIERPE*/null',json.dumps({f.stem:'data:image/webp;base64,'+base64.b64encode(f.read_bytes()).decode() for f in sorted((R/'assets/mapa/sierpe').glob('*.webp'))}));(R/'dist/lamina.html').write_text(s,'utf-8')
