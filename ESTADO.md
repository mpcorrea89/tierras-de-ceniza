# ESTADO — Motor libro → librojuego

Lee solo este archivo al empezar una sesión. Abre otros archivos solo si el paso del día los necesita.
Última actualización: 2026-12-14 · Claude (precuela: etapas 0, 1 y primera zona)

## Meta (palabras del autor, 13-12)
Pulir el motor para convertir libros en librojuegos con todas las mecánicas imaginables. Al convertir un libro, se deciden las mecánicas que se aplican según su historia.
Catálogo: `motor/catalogo_mecanicas.md`. Cada mecánica es un módulo opcional, apagado por defecto. Tierras de Ceniza es el banco de pruebas, no la meta.

## Qué hay en el repositorio
- **Juego:** "El último faro", precuela en construcción (rama `claude/precuela-jugable-eni6cy`): `books/cenizas.txt`, 196 secciones. Apertura nueva (§121–§199), reloj de días, confianza y gema. Simulación: `tools/nodetest/cenizas_sim.js`. La v5.7 anterior sigue en `dist_ultima/MetaLibro_cenizas_v5_7.html`.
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
| 5. Ilustraciones | Prompts con el estilo de tinta fijo. Toda sección con `@spot` y prueba pide su ilustración, que nombra cada punto (`@scene` + `en=X,Y`) | 14-12: se quitaron todas las ilustraciones de cenizas para rehacerlas al final, con la historia cerrada. Prompts nuevos en el Claude Doc «Tierras de Ceniza: prompts de ilustraciones para Gemini»; nombres y tamaños en `assets/LEEME.md`. Fondos de mecánicas en `motor/guia_fondos_mecanicas.md` |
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

## Módulos hechos
- **Palancas e interruptores** (13-12): `@levers` + `@lever`, encendido con `"modules": ["palancas"]` (ya en medieval_magic). Probado en `motor/labs/lab53_palancas.txt`. Cenizas no lo usa.
- **Diez acertijos** (14-12): secuencia (`@sequence`), descifrar (`@cipher`), mapa (`@treasure`), contrarreloj (`@countdown`), pistas (`@hint`), juicio (`@trial` + `@claim`), deducción (`@deduce` + `@option`), trampa (`@disarm`), oficio (`@craft`) y dados (`@dice`). Encendidos en medieval_magic; laboratorios `lab54` a `lab63`; prueba `tools/nodetest/acertijos.js`. El 14-12 cada uno se ajustó a su gemela en el juego mejor valorado (`motor/referentes_mecanicas.md`). Desde el 14-12 todas las mecánicas abren con una lámina dibujada, y `@fondos carpeta` permite usar las imágenes del libro. Sin probar en el teléfono: Marcelo los revisa todos juntos y pide cambios. Cenizas no los usa.
- **Examinar la escena** (13-12): `@spot`, encendido con `"modules": ["examinar"]` (ya en medieval_magic). Probado en `motor/labs/lab52_examinar.txt`. Cenizas no lo usa.
- **Combinar objetos** (13-12): `@combine`, encendido con `"modules": ["combinar"]` (ya en medieval_magic). Etiquetas de tipo en `@item ... #hierba`. Probado en `motor/labs/lab51_combinar.txt`. Cenizas no lo usa y sus recetas de `@station` no cambian.
- **Cerraduras y ganzúa** (13-12): `@lock`, encendido con `"modules": ["cerraduras"]` en el ruleset. Probado en `books/laboratorio.txt` §17–§20 (ruleset medieval_magic). Cenizas no lo usa y no cambia. Desde el 13-12 la ganzúa en Pulso es un minijuego táctil al estilo Skyrim (ver catálogo); falta probarlo en un teléfono real.
- Pruebas pendientes en navegador: `tools/test_engine.py` y `tools/bot_partidas.py` necesitan Playwright con Chromium, que no estaba en la sesión de Claude. Se probó con Node: paridad de parsers en los 5 libros, validador sin cambios, y 30 partidas de humo sin errores.

