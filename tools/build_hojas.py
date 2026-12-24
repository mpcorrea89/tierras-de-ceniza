#!/usr/bin/env python3
"""Une motor/demos/hojas_danadas.html + personajes.js en dist/hojas.html (un solo archivo)."""
import pathlib
r = pathlib.Path(__file__).resolve().parent.parent
d = r / "motor/demos"
t = (d / "hojas_danadas.html").read_text(encoding="utf-8")
tag = '<script src="personajes.js"></script>'
assert tag in t
(r / "dist").mkdir(exist_ok=True)
(r / "dist/hojas.html").write_text(t.replace(tag, "<script>\n" + (d / "personajes.js").read_text(encoding="utf-8") + "</script>"), encoding="utf-8")
print("dist/hojas.html")
