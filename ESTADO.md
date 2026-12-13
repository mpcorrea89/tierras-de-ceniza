# ESTADO — Motor libro → librojuego

Lee solo este archivo al empezar una sesión. Abre otros archivos solo si el paso del día los necesita.
Última actualización: 2026-12-13 · Claude (tras subir v5.5/v5.7, Arena y Prueba de batallas)

## Qué hay en el repositorio
- **Juego:** "El último faro", **v5.7** (base v5.5 + Rada, misterio y biblioteca): `books/cenizas.txt`, 124 secciones. Jugable en `dist_ultima/MetaLibro_cenizas_v5_7.html`.
- **Libro 2 (prólogo):** `books/bruma.txt`, "Las islas de la bruma" (§201+).
- **Motor MetaLibro:** `template.html` + `tools/build.py`. Modos Relato, Pulso y Táctico; guardado con versión y respaldo.
- **Validación:** `tools/validate_book.py --all` (enlaces, callejones, requisitos imposibles, rutas a finales; hoy 0 errores), `tools/test_engine.py` (paridad parser JS/Python), `tools/balance_check.py`, `tools/bot_partidas.py` (bot que juega partidas completas).
- **Integración reproducible:** `tools/integrar_v5_7.py` (cómo se pasa un borrador de `nuevas/` al libro).
- **Arena y Prueba de batallas:** `tools/arena/`, `dist_ultima/Arena_batallas.html`, `Prueba_batallas.html`. Sistema de daño nuevo (dado del arma + bonus), simulado en `tools/sim/`.
- **Borradores de Gemini:** `nuevas/` (biblia, continuidad, enlaces, Rada, misterio, biblioteca, hechizos, prompts de arte).
- **Arte:** `assets/` (subido), `prompts_gemma.*`, `analysis/guia_prosa_gemma.md`, `tools/make_*.py`.
- **Importador:** `tools/epub_to_book.py` (librojuegos EPUB de Project Aon, solo uso personal).
- **Historia del proyecto:** `docs/HISTORIAL.md` (todos los chats, versiones, plan v6 resumido en su sección 7).
- **Trabajo con varias IAs:** `CONTEXTO.md`, `BITACORA.md`, `PROMPTS_GEMINI.md`.

## Qué hace ya MetaLibro (pasos 3 a 6 del motor)
- Juega cualquier libro en su formato (`§ N`, `@place`, `@combat`, `@test`, `@item`, `@clue`, `@npc`, `@mood`, `@end`, opciones `ve al N`).
- Dibuja el mapa por lugares, lleva mochila, oro, hechizos, pistas y finales.
- Valida el libro, calibra combates por simulación y lo juega con bots.

## Qué falta: el motor libro → juego
| Paso | Qué hace | Qué existe hoy |
|---|---|---|
| 1. Biblia | Personajes, lugares, objetos, pistas, cronología | `nuevas/biblia.md` ya existe para cenizas (hecha por Gemini sobre la v5.3). Falta volverla plantilla para cualquier libro |
| 2. Adaptación | Elegir 3 a 5 decisiones con peso y convertir peligros en combates o pruebas | Nada genérico. Es el paso más difícil |
| 3. Mapa | Lugares unidos por rutas | El motor dibuja el mapa desde `@place`; `tools/guia_mapa.py` |
| 4. Números | Enemigos y héroes a 80/50/30 | `balance_check.py`, `tools/sim/`, calibraciones |
| 5. Ilustraciones | Prompts con el estilo de tinta fijo | Guía de estilo, `nuevas/prompts_arte.md` |
| 6. HTML y prueba | Compilar y jugar con bots | `build.py`, `validate_book.py`, `bot_partidas.py` |

Tú revisas y apruebas entre cada paso.

## Decisiones ya tomadas
- Español, segunda persona, presente. Sin términos ni criaturas de D&D. Nada copiado de libros fuente.
- Un solo HTML, móvil primero, un solo parser. Solo agregar, no quitar lo que funciona.
- Tres modos sincronizados: toda mecánica existe en Relato, Pulso y Táctico.
- Fallar abre otro camino, nunca cierra el libro.
- Claude hace motor, código y calibración. Gemini hace borradores de prosa e imágenes y entrega en `nuevas/`.
- Base oficial del juego: v5.5 (desde 17-11); versión actual v5.7.
- Primera prueba del motor con un texto corto y libre de derechos (leyenda o cuento), no con un libro largo.

## Pendientes fuera del motor (del juego Tierras de Ceniza)
- Subir `plan_maestro_v6.md` y los demás archivos de la v5.5 a `docs/` y `v5_5/` (lista en `docs/HISTORIAL.md`).
- Prueba de batallas: ¿curar toda la vida entre combates?; medir críticos; volver a pasar el game tester; simular el último aumento de vida de Hollin; llevar las reglas finales al juego (v5.8).
- Pendientes de la v5.7 en `BITACORA.md` (equipo, `r_parada_sereno`, §301–§303 más cortas, mapa de hexágonos).

## Próximos 3 pasos pequeños (uno por día)
1. **Plantilla de biblia:** sacar de `nuevas/biblia.md` una plantilla genérica `motor/biblia_plantilla.md` (qué campos y por qué), más corta y válida para cualquier libro, y anotar qué le falta para la adaptación (conflictos, momentos de decisión, peligros).
2. **Texto de prueba:** elegir una leyenda o cuento corto libre de derechos y sacar su biblia con esa plantilla.
3. **Guía de adaptación:** escribir cómo pasar de la biblia a un esqueleto de 10 a 15 secciones en formato MetaLibro, y validarlo con `tools/validate_book.py`.

## Cómo ahorrar uso
- Cada sesión: leer este archivo, hacer un solo paso, actualizar "Próximos pasos" y una línea en `BITACORA.md`.
- Muestrear archivos grandes (`dist_ultima/`, dossiers JSON, `docs/HISTORIAL.md`) en vez de leerlos enteros.
