# ESTADO — Motor libro → librojuego

Lee solo este archivo al empezar una sesión. Abre otros archivos solo si el paso del día los necesita.
Última actualización: 2026-12-13 · Claude

## Qué hay en el repositorio
- **Juego:** "El último faro" (Tierras de Ceniza), versión 5.3: `books/cenizas.txt`, 74 secciones. Jugable en `dist_ultima/MetaLibro_beta_cenizas_v5_3.html`.
- **Motor MetaLibro:** `template.html` (un solo HTML) + `tools/build.py`. Tres modos: Relato, Pulso, Táctico.
- **Parser:** `tools/metalibro_parse.py` convierte el libro en grafo (secciones, enlaces, avisos). Hoy: 74 secciones, 137 enlaces, 0 avisos.
- **Reglas:** `rulesets/` (ashlands, medieval_basic, medieval_magic).
- **Otros libros de prueba:** castelmar, alvareth, laboratorio (en `books/`).
- **Calibración:** `analysis/calib*.py`, `balance_montecarlo.py`, `analysis/prueba_rpg/`, bots que juegan el HTML (`bot_cobertura.py`, `bot_guionado.py`).
- **Arte:** `prompts_gemma.*`, `gemma_tandas/`, `analysis/guia_prosa_gemma.md`, `tools/make_*.py`. La carpeta `assets/` no está subida.
- **Importador:** `tools/epub_to_book.py` pasa librojuegos EPUB de Project Aon al formato MetaLibro (solo uso personal).
- **Trabajo con varias IAs:** `CONTEXTO.md` (reglas), `BITACORA.md` (relevo), `PROMPTS_GEMINI.md` (tareas P1 a P13).

## Qué hace ya MetaLibro (pasos 4 a 6 del motor)
- Juega cualquier libro escrito en su formato: `§ N`, `@place`, `@combat`, `@test`, `@item`, `@clue`, `@npc`, `@end`, opciones `ve al N`.
- Mapa por lugares (`@place`, `@terrain`), mochila, oro, hechizos, pistas, finales.
- Valida enlaces y pistas con el parser.
- Calibra combates por simulación y prueba el HTML con bots.

## Qué falta: el motor libro → juego
| Paso | Qué hace | Qué existe hoy |
|---|---|---|
| 1. Biblia | Leer el libro y sacar personajes, lugares, objetos, conflictos y cronología | Formato pedido en P2 de `PROMPTS_GEMINI.md` (para cenizas) |
| 2. Adaptación | Elegir 3 a 5 decisiones con peso y convertir peligros en combates o pruebas | Nada. Es el paso más difícil |
| 3. Mapa | Lugares de la biblia unidos por rutas | El motor ya dibuja el mapa desde `@place` |
| 4. Números | Enemigos y héroes calibrados a 80/50/30 | Scripts de calibración |
| 5. Ilustraciones | Prompts con el estilo de tinta fijo | Guía de estilo y prompts de Gemma |
| 6. HTML y prueba | Compilar y jugar con bots | `build.py` y bots |

Tú revisas y apruebas entre cada paso.

## Decisiones ya tomadas
- Español, segunda persona, presente. Sin términos ni criaturas de D&D. Nada copiado de libros fuente.
- Un solo HTML, móvil primero, un solo parser. Solo agregar, no quitar lo que funciona.
- Tres modos sincronizados: toda mecánica existe en Relato, Pulso y Táctico.
- Fallar abre otro camino, nunca cierra el libro.
- Claude hace motor, código y calibración. Gemini hace borradores de prosa e imágenes y entrega en `nuevas/`.
- Primera prueba del motor con un texto corto y libre de derechos (leyenda o cuento), no con un libro largo.

## Pendientes fuera del motor (del juego Tierras de Ceniza)
- Subir la v5.5 y el plan maestro v6 (hoy solo en la sesión anterior).
- De la página de prueba de combate con amigos: volver a correr el game tester, medir críticos, decidir si se cura todo entre peleas, simular el último aumento de vida de Hollin.

## Próximos 3 pasos pequeños (uno por día)
1. **Formato de la biblia:** escribir `motor/biblia_formato.md` (campos de personajes, lugares, objetos, conflictos, cronología) y probarlo sacando la biblia de `books/cenizas.txt`, que ya conocemos.
2. **Texto de prueba:** elegir una leyenda o cuento corto libre de derechos y sacar su biblia con ese formato.
3. **Guía de adaptación:** escribir cómo pasar de la biblia a un esqueleto de 10 a 15 secciones en formato MetaLibro, y validarlo con `tools/metalibro_parse.py`.

## Cómo ahorrar uso
- Cada sesión: leer este archivo, hacer un solo paso, actualizar "Próximos pasos" y una línea en `BITACORA.md`.
- Muestrear archivos grandes (`dist_ultima/`, dossiers JSON) en vez de leerlos enteros.
