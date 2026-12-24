#!/usr/bin/env python3
"""Arma dist/editor.html: el editor + el parser real del juego + el juego real para «Probar».
Uso: python3 tools/build_editor.py"""
import json, pathlib, re, subprocess, sys
root = pathlib.Path(__file__).resolve().parent.parent
subprocess.run([sys.executable, str(root / "tools/build.py"), "cenizas"], check=True, stdout=subprocess.DEVNULL)
game = (root / "dist/index.html").read_text(encoding="utf-8")
game = re.sub(r"const OMNI = \{.*?\};", "const OMNI = {};", game, count=1, flags=re.S)      # sin videos: la prueba es liviana
game = re.sub(r"const BOOKS = .*?;\nconst SAMPLE_BOOK = .*?;", lambda m: 'const BOOKS = {};\nconst SAMPLE_BOOK = "# Prueba\\n@ruleset ashlands\\n§ 1\\nCargando.\\n@end win";', game, count=1, flags=re.S)
bridge = (root / "editor/puente.js").read_text(encoding="utf-8")
i = game.rindex("</body>")
game = game[:i] + "<script>" + bridge + "</script>\n" + game[i:]
parser = re.search(r"//#parser-start\n(.*?)//#parser-end", (root / "template.html").read_text(encoding="utf-8"), re.S).group(1)
js = lambda x: json.dumps(x, ensure_ascii=False).replace("</", "<\\/").replace("<!--", "<\\!--")
books = {p.stem: p.read_text(encoding="utf-8") for p in sorted((root / "books").glob("*.txt"))}
rules = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted((root / "rulesets").glob("*.json"))}
data = f"const BOOKS={js(books)};\nconst RULESETS={js(rules)};\nconst GAME={js(game)};"
t = (root / "editor/editor.html").read_text(encoding="utf-8").replace("/*__PARSER__*/", parser).replace("/*__DATA__*/", data)
out = root / "dist/editor.html"
out.write_text(t, encoding="utf-8")
print(out.relative_to(root), out.stat().st_size, "bytes")
