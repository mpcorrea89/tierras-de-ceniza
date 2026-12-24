# Omni Book · Editor

Un solo archivo: `dist/editor.html` (`python3 tools/build_editor.py`). Usa el parser y el juego reales, no una copia.

**Regla:** el libro sigue siendo `books/<libro>.txt`. El editor y Claude trabajan sobre ese mismo archivo. Lo que no se toca no cambia ni una letra.

## Usuario
- Abrir carpeta (Chrome o Edge en computador): elige `tierras-de-ceniza`. «Guardar» escribe directo en `books/`.
- Sin carpeta: «Guardar» descarga el .txt; «Abrir archivo» lo vuelve a cargar.
- Nota para Claude: queda en el libro como `@nota texto`. El juego la ignora.
- Copiar para Claude: copia secciones cambiadas, notas y avisos para pegar en el chat.
- Boceto: dibujo por sección y pedido para Gemini. Se guarda en `bocetos/<libro>/NNN-boceto.png` y `NNN-gemini.*`. No entra al juego.

## Claude
- `python3 tools/libro.py notas` · `ver N` · `cambios`.
- Al resolver una `@nota`, borrarla. Si hay dudas, dejar `@nota Claude: …`.
- La primera sección del archivo es el inicio del libro: no insertar nada antes.
- Si los dos cambiaron el libro, el editor combina por sección; los choques los decide el usuario.
- Tras tocar el editor o el parser: `node tools/nodetest/editor.js`.
