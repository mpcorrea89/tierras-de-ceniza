#!/usr/bin/env python3
"""Une las pruebas de motor/demos en un solo archivo cada una: dist/hojas.html y dist/escena_libro.html."""
import pathlib, re
r = pathlib.Path(__file__).resolve().parent.parent
d = r / "motor/demos"
(r / "dist").mkdir(exist_ok=True)
for src, out in (("hojas_danadas.html", "hojas.html"), ("escena_libro.html", "escena_libro.html"), ("menus.html", "menus.html"), ("recorrer.html", "recorrer.html")):
    t = (d / src).read_text(encoding="utf-8")
    t = re.sub(r'<script src="(\w+\.js)"></script>', lambda m: "<script>\n" + (d / m.group(1)).read_text(encoding="utf-8") + "</script>", t)
    (r / "dist" / out).write_text(t, encoding="utf-8")
    print("dist/" + out)
