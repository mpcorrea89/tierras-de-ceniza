#!/usr/bin/env python3
"""MetaLibroEngine - pruebas del HTML compilado (Playwright, 390×800).

Uso: python3 tools/build.py cenizas && python3 tools/test_engine.py [cenizas]

1. Paridad de parsers: el parser JS de template.html y tools/metalibro_parse.py deben leer
   igual cada libro de books/ (secciones, opciones, requisitos, combates, pruebas, finales).
2. Guardado (skill save-systems): ida y vuelta, migración v1→v2, rechazo de versiones nuevas,
   secciones quitadas (vuelta al comienzo) y vuelta a la copia .bak si la principal está dañada.
Termina con código 1 si algo falla.
"""
import json, pathlib, sys
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from metalibro_parse import parse_book  # noqa: E402

BOOK = sys.argv[1] if len(sys.argv) > 1 else "cenizas"
fails = []


def check(name, ok, extra=""):
    print(("  ✓ " if ok else "  ✗ ") + name + (f" — {extra}" if extra and not ok else ""))
    if not ok:
        fails.append(name)


def shape(b):
    out = {}
    for k, n in b["nodes"].items():
        out[str(k)] = {
            "ch": [(c["to"], c["pay"], [(r.get("item"), r["not"], bool(r.get("clue")), bool(r.get("spell"))) for r in c["req"]]) for c in n["choices"]],
            "cb": None if not n["combat"] else {k2: n["combat"].get(k2) for k2 in ("name", "skill", "hp", "dmg", "win", "lose", "flee")},
            "ts": None if not n["test"] else {k2: n["test"].get(k2) for k2 in ("stat", "target", "win", "lose")},
            "lk": n.get("lock"),
            "end": n["end"], "mood": n.get("mood"), "adv": (n["combat"] or {}).get("adv"),
            "fx": sorted(e["type"] for e in n["effects"]),
            "tg": [e["item"].get("tags") for e in n["effects"] if e["type"] == "item"],
            "spots": n.get("spots"),
            "lv": [n.get("levers"), n.get("leverList")],
        }
    return json.loads(json.dumps(out))


JS_SHAPE = """b=>{const o={};for(const k in b.nodes){const n=b.nodes[k];o[k]={
 ch:n.choices.map(c=>[c.to,c.pay,c.req.map(r=>[r.item??null,r.not,!!r.clue,!!r.spell])]),
 cb:n.combat?{name:n.combat.name,skill:n.combat.skill,hp:n.combat.hp,dmg:n.combat.dmg,win:n.combat.win??null,lose:n.combat.lose??null,flee:n.combat.flee??null}:null,
 ts:n.test?{stat:n.test.stat,target:n.test.target,win:n.test.win??null,lose:n.test.lose??null}:null,
 lk:n.lock||null,
 end:n.end||null,mood:n.mood||null,adv:(n.combat&&n.combat.adv)||null,fx:n.effects.map(e=>e.type).sort(),tg:n.effects.filter(e=>e.type==='item').map(e=>e.item.tags||null),spots:n.spots||null,lv:[n.levers||null,n.leverList||null]};}return o;}"""


