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
#labmenu .tg{display:flex;gap:6px;margin-bottom:8px}#labmenu .tg button{flex:1;min-height:44px;border:1px solid var(--gold);background:#3a2a1a;color:var(--par);border-radius:6px;font-family:inherit;font-size:15px}#labmenu .tg button[aria-pressed=true]{background:var(--gold);color:var(--ink)}
#labmenu .lt{display:block;margin:-4px -8px 8px;line-height:0;border-radius:4px;overflow:hidden;border:1px solid var(--line)}#labmenu .lt svg{display:block;width:100%;height:auto;aspect-ratio:320/70}
#labmenu button.l{display:block;width:100%;min-height:52px;margin-top:8px;text-align:left;padding:10px 14px;background:var(--par);color:var(--ink);border:1px solid var(--line);border-radius:6px;font-size:17px;font-family:inherit}</style>
<button id="labbtn">☰ Laboratorios</button><div id="labmenu"><div class="in"><h2>Laboratorios de MetaLibro</h2><p>Cada uno prueba una sola mecánica, sin crear personaje. Las líneas QUÉ REVISAR dicen qué mirar.</p>
<div class="tg" id="labmode"><button data-v="pulso">Pulso</button><button data-v="tactico">Táctico</button><button data-v="relato">Relato</button></div>
<div class="tg" id="labsex"><button data-v="m">Protagonista hombre</button><button data-v="f">Protagonista mujer</button></div>
<div id="lablist"></div></div></div>
<script>{const m=document.getElementById('labmenu'),l=document.getElementById('lablist'),S={mode:'pulso',sex:'m'};
const tg=(id,key)=>{const e=document.getElementById(id),sy=()=>{for(const b of e.children)b.setAttribute('aria-pressed',b.dataset.v===S[key]);};e.onclick=ev=>{const b=ev.target.closest('button');if(!b)return;S[key]=b.dataset.v;sy();};sy();};
tg('labmode','mode');tg('labsex','sex');
const ART={cerraduras:'lock',candado:'lock',combinar:'combine',examinar:'examine',palancas:'levers',secuencia:'sequence',descifrar:'cipher',mapa:'treasure',contrarreloj:'countdown',pistas:'hints',juicio:'trial',deduccion:'deduce',trampa:'disarm',oficio:'forge',dados:'dice'};let n=0;
l.innerHTML=Object.keys(BOOKS).map(k=>{const t=(BOOKS[k].match(/^#\\s+(.+)$/m)||[,k])[1],a=typeof PZART!=='undefined'&&PZART[ART[k.replace(/^lab\\d+_/,'')]];n++;return '<button class="l" data-k="'+k+'">'+(a?'<span class="lt">'+a.replace(/pz([PGHW])\\b/g,'pz$1m'+n)+'</span>':'')+esc(t)+'</button>';}).join('');
l.onclick=e=>{const b=e.target.closest('button');if(!b)return;m.style.display='none';loadBundled(b.dataset.k);draft=newDraft();
  const sp=RULES.magic?RULES.magic.spells.filter(s=>!s.hidden).map(s=>s.id):[];
  newGame({name:S.sex==='f'?'Lía':'Leo',gender:S.sex,stats:{fuerza:5,destreza:5,aguante:4,suerte:4},skill:RULES.skills[0].id,spells:sp,bond:null,mode:S.mode,diff:'Normal'});render();};
document.getElementById('labbtn').onclick=()=>{m.style.display='block';};m.style.display='block';}</script>
"""
i = t.rindex("</body>")
out.write_text(t[:i] + menu + t[i:], encoding="utf-8")
print("dist/labs.html", len(labs), "laboratorios")
