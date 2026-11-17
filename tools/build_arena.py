#!/usr/bin/env python3
"""Arma la Arena de batallas copiando tal cual las piezas del motor v5.5 (dial, d20 3D, dados, overlay)
desde template.html, para que la arena se sienta igual que el juego."""
import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
T = (ROOT / 'template.html').read_text(encoding='utf-8')
SRC = (ROOT / 'tools/arena/arena_src.html').read_text(encoding='utf-8')

def cut(a, b):
    i = T.index(a); j = T.index(b, i)
    return T[i:j]

js = '\n'.join([
    cut('function ov(html)', 'function dface('),
    cut('function dface(', 'const ICO='),
    cut('const ICO=', 'async function rollOv('),
    cut('async function rollOv(', '/* dial */'),
    cut('let dcur=null', 'const ePar='),
])
edial = cut('function eDial(c)', '/* helpers de daño */')
edial = edial.replace('function eDial(c)', 'function eDialP(c)').replace('const p=ePar(c)', 'const p=c._pp')
edial = edial.replace('intenta parar', 'intenta hacer parry').replace('<b>Parada enemiga</b>', '<b>Parry enemigo</b>')
edial = edial.replace("'¡La para!'", "'¡Hace parry!'")
js += '\n' + edial

# CSS: reglas de primer nivel del overlay, dados y dial + keyframes que usan
css = re.search(r'<style>(.*?)</style>', T, re.S).group(1)
rules, depth, start = [], 0, 0
for k, ch in enumerate(css):
    if ch == '{':
        depth += 1
    elif ch == '}':
        depth -= 1
        if depth == 0:
            rules.append(css[start:k + 1].strip()); start = k + 1
keep_pref = ('#ov', '.dz', '.d20', '.dzr', '.erow', '.etx', '.dleg', '.dsum', '.dlab', '.k1', '.k2')
keep_kf = ('@keyframes land', '@keyframes dz3', '@keyframes dzr')
out = [r for r in rules if r.startswith(keep_pref) or r.startswith(keep_kf)]
html = SRC.replace('/*__ENGINE__*/', js).replace('/*__CSS__*/', '\n'.join(out))
# capa de arte, sonido y sensación de golpe (con las ilustraciones incrustadas)
import base64, json
FX = (ROOT / 'tools/arena/fx_layer.html').read_text(encoding='utf-8')
art = {f.stem: 'data:image/webp;base64,' + base64.b64encode(f.read_bytes()).decode() for f in sorted((ROOT / 'tools/arena/art').glob('*.webp'))}
fx_css = FX.split('<!--CSS-->')[1].split('<!--JS-->')[0].strip().replace('<style>', '').replace('</style>', '')
fx_js = FX.split('<!--JS-->')[1].strip().replace('/*__ART__*/{}', json.dumps(art))
assert html.count('</style>') == 1 and html.count('</body>') == 1
html = html.replace('</style>', fx_css + '\n</style>').replace('</body>', fx_js + '\n</body>')
dst = ROOT / 'dist_ultima' / 'Arena_batallas.html'
dst.write_text(html, encoding='utf-8')
print(dst, len(html), 'bytes;', len(out), 'reglas CSS')
