#!/usr/bin/env python3
"""Croquis de posiciones para pedirle el mapa a Gemini (se adjunta junto al prompt de nuevas/prompt_mapa_gemini.md).
Salida: nuevas/guia_mapa_isla.png y nuevas/guia_mapa_cabo.png (vertical 2:3, levante arriba).
Posiciones según analysis/cartografia_v5_5.md y analysis/diseno_niveles_v5_5.md."""
import math, pathlib
from PIL import Image, ImageDraw, ImageFont

OUT = pathlib.Path(__file__).resolve().parent.parent / "nuevas"
W, H = 1200, 1800
PAPER, INK, SEPIA, FAINT, EMBER = (241, 230, 204), (40, 30, 22), (120, 90, 60), (190, 172, 140), (214, 110, 40)
F = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
font = lambda s, b=False: ImageFont.truetype(FB if b else F, s)


def base(title):
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    d.rectangle([18, 18, W - 18, H - 18], outline=SEPIA, width=4)
    d.text((W / 2, 52), title, font=font(40, True), fill=INK, anchor="mm")
    d.text((W / 2, 98), "CROQUIS DE POSICIONES · solo guía: no copiar los textos ni los números", font=font(24), fill=SEPIA, anchor="mm")
    return im, d


def mist(d, cx, top, w):
    for i in range(140):
        x = cx - w / 2 + (i * 53 % int(w))
        y = top + (i * 37 % 70)
        d.ellipse([x, y, x + 6, y + 6], fill=FAINT)


def compass(d, x, y):
    d.ellipse([x - 55, y - 55, x + 55, y + 55], outline=SEPIA, width=2)
    for a, lab in ((90, "E"), (180, "N"), (270, "O"), (0, "S")):
        r = math.radians(a)
        ex, ey = x + 55 * math.cos(r), y - 55 * math.sin(r)
        d.line([x, y, ex, ey], fill=SEPIA, width=2)
        d.text((x + 78 * math.cos(r), y - 78 * math.sin(r)), lab, font=font(26, True), fill=INK, anchor="mm")


def mark(d, x, y, n, label=None, side=None, size=None, color=INK):
    d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=PAPER, outline=color, width=3)
    d.text((x, y), str(n), font=font(24, True), fill=color, anchor="mm")


def legend(d, items, top):
    d.line([40, top - 20, W - 40, top - 20], fill=SEPIA, width=2)
    half = (len(items) + 1) // 2
    for i, (n, lab) in enumerate(items):
        col, row = divmod(i, half)
        x, y = 60 + col * 560, top + row * 40
        d.text((x, y), f"{n}.", font=font(22, True), fill=INK, anchor="lm")
        d.text((x + 40, y), lab, font=font(21), fill=INK, anchor="lm")


