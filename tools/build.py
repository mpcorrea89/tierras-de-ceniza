#!/usr/bin/env python3
"""Inyecta ruleset + libro de ejemplo en template.html -> dist/index.html"""
import json, os, pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
t = (root / "template.html").read_text(encoding="utf-8")
rules = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted((root / "rulesets").glob("*.json"))}
books = {p.stem: p.read_text(encoding="utf-8") for p in sorted((root / os.environ.get("ML_BOOKS", "books")).glob("*.txt"))}
import base64
tiles = {}
for p in sorted((root / "assets/tiles").glob("*.webp")):
    tiles.setdefault(p.stem.rsplit("_", 1)[0], []).append("data:image/webp;base64," + base64.b64encode(p.read_bytes()).decode())
t = t.replace("/*__TILES__*/", "const TILES = " + json.dumps(tiles) + ";")
toks = {p.stem: "data:image/webp;base64," + base64.b64encode(p.read_bytes()).decode() for p in sorted((root / "assets/tokens").glob("*.webp"))}
t = t.replace("/*__TOKENS__*/", "const TOKENS = " + json.dumps(toks) + ";")
p_bg = root / "assets/battle/fondo.webp"
t = t.replace("/*__BATTLEBG__*/", ("const BATTLEBG = " + json.dumps("data:image/webp;base64," + base64.b64encode(p_bg.read_bytes()).decode()) + ";") if p_bg.exists() else "")
ics = {p.stem: "data:image/webp;base64," + base64.b64encode(p.read_bytes()).decode() for p in sorted((root / "assets/items").glob("*.webp"))}
t = t.replace("/*__ITEMS__*/", "const ITEMICONS = " + json.dumps(ics) + ";")
p_bag = root / "assets/battle/mochila.webp"
t = t.replace("/*__BAGBG__*/", ("const BAGBG = " + json.dumps("data:image/webp;base64," + base64.b64encode(p_bag.read_bytes()).decode()) + ";") if p_bag.exists() else "")
import re as _re, unicodedata as _ud
ens = {}
for p in sorted((root / "assets/enemies").glob("*.webp")) if (root / "assets/enemies").exists() else []:
    ens[p.stem] = "data:image/webp;base64," + base64.b64encode(p.read_bytes()).decode()
t = t.replace("/*__ENEMIES__*/", "const ENEMIES = " + json.dumps(ens) + ";")
_mime = {".webp": "image/webp", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg"}
scn = {_ud.normalize("NFD", p.stem.lower()).encode("ascii", "ignore").decode(): f"data:{_mime[p.suffix.lower()]};base64," + base64.b64encode(p.read_bytes()).decode() for p in sorted((root / "assets/scenes").glob("*")) if p.suffix.lower() in _mime} if (root / "assets/scenes").exists() else {}
t = t.replace("/*__SCENES__*/", "const SCENES = " + json.dumps(scn) + ";")
fdir = root / "assets/fondos"
fnd = {_ud.normalize("NFD", d.name.lower()).encode("ascii", "ignore").decode(): {p.stem.lower(): f"data:{_mime[p.suffix.lower()]};base64," + base64.b64encode(p.read_bytes()).decode() for p in sorted(d.glob("*")) if p.suffix.lower() in _mime} for d in sorted(fdir.iterdir()) if d.is_dir()} if fdir.exists() else {}
t = t.replace("/*__FONDOS__*/", "const FONDOS = " + json.dumps(fnd) + ";")
om = {}
for k, fn, mime in [("vid", "libro.webm", "video/webm"), ("img", "libro.webp", "image/webp"), ("snd", "zumbido.ogg", "audio/ogg"),
                    ("open", "abrir.webm", "video/webm"), ("openImg", "abierto.webp", "image/webp"), ("openSnd", "abrir.ogg", "audio/ogg"), ("bg", "fondo.webp", "image/webp")]:
    pth = root / "assets/omnibook" / fn
    if pth.exists():
        om[k] = "data:" + mime + ";base64," + base64.b64encode(pth.read_bytes()).decode()
t = t.replace("/*__OMNI__*/", "const OMNI = " + json.dumps(om) + ";")
t = t.replace("/*__RULESETS__*/", "const RULESETS = " + json.dumps(rules, ensure_ascii=False, indent=1) + ";")
t = t.replace("/*__BOOK__*/", "const BOOKS = " + json.dumps(books, ensure_ascii=False) + ";\nconst SAMPLE_BOOK = BOOKS." + (sys.argv[1] if len(sys.argv)>1 else "castelmar") + ";")
out = root / os.environ.get("ML_OUT", "dist/index.html")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(t, encoding="utf-8")
print(out.relative_to(root), len(t), "bytes")
