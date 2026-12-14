#!/bin/sh
# Prueba los laboratorios con el motor real en Node, sin navegador.
# Uso: sh tools/nodetest/run.sh   (desde la raíz del repo)
set -e
python3 tools/build_labs.py
python3 - <<'PY'
import re
s=open('dist/labs.html',encoding='utf-8').read()
sc=re.findall(r'<script[^>]*>(.*?)</script>',s,re.S)
open('dist/engine_labs.js','w',encoding='utf-8').write(max(sc,key=len))
open('dist/labmenu.js','w',encoding='utf-8').write(sc[-1])
PY
for f in motor/labs/*.txt; do python3 tools/validate_book.py "$f" | tail -1; done
cd tools/nodetest && ML_ENGINE=../../dist/engine_labs.js ML_MENU=../../dist/labmenu.js node labsmoke.js
cd tools/nodetest 2>/dev/null || true
ML_ENGINE=../../dist/engine_labs.js node combinar.js
ML_ENGINE=../../dist/engine_labs.js node examinar.js
ML_ENGINE=../../dist/engine_labs.js node palancas.js
ML_ENGINE=../../dist/engine_labs.js node acertijos.js
ML_ENGINE=../../dist/engine_labs.js node laminas.js
