#!/usr/bin/env python3
"""Lado de Claude del editor: leer y ubicar cosas del libro sin cargarlo entero.
  python3 tools/libro.py notas [libro]        notas pendientes (@nota) que dejó el usuario en el editor
  python3 tools/libro.py ver N [N...] [libro] una o más secciones, con quién lleva a cada una
  python3 tools/libro.py cambios [libro]      secciones distintas de la última versión en git"""
import pathlib, re, subprocess, sys
root = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root / "tools"))
from metalibro_parse import parse_book, node_edges  # noqa: E402

def secs(t):
    p = re.split(r"(?m)^(?=[ \t]*§\s*\d+\s*$)", t.replace("\r", ""))
    return p[0], {int(re.search(r"\d+", s).group()): s.strip() for s in p[1:]}

a = sys.argv[1:]
if not a or a[0] not in ("notas", "ver", "cambios"):
    sys.exit(__doc__)
nums = [int(x) for x in a[1:] if x.isdigit()]
name = next((x for x in a[1:] if not x.isdigit()), "cenizas")
text = (root / "books" / f"{name}.txt").read_text(encoding="utf-8")
_, S = secs(text)
if a[0] == "notas":
    n = 0
    for i, s in S.items():
        for m in re.findall(r"(?mi)^\s*@nota\s+(.+)$", s):
            n += 1; print(f"§{i}: {m}")
    print(n, "notas")
elif a[0] == "ver":
    E = list(node_edges(parse_book(text)))
    fr = lambda e: e["from"] if isinstance(e, dict) else e[0]
    to = lambda e: e["to"] if isinstance(e, dict) else e[1]
    for i in nums:
        print(S.get(i, f"§{i} no existe"), "\n← desde:", sorted({fr(e) for e in E if to(e) == i}), "\n")
else:
    old = subprocess.run(["git", "show", f"HEAD:books/{name}.txt"], cwd=root, capture_output=True, text=True).stdout
    _, O = secs(old)
    for k, L in (("cambiadas", [i for i in S if i in O and S[i] != O[i]]), ("nuevas", [i for i in S if i not in O]), ("borradas", [i for i in O if i not in S])):
        print(k + ":", ", ".join(f"§{i}" for i in L) or "ninguna")
