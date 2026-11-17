#!/usr/bin/env python3
"""Arma la «Prueba de batallas» (para amigos) a partir de la arena ya construida: misma lógica de combate,
con una capa de bienvenida, héroes, ayudas, recorrido, encuestas, medición del dial y guardado de resultados."""
import pathlib,re
ROOT=pathlib.Path(__file__).resolve().parent.parent
A=(ROOT/'dist_ultima/Arena_batallas.html').read_text(encoding='utf-8')
L=(ROOT/'tools/arena/prueba_layer.html').read_text(encoding='utf-8')
css=L.split('<!--CSS-->')[1].split('<!--HTML-->')[0].strip().replace('<style>','').replace('</style>','')
html=L.split('<!--HTML-->')[1].split('<!--JS-->')[0].strip()
js=L.split('<!--JS-->')[1].strip()
def rep(s,a,b):
    assert s.count(a)==1,a[:60];return s.replace(a,b)
A=rep(A,'<title>Arena de batallas · Tierras de Ceniza</title>','<title>Prueba de batallas · Tierras de Ceniza</title>')
A=rep(A,'</style>',css+'\n</style>')
A=rep(A,'<body>\n','<body>\n'+html+'\n')
A=rep(A,'const a=am360(a0+dir*sp*el/per*360),d=Math.abs(am360(a-zc+180)-180);','const a=am360(a0+dir*sp*el/per*360),d=Math.abs(am360(a-zc+180)-180);try{window.__tap&&window.__tap(d/360*per/sp,zs);}catch(_){}')
A=rep(A,'if(el>per*D.l){fin(0,ang);return;}','if(el>per*D.l){try{window.__tap&&window.__tap(null,zs);}catch(_){}fin(0,ang);return;}')
A=rep(A,'</body>',js+'\n</body>')
out=ROOT/'dist_ultima/Prueba_batallas.html';out.write_text(A,encoding='utf-8');print(out,len(A))
