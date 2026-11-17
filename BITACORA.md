# BITACORA — relevo entre sesiones e IAs

Formato: fecha · quién · qué se hizo · archivos · pendiente.

## 2026-11-14 · Claude
- Repositorio creado y proyecto importado (libro v5.3, reglas, motor, herramientas, análisis).
- Arreglos de vueltas en el exterior (§1,§2,§4,§5,§6,§7,§8) y botón Atrás con mapa tocable.
- Dossiers para análisis externo en `dist_ultima/`.
- Pendiente: subir v5.5 y plan maestro v6; decisiones 1–10 del plan; fase F0 (partir el HTML en fuentes).

## 2026-11-16 · Claude
- Formato de los skills dialogue-systems, save-systems y rpg aplicado al proyecto.
- `tools/validate_book.py` (`--all`): destinos, callejones sin salida, inalcanzables, trampas sin final, requisitos imposibles (pista/objeto/hechizo que solo se consigue después), pistas `{si:}` sin dueño, costes imposibles, lugares sin vuelta y ruta más corta a cada final. Resultado: los 4 libros sin errores; cenizas 0 avisos.
- Guardado v2 en `template.html`: `SAVE_VERSION`, migraciones v1→v2 (las partidas de v5.3 siguen cargando), rechazo de versiones más nuevas y de secciones inexistentes, copia `:save.bak` y vuelta automática a ella. Si se renumeran secciones: subir `SAVE_VERSION` y agregar la migración.
- `tools/balance_check.py`: tabla por enemigo × arquetipo × modo contra los objetivos (vida perdida 20/40/70 %). Hallazgo: Táctico sale bastante más fácil que Pulso (Carroñero 4–7 % de vida perdida, Mastín 18 % en Destreza/Fuerza).
- `tools/test_engine.py`: paridad parser JS/Python (4 libros iguales) y 8 pruebas de guardado. Todo pasa.
- Pendiente: rehacer el bot de partida completa (el `run.py` de /tmp/rpg no está en el repo) para medir el 80–87 % al primer intento; decidir si se endurece Táctico.
