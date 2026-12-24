#!/usr/bin/env python3
"""MetaLibroEngine - Capa 1: parser de librojuegos a grafo JSON.

Uso: python metalibro_parse.py libro.txt [-o grafo.json]

Formato de entrada (texto plano):
  # Título
  § 12                       -> inicio de sección
  @place Nombre              -> lugar (agrupa secciones en el mapa)
  @item weapon Hacha | hacha | 4 / @item armor Cota | 1 / @item key X / @item food X
  @hp +4 | @gold -2 | @repeat
  @combat Nombre | habilidad | vida | daño | win=N | lose=N | flee=N
  @test destreza 11 win=N lose=M
  @clue id | texto           -> pista o misión (misiones: id q_nombre; al cumplirla q_nombre_ok)
  @take Objeto               -> quita un objeto de la mochila al entrar a la sección
  @lock Nombre | key=Llave | pick=8 | force=10 | trap=3 | win=N | lose=M
  @lock Nombre | code=714 | intentos=3 | pista=c_id | simbolos=runas | ayuda=1 | win=N | lose=M  (candado de combinación)
  @scene archivo  (ilustración de la sección, assets/scenes/archivo.webp)
  @levers Nombre | code=arriba,abajo | intentos=3 | pista=c_id | win=N | lose=M | trampa=N | aviso=c_id  (módulo «palancas»)
  @lever Nombre | en=X,Y | inicio=arriba | dura=fuerza 9
  Acertijos (cada uno con su módulo; comunes: intentos= win= lose= trampa= aviso= pista= da=):
  @sequence Nombre | orden=A, B, C            (módulo «secuencia»)
  @cipher Nombre | texto= | tipo=cesar 3|espejo | clave=c_id | prueba=atributo N   (módulo «descifrar»)
  @treasure Nombre | tam=6 | inicio=X,Y | meta=X,Y | marcas=X,Y:Roca;...   (módulo «mapa_tesoro»)
  @countdown Nombre | turnos=4 | lose=N | texto=   ·   @countdown fin   (módulo «contrarreloj»)
  @hint Texto | costo=N                        (módulo «pistas»)
  @trial Nombre  +  @claim Afirmación | prueba=c_id u Objeto   (módulo «juicio»)
  @deduce Nombre | frase=[a] ... [b] | a=X | b=Y  +  @option a | opciones=X, Z   (módulo «deduccion»)
  @disarm Nombre | prueba=destreza 8 | pasos=3   (módulo «trampas»)
  @craft Nombre | tipo=forja|pesca | golpes=5 | prueba=fuerza 7 | mejor=   (módulo «oficio»)
  @dice Nombre | rival= | apuesta=5            (módulo «dados»)
  @spot Nombre | texto= | pista=c_id:Texto | objeto=tipo Nombre | oro=N | ir=N | requiere=Obj | oculto=c_id | prueba=atributo N | falla= | trampa=N | aviso=c_id  (módulo «examinar»)
  @combine A + B (+ C, D) = tipo Objeto | usos= | deja= | conserva= | donde= | fallo= | pista= | separar=si  (módulo «combinar»)
  @item material Salvia #hierba  (etiquetas de tipo para @combine)
                             -> cerradura (módulo opcional: el ruleset debe tener "modules": ["cerraduras"])
  @learn Hechizo             -> el protagonista aprende un hechizo (puede ser oculto en el ruleset)
  @npc Nombre                -> personaje en la sección (retrato por nombre)
  @corpse 1d6                -> cadáver saqueable (tirada de oro; con 1 en 1d6 es trampa)
  @combat ... | loot=1d6     -> botín tras ganar (opcional al registrar el cadáver)
  "Si sabes la pista id, ...ve al N."  -> opción condicionada por una pista
  @end win|dead
  @ruleset id                -> (antes de la primera sección) ruleset que usa el libro
  @fondos carpeta            -> (antes de la primera sección) fondos de las mecánicas en assets/fondos/carpeta/
  @lugar Nombre | en=X,Y | icono=🗼 | dentro=Otro | mapa=Nombre | pista=id -> (dentro= + en= : mapa propio de «Otro»; mapa= su título) (antes de la primera sección) lugar del mapa estilo Sorcery!
  Texto narrativo libre.
  "Si tienes la llave de bronce, abre la puerta, ve al 12."   -> opción condicional
  "Ofrece monedas {pay:10}, ve al 6."                          -> opción con coste
"""
import argparse, json, re, sys, unicodedata

