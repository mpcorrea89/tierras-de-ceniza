# CONTEXTO — Tierras de Ceniza (MetaLibroEngine)

Lee esto primero. Sirve para cualquier IA (Claude, Gemini, modelos locales).

## Qué es
Librojuego RPG móvil en un solo HTML. Saga "Las Tierras de Ceniza"; Libro 1 "El último faro". Español. Tono: medieval oscuro con magia, segunda persona, presente, estilo Stephen King para el peligro.

## Idioma
Responde SIEMPRE en español, corto y claro.

## Reglas de oro
1. SOLO AGREGAR. No quitar ni reemplazar lo que ya funciona sin pedirlo.
2. La lectura es el centro: cada sistema produce texto que leer.
3. Tres modos sincronizados (Relato, Táctico, Pulso). Toda mecánica existe en los tres.
4. Saber premia: una pista u objeto ayuda o evita una prueba. Fallar abre otro camino, nunca cierra el libro.
5. Sin términos ni criaturas propias de D&D. Nada copiado de libros fuente.
6. Un solo parser (JS). Un solo HTML jugable, móvil primero.
7. Nunca dejar un lugar sin camino de vuelta salvo que la historia lo exija (y avisar antes).

## Mapa del repositorio
- `books/cenizas.txt` — el libro (`§ N`, directivas `@place @item @clue @combat @test @hazard ...`; opciones terminan en `, ve al N.`)
- `rulesets/ashlands.json` — reglas del mundo (enemigos, hechizos, armas, recetas)
- `template.html` — motor; `tools/build.py` — compila (`python3 tools/build.py cenizas`)
- `analysis/` — informes y debates; `calib*.py` calibración
- `dist_ultima/` — última versión jugable, Arena y Prueba de batallas, dossiers
- `tools/arena/` — Arena y Prueba de batallas (fuentes, arte, `PENDIENTES.md`); `tools/build_arena.py`, `tools/build_prueba.py`
- `tools/sim/` — simulación del sistema de daño (estilo Baldur's Gate)
- Plan vigente: ver plan maestro v6 (fases F0–F9) en `docs/` cuando se suba

## Formato del libro (resumen)
Una condición por opción: `Si tienes X, ...` / `Si no sabes la pista X, ...` / `Si conoces Hechizo, ...`; `{pay:N}`; `{si:id|texto}`; `{o|a}`.
Pistas con prefijo: `q_` misión, `m_` memoria, `r_` recurso, `v_` vínculo.

## Reparto de trabajo entre IAs
| Tarea | Quién |
|---|---|
| Motor, código, pruebas, calibración por simulación | Claude |
| Revisión de continuidad y formato antes de integrar | Claude |
| Borradores de secciones nuevas, variantes de prosa, ideas, mitología chilena | Gemini / modelo local |
| Imágenes | Gemini, cuando la historia esté cerrada. Prompts en el Claude Doc «Tierras de Ceniza: prompts de ilustraciones para Gemini»; nombres y tamaños en `assets/LEEME.md` |

## Cómo entregar trabajo (cualquier IA)
- NO editar `books/cenizas.txt` directamente. Escribir en `nuevas/NOMBRE.txt` (mismas directivas).
- NO editar `rulesets/ashlands.json`. Enemigos, objetos o hechizos nuevos van en `nuevas/NOMBRE_reglas.json`, con el mismo formato; Claude los integra.
- No inventar números de sección ni pistas: cita solo los que existen en el libro, o márcalos como NUEVOS.
- Al terminar, anotar en `BITACORA.md`: qué hiciste, qué archivos, qué falta.
- Claude valida con el parser (enlaces, pistas, finales) e integra.