## Próximos 3 pasos pequeños (uno por día)
0. **Combinar objetos (en curso, 13-12):** ficha aprobada como pieza general del motor. Diseño: `@combine A + B (+ C, D) = tipo Objeto | usos= | deja= | conserva= | donde=estación | fallo= | pista=c_id`, ingredientes por tipo (`#hierba`), resultado con números, recetario en el diario, separar objetos. Une las recetas de `@station` con combinar; las de Cenizas deben seguir igual. Hecho (13-12): demo `motor/demos/combinar.html` y módulo `combinar` en el motor (parser JS y Python, validador, laboratorio `lab51_combinar`, prueba `tools/nodetest/combinar.js`). Falta: que el autor lo pruebe en el teléfono y pida ajustes.
**Ficha · Examinar la escena (hecha, 13-12).** Una sala con puntos que se tocan para mirar de cerca: lo encontrado se escribe en la página (la lectura es el centro). Sintaxis: `@spot Nombre | texto= | pista=c_id:Texto | objeto=tipo Nombre | oro=N | ir=N | requiere=Obj | oculto=c_id | prueba=atributo N | falla= | trampa=N | aviso=c_id`. Relato: sin pruebas. Táctico: 2d6 + atributo ≥ N. Pulso: la lupa (arrastrarla hasta el brillo antes de que se apague la vela; el atributo la agranda). Saber premia: `oculto=` y `aviso=` dependen de pistas; fallar no cierra nada. Demo `motor/demos/examinar.html`, laboratorio `lab52_examinar`. Falta: probarlo en el teléfono.
**Ficha · Palancas e interruptores (hecha, 13-12).** Un muro o máquina con 2 a 6 palancas arriba/abajo; al accionar se oye cuántas están en su sitio, y con eso se razona la combinación. Sintaxis: `@levers Nombre | code=arriba,abajo,… | intentos=3 | pista=c_id | win=N | lose=M | trampa=N | aviso=c_id` y `@lever Nombre | en=X,Y | inicio= | dura=atributo N`. Relato: toques, sin límite ni trampa. Táctico: toques; las duras piden 2d6 + atributo. Pulso: se arrastra cada mango hasta el tope sobre la `@scene` (o un muro dibujado); las duras resbalan si vas rápido. Saber premia: «Colocar según la pista» y `aviso=` contra la trampa. Fallar todo lleva a `lose`, otro camino. Demo `motor/demos/palancas.html`, laboratorio `lab53_palancas`. Falta: probarlo en el teléfono.
1. **Siguiente módulo:** el autor elige otro del catálogo (`motor/catalogo_mecanicas.md`). Mismo patrón: directiva + `modules` + ejemplo en el laboratorio + validador.
2. **Plantilla de biblia:** sacarla de `nuevas/biblia.md`, con una sección de "señales" que diga qué módulos del catálogo pide el libro.
3. **Laboratorios por mecánica:** `motor/labs/labNN_*.txt` (uno por mecánica, con líneas QUÉ REVISAR) y `tools/build_labs.py` → `dist/labs.html` con menú. Hechos 1–8 el 13-12; faltan 9–19 (mapa, movimiento en el tablero, punto sin retorno, pistas, peligros, descanso, recetas, cadáveres, retratos, música, diario). El combate se prueba en la Arena.

## Cómo ahorrar uso
- Prueba rápida sin navegador: `sh tools/nodetest/run.sh` (arma `dist/labs.html`, valida los laboratorios, juega 12 partidas por laboratorio en Node y prueba el módulo combinar).
- Cada sesión: leer este archivo, hacer un solo paso, actualizar "Próximos pasos" y una línea en `BITACORA.md`.
- Muestrear archivos grandes (`dist_ultima/`, dossiers JSON, `docs/HISTORIAL.md`) en vez de leerlos enteros.
