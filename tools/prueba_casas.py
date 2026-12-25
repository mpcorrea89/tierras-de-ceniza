"""Se entra a cada casa, se alcanza cada habitación, se sale, y el reloj corre igual dentro que fuera."""
import os,sys
from playwright.sync_api import sync_playwright
R=os.path.abspath(os.path.join(os.path.dirname(__file__),'..'));mal=0
def ok(t,v,x=''):
    global mal;mal+=not v;print('✓' if v else '✗',t,x if not v else '')
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();err=[];g.on('pageerror',lambda e:err.append(str(e)));g.goto('file://'+R+'/dist/recorrer.html#prueba');g.wait_for_timeout(1500)
    for n,calle,entra,salas,sale in g.evaluate("""()=>{reinicia();jugando=1;const isla=MU,R=[];/* con el tablón puesto se cruza la zanja */for(let y=60;y<67;y++)for(let x=45;x<48;x++)if(isla.g[y*100+x]===0)isla.g[y*100+x]=1;
      for(const s of SITIOS.filter(s=>s.casa)){const a={x:56,y:46},r0=camino(isla,a,s.en);Object.assign(yo,s.en);entra(s.casa);const m=MU,C=m.C;C.puertas.forEach(p=>{if(!p.fuera)p.ab=1;});
      const sal=C.salas.map(z=>{for(let y=z.y;y<z.y+z.h;y++)for(let x=z.x;x<z.x+z.w;x++)if(m.costo(x,y)){const r=camino(m,yo,{x:x+.5,y:y+.5});if(r&&r.length)return [z.n,1];}return [z.n,0];});const e=MU.id===s.casa;sale();R.push([s.n,!!r0,e,sal,MU===isla]);}return R;}"""):
        ok(f'{n}: se llega, se entra y se sale',calle and entra and sale,(calle,entra,sale));ok(f'  {len(salas)} habitaciones alcanzables',all(v for _,v in salas),salas)
    v=g.evaluate("""()=>{const mide=(q)=>{const t0=tiempo;let s=0;ir(q);const real=performance.now;let t=performance.now();ult=t;for(let i=0;i<20&&ruta&&ruta.length;i++){t+=40;cuadro(t);s+=.04;}return (tiempo-t0)/s;};
      requestAnimationFrame=()=>0;reinicia();jugando=1;$('#ini').hidden=true;pausa=0;const f=mide({x:56,y:52});entra('cuartel');pausa=0;const d=mide({x:20,y:14});return [f,d];}""")
    ok('el reloj corre igual dentro que fuera',v[0]>0 and abs(v[0]-v[1])/v[0]<.12,v);ok('sin errores',not err,err);b.close()
print('TODO BIEN' if not mal else f'{mal} MAL');sys.exit(bool(mal))