def island():
    im, d = base("ISLA ENTERA · levante (este) arriba")
    # lágrima: punta fina arriba (cabo del faro, NE), parte ancha abajo (turbera, SO)
    pts = []
    for t in range(0, 360, 4):
        a = math.radians(t)
        r = 1 - 0.55 * (1 + math.sin(a)) / 2          # más fina arriba
        x = 600 + 360 * r * math.cos(a) + 40 * math.sin(a)
        y = 1050 - 650 * math.sin(a) * (0.95 if math.sin(a) > 0 else 0.62)
        pts.append((x, y))
    d.polygon(pts, fill=(232, 219, 188), outline=INK, width=5)
    for k in range(1, 6):                              # oleaje
        d.line([(p[0] + (p[0] - 600) * 0.05 * k, p[1] + (p[1] - 1050) * 0.04 * k) for p in pts[::3]], fill=FAINT, width=1)
    mist(d, 600, 170, 700)
    d.text((600, 290), "LA BRUMA (banda punteada)", font=font(26, True), fill=SEPIA, anchor="mm")
    d.line([600, 410, 600, 330], fill=SEPIA, width=4)
    d.polygon([(600, 318), (588, 342), (612, 342)], fill=SEPIA)
    d.text((620, 370), "corriente hacia la bruma", font=font(22), fill=SEPIA, anchor="lm")
    d.text((170, 1100), "MAR DE CENIZA", font=font(28, True), fill=SEPIA, anchor="mm")
    # faro
    d.rectangle([588, 430, 612, 500], fill=INK)
    d.ellipse([594, 436, 606, 448], fill=EMBER)
    marks = [
        (640, 540, 1, "FARO y cabo (ver la otra lámina)", "r"),
        (720, 590, 2, "Acantilado (piedras caen al mar)", "r"),
        (460, 640, 3, "Mirador de Ceniza (cresta, lado norte)", "l"),
        (610, 760, 4, "Bosque Quemado (troncos negros)", "r"),
        (520, 860, 5, "Sendero Oculto (línea de puntos)", "l"),
        (760, 900, 6, "Cueva del contrabandista", "r"),
        (560, 1010, 7, "Choza de Sorba (borde de la turbera, con humo)", "r"),
        (600, 1230, 8, "TURBERA: zanjas de turba y chozas bajas", "r"),
    ]
    for x, y, n, lab, s in marks:
        mark(d, x, y, n)
    legend(d, [(n, lab) for _, _, n, lab, _ in marks], 1530)
    for (x, y) in ((470, 1300), (720, 1330), (560, 1400)):        # chozas sin nombre
        d.polygon([(x - 18, y + 12), (x, y - 14), (x + 18, y + 12)], outline=INK, fill=PAPER, width=2)
    d.line([(520, 860), (560, 940), (560, 1010)], fill=SEPIA, width=3)
    compass(d, 1060, 420)
    d.text((W / 2, 1740), "Lágrima: punta fina arriba (faro), parte ancha abajo (turbera). Alto arriba, llano abajo.", font=font(22), fill=SEPIA, anchor="mm")
    im.save(OUT / "guia_mapa_isla.png")


def cape():
    im, d = base("DETALLE DEL CABO DEL FARO · levante arriba")
    mist(d, 600, 150, 1050)
    d.text((600, 270), "MAR ABIERTO Y BRUMA", font=font(28, True), fill=SEPIA, anchor="mm")
    # costa: tierra abajo, agua arriba
    coast = [(30, 820), (180, 760), (300, 800), (420, 760), (560, 700), (700, 640), (820, 610), (960, 640), (1100, 600), (1170, 620)]
    land = coast + [(1170, 1440), (30, 1440)]
    d.polygon(land, fill=(232, 219, 188), outline=INK)
    d.line(coast, fill=INK, width=5)
    # acantilado (borde dentado abajo)
    cliff = [(30, 1180), (200, 1150), (380, 1170), (560, 1130), (760, 1150), (980, 1120), (1170, 1140)]
    d.line(cliff, fill=INK, width=4)
    for x in range(40, 1170, 26):
        d.line([x, 1150, x + 8, 1185], fill=SEPIA, width=2)
    d.text((600, 1230), "borde del ACANTILADO (arriba de él, la meseta)", font=font(24), fill=SEPIA, anchor="mm")
    # paredón de la cala
    d.line([(250, 780), (240, 900)], fill=INK, width=8)
    # faro
    d.rectangle([800, 660, 850, 820], fill=INK)
    d.ellipse([813, 670, 837, 694], fill=EMBER)
    marks = [
        (825, 860, 1, "FARO (torre negra, algo torcida)", "r"),
        (960, 880, 2, "Puerta de hierro", "r"),
        (880, 540, 3, "Base del faro: cascos hundidos asomando", "r"),
        (1080, 520, 4, "Rocas con espuma (barlovento)", "l"),
        (640, 560, 5, "Restos del barco", "l"),
        (420, 600, 6, "Muelle roto (tablas en el agua)", "l"),
        (380, 760, 7, "Garita del muelle", "l"),
        (150, 700, 8, "Cala tras el paredón, con la barcaza", "r"),
        (560, 900, 9, "Playa de cantos: ballenero volcado con humo", "l"),
        (420, 1000, 10, "Astillero (toldo de velas)", "l"),
        (720, 980, 11, "Grieta de los cimientos (barro negro)", "r"),
        (960, 1060, 12, "Escalones tallados en la roca", "r"),
        (200, 1300, 13, "Mirador (piedras planas)", "r"),
        (720, 1340, 14, "Comienzo del Bosque Quemado", "r"),
    ]
    for x, y, n, lab, s in marks:
        mark(d, x, y, n)
    legend(d, [(n, lab) for _, _, n, lab, _ in marks], 1478)
    # muelle
    for i in range(6):
        d.line([360 + i * 22, 760 - i * 30, 380 + i * 22, 760 - i * 30], fill=INK, width=6)
    d.line([960, 1060, 900, 1120], fill=INK, width=3)
    compass(d, 1070, 400)
    d.text((W / 2, 1408), "Todo cabe en unos 400 m · tierra abajo, mar arriba · sin túneles ni pasadizos", font=font(21), fill=SEPIA, anchor="mm")
    im.save(OUT / "guia_mapa_cabo.png")


