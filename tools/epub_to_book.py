#!/usr/bin/env python3
"""MetaLibroEngine - Capa 1 (importador EPUB de Project Aon).

Convierte una Internet Edition de Project Aon (EPUB) al formato de texto del
parser (§ N, @combat, "…, ve al N."). SOLO PARA USO PERSONAL / DESARROLLO:
la licencia de Project Aon no permite redistribuir el texto, así que la salida
debe quedarse fuera de cualquier repositorio o publicación (ver books_local/).

Uso: python epub_to_book.py libro.epub -o books_local/libro.txt [--ruleset id]
"""
import argparse, html, re, sys, zipfile

NUM = re.compile(r'<span class="bold"><span class="[^"]+">(\d+)</span></span>')
BLOCK = re.compile(r"<(p|blockquote)\b[^>]*>(.*?)</\1>", re.S)
ANCHOR = re.compile(r'<a\s+[^>]*href="([^"#]*)[^"]*"[^>]*>(.*?)</a>', re.S)
ENEMY = re.compile(r"^(.*?):\s*COMBAT SKILL\s+(\d+)\s+ENDURANCE\s+(\d+)", re.I)
DEATH = re.compile(r"(your (life|quest|adventure|mission)[^.]{0,40}(end|over|fail)|you are dead|your journey ends)", re.I)
FLEE = re.compile(r"\b(evade|flee|escape|run|retreat)\b", re.I)


def clean(s):
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def convert(path, ruleset):
    z = zipfile.ZipFile(path)
    files = {n: z.read(n).decode("utf-8", "replace") for n in z.namelist() if n.endswith((".html", ".xhtml"))}
    opf = next((z.read(n).decode("utf-8", "replace") for n in z.namelist() if n.endswith(".opf")), "")
    m = re.search(r"<dc:title>([^<]+)", opf)
    title = html.unescape(m.group(1)) if m else "Libro importado"
    secnum = {}
    for n, h in files.items():
        m = NUM.search(h)
        if m:
            secnum[n.split("/")[-1]] = int(m.group(1))
    out = [f"# {title}", f"@ruleset {ruleset}", ""]
    stats = {"sections": 0, "links": 0, "combats": 0, "death": 0, "win": 0, "unresolved": 0, "random": 0}
    for n in sorted(files, key=lambda k: secnum.get(k.split("/")[-1], 10**9)):
        fn = n.split("/")[-1]
        if fn not in secnum:
            continue
        sid = secnum[fn]
        h = files[n]
        text, choices, enemy = [], [], None
        for tag, inner in BLOCK.findall(h):
            plain = clean(inner)
            if not plain or plain == str(sid) or plain.startswith("Text copyright") or plain.startswith("Illustrations copyright"):
                continue
            em = ENEMY.match(plain)
            if em:
                enemy = {"name": em.group(1).strip(), "cs": int(em.group(2)), "ep": int(em.group(3))}
                continue
            if re.search(r"Random Number Table", plain, re.I):
                stats["random"] += 1
            anchors = list(ANCHOR.finditer(inner))
            targets = []
            marked = inner
            for a in reversed(anchors):
                t = secnum.get(a.group(1).split("/")[-1])
                if t is None:
                    stats["unresolved"] += 1
                    marked = marked[:a.start()] + " " + marked[a.end():]
                else:
                    marked = marked[:a.start()] + f" ⟦{t}⟧ " + marked[a.end():]
            if "⟦" not in marked:
                text.append(plain)
                continue
            parts = re.split(r"⟦(\d+)⟧", clean(marked))
            # parts: label0, t0, label1, t1, ..., tail
            for i in range(0, len(parts) - 1, 2):
                label = parts[i].strip(" ,.;:")
                label = re.sub(r"[\s,]*(turn|go|proceed|continue) to$", "", label, flags=re.I).strip(" ,.;:")
                choices.append((label, int(parts[i + 1])))
        out.append(f"§ {sid}")
        stats["sections"] += 1
        for t in text:
            out.append(t)
        if enemy:
            stats["combats"] += 1
            win = flee = None
            rest = []
            for label, t in choices:
                if FLEE.search(label) and flee is None:
                    flee = t
                elif win is None and not FLEE.search(label):
                    win = t
                else:
                    rest.append((label, t))
            nm = enemy["name"].replace("|", "/")
            line = f"@combat {nm} | {enemy['cs']} | {enemy['ep']} |"
            if win is not None:
                line += f" win={win}"
            if flee is not None:
                line += f" flee={flee}"
            out.append(line)
            choices = rest
        for label, t in choices:
            stats["links"] += 1
            out.append(f"{label or 'Continuar'}, ve al {t}.")
        if not choices and not enemy:
            if DEATH.search(" ".join(text)):
                out.append("@end dead"); stats["death"] += 1
            else:
                out.append("@end win"); stats["win"] += 1
        out.append("")
    return "\n".join(out), stats


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("epub")
    ap.add_argument("-o", "--output", required=True)
    ap.add_argument("--ruleset", default="lone_wolf_kai")
    a = ap.parse_args()
    txt, st = convert(a.epub, a.ruleset)
    open(a.output, "w", encoding="utf-8").write(txt)
    print(st, file=sys.stderr)
