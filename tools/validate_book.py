#!/usr/bin/env python3
"""MetaLibroEngine - validador del libro como grafo (formato del skill dialogue-systems).

Uso:
  python3 tools/validate_book.py cenizas            # un libro de books/
  python3 tools/validate_book.py --all              # todos los libros
  python3 tools/validate_book.py nuevas/x.txt --ruleset ashlands

Revisa, sin tocar ningún archivo:
  ERRORES (el script termina con código 1)
    - destinos que no existen
    - secciones sin salida ni final (callejón sin salida)
    - secciones inalcanzables desde el inicio
    - trampas: lugares desde los que ya no se llega a ningún final
    - requisitos imposibles: pista, objeto o hechizo que no se puede conseguir
      antes de llegar a la opción que lo pide
    - pistas usadas en {si:id|..}/{no:id|..} o en condiciones que nadie entrega
    - costes {pay:N} mayores que todo el oro que existe en el libro
  AVISOS
    - lugares sin camino de vuelta (regla 7 de CONTEXTO.md), salvo noReturn del ruleset
    - costes en secciones @repeat (se cobran otra vez al volver)
    - finales: lista con la ruta más corta desde §inicio
"""
import argparse, json, pathlib, re, sys
from collections import deque

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from metalibro_parse import parse_book, node_edges, norm  # noqa: E402


def has_like(inv, name):
    """Misma regla que `has` en template.html: coincidencia parcial normalizada."""
    return any(a in name or name in a for a in inv)


def load_ruleset(book, override=None):
    rid = override or book.get("ruleset")
    if not rid:
        return {}
    p = ROOT / "rulesets" / f"{rid}.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def providers(book, rules):
    """Qué entrega cada sección: pistas, objetos, hechizos, oro."""
    prov = {}
    for n in book["nodes"].values():
        p = {"clue": set(), "item": set(), "spell": set(), "take": set(), "gold": 0}
        for e in n["effects"]:
            t = e["type"]
            if t == "clue":
                p["clue"].add(e["id"])
            elif t == "item":
                p["item"].add(norm(e["item"]["name"]))
            elif t == "learn":
                p["spell"].add(norm(e["name"]))
            elif t == "take":
                p["take"].add(norm(e["name"]))
            elif t == "gold" and e["n"] > 0:
                p["gold"] += e["n"]
        if n.get("corpse"):
            p["gold"] += n["corpse"]["n"] * n["corpse"]["s"]
        cb = n.get("combat") or {}
        if cb.get("loot"):
            p["gold"] += cb["loot"]["n"] * cb["loot"]["s"]
        if n.get("station"):
            for r in rules.get("recipes", []):
                if r.get("station") == n["station"]:
                    p.setdefault("craft", []).append(r)
        prov[n["id"]] = p
    if "examinar" in (rules.get("modules") or []):   # lo que se encuentra examinando cuenta como obtenido en esa sección
        for n in book["nodes"].values():
            for sp in n.get("spots") or []:
                if sp.get("pista"):
                    prov[n["id"]]["clue"].add(norm(str(sp["pista"]).split(":")[0]))
                if sp.get("objeto"):
                    o = str(sp["objeto"]).strip()
                    prov[n["id"]]["item"].add(norm(o.split(" ", 1)[1] if " " in o else o))
                if isinstance(sp.get("oro"), int):
                    prov[n["id"]]["gold"] += sp["oro"]
    if "combinar" in (rules.get("modules") or []):   # aproximación: lo que se combina cuenta como obtenido donde está la receta
        for r in book.get("recipes") or []:
            if r["sec"] in prov and r["out"].get("name"):
                prov[r["sec"]]["item"].add(norm(r["out"]["name"]))
    return prov


def start_state(rules):
    s = {"clue": set(), "item": set(), "spell": set()}
    for it in rules.get("startItems", []):
        s["item"].add(norm(it["name"]))
    for sk in rules.get("skills", []):
        if sk.get("weapon"):
            s["item"].add(norm(sk["weapon"]))
    for b in rules.get("bonds", []):            # cada vínculo es una pista posible al inicio
        s["clue"].add("v_" + b["id"])
    mg = rules.get("magic") or {}
    for sp in mg.get("spells", []):
        if not sp.get("hidden"):
            s["spell"].add(norm(sp["name"]))
    return s