GOTO = re.compile(r",?\s*\b(?:ve|pasa|vuelve|regresa)\s+(?:al|a)\s+(?:la\s+sección\s+)?(\d+)\s*\.?", re.I)
COND = re.compile(r"^Si\s+(no\s+)?(tienes|conoces|sabes)\s+(?:el\s+hechizo\s+|la\s+pista\s+|el\s+|la\s+|los\s+|las\s+|un\s+|una\s+)?([^,]+),\s*", re.I)
COND_T = re.compile(r"^Si\s+(no\s+)?es\s+de\s+(noche|d[ií]a|ma[ñn]ana|tarde),\s*", re.I)          # etapa 1: según la hora
COND_A = re.compile(r"^Si\s+([A-ZÁÉÍÓÚÑ][a-záéíóúñ]+)\s+(no\s+)?(te sigue|te escucha|te tolera|desconf[ií]a de ti),\s*")  # afinidad
AFF_LV = {"te sigue": 3, "te escucha": 2, "te tolera": 1, "desconfia de ti": 0}


def norm(s):
    s = unicodedata.normalize("NFD", str(s).lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", s).strip()


def ev_of(s):
    E = {}
    for x in re.split(r"[|\s]+", str(s)):
        i = x.find("=")
        if i > 0:
            k, v = norm(x[:i]), x[i + 1:].strip()
            E[k] = int(v) if re.fullmatch(r"\d+", v) else norm(v)
    return E


def kv(s):
    o = {k: int(v) for k, v in re.findall(r"\b(win|lose|flee)=(\d+)", s)}
    lm = re.search(r"\bloot=(\d+)d(\d+)", s, re.I)
    if lm:
        o["loot"] = {"n": int(lm.group(1)), "s": int(lm.group(2))}
    am = re.search(r"\badv=([^|]+)", s, re.I)   # v5.5: pista u objeto que da ventaja
    if am:
        o["adv"] = norm(am.group(1))
    return o


def parse_directive(n, d, book):
    sp = d.find(" ")
    cmd = (d if sp < 0 else d[:sp]).lower()
    rest = "" if sp < 0 else d[sp + 1:].strip()
    if cmd == "place":
        n["place"] = rest
    elif cmd == "nota":                          # nota de trabajo del editor: el juego la ignora
        pass
    elif cmd == "terrain":
        n["terrain"] = rest.lower()
    elif cmd == "repeat":
        n["repeat"] = True
    elif cmd in ("hp", "gold"):
        n["effects"].append({"type": cmd, "n": int(rest)})
    elif cmd == "item":
        parts = [x.strip() for x in rest.split("|")]
        head, ps = parts[0], parts[1:]
        i = head.find(" ")
        typ, name = head[:i], head[i + 1:].strip()
        tg = re.findall(r"#[^\W]+", name)                # etiquetas de tipo: @item material Salvia #hierba
        if tg:
            name = re.sub(r"\s*#[^\W]+", "", name).strip()
        it = {"type": typ, "name": name}
        if tg:
            it["tags"] = [norm(t[1:]) for t in tg]
        if typ == "weapon":
            it.update(skill=norm(ps[0] if ps else ""), dmg=int(ps[1]) if len(ps) > 1 and ps[1] != "" else 2, atk=0)
        if typ == "special":
            it["desc"] = ps[0] if ps else ""
        if typ == "potion":
            it["cure"] = (ps[0] if ps else "").lower()
            it["heal"] = int(ps[1]) if len(ps) > 1 and ps[1] else 0
        if typ == "armor":
            it["def"] = int(ps[0]) if ps and ps[0] != "" else 1
        n["effects"].append({"type": "item", "item": it})
    elif cmd == "combat":
        p = [x.strip() for x in rest.split("|")]
        n["combat"] = {"name": p[0], "skill": int(p[1]), "hp": int(p[2]), "dmg": int(p[3]) if len(p) > 3 and re.fullmatch(r"\d+", p[3]) else 0, **kv(rest)}
    elif cmd == "test":
        m = re.match(r"^(\S+)\s+(\d+)", rest)
        n["test"] = {"stat": norm(m.group(1)), "target": int(m.group(2)), **kv(rest)}
    elif cmd == "eat":
        n["effects"].append({"type": "eat"})
    elif cmd == "hazard":
        p = [x.strip() for x in rest.split("|")]
        m = re.match(r"^(\S+)\s+(\d+)", p[0])
        if not m:
            book["warnings"].append(f"@hazard mal formado en §{n['id']}")
            return
        h = {"type": "hazard", "stat": norm(m.group(1)), "target": int(m.group(2)), "dmg": 1}
        for sgm in p[1:]:
            i = sgm.find("=")
            if i > 0:
                h[sgm[:i].strip()] = sgm[i + 1:].strip()
        try:
            h["dmg"] = int(h["dmg"])
        except (ValueError, TypeError):
            h["dmg"] = 0
        h["poison"] = h.get("poison") == "1"
        n["effects"].append(h)
    elif cmd == "safe":
        n["safe"] = True
    elif cmd == "lock":                          # módulo opcional «cerraduras»
        p = [x.strip() for x in rest.split("|")]
        L = {"name": p[0] or "Cerradura"}
        for sgm in p[1:]:
            i = sgm.find("=")
            if i > 0:
                k, v = sgm[:i].strip(), sgm[i + 1:].strip()
                L[k] = int(v) if k != "code" and re.fullmatch(r"\d+", v) else v  # code= queda como texto (ceros a la izquierda)
        n["lock"] = L
    elif cmd in ("levers", "lever"):             # módulo opcional «palancas»
        p = [x.strip() for x in rest.split("|")]
        lv = {"name": p[0]}
        for sgm in p[1:]:
            i = sgm.find("=")
            if i > 0:
                k, v = norm(sgm[:i]), sgm[i + 1:].strip()
                lv[k] = int(v) if re.fullmatch(r"\d+", v) else v
        if cmd == "levers":
            n["levers"] = lv
        else:
            n.setdefault("leverList", []).append(lv)
    elif cmd in ("sequence", "cipher", "treasure", "countdown", "trial", "deduce", "disarm", "craft", "dice", "claim", "option", "hint"):  # acertijos opcionales
        p = [x.strip() for x in rest.split("|")]
        pz = {"name": p[0]}
        for sgm in p[1:]:
            i = sgm.find("=")
            if i > 0:
                k, v = norm(sgm[:i]), sgm[i + 1:].strip()
                pz[k] = int(v) if re.fullmatch(r"\d+", v) else v
        if cmd == "claim":
            n.setdefault("claims", []).append(pz)
        elif cmd == "option":
            n.setdefault("options", []).append(pz)
        elif cmd == "hint":
            n.setdefault("hints", []).append(pz)
        else:
            n[cmd] = pz
    elif cmd == "spot":                          # módulo opcional «examinar»
        p = [x.strip() for x in rest.split("|")]
        sp = {"name": p[0]}
        for sgm in p[1:]:
            i = sgm.find("=")
            if i > 0:
                k, v = norm(sgm[:i]), sgm[i + 1:].strip()
                sp[k] = int(v) if re.fullmatch(r"\d+", v) else v
        n.setdefault("spots", []).append(sp)
    elif cmd == "combine":                       # módulo opcional «combinar»
        p = [x.strip() for x in rest.split("|")]
        eq = p[0].find("=")
        if eq < 0:
            book["warnings"].append(f"@combine sin «=» en §{n['id']}")
            return
        ing = [x.strip() for x in re.split(r"[+,]", re.sub(r"[()]", " ", p[0][:eq]))]
        ing = [{"tag": norm(x[1:])} if x.startswith("#") else {"name": x} for x in ing if x]
        rh = p[0][eq + 1:].strip()
        j = rh.find(" ")
        rc = {"sec": n["id"], "ing": ing, "out": {"type": rh if j < 0 else rh[:j], "name": "" if j < 0 else rh[j + 1:].strip()}}
        for sgm in p[1:]:
            i = sgm.find("=")
            if i > 0:
                k, v = norm(sgm[:i]), sgm[i + 1:].strip()
                rc[k] = int(v) if re.fullmatch(r"\d+", v) else v
        book["recipes"].append(rc)
    elif cmd == "mood":                          # v5.5: emoción para la música
        n["mood"] = rest.strip().lower()
    elif cmd == "zona":                          # etapa 1: zona de la isla (cruzarla gasta un tramo del día)
        n["zone"] = norm(rest)
    elif cmd == "tiempo":
        m = re.match(r"^([+-]?\d+)", rest)
        n["effects"].append({"type": "tiempo", "n": int(m.group(1))} if m else {"type": "tiempo", "to": norm(rest)})
    elif cmd == "evento":
        n.setdefault("events", []).append(ev_of(rest))
    elif cmd == "afinidad":
        m = re.match(r"^(.+?)\s+([+-]\d+)\s*$", rest)
        if m:
            n["effects"].append({"type": "afin", "who": norm(m.group(1)), "n": int(m.group(2))})
        else:
            book["warnings"].append(f"@afinidad mal formado en §{n['id']}")
    elif cmd == "rasgo":
        m = re.match(r"^(\S+)\s+([+-]\d+)\s*$", rest)
        if m:
            n["effects"].append({"type": "rasgo", "stat": norm(m.group(1)), "n": int(m.group(2))})
        else:
            book["warnings"].append(f"@rasgo mal formado en §{n['id']}")
    elif cmd == "station":
        n["station"] = rest.lower()
    elif cmd == "clue":
        i = rest.find("|")
        n["effects"].append({"type": "clue", "id": norm(rest if i < 0 else rest[:i]), "text": "" if i < 0 else rest[i + 1:].strip()})
    elif cmd == "take":
        n["effects"].append({"type": "take", "name": rest})
    elif cmd == "npc":
        n["npc"] = rest
    elif cmd == "scene":                         # ilustración de la sección (la usa la lupa de «examinar»)
        n["scene"] = rest.strip()
    elif cmd == "learn":
        m = re.match(r"^elige\s+(\d+)", rest, re.I)
        n["effects"].append({"type": "pick", "n": int(m.group(1))} if m else {"type": "learn", "name": rest})
    elif cmd == "decide":                        # sección invisible: toma la primera opción posible
        n["auto"] = True
    elif cmd == "cuenta":
        m = re.match(r"^(\S+)\s+([+-]\d+)\s*$", rest)
        if m:
            n["effects"].append({"type": "cuenta", "id": norm(m.group(1)), "n": int(m.group(2))})
        else:
            book["warnings"].append(f"@cuenta mal formado en §{n['id']}")
    elif cmd == "vidamax":
        n["effects"].append({"type": "maxhp", "n": int(rest)})
    elif cmd == "corpse":
        m = re.search(r"(\d+)d(\d+)", rest, re.I)
        n["corpse"] = {"n": int(m.group(1)) if m else 1, "s": int(m.group(2)) if m else 6}
    elif cmd == "end":
        n["end"] = "win" if rest.lower().startswith("win") else "dead"
    else:
        book["warnings"].append(f"Directiva desconocida en §{n['id']}: @{cmd}")


def parse_book(text):
    book = {"title": "Sin título", "start": None, "ruleset": None, "nodes": {}, "warnings": [], "recipes": []}
    cur = None
    for raw in text.replace("\r", "").split("\n"):
        line = raw.strip()
        m = re.match(r"^#\s+(.+)$", line)
        if m and cur is None:
            book["title"] = m.group(1)
            continue
        m = re.match(r"^§\s*(\d+)\s*$", line)
        if m:
            cur = {"id": int(m.group(1)), "place": "", "text": [], "choices": [], "effects": [],
                   "repeat": False, "combat": None, "test": None, "lock": None, "end": None}
            if cur["id"] in book["nodes"]:
                book["warnings"].append(f"Sección duplicada {cur['id']}")
            book["nodes"][cur["id"]] = cur
            if book["start"] is None:
                book["start"] = cur["id"]
            continue
        m = re.match(r"^@ruleset\s+(\S+)", line, re.I)
        if cur is None and m:
            book["ruleset"] = m.group(1)
            continue
        m = re.match(r"^@fondos\s+(\S+)", line, re.I)
        if cur is None and m:
            book["fondos"] = m.group(1)
            continue
        m = re.match(r"^@lugar\s+(.+)$", line, re.I)
        if cur is None and m:
            parts = [x.strip() for x in m.group(1).split("|")]
            L = {"name": parts[0]}
            for kv in parts[1:]:
                q = re.match(r"^(\w+)\s*=\s*(.+)$", kv)
                if not q:
                    continue
                k, v = norm(q.group(1)), q.group(2).strip()
                if k == "en":
                    try:
                        c = [float(x) for x in v.split(",")]
                        if len(c) == 2:
                            L["x"], L["y"] = (int(c[0]) if c[0].is_integer() else c[0]), (int(c[1]) if c[1].is_integer() else c[1])
                    except ValueError:
                        pass
                elif k == "icono":
                    L["icon"] = v
                elif k == "dentro":
                    L["inside"] = v
                elif k == "mapa":
                    L["map"] = v
                elif k == "pista":
                    L["clue"] = norm(v)
            book.setdefault("lugares", {})[norm(L["name"])] = L
            continue
        m = re.match(r"^@reloj\s+(.+)$", line, re.I)
        if cur is None and m:
            book["clock"] = ev_of(m.group(1))
            continue
        m = re.match(r"^@evento\s+(.+)$", line, re.I)
        if cur is None and m:
            book.setdefault("events", []).append(ev_of(m.group(1)))
            continue
        if cur is None or line == "":
            continue
        if line[0] == "@":
            parse_directive(cur, line[1:].strip(), book)
            continue
        g = GOTO.search(line)
        if g:
            label = GOTO.sub("", line, count=1).strip()
            pay = 0
            pm = re.search(r"\{pay:(\d+)\}", label, re.I)
            if pm:
                pay = int(pm.group(1))
                label = re.sub(r"\s+", " ", label.replace(pm.group(0), "")).strip()
            req = []
            cm, tm, am = COND.match(label), COND_T.match(label), COND_A.match(label)
            if tm:
                req.append({"time": norm(tm.group(2)), "raw": "de " + tm.group(2).lower(), "not": bool(tm.group(1))})
                label = label[tm.end():]
            elif am:
                req.append({"aff": norm(am.group(1)), "lvl": AFF_LV[norm(am.group(3))], "raw": am.group(1) + " " + am.group(3), "not": bool(am.group(2))})
                label = label[am.end():]
            elif cm:
                r = {"item": norm(cm.group(3)), "raw": cm.group(3).strip(), "not": bool(cm.group(1))}
                kw = cm.group(2).lower()
                if kw == "conoces":
                    r["spell"] = True
                if kw == "sabes":
                    r["clue"] = True
                sm = kw == "tienes" and re.fullmatch(r"([a-z]+)\s+(\d+)", r["item"])
                if sm:
                    r["stat"], r["min"] = sm.group(1), int(sm.group(2))
                req.append(r)
                label = label[cm.end():]
            label = re.sub(r"[\s,.;]+$", "", label)
            label = label[:1].upper() + label[1:]
            label = label or "Continuar"
            cur["choices"].append({"to": int(g.group(1)), "label": label, "pay": pay, "req": req})
            continue
        cur["text"].append(line)
    return book


PZKEYS = ("sequence", "cipher", "treasure", "trial", "deduce", "disarm", "craft", "dice")


def node_edges(book):
    E = []
    for n in book["nodes"].values():
        for c in n["choices"]:
            E.append({"from": n["id"], "to": c["to"], "kind": "choice"})
        for key in ("combat", "test", "lock", "levers", "sequence", "cipher", "treasure", "countdown", "trial", "deduce", "disarm", "craft", "dice"):
            blk = n.get(key)
            if blk:
                for k in ("win", "lose", "flee"):
                    if k in blk:
                        E.append({"from": n["id"], "to": blk[k], "kind": k})
        for ev in n.get("events", []):
            if ev.get("ir") is not None:
                E.append({"from": n["id"], "to": ev["ir"], "kind": "evento"})
    for ev in book.get("events", []):
        if ev.get("ir") is not None and book.get("start") is not None:
            E.append({"from": book["start"], "to": ev["ir"], "kind": "evento"})
    return E


def validate(book):
    w = list(book["warnings"])
    ids = set(book["nodes"])
    E = node_edges(book)
    for e in E:
        if e["to"] not in ids:
            w.append(f"§{e['from']} apunta a la sección inexistente §{e['to']}")
    seen, stack = set(), [book["start"]]
    while stack:
        u = stack.pop()
        if u in seen or u not in ids:
            continue
        seen.add(u)
        stack += [e["to"] for e in E if e["from"] == u]
    for i in sorted(ids - seen):
        w.append(f"§{i} es inalcanzable desde el inicio")
    for n in book["nodes"].values():
        if not n["choices"] and not n["combat"] and not n["test"] and not n.get("lock") and not n.get("levers") and not any((n.get(k) or {}).get("win") is not None for k in PZKEYS) and not (n.get("countdown") or {}).get("lose") is not None and not n["end"]:
            w.append(f"§{n['id']} no tiene salidas ni final")
    return w


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("-o", "--output")
    a = ap.parse_args()
    with open(a.input, encoding="utf-8") as f:
        book = parse_book(f.read())
    book["warnings"] = validate(book)
    book["edges"] = node_edges(book)
    out = json.dumps(book, ensure_ascii=False, indent=2)
    if a.output:
        with open(a.output, "w", encoding="utf-8") as f:
            f.write(out)
    else:
        sys.stdout.write(out)
    for w in book["warnings"]:
        print("⚠", w, file=sys.stderr)
    print(f"{len(book['nodes'])} secciones, {len(book['edges'])} transiciones.", file=sys.stderr)


if __name__ == "__main__":
    main()
