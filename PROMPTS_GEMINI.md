# PROMPTS PARA GEMINI (Antigravity) — Tierras de Ceniza

Úsalos en orden, uno por conversación nueva. Cada uno empieza igual: que lea CONTEXTO.md y BITACORA.md.
Entregas siempre en `nuevas/`. Al terminar cada tarea: súbelo con GitHub Desktop (Commit + Push) y avisa a Claude.

Aviso de numeración: el libro del repositorio es la v5.3 (74 secciones). Tu v5.5 tiene más (tutorial §110+, libro 2 §201+).
Mientras la v5.5 no esté subida, las secciones nuevas NO llevan número final: usa NUEVO-A, NUEVO-B, ... y Claude las numera al integrar.

Prefijo común (pégalo al inicio de CADA prompt):
```
Lee CONTEXTO.md y BITACORA.md de la carpeta raíz y sigue sus reglas. Responde en español, corto.
No edites books/cenizas.txt ni rulesets/ashlands.json. Entrega solo en la carpeta nuevas/.
No inventes números de sección, pistas ni objetos: cita solo los que existen en el libro, o márcalos como NUEVO.
Al terminar, añade una entrada a BITACORA.md (fecha · quién · qué hiciste · archivos · pendiente).
```

---
## P1 · Informe de enlaces (solo lectura) — YA ENVIADO
```
Lee books/cenizas.txt. Sin editar nada, crea nuevas/informe_enlaces.md con:
1. Los lugares (@place) con una sola salida o ninguna para volver atrás.
2. Los números de sección a los que se llega pero que no existen.
3. Las pistas (@clue) que se piden en alguna opción pero nunca se dan.
Para cada hallazgo cita el número de sección.
```

## P2 · Biblia de datos (solo lectura)
Para que todas las IAs compartan los mismos nombres y hechos.
```
Lee books/cenizas.txt y rulesets/ashlands.json. Crea nuevas/biblia.md con tablas:
1. Personajes: nombre, dónde aparece (§), qué sabe, qué quiere.
2. Lugares: nombre, secciones, conexiones.
3. Objetos: nombre, tipo, dónde se consigue, para qué sirve.
4. Pistas: id, dónde se da, dónde se usa.
5. Cronología de la historia, ordenada.
Solo lo que está escrito en el libro. Si algo se contradice, anótalo al final en "Contradicciones" con las secciones.
```

## P3 · Continuidad (solo lectura)
```
Lee books/cenizas.txt y nuevas/biblia.md. Crea nuevas/continuidad.md con:
1. Contradicciones de hechos, lugares, objetos o descripciones físicas.
2. Frases o imágenes repetidas casi iguales en distintas secciones.
3. Hilos abiertos: lo que se promete o se insinúa y nunca se resuelve.
Cita secciones. No reescribas nada: solo informa.
```

## P4 · Epitafios de finales
```
Lee los finales del libro (§36, §37, §38, §39 y las muertes §60 a §63). Crea nuevas/epitafios.txt:
para cada final, un párrafo de cierre de 80 a 120 palabras que se pueda añadir al final del texto existente,
con tono distinto según el final (victoria, final amargo, pacto oscuro, muerte). Segunda persona, presente, estilo Stephen King.
No cambies la elección que lleva a cada final. Marca claramente cuál es victoria completa y cuál es final amargo.
```

## P5 · Cierre de la barcaza (3 propuestas)
```
La barcaza (§56, §71, §72) se arregla pero no desemboca en ningún final. Lee esas secciones y las del faro.
En nuevas/barcaza_propuestas.md escribe 3 propuestas distintas, de menos a más ambiciosa:
A) un final extra corto (~150 palabras), B) una escena de cruce de 3 secciones, C) un puente jugable hacia el Libro 2.
Para cada una: texto de ejemplo, qué pistas u objetos exige, y qué cambia en los finales. Sin quitar nada del libro.
```

## P6 · Misterio: tres versiones de la noche (tanda 2)
```
Lee las secciones del diario de Orsa (§22), la cámara de Orsa y a Hollin. Crea nuevas/misterio.txt con 3 secciones nuevas
en el formato del libro (usa NUEVO-A, NUEVO-B, NUEVO-C): el parte de guardia de Hollin, el rumor del contrabandista y un fragmento
del diario que no estaba. Las tres cuentan la MISMA noche con versiones que se contradicen en un detalle clave.
Cada una da una pista (@clue) distinta que ayuda a deducir qué pasó. Juego limpio: el jugador debe poder resolver el misterio con las pistas.
```

## P7 · La Rada (SOLO tras confirmar los personajes)
```
Crea nuevas/rada.txt: 4 secciones en el formato del libro, una por personaje: Brena la fogonera (lugar seguro y rumores),
Ilmo el calafate (hace visible la barcaza), Tesa la niña (guía), El Sereno (enseña a parar). Cada uno con un secreto
que se descubre con una pista. Cada sección con camino de vuelta. Usa NUEVO-A... y marca qué @clue y @item son nuevos.
```

## P8 · Tercer acto: la biblioteca bajo la isla (esquema primero)
```
Lee la historia de Orsa, Ember y Hollin. En nuevas/biblioteca_esquema.md propón el esquema de un tercer acto:
6 a 8 secciones en un grafo (qué sección lleva a cuál), con una misión "El descanso de Ember", dos puntos de decisión
y una salida que lleve a la barcaza. Solo esquema (una línea por sección). No escribas el texto todavía.
```

## P9 · Biblioteca: texto (tras aprobar el esquema)
```
Usando nuevas/biblioteca_esquema.md ya aprobado, escribe nuevas/biblioteca.txt con las secciones en el formato del libro.
Cada una con @place, camino de vuelta, y pistas con prefijos q_/m_/r_/v_. ~120 a 180 palabras por sección.
```

## P10 · Hechizos nuevos (texto y propuesta, sin calibrar)
```
Propón 12 hechizos nuevos: 6 de "sangre" (coste en vida, más fuertes cuanto más herido) y 6 "arcanos" (coste en una reserva de Chispa).
En nuevas/hechizos_reglas.json, uno por hechizo: id, nombre, escuela, coste, efecto en una frase, y texto corto de lanzamiento.
Los números son PROPUESTAS: Claude las calibra con simulación. No uses nombres propios de D&D.
```

## P11 · Prompts de arte para escenas nuevas
```
Lee analysis/guia_prosa_gemma.md y analysis/prompt_gemma_v2.md. Para cada lugar nuevo de nuevas/*.txt escribe un prompt de imagen
en nuevas/prompts_arte.md siguiendo exactamente esa guía de estilo (blanco y negro, grabado, sin color salvo lo indicado).
Un prompt por lugar, con nombre de archivo sugerido.
```

## P12 · Mitología chilena (para libros futuros) — adjunta tus fichas
```
Te paso fichas de mitología chilena por región. Crea nuevas/mitos_chile.md con una tabla: criatura/leyenda, región, qué la caracteriza,
y 2 ideas de encuentro jugable (combate, trato o prueba). Sin copiar texto de las fuentes: resume con tus palabras. No mezcles con las Tierras de Ceniza.
```

## P13 · Cierre de ciclo
```
Resume en nuevas/entrega_para_claude.md: qué archivos creaste en nuevas/, cuántas secciones nuevas hay, qué pistas y objetos NUEVOS introdujiste,
qué enlaces quedan sin resolver y qué decisiones necesito del usuario. Es la lista que Claude usará para validar e integrar.
```
