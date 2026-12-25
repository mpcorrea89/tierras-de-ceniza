#!/usr/bin/env python3
"""Une las pruebas de motor/demos en un solo archivo cada una: dist/hojas.html y dist/escena_libro.html."""
import base64, json, pathlib, re
r = pathlib.Path(__file__).resolve().parent.parent
d = r / "motor/demos"
(r / "dist").mkdir(exist_ok=True)
for src, out in (("hojas_danadas.html", "hojas.html"), ("escena_libro.html", "escena_libro.html"), ("menus.html", "menus.html"), ("recorrer.html", "recorrer.html"), ("voz.html", "voz.html")):
    t = (d / src).read_text(encoding="utf-8")
    t = re.sub(r'<script src="(\w+\.js)"></script>', lambda m: "<script>\n" + (d / m.group(1)).read_text(encoding="utf-8") + "</script>", t)
    t = t.replace("/*LETRA*/null", json.dumps(["data:font/woff2;base64," + base64.b64encode((r / "assets/letras" / f).read_bytes()).decode() for f in ("fondamento-latin-400-normal.woff2", "fondamento-latin-400-italic.woff2", "milonga-numeros.woff2")])) if "/*LETRA*/null" in t else t
    if "/*SIERPE*/null" in t:  # piezas de la serpiente marina
        t = t.replace("/*SIERPE*/null", json.dumps({f.stem: "data:image/webp;base64," + base64.b64encode(f.read_bytes()).decode() for f in sorted((r / "assets/mapa/sierpe").glob("*.webp"))}))
    if "/*ISLA*/null" in t:  # isla ilustrada
        t = t.replace("/*ISLA*/null", json.dumps("data:image/webp;base64," + base64.b64encode((r / "assets/mapa/isla.webp").read_bytes()).decode()))
    if "/*GENTE*/null" in t:  # personajes ilustrados
        t = t.replace("/*GENTE*/null", json.dumps({"p": json.loads((r / "assets/mapa/gente_il.json").read_text()), "img": "data:image/webp;base64," + base64.b64encode((r / "assets/mapa/gente.webp").read_bytes()).decode()}))
    if "/*VIAJERO*/null" in t:  # el viajero por capas
        t = t.replace("/*VIAJERO*/null", json.dumps({**json.loads((r / "assets/mapa/viajero_il.json").read_text(encoding="utf-8")), "img": "data:image/webp;base64," + base64.b64encode((r / "assets/mapa/viajero_il.webp").read_bytes()).decode()}, ensure_ascii=False))
    if "/*MECANICA*/null" in t:  # piezas de Sculta
        t = t.replace("/*MECANICA*/null", json.dumps({**json.loads((r / "assets/mapa/mecanica.json").read_text()), "img": "data:image/webp;base64," + base64.b64encode((r / "assets/mapa/mecanica.webp").read_bytes()).decode()}))
    if "/*FONDOS*/null" in t:  # un fondo por lugar
        t = t.replace("/*FONDOS*/null", json.dumps({f.stem: "data:image/webp;base64," + base64.b64encode(f.read_bytes()).decode() for f in sorted((r / "assets/fondos").glob("*.webp"))}))
    if "/*TOTAL*/null" in t:  # casas, planos y objetos ilustrados
        t = t.replace("/*TOTAL*/null", json.dumps({**json.loads((r / "assets/mapa/total.json").read_text(encoding="utf-8")), "img": "data:image/webp;base64," + base64.b64encode((r / "assets/mapa/total.webp").read_bytes()).decode()}, ensure_ascii=False))
    if "/*L3TEX*/null" in t:  # libro en 3D
        t = t.replace("/*L3TEX*/null", json.dumps({k: "data:image/webp;base64," + base64.b64encode((r / "assets/libro3d" / (k + ".webp")).read_bytes()).decode() for k in ("tapa", "papel", "tapa_r", "papel_r")}))
    if "/*OMNI*/" in t:  # portada del juego: libro, galaxia y sus estilos salen de template.html y assets/omnibook
        tp = (r / "template.html").read_text(encoding="utf-8")
        b = lambda f, m: "data:%s;base64,%s" % (m, base64.b64encode((r / "assets/omnibook" / f).read_bytes()).decode())
        om = {"img": b("libro.webp", "image/webp"), "openImg": b("abierto.webp", "image/webp"), "bg": b("fondo.webp", "image/webp"), "moch": b("mochila.webp", "image/webp")}
        corta = lambda a, z: tp[tp.index(a):tp.index(z)]
        t = t.replace("/*OMNI*/", "const OMNI=" + json.dumps(om) + ";")
        t = t.replace("/*SKY*/", corta("const SKY={raf:0", "function slotMeta("))
        t = t.replace("/*OBCSS*/", corta("@keyframes opulse", ".obook .odust") + corta("@keyframes odust", "@media (prefers-reduced-motion:reduce){.obook") + corta("/* el libro queda en el mismo sitio", ".bspread{display:flex")).replace("Cinzel", "Omni").replace("IM Fell English", "Omni")
    (r / "dist" / out).write_text(t, encoding="utf-8")
    print("dist/" + out)