if __name__ == "__main__":
    island()
    cape()
    print("guías guardadas en", OUT)


def island_clean():
    """Versión SIN ningún texto ni número: solo silueta y siluetas simples en cada lugar (Gemini copia las letras)."""
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    pts = []
    for t in range(0, 360, 4):
        a = math.radians(t)
        r = 1 - 0.55 * (1 + math.sin(a)) / 2
        pts.append((600 + 360 * r * math.cos(a) + 40 * math.sin(a), 1050 - 650 * math.sin(a) * (0.95 if math.sin(a) > 0 else 0.62)))
    d.polygon(pts, fill=(232, 219, 188), outline=INK, width=5)
    mist(d, 600, 170, 700)
    d.line([600, 410, 600, 330], fill=SEPIA, width=4)
    d.polygon([(600, 318), (588, 342), (612, 342)], fill=SEPIA)
    # faro
    d.rectangle([588, 430, 612, 500], fill=INK); d.ellipse([594, 436, 606, 448], fill=EMBER)
    # acantilado: dientes en la costa derecha alta
    for i in range(8):
        x, y = 690 + i * 12, 520 + i * 34
        d.line([x, y, x + 22, y + 10], fill=INK, width=3)
    # mirador: losas planas a la izquierda
    for dx in (0, 26, 52):
        d.rectangle([430 + dx, 630, 452 + dx, 640], fill=INK)
    # bosque: troncos
    for i in range(9):
        x, y = 560 + (i % 3) * 30, 720 + (i // 3) * 28
        d.line([x, y, x, y + 34], fill=INK, width=3); d.line([x, y + 10, x - 10, y], fill=INK, width=2); d.line([x, y + 14, x + 10, y + 4], fill=INK, width=2)
    # sendero de puntos
    for k in range(10):
        d.ellipse([520 + k * 4 - 3, 860 + k * 15 - 3, 520 + k * 4 + 3, 860 + k * 15 + 3], fill=SEPIA)
    # cueva
    d.chord([730, 880, 800, 940], 180, 360, fill=INK)
    # choza de Sorba con humo
    d.polygon([(535, 1020), (560, 990), (585, 1020)], fill=PAPER, outline=INK, width=3)
    d.rectangle([540, 1020, 580, 1045], outline=INK, width=3)
    for k in range(4):
        d.ellipse([560 + k * 8, 960 - k * 22, 580 + k * 8, 978 - k * 22], outline=SEPIA, width=2)
    # turbera: zanjas y chozas bajas
    for k in range(5):
        d.line([430 + k * 60, 1180, 470 + k * 60, 1260], fill=SEPIA, width=4)
    for (x, y) in ((470, 1300), (720, 1330), (560, 1400)):
        d.polygon([(x - 18, y + 12), (x, y - 14), (x + 18, y + 12)], outline=INK, fill=PAPER, width=2)
    im.save(OUT / "guia_mapa_isla_sin_texto.png")


if __name__ == "__main__":
    island_clean()
