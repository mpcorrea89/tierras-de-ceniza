#!/usr/bin/env python3
"""Integra el material de nuevas/ (Gemini, 15-11) en books/cenizas.txt -> v5.6.

Uso: python3 tools/integrar_v5_6.py  (lee books/cenizas.txt de la v5.3 y lo reescribe; falla si ya está integrado)

Numeración elegida para no chocar con la v5.5 de Fable (que usa §76+, §110, §201, §214):
  Rada §300–303 · puerta del marinero §305 · misterio §310–312 · biblioteca §320–327 · barcaza (propuesta B) §330–332
Decisiones aplicadas (recomendaciones de Claude, ver docs/HISTORIAL.md §9):
  barcaza B como 5.º final desde la lente; biblioteca tras vencer a Hollin; hechizos nuevos fuera (Libro 2);
  correcciones de continuidad §22, §42, §72, §73.
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOOK = ROOT / "books" / "cenizas.txt"
NUE = ROOT / "nuevas"
RULES = ROOT / "rulesets" / "ashlands.json"

book = BOOK.read_text(encoding="utf-8")
if "§ 300" in book:
    sys.exit("El libro ya tiene la v5.6 integrada.")


def sections(text):
    """Devuelve {id: bloque} de las secciones '§ X' de un borrador, sin comentarios '#'."""
    out, cur, buf = {}, None, []
    for line in text.replace("\r", "").split("\n"):
        m = re.match(r"^§\s*([\w-]+)(?:\s*\[NUEVO\])?\s*$", line.strip())
        if m:
            if cur:
                out[cur] = buf
            cur, buf = m.group(1), []
            continue
        if re.match(r"^(#|```|={3,}|-{3,}|##)", line.strip()):
            if cur and re.match(r"^(# ====|={3,}|-{3,}|```|##)", line.strip()):
                out[cur], cur, buf = buf, None, []   # fin del bloque de la sección (comentarios del borrador)
            continue
        if cur is not None:
            buf.append(line.rstrip())
    if cur:
        out[cur] = buf
    return {k: "\n".join(l for l in v).strip("\n") for k, v in out.items()}


def clean(block):
    block = re.sub(r"\s*\[NUEV[OA]\]", "", block)
    block = re.sub(r"ve al (\d+) \[NUEVO\]", r"ve al \1", block)
    return re.sub(r"\n{2,}", "\n", block).strip()


def sec_of(n):
    m = re.search(rf"^§ {n}\n(.*?)(?=^§ |\Z)", book, re.M | re.S)
    if not m:
        raise SystemExit(f"falta §{n}")
    return m


def add_options(n, *lines, before=None):
    """Agrega opciones al final de §n (o antes de la línea `before`)."""
    global book
    m = sec_of(n)
    body = m.group(1).rstrip("\n")
    if before:
        assert before in body, (n, before)
        body = body.replace(before, "\n".join(lines) + "\n" + before, 1)
    else:
        body = body + "\n" + "\n".join(lines)
    book = book[:m.start(1)] + body + "\n\n" + book[m.end(1):].lstrip("\n")


def replace_in(n, old, new):
    global book
    m = sec_of(n)
    assert m.group(1).count(old) == 1, (n, old)
    body = m.group(1).replace(old, new, 1)
    book = book[:m.start(1)] + body + book[m.end(1):]


# ---------- 1. La Rada §300–303 ----------
rada = sections((NUE / "rada.txt").read_text(encoding="utf-8"))
r300 = clean(rada["300"]).replace("te pone en la palma dos monedas de latón viejo y un puñado de sal caliente", "te pone en la palma un puñado de sal caliente")
new = [f"§ 300\n{r300}", f"§ 301\n{clean(rada['301'])}", f"§ 302\n{clean(rada['302'])}", f"§ 303\n{clean(rada['303'])}"]
add_options(6, "Acércate al humo de los cascos varados en la Rada, ve al 300.")
add_options(7, "Sigue el golpe de martillo entre los botes volcados, ve al 301.")
add_options(56, "Habla con la figura de capote gris junto al farol del muelle, ve al 303.")

# ---------- 2. Misterio de la misma noche §310–312 ----------
mis = sections((NUE / "misterio.txt").read_text(encoding="utf-8"))
for src, dst in (("NUEVO-A", 310), ("NUEVO-B", 311), ("NUEVO-C", 312)):
    b = clean(mis[src]).replace("«Último día».Alguien", "«Último día». Alguien")
    new.append(f"§ {dst}\n{b}")
add_options(14, "Examina el parte de guardia clavado junto al diario húmedo, ve al 310.")
add_options(50, "Pregúntale qué más vio la noche en que Orsa bajó a las raíces, ve al 311.")
add_options(22, "Busca en el forro del cuaderno el trozo de página arrancado, ve al 312.", before="Cierra el cuaderno, ve al 23.")
REACT = ("{si:m_parte_hollin|«Mentiste en tu parte de guardia», le dices.}"
         "{si:m_testigo_cala|«Te vieron bajar detrás de ella con el farol tapado», añades.}"
         "{si:m_hoja_arrancada|Le muestras el papel arrancado del diario. Hollin baja el puño medio palmo al reconocer su propia mancha de hollín en el borde.}")
for n in (33, 41):
    m = sec_of(n)
    body = re.sub(r"(@combat Hollin \|[^\n]*?\| loot=2d6)", r"\1 | adv=m_hoja_arrancada", m.group(1), count=1)
    body = body.rstrip("\n") + "\n" + REACT + "\n"
    book = book[:m.start(1)] + body + "\n" + book[m.end(1):].lstrip("\n")

# ---------- 3. Biblioteca bajo la isla §320–327 ----------
bib = sections((NUE / "biblioteca.txt").read_text(encoding="utf-8"))
b320 = clean(bib["320"]).replace("Sube de nuevo a la cámara bajo las raíces, ve al 51.", "Sube de nuevo a la linterna, ve al 35.")
b327 = clean(bib["327"])
b327 = re.sub(r"\nSi tienes Carta de pizarra.*\Z", "", b327, flags=re.S)
b327 = b327.replace("Sabes que en cuanto cruces este postigo la barra de contrapeso caerá por dentro y ya no podrás volver al archivo ni al faro. ", "")
b327 += ("\nSi sabes la pista q_barcaza_ok, cruza el túnel de bajamar hasta la barcaza que calafateaste, ve al 330."
         "\nSube por la escalera del archivo de vuelta a la linterna, ve al 35.")
new += [f"§ 320\n{b320}"] + [f"§ {k}\n{clean(bib[str(k)])}" for k in range(321, 327)] + [f"§ 327\n{b327}"]
add_options(34, "Si sabes la pista orsa_viva, baja a la cámara donde estuvo Orsa y busca la losa suelta tras sus cadenas, ve al 320.",
            before=re.search(r"^[^@\n][^\n]*ve al 35\.$", sec_of(34).group(1), re.M).group(0))

# ---------- 4. Barcaza, propuesta B §330–332 ----------
prop = (NUE / "barcaza_propuestas.md").read_text(encoding="utf-8")
blk = prop[prop.index("## Propuesta B"):prop.index("## Propuesta C")]
blk = blk[blk.index("```text\n§ 76"):]
bar = sections(blk)
b330 = clean(bar["76"]).replace("ve al 77", "ve al 331").replace("Deja la barcaza amarrada por ahora y vuelve al muelle, ve al 56.", "Si tienes Carta de pizarra, sigue el canal limpio que traza la carta, ve al 331.\nDeja la barcaza amarrada por ahora y vuelve a la linterna, ve al 35.")
b331 = clean(bar["77"]).replace("@hazard vigor 8", "@hazard aguante 8").replace("ve al 78", "ve al 332")
b332 = clean(bar["78"])
new += [f"§ 330\n{b330}", f"§ 331\n{b331}", f"§ 332\n{b332}"]
add_options(35, "Si sabes la pista q_barcaza_ok, da la espalda a la lente y baja a la cala para zarpar, ve al 330.")

# ---------- 5. Epitafios (párrafo de cierre al final de cada final y muerte) ----------
epi = (NUE / "epitafios.txt").read_text(encoding="utf-8")
FIX = {
    "olor a pluma chamuscada": "olor a brasa", "el pájaro grita una sola vez": "Ember crepita una sola vez",
    "En el Puente Roto los faroles": "En la Rada los faroles", "ves una pluma encendida perderse": "ves una chispa limpia perderse",
    "el pájaro encadenado dobla el cuello bajo el bronce": "Ember, encadenado, se encoge bajo el bronce",
    "en el Puente Roto y en la Capilla, la gente": "en la Rada, la gente", "El agua helada de la cala": "El agua helada de la bodega",
    "Por el boquete del costado ves la luna gris colándose entre las cuadernas podridas de la Rada del Esqueleto": "Por una grieta del muro ves la luna gris colándose entre las vigas podridas",
    "a solo diez pasos de la jaula de bronce": "a solo diez pasos de la lente",
}
for n in (36, 37, 38, 39, 60, 61, 62, 63):
    m = re.search(rf"^§ {n}\n.*?\[PÁRRAFO DE CIERRE A AÑADIR[^\]]*\]\n(.+?)(?:\n\n|\Z)", epi, re.S | re.M)
    p = m.group(1).strip()
    for a, b in FIX.items():
        p = p.replace(a, b)
    bad = [w for w in ("pájaro", "pluma", "jaula", "Puente Roto", "Capilla") if w in p]
    assert not bad, (n, bad)
    s = sec_of(n)
    body = s.group(1).rstrip("\n") + "\n" + p + "\n"
    book = book[:s.start(1)] + body + "\n" + book[s.end(1):].lstrip("\n")

# ---------- 6. Correcciones de continuidad ----------
replace_in(22, "mantener a algo encerrado en la base.", "mantener a algo encerrado en la linterna.")
replace_in(42, "Si tienes Poción de calor, dásela, ve al 43.", "Si tienes Poción de calor, sácala de la mochila, ve al 305.")
new.append("""§ 305
@place Rincón de la Bodega
@terrain interior
@npc Marinero herido
Destapas la poción de calor. El marinero mira el frasco y después te mira a ti, con la fiebre temblándole en los párpados.
Si no sabes la pista q_marinero_ok, dale la poción, ve al 43.
Si sabes la pista q_marinero_ok, guarda la poción: ya le diste lo que podía salvarlo, ve al 42.""")
replace_in(72, "con el cabo del marinero", "con un cabo viejo que cuelga del casco")
replace_in(73, "«Dos monedas… tres… las cosí en el forro", "«Dos monedas… tres… cuatro… las cosí en el forro")

book = book.rstrip("\n") + "\n\n" + "\n\n".join(new) + "\n"
BOOK.write_text(book, encoding="utf-8")

rules = json.loads(RULES.read_text(encoding="utf-8"))
rules["noReturn"] = sorted(set(rules.get("noReturn", [])) | {331})
RULES.write_text(json.dumps(rules, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("v5.6 integrada:", len(re.findall(r"^§ ", book, re.M)), "secciones")