def graph(book):
    adj = {i: [] for i in book["nodes"]}
    for e in node_edges(book):
        if e["from"] in adj:
            adj[e["from"]].append(e["to"])
    return adj


def reach(adj, src, banned_edge=None):
    seen, st = set(), [src]
    while st:
        u = st.pop()
        if u in seen or u not in adj:
            continue
        seen.add(u)
        skipped = False
        for v in adj[u]:
            if banned_edge and not skipped and (u, v) == banned_edge:
                skipped = True          # quita solo esa opción, no otras que vayan al mismo destino
                continue
            st.append(v)
    return seen


def shortest(adj, src, dst):
    prev, q = {src: None}, deque([src])
    while q:
        u = q.popleft()
        if u == dst:
            path = []
            while u is not None:
                path.append(u)
                u = prev[u]
            return path[::-1]
        for v in adj.get(u, []):
            if v not in prev and v in adj:
                prev[v] = u
                q.append(v)
    return None


def legacy_state(book_stem, rules):
    """v5.5: al zarpar (función sequel del motor) el libro secuela (ruleset.sequel.book) recibe del anterior
    toda la mochila, los hechizos y las pistas v_/r_/m_, más la pista fin_<final> del final desde el que zarpó."""
    seq = rules.get("sequel") or {}
    if not seq or seq.get("book") != book_stem:
        return None
    s = {"clue": {f"fin_{f}" for f in seq.get("from", [])}, "item": set(), "spell": set()}
    for p in sorted((ROOT / "books").glob("*.txt")):
        if p.stem == book_stem:
            continue
        prev = parse_book(p.read_text(encoding="utf-8"))
        if all(f in prev["nodes"] for f in seq.get("from", [])):
            s["item"] |= start_state(rules)["item"]
            for pr in providers(prev, rules).values():
                s["clue"] |= {c for c in pr["clue"] if re.match(r"^(v_|r_|m_)", c)}
                s["item"] |= pr["item"] | {norm(r["out"]["name"]) for r in pr.get("craft", [])}
                s["spell"] |= pr["spell"]
    return s


