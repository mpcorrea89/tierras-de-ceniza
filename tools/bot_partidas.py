#!/usr/bin/env python3
"""MetaLibroEngine - bot que juega partidas completas con el motor real (dist/index.html).

Uso: python3 tools/build.py cenizas && python3 tools/bot_partidas.py [--n 120] [--modos relato,pulso,tactico]

El bot crea un personaje al azar y juega hasta un final: elige opciones (prefiere lugares no visitados),
pelea (Pulso: simula un jugador medio en el dial; Táctico: d20 real), hace pruebas, registra cadáveres,
come cuando está bajo de vida y compra si le alcanza. Informa:
  - finales alcanzados por modo y % de victoria
  - secciones que ninguna partida visitó (cobertura)
  - errores de JavaScript y partidas atascadas
Termina con código 1 si hay errores de JS, partidas atascadas o finales nunca alcanzados en Relato.
"""
import argparse, collections, json, pathlib, re, sys
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent

PATCH = r"""()=>{
  const st=window.setTimeout;window.setTimeout=(f,ms,...a)=>st(f,0,...a);
  window.showDice=async()=>{};
  if(typeof d20Spin==='function')window.d20Spin=async()=>{};   // v5.5 (12-11): d20 en 3D, animación de ~1 s
  window.ask=async(t,opts)=>{const ok=opts.filter(o=>!o.off);const pref=['p','c','x','a'];for(const p of pref){const o=ok.find(o=>o.id===p);if(o)return o.id;}return ok.length?ok[0].id:null;};
  // jugador medio: error de toque gaussiano de ~60 ms. v5.5: una pasada con zonas concéntricas (DZ y centro ≤ 60 %).
  const gauss=()=>{let u=0,v=0;while(!u)u=Math.random();while(!v)v=Math.random();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v);};
  window.dial=async(zs,per)=>{per=per||1250;if(typeof DZ==='function'){zs=zs.map(z=>Math.max(8,Math.round(z*DZ())));for(let i=1;i<zs.length;i++)zs[i]=Math.min(zs[i],Math.round(zs[i-1]*.6));}
    const err=Math.abs(gauss()*60/per*360);let ok=0;for(const z of zs){if(err<=z/2)ok++;else if(typeof DZ!=='function')break;}return ok;};
  window.fishGame=async()=>({ok:Math.random()<.7,perfect:Math.random()<.2,why:'bot'});
  window.alert=m=>{window.__alerts=(window.__alerts||[]).concat(m)};
}"""

