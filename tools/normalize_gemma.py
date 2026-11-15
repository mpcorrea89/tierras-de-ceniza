#!/usr/bin/env python3
"""Reconstruye saltos de línea cuando un modelo entrega cada sección aplastada en una línea.
Uso: normalize_gemma.py entrada.txt [--places "Lugar A|Lugar B"] > salida.txt
Reglas: '§ N' abre sección; '@place' toma [Nombre] si hay corchetes, o el primer lugar de --places
que coincida; '@item'/'@clue' terminan en el primer '.' de su descripción; las opciones son las
últimas frases que terminan en 've al N.'"""
import re, sys
def main():
    a=sys.argv[1:]; places=[]
    if '--places' in a:
        i=a.index('--places'); places=[p.strip() for p in a[i+1].split('|') if p.strip()]; del a[i:i+2]
    t=open(a[0],encoding='utf-8').read().replace('\r','')
    head,*parts=re.split(r'(?m)(?:^|\s)(?=§\s*\d+\b)',t); parts=[x for x in parts if x.strip()]
    out=[l for l in head.strip().replace('@ruleset','\n@ruleset').split('\n') if l.strip()]
    for p in parts:
        p=' '.join(p.split()); m=re.match(r'§\s*(\d+)\s*(.*)',p); n,rest=m.group(1),m.group(2)
        lines=['','§ '+n]
        if rest.startswith('@place'):
            rest=rest[6:].strip(); b=re.match(r'\[([^\]]+)\]\s*(.*)',rest)
            if b: name,rest=b.group(1),b.group(2)
            else:
                name=None
                for pl in sorted(places,key=len,reverse=True):
                    if rest.lower().startswith(pl.lower()): name,rest=pl,rest[len(pl):].strip(); break
                if name is None:
                    w=rest.split(); k=min(3,len(w)); name=' '.join(w[:k]); rest=' '.join(w[k:])
            lines.append('@place '+name)
        while True:
            d=re.match(r'@(item|clue)\s+([^.]*?\.)\s*(.*)',rest)
            if not d: break
            lines.append('@'+d.group(1)+' '+d.group(2).rstrip('.')+('.' if d.group(1)=='item' else '')); rest=d.group(3)
        sents=re.split(r'(?<=[.!?)])\s+(?=[A-ZÁÉÍÓÚÑ¿¡(@{])',rest)
        k=len(sents)
        while k>0 and re.search(r've al \d+\.$',sents[k-1]): k-=1
        lines.append(' '.join(sents[:k])); lines+=sents[k:]
        out+=lines
    print('\n'.join(out))
main()