def validate(book, rules, stem=None):
    err, warn, info = [], [], []
    nodes, start = book["nodes"], book["start"]
    ids = set(nodes)
    adj = graph(book)
    epi = rules.get("epilogue") or {}          # v5.5: tras ciertos finales el motor vuelve a una sección (función epilogue)
    for f in epi.get("from", []):
        if f in adj and epi.get("to") in nodes:
            adj[f].append(epi["to"])
    prov = providers(book, rules)
    st0 = start_state(rules)
    lg = legacy_state(stem, rules)
    if lg:
        for k in st0:
            st0[k] |= lg[k]
        info.append(f"secuela: hereda {len(lg['clue'])} pistas y {len(lg['item'])} objetos del libro anterior")

    for w in book["warnings"]:
        err.append(w)

    # 1. destinos y salidas
    for e in node_edges(book):
        if e["to"] not in ids:
            err.append(f"§{e['from']} ({e['kind']}) apunta a §{e['to']}, que no existe")
    for n in nodes.values():
        if not n["choices"] and not n["combat"] and not n["test"] and not n.get("lock") and not n.get("levers") and not n["end"]:
            err.append(f"§{n['id']} es un callejón sin salida: no tiene opciones ni @end")
        L = n.get("lock")
        if L:                                    # módulo opcional «cerraduras»
            if "cerraduras" not in (rules.get("modules") or []):
                warn.append(f"§{n['id']} tiene @lock pero el ruleset no enciende el módulo «cerraduras»: el motor lo ignora")
            if "win" not in L:
                err.append(f"§{n['id']}: @lock sin win=N (a dónde lleva abrir)")
            if ("pick" in L or "force" in L) and "lose" not in L:
                warn.append(f"§{n['id']}: @lock con ganzúa o forzar sin lose=N; al fallar se queda en la sección")
            if not n["choices"]:
                warn.append(f"§{n['id']}: @lock sin otra opción; si el jugador no puede abrir, queda atrapado")
            if "code" in L:                      # candado de combinación
                dg = re.sub(r"\D", "", str(L["code"]))
                if not 2 <= len(dg) <= 6:
                    err.append(f"§{n['id']}: code={L['code']} debe tener de 2 a 6 cifras")
                if "lose" not in L:
                    warn.append(f"§{n['id']}: @lock con code= sin lose=N; al acabar los intentos se queda en la sección")
                clues = {e["id"]: e.get("text", "") for m in nodes.values() for e in m["effects"] if e.get("type") == "clue"}
                if L.get("pista") and norm(str(L["pista"])) not in clues:
                    warn.append(f"§{n['id']}: pista={L['pista']} no aparece en ningún @clue del libro")
                if L.get("simbolos") != "runas" and dg:
                    pat = re.compile(r"(?<!\d)" + r"(?:\s*[-–·.,/]?\s*|\s+y\s+)".join(dg) + r"(?!\d)")
                    seen = any(m["id"] != n["id"] and pat.search(" ".join(m["text"]) + " " + " ".join(e.get("text", "") for e in m["effects"] if e.get("type") == "clue")) for m in nodes.values())
                    if not seen:
                        warn.append(f"§{n['id']}: el código {dg} no aparece en el texto de otra sección ni en una pista; el lector no podrá encontrarlo")
        if n["end"] and (n["choices"] or n["combat"] or n["test"]):
            warn.append(f"§{n['id']} tiene @end y además salidas: el final corta la partida antes")

    # 1a. combinar objetos (módulo opcional «combinar»)
    recs = book.get("recipes") or []
    if recs:
        if "combinar" not in (rules.get("modules") or []):
            warn.append(f"el libro tiene {len(recs)} @combine pero el ruleset no enciende el módulo «combinar»: el motor los ignora")
        its = [e["item"] for m in nodes.values() for e in m["effects"] if e.get("type") == "item"]
        names = {norm(i["name"]) for i in its} | {norm(x.get("name", x) if isinstance(x, dict) else x) for x in rules.get("startItems", [])}
        tags = {t for i in its for t in i.get("tags", [])}
        outs = {norm(r["out"]["name"]) for r in recs}
        stations = {norm(m["station"]) for m in nodes.values() if m.get("station")}
        clues = {e["id"] for m in nodes.values() for e in m["effects"] if e.get("type") == "clue"}
        tipos = {"pocion", "potion", "arma", "weapon", "armadura", "armor", "herramienta", "objeto", "special", "material", "ingrediente", "comida", "food", "llave", "key"}
        seen_mix = {}
        for r in recs:
            w0 = f"§{r['sec']} @combine {r['out'].get('name') or '?'}"
            if not r["out"].get("name"):
                err.append(f"§{r['sec']}: @combine sin resultado (falta «= tipo Objeto»)")
            elif norm(r["out"]["type"]) not in tipos:
                warn.append(f"{w0}: tipo «{r['out']['type']}» desconocido; se trata como herramienta")
            if not 2 <= len(r["ing"]) <= 4:
                err.append(f"{w0}: necesita de 2 a 4 ingredientes (tiene {len(r['ing'])})")
            for g in r["ing"]:
                if "tag" in g and g["tag"] not in tags:
                    warn.append(f"{w0}: ningún @item tiene la etiqueta #{g['tag']}")
                if "name" in g and norm(g["name"]) not in names | outs:
                    warn.append(f"{w0}: el ingrediente «{g['name']}» no aparece en ningún @item")
            if r.get("donde") and norm(str(r["donde"])) not in stations:
                warn.append(f"{w0}: donde={r['donde']} pero ninguna sección tiene @station {r['donde']}")
            if r.get("pista") and norm(str(r["pista"])) not in clues:
                warn.append(f"{w0}: pista={r['pista']} no aparece en ningún @clue; la receta solo se descubre probando")
            ingn = {norm(g["name"]) for g in r["ing"] if "name" in g}
            for c in [x for x in str(r.get("conserva", "")).split(",") if x.strip()]:
                if norm(c) not in ingn:
                    warn.append(f"{w0}: conserva={c.strip()} no está entre los ingredientes")
            if str(r.get("separar", "")).lower().startswith("s") and any("tag" in g for g in r["ing"]):
                warn.append(f"{w0}: separar=si con ingredientes por tipo (#…); no se sabe qué devolver")
            key = tuple(sorted((("#" + g["tag"]) if "tag" in g else norm(g["name"])) for g in r["ing"]))
            if key in seen_mix:
                warn.append(f"{w0}: los mismos ingredientes que la receta de §{seen_mix[key]}; solo se usa la primera")
            seen_mix.setdefault(key, r["sec"])

    # 1a''. palancas e interruptores (módulo opcional «palancas»)
    allclues_lv = {e["id"] for m in nodes.values() for e in m["effects"] if e.get("type") == "clue"} | {norm(str(sp["pista"]).split(":")[0]) for m in nodes.values() for sp in m.get("spots") or [] if sp.get("pista")}
    nlev = 0
    for n in nodes.values():
        LV, LL = n.get("levers"), n.get("leverList") or []
        if LL and not LV:
            err.append(f"§{n['id']}: tiene @lever sin @levers (falta el mecanismo con code= y win=)")
        if not LV:
            continue
        nlev += 1
        w0 = f"§{n['id']} @levers {LV['name']}"
        code = [x.strip() for x in str(LV.get("code", "")).split(",") if x.strip()]
        if not code:
            err.append(f"{w0}: sin code= (por ejemplo code=arriba,abajo,arriba)")
        bad = [x for x in code if norm(x) not in ("arriba", "abajo", "a", "1", "0", "up", "down", "alta", "baja", "si", "no")]
        if bad:
            err.append(f"{w0}: code= solo admite arriba o abajo (no {', '.join(bad)})")
        if LL and len(LL) != len(code):
            err.append(f"{w0}: hay {len(LL)} @lever y code= tiene {len(code)} posiciones")
        if len(code) > 6:
            warn.append(f"{w0}: {len(code)} palancas; en el teléfono conviene 6 o menos")
        if "win" not in LV:
            err.append(f"{w0}: sin win=N (a dónde lleva abrir)")
        elif LV["win"] not in ids:
            err.append(f"{w0}: win={LV['win']} no existe")
        if "lose" in LV and LV["lose"] not in ids:
            err.append(f"{w0}: lose={LV['lose']} no existe")
        if "lose" not in LV:
            warn.append(f"{w0}: sin lose=N; al acabar los intentos se queda en la sección (que tenga otra salida)")
        for k in ("intentos", "trampa"):
            if k in LV and not isinstance(LV[k], int):
                err.append(f"{w0}: {k}= debe ser un número")
        for k in ("pista", "aviso"):
            if LV.get(k) and norm(str(LV[k])) not in allclues_lv:
                warn.append(f"{w0}: {k}={LV[k]} no aparece en ningún @clue ni pista de @spot")
        if not n["choices"]:
            warn.append(f"{w0}: la sección no tiene otra opción; si el jugador no da con la combinación queda atrapado hasta gastar los intentos")
        for L in LL:
            if L.get("en") and not re.match(r"^\s*\d+(\.\d+)?\s*,\s*\d+(\.\d+)?\s*$", str(L["en"])):
                err.append(f"{w0}: @lever {L['name']} en={L['en']} debe ser X,Y en porcentaje")
            elif L.get("en") and any(not 0 <= float(v) <= 100 for v in str(L["en"]).split(",")):
                err.append(f"{w0}: @lever {L['name']} en={L['en']} fuera de 0 a 100")
            if L.get("dura"):
                m = re.match(r"^(\S+)\s+(\d+)$", str(L["dura"]).strip())
                if not m:
                    err.append(f"{w0}: @lever {L['name']} dura={L['dura']} debe ser «atributo N» (por ejemplo fuerza 9)")
                elif norm(m.group(1)) not in {norm(s0["id"]) for s0 in rules.get("stats", [])} | {norm(s0.get("name", "")) for s0 in rules.get("stats", [])}:
                    warn.append(f"{w0}: @lever {L['name']}: el atributo «{m.group(1)}» no existe en el ruleset")
            if L.get("inicio") and norm(str(L["inicio"])) not in ("arriba", "abajo"):
                err.append(f"{w0}: @lever {L['name']} inicio= debe ser arriba o abajo")
        if n.get("scene"):
            sc = ROOT / "assets" / "scenes"
            if not any((sc / (n["scene"] + e)).exists() for e in (".webp", ".png", ".jpg", ".jpeg")) and not n.get("spots"):
                warn.append(f"§{n['id']}: @scene {n['scene']} no está en assets/scenes/ (las palancas irán sobre un muro dibujado)")
    if nlev and "palancas" not in (rules.get("modules") or []):
        warn.append(f"el libro tiene {nlev} @levers pero el ruleset no enciende el módulo «palancas»: el motor los ignora")

    # 1a'. examinar la escena (módulo opcional «examinar»)
    allclues = {e["id"] for m in nodes.values() for e in m["effects"] if e.get("type") == "clue"} | {norm(str(sp["pista"]).split(":")[0]) for m in nodes.values() for sp in m.get("spots") or [] if sp.get("pista")}
    allitems = {norm(e["item"]["name"]) for m in nodes.values() for e in m["effects"] if e.get("type") == "item"} | {norm(x.get("name", x) if isinstance(x, dict) else x) for x in rules.get("startItems", [])} | {norm(str(sp["objeto"]).strip().split(" ", 1)[-1]) for m in nodes.values() for sp in m.get("spots") or [] if sp.get("objeto")}
    stats_ok = {norm(s0["id"]) for s0 in rules.get("stats", [])} | {norm(s0.get("name", "")) for s0 in rules.get("stats", [])}
    nspots = 0
    for n in nodes.values():
        sps = n.get("spots") or []
        nspots += len(sps)
        if len(sps) > 6:
            warn.append(f"§{n['id']}: {len(sps)} puntos @spot; en el teléfono conviene 6 o menos")
        names = [norm(sp["name"]) for sp in sps]
        for sp in sps:
            w0 = f"§{n['id']} @spot {sp['name']}"
            if not sp.get("texto"):
                err.append(f"{w0}: sin texto= (lo que lee el jugador al examinar)")
            if names.count(norm(sp["name"])) > 1:
                warn.append(f"{w0}: nombre repetido en la sección")
            if sp.get("ir") is not None and sp["ir"] not in ids:
                err.append(f"{w0}: ir={sp['ir']} no existe")
            for k in ("oculto", "aviso"):
                if sp.get(k) and norm(str(sp[k])) not in allclues:
                    warn.append(f"{w0}: {k}={sp[k]} no aparece en ningún @clue ni pista de @spot")
            if sp.get("pista") and ":" not in str(sp["pista"]):
                warn.append(f"{w0}: pista={sp['pista']} sin texto; usa pista=c_id:Texto de la pista")
            if sp.get("requiere") and norm(str(sp["requiere"])) not in allitems:
                warn.append(f"{w0}: requiere={sp['requiere']} pero ningún @item lo da")
            if sp.get("prueba"):
                m = re.match(r"^(\S+)\s+(\d+)$", str(sp["prueba"]).strip())
                if not m:
                    err.append(f"{w0}: prueba={sp['prueba']} debe ser «atributo N» (por ejemplo destreza 8)")
                elif norm(m.group(1)) not in stats_ok:
                    warn.append(f"{w0}: el atributo «{m.group(1)}» no existe en el ruleset")
            if sp.get("trampa") is not None and not isinstance(sp.get("trampa"), int):
                err.append(f"{w0}: trampa= debe ser un número")
        if sps and n.get("scene"):
            sc = ROOT / "assets" / "scenes"
            if not any((sc / (n["scene"] + e)).exists() for e in (".webp", ".png", ".jpg", ".jpeg")):
                warn.append(f"§{n['id']}: @scene {n['scene']} no está en assets/scenes/ (la lupa usará figuras)")
            for sp in sps:
                if sp.get("en") is None:
                    if sp.get("prueba"):
                        warn.append(f"§{n['id']} @spot {sp['name']}: sin en=X,Y; el brillo caerá en un lugar al azar del dibujo")
                elif not re.fullmatch(r"\s*\d+(\.\d+)?\s*,\s*\d+(\.\d+)?\s*", str(sp["en"])) or any(float(v) > 100 for v in str(sp["en"]).split(",")):
                    err.append(f"§{n['id']} @spot {sp['name']}: en={sp['en']} debe ser X,Y en % del dibujo (0 a 100)")
        elif any(sp.get("prueba") for sp in sps):
            warn.append(f"§{n['id']}: tiene @spot con prueba pero no @scene; en Pulso la lupa usará figuras simples")
    if nspots and "examinar" not in (rules.get("modules") or []):
        warn.append(f"el libro tiene {nspots} @spot pero el ruleset no enciende el módulo «examinar»: el motor los ignora")

    # 1b. restos de formato de los borradores (markdown, separadores, notas)
    for n in nodes.values():
        for line in n["text"]:
            if re.match(r"^(={3,}|-{3,}|#|```|\||[-*] |\d+\. [A-ZÁÉÍÓÚ]{3,})", line.strip()):
                err.append(f"§{n['id']}: línea con restos de formato del borrador: «{line.strip()[:60]}»")

    # 2. alcanzables y trampas
    seen = reach(adj, start)
    for i in sorted(ids - seen):
        err.append(f"§{i} es inalcanzable desde §{start}")
    ends = {i for i, n in nodes.items() if n["end"]}
    rev = {i: [] for i in ids}
    for u, vs in adj.items():
        for v in vs:
            if v in rev:
                rev[v].append(u)
    can_end = set()
    st = list(ends)
    while st:
        u = st.pop()
        if u in can_end:
            continue
        can_end.add(u)
        st += rev.get(u, [])
    for i in sorted(seen - can_end):
        err.append(f"§{i} es una trampa: desde ahí no se llega a ningún final")

    # 3. pistas usadas vs entregadas
    given_clues = set(st0["clue"]) | {c for p in prov.values() for c in p["clue"]}
    given_items = set(st0["item"]) | {c for p in prov.values() for c in p["item"]}
    for p in prov.values():
        for r in p.get("craft", []):
            given_items.add(norm(r["out"]["name"]))
    given_spells = set(st0["spell"]) | {c for p in prov.values() for c in p["spell"]}
    for n in nodes.values():
        for t in n["text"]:
            for k, cid in re.findall(r"\{(si|no):([\w]+)\|", t):
                if cid not in given_clues:
                    err.append(f"§{n['id']}: {{{k}:{cid}|…}} usa una pista que nadie entrega")

    # 4. requisitos de cada opción: ¿se puede conseguir antes?
    def ok_from(src_ids, kind, name):
        for pid in src_ids:
            p = prov[pid]
            if kind == "clue" and name in p["clue"]:
                return True
            if kind == "item" and has_like(p["item"], name):
                return True
            if kind == "item" and any(has_like({norm(r["out"]["name"])}, name) for r in p.get("craft", [])):
                return True
            if kind == "spell" and has_like(p["spell"], name):
                return True
        return False

    for n in nodes.values():
        for c in n["choices"]:
            for r in c["req"]:
                if r["not"]:
                    continue
                kind = "clue" if r.get("clue") else "spell" if r.get("spell") else "item"
                name = r["item"]
                pool = {"clue": given_clues, "item": given_items, "spell": given_spells}[kind]
                at_start = (name in st0["clue"]) if kind == "clue" else has_like(st0[kind], name)
                if not at_start and not (name in pool if kind == "clue" else has_like(pool, name)):
                    err.append(f"§{n['id']} → §{c['to']}: pide {kind} «{r['raw']}», que no existe en el libro")
                    continue
                if at_start:
                    continue
                before = reach(adj, start, banned_edge=(n["id"], c["to"]))
                anc = {u for u in before if n["id"] in reach(adj, u, banned_edge=(n["id"], c["to"]))}
                if not ok_from(anc, kind, name):
                    err.append(f"§{n['id']} → §{c['to']}: «{r['raw']}» solo se consigue después de esta opción")

    # 5. oro
    gold_total = rules.get("startGold", 0) + sum(p["gold"] for i, p in prov.items() if i in seen)
    for n in nodes.values():
        for c in n["choices"]:
            if c["pay"] > gold_total:
                err.append(f"§{n['id']} → §{c['to']}: cuesta {c['pay']} monedas y en todo el libro hay como mucho {gold_total}")
        if n["repeat"]:
            for e in n["effects"]:
                if (e["type"] in ("gold", "hp") and e["n"] < 0) or e["type"] == "take":
                    warn.append(f"§{n['id']} es @repeat y cobra {e['type']} {e.get('n', e.get('name'))} en cada visita")

    # 6. lugares sin vuelta (regla 7)
    no_ret = set(rules.get("noReturn", []))
    if lg:                                   # la secuela es un viaje por mar: sin vuelta por diseño
        no_ret.add(start)
    after_nr = set().union(*[reach(adj, x) for x in no_ret]) if no_ret else set()
    one_way = []
    for u in sorted(seen):
        if u in ends or u in after_nr:
            continue
        for v in adj[u]:
            if v in ends or v not in ids or nodes[v].get("combat") or nodes[u].get("combat") or nodes[u].get("test") or nodes[u].get("lock") or nodes[u].get("levers"):
                continue
            if nodes[u]["place"] == nodes[v]["place"]:
                continue
            if u not in reach(adj, v):
                one_way.append((u, v))
    for u, v in one_way:
        warn.append(f"§{u} → §{v} ({nodes[v]['place']}): no hay camino de vuelta y no está marcado en noReturn")

    # 7. finales
    for e in sorted(ends):
        path = shortest(adj, start, e)
        gated = []
        if path:
            for a, b in zip(path, path[1:]):
                for c in nodes[a]["choices"]:
                    if c["to"] == b and c["req"]:
                        gated.append(("no " if c["req"][0]["not"] else "") + c["req"][0]["raw"])
        info.append(f"final §{e} ({nodes[e]['end']}): {'sin ruta' if not path else len(path) - 1} pasos"
                    + (f", ruta {'→'.join(map(str, path))}" if path else "")
                    + (f", requiere {', '.join(gated)}" if gated else ""))
    return err, warn, info


def run(path, rules_id=None, quiet=False):
    text = pathlib.Path(path).read_text(encoding="utf-8")
    book = parse_book(text)
    rules = load_ruleset(book, rules_id)
    err, warn, info = validate(book, rules, pathlib.Path(path).stem)
    print(f"\n=== {pathlib.Path(path).name}: {len(book['nodes'])} secciones, ruleset {rules.get('id', '—')}")
    for x in err:
        print("  ✗", x)
    for x in warn:
        print("  ⚠", x)
    if not quiet:
        for x in info:
            print("  ·", x)
    print(f"  → {len(err)} errores, {len(warn)} avisos")
    return len(err)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("book", nargs="?")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--ruleset")
    ap.add_argument("-q", "--quiet", action="store_true")
    a = ap.parse_args()
    paths = sorted((ROOT / "books").glob("*.txt")) if a.all else []
    if a.book:
        p = pathlib.Path(a.book)
        paths.append(p if p.exists() else ROOT / "books" / f"{a.book}.txt")
    if not paths:
        ap.error("indica un libro o --all")
    total = sum(run(p, a.ruleset, a.quiet) for p in paths)
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