def main():
    dist = ROOT / "dist" / "index.html"
    if not dist.exists():
        sys.exit("Compila primero: python3 tools/build.py " + BOOK)
    errs = []
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={"width": 390, "height": 800})
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(dist.as_uri())

        print("Paridad de parsers")
        for f in sorted((ROOT / "books").glob("*.txt")):
            txt = f.read_text(encoding="utf-8")
            py = shape(parse_book(txt))
            js = pg.evaluate("t=>(" + JS_SHAPE + ")(parseBook(t))", txt)
            diff = [k for k in set(py) | set(js) if py.get(k) != js.get(k)]
            rp = json.loads(json.dumps(parse_book(txt)["recipes"]))
            rj = pg.evaluate("t=>parseBook(t).recipes", txt)
            check(f"{f.stem}: {len(rp)} recetas @combine iguales en JS y Python", rp == rj)
            lp = json.loads(json.dumps(parse_book(txt).get("lugares") or {}))
            lj = pg.evaluate("t=>parseBook(t).lugares||{}", txt)
            check(f"{f.stem}: {len(lp)} @lugar iguales en JS y Python", lp == lj, str([k for k in set(lp)|set(lj) if lp.get(k)!=lj.get(k)][:3]))
            check(f"{f.stem}: {len(py)} secciones iguales en JS y Python", not diff,
                  "difieren " + ", ".join("§" + d for d in sorted(diff, key=int)[:8]))

        print("Guardado")
        if not pg.evaluate("typeof SAVE_VERSION!=='undefined'"):
            print("  · omitidas: este motor aún no tiene el guardado versionado (SAVE_VERSION)")
            check("sin errores de JavaScript", not errs, "; ".join(errs[:3]))
            br.close()
            print(f"\n{len(fails)} pruebas fallidas." if fails else "\nTodo bien.")
            sys.exit(1 if fails else 0)
        pg.evaluate("""()=>{localStorage.clear();draft=newDraft();
          newGame({name:'Prueba',gender:'m',stats:{fuerza:5,destreza:5,aguante:4,suerte:3},skill:RULES.skills[0].id,
          spells:RULES.magic?RULES.magic.spells.filter(s=>!s.hidden).slice(0,RULES.magic.pick).map(s=>s.id):[],
          bond:RULES.bonds?RULES.bonds[0].id:null,mode:'pulso',diff:'Normal'});}""")
        first = pg.evaluate("G.node")
        nxt = pg.evaluate("book.nodes[G.node].choices.find(c=>canTake(c)).to")
        pg.evaluate(f"enterNode({nxt})")
        raw = pg.evaluate("localStorage.getItem(bkey()+':save')")
        check("la partida se guarda con version = SAVE_VERSION", json.loads(raw)["v"] == pg.evaluate("SAVE_VERSION"))
        check("la copia .bak guarda la sección anterior",
              json.loads(pg.evaluate("localStorage.getItem(bkey()+':save.bak')") or "{}").get("node") == first)
        pg.evaluate("G=null;loadAuto()")
        check("ida y vuelta: se carga en la misma sección", pg.evaluate("G&&G.node") == nxt)

        v1 = json.loads(raw)
        v1["v"] = 1
        v1["mode"] = "dados"
        v1.pop("hist", None)
        v1.pop("diff", None)
        g = pg.evaluate("s=>{const g=unsnap(s);return {mode:g.mode,diff:g.diff,hist:Array.isArray(g.hist),v:g.v}}", json.dumps(v1))
        check("migración v1→v2 (modo dados→pulso, valores por defecto)",
              g == {"mode": "pulso", "diff": "Normal", "hist": True, "v": pg.evaluate("SAVE_VERSION")}, str(g))

        newer = dict(json.loads(raw), v=99)
        msg = pg.evaluate("s=>{try{unsnap(s);return ''}catch(e){return e.message}}", json.dumps(newer))
        check("rechaza partidas de una versión más nueva", "más nueva" in msg, msg)

        gone = dict(json.loads(raw), node=99999)
        moved = pg.evaluate("s=>{try{const g=unsnap(s);return [g.node,!!g.moved]}catch(e){return e.message}}", json.dumps(gone))
        check("sección quitada del libro: vuelve al comienzo con todo lo que llevaba",
              moved == [pg.evaluate("book.start"), True], str(moved))

        pg.evaluate("localStorage.setItem(bkey()+':save','{\"v\":2,\"book\":')")   # principal truncada
        pg.evaluate("window.alert=m=>{window.__alert=m};G=null;loadAuto()")
        check("principal dañada → carga la copia .bak",
              pg.evaluate("!!G&&G.node") == first and "copia anterior" in (pg.evaluate("$('#toast').textContent") or ""))
        check("sin errores de JavaScript", not errs, "; ".join(errs[:3]))
        pg.screenshot(path=str(ROOT / "dist" / "test_engine.png"))
        br.close()
    print(f"\n{len(fails)} pruebas fallidas." if fails else "\nTodo bien.")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
