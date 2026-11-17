#!/usr/bin/env python3
"""v5.7 = v5.5 (base oficial) + correcciones + contenido de Antigravity (nuevas/), ajustado por el panel
(UX, cartógrafo, diseñador de niveles: analysis/cartografia_v5_5.md y analysis/diseno_niveles_v5_5.md).

Uso: python3 tools/integrar_v5_7.py   (lee books/cenizas.txt de la v5.5 y lo reescribe; falla si ya está integrado)

Numeración (sin choques con la v5.5 ni con el Libro 2): misterio §103–104, pesca §105, marinero §305,
Rada §300–303, biblioteca §320–328.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BOOK = ROOT / "books" / "cenizas.txt"
NUE = ROOT / "nuevas"
book = BOOK.read_text(encoding="utf-8")
if "§ 300" in book:
    sys.exit("El libro ya tiene la v5.7 integrada.")


def sections(text):
    """{id: bloque} de un borrador; corta en separadores, comentarios y markdown."""
    out, cur, buf = {}, None, []
    for line in text.replace("\r", "").split("\n"):
        s = line.strip()
        m = re.match(r"^§\s*([\w-]+)(?:\s*\[NUEVO\])?\s*$", s)
        if m:
            if cur:
                out[cur] = buf
            cur, buf = m.group(1), []
            continue
        if re.match(r"^(#|```|={3,}|-{3,})", s):
            if cur and re.match(r"^(# ====|={3,}|-{3,}|```)", s):
                out[cur], cur, buf = buf, None, []
            continue
        if cur is not None:
            buf.append(line.rstrip())
    if cur:
        out[cur] = buf
    return {k: "\n".join(v).strip("\n") for k, v in out.items()}


def clean(b):
    b = re.sub(r"\s*\[NUEV[OA]\]", "", b)
    return re.sub(r"\n{2,}", "\n", b).strip()


def sub(block, old, new, count=1):
    assert block.count(old) >= 1, ("no encuentro", old[:70])
    return block.replace(old, new, count)


def drop_line(block, startswith):
    lines = block.split("\n")
    keep = [l for l in lines if not l.startswith(startswith)]
    assert len(keep) == len(lines) - 1, ("línea", startswith)
    return "\n".join(keep)


def sec(n):
    m = re.search(rf"^§ {n}\n(.*?)(?=^§ |\Z)", book, re.M | re.S)
    assert m, f"falta §{n}"
    return m


def edit(n, fn):
    global book
    m = sec(n)
    body = fn(m.group(1).rstrip("\n")) + "\n\n"
    book = book[:m.start(1)] + body + book[m.end(1):].lstrip("\n")


def add_opt(n, line, before=None):
    def f(b):
        if before:
            return sub(b, before, line + "\n" + before)
        return b + "\n" + line
    edit(n, f)


new = []

# ---------------- 1. Correcciones ----------------
edit(1, lambda b: sub(b, "Lleva años apagado", "Lleva lunas apagado"))
edit(22, lambda b: sub(b, "mantener a algo encerrado en la base.", "mantener a algo encerrado en la linterna."))
edit(42, lambda b: sub(b, "Si tienes Poción de calor, dásela, ve al 43.", "Si tienes Poción de calor, sácala de la mochila, ve al 305."))
new.append("""§ 305
@mood pena
@place Rincón de la Bodega
@terrain interior
@npc Marinero herido
Destapas la poción de calor. El marinero mira el frasco y después te mira a ti, con la fiebre temblándole en los párpados.
Si no sabes la pista q_marinero_ok, dale la poción, ve al 43.
Si sabes la pista q_marinero_ok, guarda la poción: ya le diste lo que podía salvarlo, ve al 42.""")
edit(73, lambda b: sub(b, "«Dos monedas… tres… las cosí en el forro", "«Dos monedas… tres… cuatro… las cosí en el forro"))
# pescar en el muelle exige la caña (con la Rada se llega al muelle sin ella)
edit(56, lambda b: sub(b, "Si no sabes la pista pesca_muelle, lanza la caña, ve al 57.", "Si tienes Caña improvisada del marinero, prepara la caña, ve al 105."))
new.append("""§ 105
@mood calma
@place Muelle Roto
@terrain costa
Desenrollas el sedal y buscas un tablón que aguante tu peso en el borde del muelle.
Si no sabes la pista pesca_muelle, lanza la caña, ve al 57.
Si sabes la pista pesca_muelle, aquí ya no pica nada: recoge el sedal, ve al 56.""")

# ---------------- 2. La Rada §300–303 ----------------
rada = sections((NUE / "rada.txt").read_text(encoding="utf-8"))
NO = re.compile(r"\{no:[a-z_]+\|[^{}]*\}")              # pantallas más cortas: fuera los bloques {no:…}
r300 = NO.sub("", clean(rada["300"]))
r300 = drop_line(r300, "@station fuego")                  # §69: en la isla solo hay dos fogones
r300 = sub(r300, "lleno de turba seca", "lleno de carbón viejo de la guarnición")
r300 = sub(r300, "«Si traes raíces pálidas, usa mi olla», dice sin cobrarte un cobre. ", "")
r300 = sub(r300, "te pone en la palma dos monedas de latón viejo y un puñado de sal caliente", "te pone en la palma un puñado de sal caliente")
r300 = sub(r300, "No subí al bote porque prometí a Orsa que alguien mantendría encendido un fuego aquí abajo hasta que ella saliera.",
           "Subí al bote con ellos y volví sola años después, porque le había prometido a Orsa que alguien mantendría un fuego encendido aquí abajo hasta que ella saliera.")
r300 = drop_line(r300, "Sube por los peldaños de piedra donde juega Tesa")
r300 = drop_line(r300, "Regresa a la base del faro")
r301 = NO.sub("", clean(rada["301"]))
r301 = sub(r301, "Ellos me compraron esa barcaza hace tres noches para bajar a tierra", "Ellos me compraron mi chinchorro hace tres noches para rodear el cabo")
r301 = drop_line(r301, "Busca a Tesa en las escaleras de la Rada")
r301 = drop_line(r301, "Camina directo hacia el Muelle Roto")
r301 += "\nAcércate a la garita del muelle, ve al 303."
r302 = NO.sub("", clean(rada["302"]))                      # Tesa: paso entre el Acantilado y los Cimientos
r302 = drop_line(r302, "Baja al fogón de Brena")
r302 = drop_line(r302, "Pasa por el astillero de Ilmo")
r303 = NO.sub("", clean(rada["303"]))
r303 = sub(r303, "Así que llegó anoche hasta las rocas y no alcancé a verlo.", "Llegó hasta esas rocas y yo no estaba para verlo.")
new += [f"§ 300\n{r300}", f"§ 301\n{r301}", f"§ 302\n{r302}", f"§ 303\n{r303}"]
add_opt(7, "Sigue el golpe de martillo entre los cascos volcados de la playa, ve al 301.", before="Procede hacia la entrada principal del faro, ve al 8.")
add_opt(4, "Baja por los peldaños tallados en la roca, ve al 302.", before="Vuelve al bosque quemado, ve al 1.")
# premio del aviso de Brena: evita el lodo de los cimientos
edit(10, lambda b: sub(b, "@hazard aguante 8 | dmg=0 | poison=1 |",
                       "@hazard aguante 8 | dmg=0 | poison=1 | avoid=r_rumor_brena | know=Recuerdas el aviso de Brena: nada de tocar el lodo con cortes en las manos. Te envuelves los dedos en la manga antes de arrastrarte. |"))

# ---------------- 3. Misterio de la misma noche §103–104 ----------------
mis = sections((NUE / "misterio.txt").read_text(encoding="utf-8"))
b103 = clean(mis["NUEVO-B"])
b103 = sub(b103, "Pero por el tragaluz del sótano no bajó una sola persona: bajaron dos.", "Pero al fondo de la grieta no pasó una luz: pasaron dos.")
b103 = sub(b103, "Después Hollin subió solo por el pasillo, apoyó la mano negra de hollín en el marco de su cuarto para tomar aire y el faro volvió a encenderse arriba con una luz flaca y enferma.",
           "Después solo volvió a pasar una luz, la del farol ahumado, y el faro se encendió arriba con una luz flaca y enferma.")
b103 = sub(b103, "Si él te dice que no bajó, te miente a la cara.", "Si te dice que ella bajó sola, miente.")
b104 = clean(mis["NUEVO-C"]).replace("«Último día».Alguien", "«Último día». Alguien")
b104 = re.sub(r"(Doblas el fragmento.*?), ve al 22\.", r"\1, ve al 22.", b104)
new += [f"§ 103\n{b103}", f"§ 104\n{b104}"]
add_opt(50, "Pregúntale qué más vio la noche en que Orsa bajó a las raíces, ve al 103.")
add_opt(22, "Si sabes la pista m_testigo_cala, busca en el forro del cuaderno el trozo de página arrancado, ve al 104.", before="Cierra el cuaderno, ve al 23.")
REACT = ("{si:m_testigo_cala|«Te vieron bajar detrás de ella con el farol tapado», le dices.}"
         "{si:m_hoja_arrancada|Le muestras el papel arrancado del diario. Hollin baja el puño medio palmo al reconocer su propia mancha de hollín en el borde.}")
for n in (33, 41):
    edit(n, lambda b: re.sub(r"(@combat Hollin \|[^\n]*?\| loot=2d6)\n", r"\1 | adv=m_hoja_arrancada\n", b, count=1) + "\n" + REACT)

# ---------------- 4. Biblioteca bajo la isla §320–328 ----------------
bib = sections((NUE / "biblioteca.txt").read_text(encoding="utf-8"))
B = {k: clean(bib[str(k)]) for k in range(320, 328)}
B[320] = sub(B[320], "Cuando regresas a la cámara bajo las raíces tras vencer a Hollin arriba en la torre, el rincón",
             "Vuelves a la cámara bajo las raíces. El rincón")
B[320] = sub(B[320], "Sube de nuevo a la cámara bajo las raíces, ve al 51.",
             "Si sabes la pista v_fin_faro, sube de nuevo a la cámara bajo las raíces, ve al 51.\nSi no sabes la pista v_fin_faro, vuelve a la escalera del faro, ve al 77.")
# nave central: máximo 4 opciones (la mesa de cartas y el libro encadenado se recorren en cadena)
B[321] = drop_line(B[321], "Abre el libro encadenado del pupitre central")
B[321] = drop_line(B[321], "Limpia la ceniza de la mesa de las cartas")
B[322] = sub(B[322], "Deja el tubo en el anaquel y vuelve al centro de la nave, ve al 321.",
             "Limpia la ceniza de la mesa de las cartas, ve al 324.\nDeja el tubo en el anaquel y vuelve al centro de la nave, ve al 321.")
B[324] = sub(B[324], "Regresa al centro de la nave de los anaqueles, ve al 321.",
             "Abre el libro encadenado del pupitre central, ve al 323.\nRegresa al centro de la nave de los anaqueles, ve al 321.")
for a, b in (("a dos horas de remo hacia el sur", "a una noche de remo, hacia donde mira el faro"),
             ("bahía cerrada", "rosario de islas"), ("a media legua de los arrecifes", "pegada a los arrecifes")):
    if a in B[324]:
        B[324] = B[324].replace(a, b)
# §327 reescrita a ~150 palabras; la salida respeta el epílogo y el ahogado de §88
B[327] = """@place Biblioteca Bajo la Isla
@terrain ruinas
@clue q_descanso_ember_ok | Cumplida: El descanso de Ember — resolviste el destino del rescoldo bajo la isla.
La piedra del altar se asienta con un chasquido grave y por el tubo de bronce sube un suspiro de aire caliente, libre al fin de cuarenta inviernos. Detrás de la pila se abre un postigo de roble calafateado. Da a un túnel de bajamar: al fondo chapotea el agua contra una quilla y entra la claridad gris de la costa. A tu espalda quedan los anaqueles, el escriba seco y los nombres de los fareros. Nadie volverá a leerlos. Tú sí los llevas.
Si sabes la pista v_fin_faro, sube por la escalera del archivo hasta el pasillo, ve al 12.
Si no sabes la pista v_fin_faro, cruza el postigo hacia la cala, ve al 328."""
new += [f"§ {k}\n{B[k]}" for k in range(320, 328)]
new.append("""§ 328
@mood inquietud
@place Cala de la Barcaza
@terrain costa
El túnel termina bajo el paredón de la cala. Sales con el agua por las rodillas y la sal te muerde los cortes. La barcaza cabecea donde la dejaste.
Si sabes la pista r_codicia, sal a la orilla de la cala, ve al 88.
Si no sabes la pista r_codicia, sal a la orilla de la cala, ve al 78.""")
# entradas: tras la lente, al bajar hacia la barcaza (§77, §79) y en el epílogo (§51)
add_opt(77, "Si sabes la pista orsa_viva, desvíate a las raíces antes de salir, ve al 320.")
add_opt(79, "Si sabes la pista orsa_viva, desvíate a las raíces antes de salir, ve al 320.")
add_opt(51, "Si sabes la pista v_fin_faro, examina la losa suelta tras las cadenas, ve al 320.")

book = book.rstrip("\n") + "\n\n" + "\n\n".join(new) + "\n"
BOOK.write_text(book, encoding="utf-8")
print("v5.7 integrada:", len(re.findall(r"^§ ", book, re.M)), "secciones")