BOT = r"""async (cfg)=>{
  const R=RULES,pick=a=>a[Math.floor(Math.random()*a.length)];
  const pool=(R.creation&&R.creation.pool)||8, stats={};R.stats.forEach(s=>stats[s.id]=(R.creation&&R.creation.base)||1);
  let left=pool;while(left>0){const s=pick(R.stats).id;if(stats[s]<((R.creation&&R.creation.max)||8)){stats[s]++;left--;}}
  const spells=R.magic?R.magic.spells.filter(s=>!s.hidden).map(s=>s.id).sort(()=>Math.random()-.5).slice(0,R.magic.pick):[];
  localStorage.clear();draft=newDraft();
  newGame({name:'Bot',gender:pick(['m','f']),stats,skill:pick(R.skills).id,spells,bond:R.bonds?pick(R.bonds).id:null,mode:cfg.mode,diff:'Normal'});
  let steps=0,stuck='';const route=[...(cfg.route||[])];
  const nextOf=(u)=>{const nn=book.nodes[u];if(!nn)return [];
    if(u!==G.node&&nn.combat)return [nn.combat.win];
    if(u!==G.node&&nn.test)return [nn.test.win,nn.test.lose];
    return nn.choices.map((c,i)=>({c,i})).filter(x=>u===G.node?canTake(x.c):x.c.req.every(r=>holds(r)!==r.not)).map(x=>u===G.node?[x.c.to,x.i]:x.c.to);};
  const bfs=(t)=>{const q=[],seen=new Set([G.node]);
    nextOf(G.node).forEach(([to,i])=>{if(!seen.has(to)){seen.add(to);q.push([to,i]);}});
    while(q.length){const [u,first]=q.shift();if(u===t)return first;for(const v of nextOf(u)){if(!seen.has(v)){seen.add(v);q.push([v,first]);}}}return null;};
  while(!G.ended&&steps<700){steps++;
    const n=book.nodes[G.node],c=G.combat;
    if(c&&!c.done){await attack();continue;}
    if(c&&c.done){if(c.done==='win'&&n.combat.loot&&!G.looted.has('c'+G.node))await lootCombat();afterCombat();continue;}
    if(n.test&&!G.testRes){await doTest();continue;}
    if(n.test&&G.testRes){afterTest();continue;}
    if(n.corpse&&!G.looted.has('n'+G.node))await lootCorpse();
    if(G.ended)break;
    if(G.hp<=G.maxHp/2){const k=G.inv.findIndex(i=>i.type==='food'||(i.type==='potion'&&i.heal));if(k>=0)useItem(k);}
    const ok=n.choices.map((ch,i)=>({ch,i})).filter(x=>canTake(x.ch));
    if(!ok.length){stuck='§'+G.node+' sin opciones disponibles';break;}
    let opts=ok;
    const pref=(cfg.prefer||{})[G.node]||(G.node===35?cfg.ending:null);
    if(pref){const f=ok.filter(x=>x.ch.to===pref);if(f.length){go(f[0].i);continue;}}
    // ruta con objetivo: visita los puntos de cfg.route en orden; después de explorar un rato, va a la lente (§35)
    while(route.length&&G.visited.has(route[0]))route.shift();
    let moved=false;
    for(const goal of [route[0],steps>cfg.explore?35:null]){if(goal==null||goal===G.node)continue;const i=bfs(goal);if(i!=null){go(i);moved=true;break;}}
    if(moved)continue;
    const fresh=opts.filter(x=>!G.visited.has(x.ch.to));
    const x=(fresh.length&&Math.random()<.8)?pick(fresh):pick(opts);
    go(x.i);
  }
  return {ended:G.ended,node:G.node,visited:[...G.visited],steps,stuck,cap:!G.ended&&!stuck,hp:G.hp};
}"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=120)
    ap.add_argument("--modos", default="relato,pulso,tactico")
    ap.add_argument("--libro", help="probar otro texto de libro (p. ej. una versión anterior) con el mismo motor")
    a = ap.parse_args()
    dist = ROOT / "dist" / "index.html"
    errs, results = [], collections.defaultdict(list)
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={"width": 390, "height": 800})
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(dist.as_uri())
        pg.evaluate(PATCH)
        if a.libro:
            pg.evaluate("t=>{setBook(parseBook(t));}", pathlib.Path(a.libro).read_text(encoding="utf-8"))
        nodes = pg.evaluate("Object.keys(book.nodes).map(Number)")
        endings = pg.evaluate("Object.values(book.nodes).filter(n=>n.end).map(n=>[n.id,n.end])")
        win_ends = [e for e, k in endings if k == "win"]
        lens = pg.evaluate("book.nodes[35]?book.nodes[35].choices.map(c=>c.to):[]")
        extra = [x for x in lens if x not in (36, 37, 38, 39)]          # quinta salida de la lente (barcaza), sea cual sea su número
        has_lib = pg.evaluate("!!book.nodes[320]")
        for mode in a.modos.split(","):
            for k in range(a.n):
                cfg = {"mode": mode, "ending": lens[k % len(lens)] if lens else None, "explore": 120}
                if k % 7 == 5 and extra:   # ruta a la barcaza: rumor (§50), brea (§70), calafatear (§72) y quinta salida
                    cfg.update(route=[50, 70, 72], ending=extra[0])
                if k % 7 == 6 and extra and has_lib:  # v5.7: barcaza pasando por la biblioteca (Orsa en §51, salida §77)
                    cfg.update(route=[22, 51, 50, 70, 72], ending=extra[0],
                               prefer={76: 101, 101: 77, 77: 320, 320: 321, 321: 322, 322: 324, 324: 323, 323: 326, 326: 327, 327: 328})
                if k % 7 == 4 and has_lib:  # v5.7: la Rada y el misterio completo
                    cfg.update(route=[7, 301, 300, 303, 4, 302, 50, 103, 22, 104])
                if "prefer" in cfg:
                    cfg["prefer"] = {str(k2): v for k2, v in cfg["prefer"].items()}
                r = pg.evaluate(BOT, cfg)
                results[mode].append(r)
        br.close()

    bad = 0
    seen = set()
    print(f"Libro: {len(nodes)} secciones · finales {sorted(e for e, _ in endings)}")
    for mode, rs in results.items():
        cnt = collections.Counter(r["node"] if r["ended"] else ("atascada" if r["stuck"] else "sin terminar") for r in rs)
        wins = sum(r["ended"] == "win" for r in rs)
        stuck = [r["stuck"] for r in rs if r["stuck"]]
        for r in rs:
            seen |= set(r["visited"])
        print(f"\n{mode}: {len(rs)} partidas · victoria {wins / len(rs) * 100:.0f}% · pasos medios {sum(r['steps'] for r in rs) / len(rs):.0f}")
        print("  finales:", ", ".join(f"§{k}×{v}" for k, v in sorted(cnt.items(), key=lambda kv: str(kv[0]))))
        if stuck:
            bad += len(stuck)
            print("  ✗ atascadas:", "; ".join(sorted(set(stuck))[:8]))
        if mode == "relato":
            missing = [e for e in win_ends if e not in cnt]
            if missing:
                bad += 1
                print("  ✗ finales de victoria nunca alcanzados:", missing)
    never = sorted(set(nodes) - seen)
    print(f"\nCobertura: {len(seen & set(nodes))}/{len(nodes)} secciones visitadas" + (f" · nunca: {never}" if never else ""))
    if errs:
        bad += 1
        print("✗ errores de JavaScript:", "; ".join(sorted(set(errs))[:5]))
    print("\nTodo bien." if not bad else f"\n{bad} problemas.")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
