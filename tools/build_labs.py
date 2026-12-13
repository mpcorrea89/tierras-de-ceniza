#!/usr/bin/env python3
"""Arma dist/labs.html: el motor con un laboratorio por mecánica (motor/labs/*.txt) y un menú para entrar a cada uno."""
import os, pathlib, subprocess, sys
root = pathlib.Path(__file__).resolve().parent.parent
labs = sorted(p.stem for p in (root / "motor/labs").glob("*.txt"))
env = dict(os.environ, ML_BOOKS="motor/labs", ML_OUT="dist/labs.html")
subprocess.run([sys.executable, str(root / "tools/build.py"), labs[0]], check=True, env=env, stdout=subprocess.DEVNULL)
out = root / "dist/labs.html"
t = out.read_text(encoding="utf-8")
menu = """<style>#labbtn{position:fixed;left:8px;bottom:8px;z-index:70;min-height:44px;padding:8px 14px;border-radius:22px;border:1px solid var(--gold);background:#3a2a1a;color:var(--par);font-family:Cinzel,serif;font-size:14px}
#labmenu{position:fixed;inset:0;z-index:80;background:rgba(10,6,3,.94);display:none;overflow-y:auto}
#labmenu .in{max-width:520px;margin:0 auto;padding:18px 14px 40px}#labmenu h2{font-family:Cinzel,serif;color:var(--gold);text-align:center;margin:6px 0 4px}
#labmenu p{color:var(--par2);text-align:center;margin:0 0 12px;font-size:15px}
#labmenu button.l{display:block;width:100%;min-height:52px;margin-top:8px;text-align:left;padding:10px 14px;background:var(--par);color:var(--ink);border:1px solid var(--line);border-radius:6px;font-size:17px;font-family:inherit}</style>
<button id="labbtn">☰ Laboratorios</button><div id="labmenu"><div class="in"><h2>Laboratorios de MetaLibro</h2><p>Cada uno prueba una sola mecánica. Dentro, las líneas QUÉ REVISAR dicen qué mirar.</p><div id="lablist"></div></div></div>
<script>{const m=document.getElementById('labmenu'),l=document.getElementById('lablist');
l.innerHTML=Object.keys(BOOKS).map(k=>{const t=(BOOKS[k].match(/^#\\s+(.+)$/m)||[,k])[1];return '<button class="l" data-k="'+k+'">'+esc(t)+'</button>';}).join('');
l.onclick=e=>{const b=e.target.closest('button');if(!b)return;m.style.display='none';loadBundled(b.dataset.k);};
document.getElementById('labbtn').onclick=()=>{m.style.display='block';};m.style.display='block';}</script>
"""
i = t.rindex("</body>")
out.write_text(t[:i] + menu + t[i:], encoding="utf-8")
print("dist/labs.html", len(labs), "laboratorios")
