# BITACORA — relevo entre sesiones e IAs

Formato: fecha · quién · qué se hizo · archivos · pendiente.

## 2026-11-14 · Claude
- Repositorio creado y proyecto importado (libro v5.3, reglas, motor, herramientas, análisis).
- Arreglos de vueltas en el exterior (§1,§2,§4,§5,§6,§7,§8) y botón Atrás con mapa tocable.
- Dossiers para análisis externo en `dist_ultima/`.
- Pendiente: subir v5.5 y plan maestro v6; decisiones 1–10 del plan; fase F0 (partir el HTML en fuentes).

## 2026-11-15 · Gemini
- Redactados epitafios y variantes de cierre de los 4 finales (§36–§39) y las 4 muertes (§60–§63) en `nuevas/epitafios.txt`.
- Redactadas 3 propuestas (menor, media, mayor) para el cierre de la barcaza (§76–§79) en `nuevas/cierre_barcaza.txt`.
- Redactado el misterio de las tres versiones de la misma noche con pistas (`m_noche_guarnicion`, `m_noche_hollin`, `m_noche_orsa`, `m_noche_verdad`, §80–§83) en `nuevas/misterio_tres_versiones.txt`.
- Diseñado el esquema de la Biblioteca bajo la isla (§84–§89) en `nuevas/esquema_biblioteca.txt`.
- Creado informe estático de enlaces, salidas y pistas de `books/cenizas.txt` en `nuevas/informe_enlaces.md`.
- Creada la biblia del libro (tablas de personajes, lugares, objetos, pistas, cronología y contradicciones) a partir de `books/cenizas.txt` y `rulesets/ashlands.json` en `nuevas/biblia.md`.
- Creado informe de continuidad (10 contradicciones, 12 repeticiones de frases/imágenes y 10 hilos abiertos con secciones citadas) en `nuevas/continuidad.md`.
- Actualizado `nuevas/epitafios.txt` con un párrafo de cierre de 80 a 120 palabras para añadir al final de cada uno de los 4 finales (§36–§39) y las 4 muertes (§60–§63), clasificados por tono (victoria completa en §37, final amargo en §36 y §38, pacto oscuro en §39, muerte en §60–§63), sin alterar las elecciones de §35.
- Creado `nuevas/barcaza_propuestas.md` con 3 propuestas escalonadas para cerrar el arco de la barcaza (§56, §71, §72): A) final extra corto (~150 palabras, §76 [NUEVO]), B) escena de cruce de 3 secciones (§76–§78 [NUEVO]), y C) puente jugable hacia el Libro 2 (§76–§80 [NUEVO]), detallando requisitos de pistas/objetos e impacto en los finales sin quitar nada del libro.
- Creado `nuevas/misterio.txt` con 3 secciones nuevas en formato del libro (`§ NUEVO-A` parte de guardia de Hollin desde §14, `§ NUEVO-B` rumor del contrabandista desde §50, `§ NUEVO-C` fragmento arrancado del diario de Orsa desde §22) que narran la misma noche con contradicción clave y otorgan las pistas `m_parte_hollin [NUEVO]`, `m_testigo_cala [NUEVO]` y `m_hoja_arrancada [NUEVO]` para resolver el misterio y obtener ventaja ante Hollin (§33/§41).
- P10 completado: creado `nuevas/hechizos_reglas.json` con propuestas para 12 hechizos nuevos (6 de escuela `sangre` con coste en vida que escalan cuanto más herido estás, y 6 de escuela `arcano` con coste en reserva de `Chispa`), listos para calibración por simulación de Claude.
- P7 completado: creado `nuevas/rada.txt` con las 4 secciones de los personajes de La Rada (`§ 300` Brena la fogonera, `§ 301` Ilmo el calafate, `§ 302` Tesa la niña, `§ 303` El Sereno), cada uno con secreto desbloqueable mediante pistas de `nuevas/biblia.md` (`m_guarnicion`, `m_tripulacion`, `diario_orsa`, `medallon`), pistas nuevas declaradas al inicio y caminos de vuelta.
- P11 completado: creado `nuevas/prompts_arte.md` con los prompts de imagen en estilo grabado blanco y negro (con acento puntual de brasa solo donde se indica) y nombres de archivo sugeridos para cada lugar nuevo de `nuevas/*.txt` (`Fogón de Brena`, `Astillero de Ilmo`, `Escaleras de la Rada`, `Garita del Sereno`, `Mar de Ceniza`, `Bajos de Ceniza`, `Mar Abierto`, `Otra Orilla`, `Umbral del Archivo`, `Biblioteca Bajo la Isla` y viñetas de `misterio.txt`).
- P13 completado: creado `nuevas/entrega_para_claude.md` con el inventario completo de archivos en `nuevas/`, conteo de secciones nuevas, tabla de pistas y objetos NUEVOS, enlaces pendientes de enganchar en `books/cenizas.txt` y decisiones requeridas del usuario.
- P9 completado: creado `nuevas/biblioteca.txt` (8 secciones, `§ 320` a `§ 327`, 120–180 palabras cada una) para la Biblioteca bajo la isla, accesible tras vencer a Hollin detrás de las cadenas de Orsa en `§ 51` (sin entrar desde `§ 11` ni `§ 24`), con la misión `"El descanso de Ember"`, dos puntos de decisión reales (`§ 326` y `§ 327`), `@hazard` opcional de cal viva evitable con `medallon` en `§ 323`, reconocimiento de `{si:m_hoja_arrancada|...}`, objetos del esquema (`Sello de plomo`, `Carta de pizarra`), y salida final en `§ 327` (`noReturn`) hacia el inicio del cruce de la barcaza (`§ 76`, Propuesta B).
- Generada imagen de prueba de `Fogón de Brena` (`§ 300`) siguiendo el prompt de `nuevas/prompts_arte.md` (grabado en blanco y negro con acento de brasa en el tambor de turba) y guardada en `nuevas/arte/fogon_de_brena.png` (y `.webp`).
- ARTE tanda 1 completada: generadas y guardadas en `nuevas/arte/` las láminas de todos los lugares nuevos de `nuevas/*.txt` (`fogon_de_brena.png`, `astillero_de_ilmo.png`, `escaleras_de_la_rada.png`, `garita_del_sereno.png`, `mar_de_ceniza.png`, `bajos_de_ceniza.png`, `mar_abierto.png`, `otra_orilla.png`, `umbral_del_archivo.png`, `biblioteca_bajo_la_isla.png`) y 2 viñetas de `misterio.txt` (`parte_guardia_hollin.png`, `testigo_dos_linternas.png`) en `.png` y `.webp`.
- ARTE tanda 2 completada: guardados en `nuevas/arte/` (`.png` y `.webp`) los 11 avatares de personajes (`avatar_protagonista` / `_m` / `_f`, `avatar_orsa`, `avatar_ember`, `avatar_hollin`, `avatar_marinero`, `avatar_contrabandista`, `avatar_sorba`, `avatar_brena`, `avatar_ilmo`, `avatar_tesa`, `avatar_sereno`) más el primer enemigo de la Tanda 3 (`enemigo_sombra_de_ceniza`).
- Pendiente: recibir y guardar `enemigo_carronero_de_casco` y `enemigo_mastin_de_ceniza` para cerrar la Tanda 3, y continuar con Tandas 4, 5 y 6.

## 2026-11-16 · Claude
- Formato de los skills dialogue-systems, save-systems y rpg aplicado al proyecto.
- `tools/validate_book.py` (`--all`): destinos, callejones sin salida, inalcanzables, trampas sin final, requisitos imposibles (pista/objeto/hechizo que solo se consigue después), pistas `{si:}` sin dueño, costes imposibles, lugares sin vuelta y ruta más corta a cada final. Resultado: los 4 libros sin errores; cenizas 0 avisos.
- Guardado v2 en `template.html`: `SAVE_VERSION`, migraciones v1→v2 (las partidas de v5.3 siguen cargando), rechazo de versiones más nuevas y de secciones inexistentes, copia `:save.bak` y vuelta automática a ella. Si se renumeran secciones: subir `SAVE_VERSION` y agregar la migración.
- `tools/balance_check.py`: tabla por enemigo × arquetipo × modo contra los objetivos (vida perdida 20/40/70 %). Hallazgo: Táctico sale bastante más fácil que Pulso (Carroñero 4–7 % de vida perdida, Mastín 18 % en Destreza/Fuerza).
- `tools/test_engine.py`: paridad parser JS/Python (4 libros iguales) y 8 pruebas de guardado. Todo pasa.
- Subidos al repo los textos de `nuevas/` (Gemini, 15-11; sin el arte) y creado `docs/HISTORIAL.md`, que junta todos los chats del proyecto.
- Pendiente: adaptar el bot de partida completa (`analysis/prueba_rpg/run.py` + `bot.js`, hoy con rutas fijas a /tmp y /home/claude/metalibro) para medir el 80–87 % al primer intento; decidir si se endurece Táctico.

## 2026-11-16 (noche) · Claude — v5.6
- Base: v5.3 del repo (la v5.5 de Fable no está en el repo ni en la carpeta local). Numeración elegida para no chocar con la v5.5 al unirlas: Rada §300–303, puerta del marinero §305, misterio §310–312, biblioteca §320–327, barcaza §330–332.
- Integrado `nuevas/` con `tools/integrar_v5_6.py` (reproducible desde la v5.3):
  - La Rada (§300–303), con entradas desde §6, §7 y §56.
  - Misterio de la misma noche (§310–312), con entradas desde §14, §50 y §22. En §33 y §41 hay frases que reaccionan a las pistas y `adv=m_hoja_arrancada` contra Hollin.
  - Biblioteca (§320–327), tras vencer a Hollin desde §34 con la pista `orsa_viva`. Sale a la barcaza si está calafateada o vuelve a la lente.
  - Barcaza, propuesta B (§330–332): quinto final desde §35 con `q_barcaza_ok`. Se agregó §331 a `noReturn`.
  - Epitafios en los 8 finales. Se ajustaron a Ember y a la Rada (los borradores decían «pájaro», Puente Roto y Capilla).
  - Correcciones: §22 (encerrado en la linterna), §42→§305 (sin doble recompensa), §72 (cabo), §73 (cuatro monedas).
- Los 12 hechizos nuevos de `nuevas/hechizos_reglas.json` NO se integraron: quedan para el Libro 2, después de calibrarlos.
- Problemas de los borradores corregidos al integrar: atributo «vigor» inexistente (pasa a aguante), salida de la biblioteca a una barcaza sin calafatear, pistas con «[NUEVO]» pegado y restos de formato. Ahora el validador detecta estos restos.
- Arte: las imágenes de la v5.3 se recuperaron de `dist_ultima` a `assets/` (46 webp, 1,1 MB). Las nuevas de `nuevas/arte/` quedan para después.
- Pantalla de inicio: cada arma muestra su daño, su parada y su peso reales. Se quitó el «Ataque +1», que no hacía nada.
- Pruebas: validador 0 errores; motor 12/12; `tools/bot_partidas.py` con 150 partidas: los 5 finales de victoria salen en Relato, Pulso y Táctico, sin errores de JS ni atascos. El bot gana 37 % en Pulso tanto en la v5.3 como en la v5.6 (200 partidas cada una): sin regresión.
- Entrega: `dist_ultima/MetaLibro_cenizas_v5_6.html`.
- Pendiente: unir con la v5.5 (tutorial §110, Libro 2 §201, música); arte nuevo; motor v6.

## 2026-11-17 · Claude — base v5.5 y v5.7
- **Base oficial: v5.5.** El motor y las reglas son de `MetaLibro_cenizas_v5_5.html` del 12-11 (dados 3D, d20 3D, pantalla fija, fichas de armas con pros y contras). El texto de los libros es de la copia «(1)», con ~20 frases mejor redactadas y la misma estructura. Recompila idéntica al HTML original. La v5.6 (hecha sobre la v5.3) queda DESCARTADA.
- Antigravity (Gemini): todo lo suyo son los textos de `nuevas/` y las imágenes de `nuevas/arte/` (transcripción revisada). No hizo nada de motor, Pulso, dados ni equipo.
- Panel: UX, cartógrafo y diseñador de niveles. Informes en `analysis/cartografia_v5_5.md` y `analysis/diseno_niveles_v5_5.md`. Rol, literatura y arquitectura se detuvieron sin informe.
- **v5.7** = v5.5 + `tools/integrar_v5_7.py`:
  - **Correcciones:**
    - §1: «lunas» en vez de «años».
    - §22: «encerrado en la linterna».
    - §42→§305: el marinero ya no paga dos veces.
    - §73: cuatro monedas.
    - §56→§105: pescar exige la caña.
  - **La Rada** (§300, §301, §303):
    - Entrada desde §7.
    - Brena sin fogón; textos ajustados al libro (bote, chinchorro, «anoche»).
    - El aviso de Brena evita el lodo de §10.
    - Tesa (§302) pasa a ser un camino Acantilado (§4) → Cimientos (§10).
  - **El misterio:**
    - Se descarta NUEVO-A, porque §40 ya es el parte.
    - §103 (las dos linternas) desde §50.
    - §104 (hoja arrancada) desde §22, con `m_testigo_cala`.
    - `adv=m_hoja_arrancada` contra Hollin en §33 y §41.
  - **La biblioteca** (§320–328):
    - Entradas desde §77 y §79 (si sabes `orsa_viva`) y desde §51 en el epílogo (`v_fin_faro`).
    - La nave central queda con un máximo de 4 opciones.
    - §327 reescrita (84 palabras).
    - La salida por §328 lleva a §78, o a §88 si sabes `r_codicia`. En el epílogo vuelve al pasillo.
  - Descartados: la barcaza de Gemini (la v5.5 tiene la suya) y sus epitafios (contradicen el libro; la v5.5 tiene los suyos).
- Herramientas:
  - El validador ahora sigue el epílogo y la secuela.
  - El bot tiene rutas para la Rada, el misterio y la biblioteca.
  - Las pruebas del guardado se omiten si el motor no tiene `SAVE_VERSION`.
- Pruebas:
  - Validador: 0 errores. Paridad de parsers en 5 libros.
  - Bot (147 partidas): los 7 finales de victoria aparecen en los 3 modos; victorias Relato 90 %, Pulso 57 %, Táctico 49 %, parecido a la v5.5. Cobertura 116/124.
  - Sin errores de JS.
- Entrega: `dist_ultima/MetaLibro_cenizas_v5_7.html`.
- **Pendiente:**
  - Pantalla de equipo y guardado nuevo (con versión y respaldo) sobre el motor v5.5.
  - Efecto real de `r_parada_sereno` (el Mastín ya usa su único `adv=r_fuego`).
  - Acortar §301, §302, §303 a unas 170 palabras.
  - §7 tiene 5 opciones.
  - Revisar la muerte en §42 justo después de ganar al Carroñero (vista 2 veces con el bot).
  - Arreglar los vecinos del mapa de hexágonos (17 pares, ver diseño de niveles §7).
  - Mapa ilustrado (pausado).

## 2026-11-17 · Pendiente pedido por el autor
- **Cambio futuro (no aplicado):** en las fichas de armas (pantalla de creación, `wpnCard` en template.html), la palabra «Parada» debe decir **«Parry»**. Ojo: «Parada» también aparece en los textos del combate (dial «🛡 Parada», «¡Parada perfecta!», «Parada enemiga», ayuda de la intro). Confirmar con el autor si el cambio es solo en las fichas de armas o en todo el juego antes de aplicarlo.

## 2026-11-17 a 18 · Arena y Prueba de batallas para amigos
- **Prueba de batallas** (página pública para amigos, sin inicio de sesión): 4 clases (Bárbaro, Guerrero, Arquero, Asesino) con historia corta y «Aprendes:»; la clase solo sugiere atributos y **el jugador elige su equipo** (cualidades de cada arma/armadura, «Sugerir equipo»); práctica con muñeco de vida infinita; ruta Sombra → Ballestero → Brujo → Fogata → Mastín → Hollin; historia de cada enemigo; **encuesta solo al final** y «Copiar resultados» para WhatsApp.
- **Arte**: 7 enemigos y 4 héroes sin piso, mismo tono que el fondo, alta resolución, tamaño y posición por personaje; volumen más alto; «Aliento» pasa a llamarse **Estamina**; dial al 40 %.
- **Sistema de daño nuevo (estilo Baldur's Gate / D&D 5e)**:
  - Daño = dado del arma + bonus (Fuerza; Destreza en daga y arco; la mayor en espada corta). Daga 1d6, espada corta 1d6, hacha 1d8, maza 1d6, espada larga 1d8, lanza 1d8, hacha de guerra 1d10, arco 1d6.
  - Táctico: d20 + bonus contra Defensa. Pulso: el dial decide (fuera de zona fallas; Certero = promedio; Crítico = doble del promedio).
  - Defensa: sin armadura 11, ligera 12, media 13 (−1 daño), placa 15 (−1 daño), escudo +2. Vida = 16 + 1,5 × Aguante.
  - El enemigo tira d20 + puntería contra tu Defensa; luego parry (dial / d20+2 con escudo) o esquiva (gasta Estamina). Solo el escudo para proyectiles; por sorpresa casi imposible. Tope: un común no quita más del 50 % de tu vida máxima (sorpresa 40 %). Arco con el enemigo encima: −3.
  - Alcance: arma larga más difícil de parar (−10 % por punto sobre 1). Tiradores ven primero (Ballestero Alerta 10). Velo contra ineludible: solo la mitad.
  - La dificultad cambia vida, Defensa y puntería del enemigo, nunca su daño (`BG.T` en `arena_src.html`).
- **Simulación en el juego** (Pulso / Táctico, vida llena): comunes 83/77 · 53/52 · 32/30 y Hollin 52/48 · 34/44 · 10/16 (Fácil · Normal · Difícil); héroes a menos de 20 puntos entre sí. Tras esa medición se subió algo la vida de Hollin en Normal (sin volver a simular).
- **Pendiente**: ¿curar toda la vida entre combates de la ruta?; medir críticos; volver a pasar el game tester; llevar las reglas finales al juego completo (v5.8) y al documento de armas.

## 2026-12-13 · Claude — motor libro → librojuego
- Creado `ESTADO.md`: estado del repo y plan del motor libro → librojuego (6 pasos), para leer al empezar cada sesión. Actualizado tras subir la v5.5/v5.7, la Arena y la Prueba de batallas.
- Meta fijada por el autor: motor con todas las mecánicas como módulos opcionales. Creado `motor/catalogo_mecanicas.md`.
- Pendiente: que el autor elija la primera mecánica a construir.
- Módulo «cerraduras» (`@lock`): parser JS y Python, motor (`modOn`, `doLock`, `lockHTML`), validador (avisa si el ruleset no lo enciende) y paridad en `test_engine.py`. Encendido en `medieval_magic`; ejemplo en laboratorio §17–§20. Cenizas sin cambios.
- Pendiente: correr `test_engine.py` y `bot_partidas.py` en un equipo con Playwright y Chromium.
- Ganzúa al estilo Skyrim en Pulso (minijuego táctil: ángulo + GIRAR, se traba, vibra y se rompe). 4 niveles (`nivel=`), Destreza ensancha la zona, ganzúas como material apilable. Táctico rompe una al fallar. Probado en Node (sin navegador): paridad 5 libros, validador sin cambios, 30 partidas de humo de cenizas sin errores. Falta probarlo en un teléfono.
- Demo suelta de la ganzúa en `motor/demos/ganzua.html`; el autor la probó y le gustó.
- Laboratorios por mecánica: 8 libros chicos en `motor/labs/` y `tools/build_labs.py` (menú). `build.py` acepta ML_BOOKS y ML_OUT. Probados en Node: 96 partidas, 0 errores.
- Candado de combinación (`code=` en @lock): ruedas táctiles, intentos, pista como recuerdo, runas y ayuda opcional. Parsers JS y Python, validador (avisa si el código no está escrito en el libro), laboratorio lab50. Probado en Node: paridad, validador, 108 partidas de laboratorio y 30 de cenizas sin errores.

## 2026-12-13 · Demo suelta de combinar objetos
- `motor/demos/combinar.html`: página sola, sin el motor, con el estilo del candado. Mesa de 4 huecos, mochila táctil, recetas escritas como `@combine` (ingredientes por nombre o por tipo `#hierba`, `usos=`, `deja=` al gastarse, `conserva=` herramienta, `donde=fuego`, `fallo=quema 1`, `pista=`, `separar=si`), recetario en el diario con «Preparar», descubrir recetas probando, usar y separar objetos hechos. Ajustes de prueba: con o sin fuego, con o sin pistas, fallo «no pasa nada» o «pierdes un ingrediente». Función pura `matchRecipe` lista para el motor. Probada en Playwright a 390×800 sin errores.

## 2026-12-13 · Combinar objetos en el motor (módulo `combinar`)
- `template.html`: directiva `@combine` (recetas de todo el libro en `book.recipes`), etiquetas `#tipo` en `@item`, mesa «🧪 Combinar» en la mochila (hasta 4 objetos), recetario en el diario y en la mesa con «Preparar», «🔥 Preparar» en las estaciones, `usos`, `deja`, `conserva`, `donde` + `fallo=quema N`, `separar=si`, `combineFail` opcional en el ruleset. Apagado salvo `"modules": ["combinar"]`; las recetas de `@station` de Cenizas no cambian.
- `tools/metalibro_parse.py`: el mismo parser. `tools/test_engine.py` compara también recetas y etiquetas.
- `tools/validate_book.py`: avisos de @combine (módulo apagado, ingredientes, etiquetas, estación, pista, conserva, separar, repetidas, 2–4 ingredientes). Lo combinado cuenta como objeto obtenible.
- `motor/labs/lab51_combinar.txt` (medieval_magic ahora enciende `combinar`) y `tools/nodetest/combinar.js` (19 comprobaciones, en `run.sh`).
- Pruebas: `sh tools/nodetest/run.sh` sin errores (10 laboratorios × 12 partidas + combinar 19/19); `validate_book.py --all` sin errores nuevos; `test_engine.py` (Playwright): paridad de secciones y recetas en los 5 libros y en los 10 laboratorios.

## 2026-12-13 · Examinar la escena (módulo `examinar`)
- Ficha en `ESTADO.md`; demo `motor/demos/examinar.html` (sola, con Pulso/Táctico/Relato, Linterna y pista de ajuste).
- `template.html`: directiva `@spot` (n.spots), bloque «🔍 Examinar» bajo el texto, lo encontrado queda escrito en la página, pistas/objetos/oro, `ir=`, `requiere=`, `oculto=`, `prueba=` (Relato sin prueba, Táctico 2d6, Pulso aguja), `trampa=` que nunca mata y `aviso=`. Apagado salvo `"modules": ["examinar"]`; medieval_magic lo enciende para el laboratorio.
- `tools/metalibro_parse.py`: mismo parser. `tools/test_engine.py` compara también los @spot. `tools/validate_book.py`: avisos de @spot y lo encontrado cuenta como obtenido.
- `motor/labs/lab52_examinar.txt` y `tools/nodetest/examinar.js` (17 comprobaciones, en `run.sh`).
- Pruebas: `run.sh` sin errores (11 laboratorios × 12 partidas, combinar 19/19, examinar 17/17); `validate_book.py --all` sin errores; paridad JS/Python en 5 libros y 11 laboratorios. Tierras de Ceniza sin cambios.

## 13-12 · Examinar: la lupa reemplaza la aguja (demo)
- En `motor/demos/examinar.html`, la prueba de Pulso al examinar ya no es una aguja que va y viene: el rincón aparece en penumbra, cada punto de la sección es una figura simple con su nombre, y se arrastra una lupa (va justo sobre el dedo) hasta encontrar un brillo escondido en el punto que pide prueba, antes de que se apague la vela.
- Destreza agranda la lupa (24 + 3 × Destreza px); la dificultad de la prueba acorta la vela (entre 4 y 12 s). Al fallar se ve dónde estaba el brillo.
- Nuevo ajuste de prueba: Destreza 3, 5 u 8. Falta llevar la lupa al módulo `examinar` del motor.
- Ya en el motor: el módulo `examinar` usa la lupa en Pulso (`exLupa`) en vez del dial. Relato y Táctico no cambian. Prueba en Node con dos chequeos nuevos; catálogo y ESTADO al día.

## 13-12 · Examinar: la lupa recorre la ilustración de la escena
- Nueva directiva `@scene archivo` por sección (parser JS y Python) y opción `en=X,Y` de `@spot` (posición del punto en % del dibujo). `build.py` incrusta `assets/scenes/*` como `SCENES`.
- La lupa de Pulso usa la ilustración si existe y pone el brillo en `en=` (con un pequeño desvío al azar); si no hay ilustración, siguen las figuras simples.
- Validador: avisa `@scene` sin archivo, puntos con prueba sin `en=`, secciones con prueba sin `@scene`; error si `en=` no es X,Y entre 0 y 100.
- `assets/scenes/lab_celda.webp`: dibujo de prueba hecho con código (no es arte final) para `lab52_examinar` y la demo, que ahora tiene el ajuste «Con ilustración / Sin ilustración».
- Regla en el catálogo para convertir libros: el prompt de arte de cada escena con puntos nombra cada punto, y luego se anota su `en=`.

## 2026-12-13 · Palancas e interruptores (módulo `palancas`)
- Ficha en `ESTADO.md`; demo `motor/demos/palancas.html` (sola: Pulso con arrastre, Táctico con dados, Relato; pista, aviso de trampa y Fuerza de ajuste).
- `template.html`: directivas `@levers` (n.levers) y `@lever` (n.leverList), bloque «⚙» bajo el texto con las palancas, «Accionar el mecanismo» con «oyes N chasquidos», intentos, trampa que nunca mata y `aviso=`, «Colocar según la pista», `win`/`lose` como botones. En Pulso, el muro de las palancas sobre la `@scene` o piedra dibujada: arrastrar cada mango hasta el tope; las duras resbalan si se mueven rápido (sin dial ni aguja). Apagado salvo `"modules": ["palancas"]`; medieval_magic lo enciende.
- `tools/metalibro_parse.py`: mismo parser y aristas win/lose de `@levers`. `tools/test_engine.py` compara también las palancas. `tools/validate_book.py`: avisos de `@levers` y `@lever`.
- `motor/labs/lab53_palancas.txt` y `tools/nodetest/palancas.js` (20 comprobaciones, en `run.sh`).
- Pruebas: `run.sh` sin errores (12 laboratorios × 12 partidas; combinar, examinar y palancas todo bien); `validate_book.py --all` sin errores; paridad JS/Python en 5 libros y 12 laboratorios; arrastre probado en navegador (rápido resbala, despacio pasa). Tierras de Ceniza sin cambios.

## 13-12 · Palancas: se explica mejor la palanca dura
- Al abrir el muro en Pulso, cada palanca dura dice cuánto pide, cuánto tienes y a qué ritmo moverla («pide Fuerza 9 y tú tienes 5. Muévela muy despacio»), y que con más Fuerza se mueve más rápido. La etiqueta dice «⛓ dura».
- Mientras arrastras una dura, el mango se pone rojo cuando te acercas al límite de velocidad; si resbala, el mensaje dice por qué. Igual en la demo. Chequeo nuevo en `tools/nodetest/palancas.js`.

## 13-12 · Guía de fondos de cada mecánica
- `motor/guia_fondos_mecanicas.md`: ficha de arte por libro (estilo, color, época, materiales, símbolos, prohibido), reglas comunes (zona libre para los controles, sin texto, 3:4) y una plantilla de prompt por mecánica, con Tierras de Ceniza y un ejemplo romano. Falta que el motor cargue `assets/fondos/<libro>/<mecanica>.webp`.

## 14-12 · Los diez acertijos que faltaban
- Marcelo pidió hacer todas las mecánicas seguidas y revisarlas después. Se hicieron las diez en el motor, cada una con su módulo apagado por defecto: `secuencia`, `descifrar`, `mapa_tesoro`, `contrarreloj`, `pistas`, `juicio`, `deduccion`, `trampas`, `oficio`, `dados` (encendidos en medieval_magic).
- Base común en `template.html` (`pzSt`, `pzWin`, `pzFail`, `pzFoot`): intentos, win/lose, trampa que nunca mata con aviso, pista que lo resuelve y premio `da=`. Estado en `G.pz`, que se guarda. La cuenta atrás va en `G.cd` y avanza en `enterNode`.
- Cada una tiene gesto propio en Pulso que se parece a la acción: repisa para ordenar, disco de letras, dedo por la cuadrícula, tarjeta de prueba que se arrastra, fichas a los huecos de la frase, herramienta por un canal, anillo de ritmo, cubilete que se agita.
- Lectores JS y Python iguales (paridad comprobada en los diez laboratorios); el validador revisa cada acertijo (destinos, huecos y opciones de la deducción, pruebas del juicio que existan, cuadrícula del mapa, tipo de cifrado, `@countdown fin`).
- Laboratorios `lab54_secuencia` … `lab63_dados` y `tools/nodetest/acertijos.js` (61 chequeos) en `run.sh`.
- Pruebas: `run.sh` todo bien (22 laboratorios); `validate_book.py --all` sin errores. Sin probar en el teléfono los gestos de Pulso. Tierras de Ceniza sin cambios.


## 14-12 · Cada acertijo sigue a su gemela en el mejor juego
- Marcelo pidió comparar cada mecánica con su gemela en los juegos mejor valorados y basarnos en ellas, como con la ganzúa de Skyrim. Tabla en `motor/referentes_mecanicas.md`.
- Cambios: secuencia como Ocarina (notas, la pista enseña y tú repites); descifrar con glifos como Chants of Sennaar (`tipo=glifos`, `letras=`); mapa como Red Dead 2 (boceto y niebla); contrarreloj como Majora (avisos `mitad=` y `final=`); pistas como Layton (monedas de pista, súper pista); juicio como Ace Attorney (◀ ▶, insistir, solo mienten las frases con prueba); deducción como Golden Idol (palabras que se ganan con pistas); trampa como BG3 (`herramienta=`, `gasta=si`); forja como Kingdom Come 2 y pesca como Stardew; dados como el Farkle de Kingdom Come (`juego=suma` deja el anterior).
- Validador, laboratorios lab54 a lab63 y `acertijos.js` actualizados. Pruebas: `run.sh` todo bien; paridad JS/Python sin diferencias. Sin probar en el teléfono.

## 14-12 · Láminas para todas las mecánicas
- Marcelo pidió mejorar la gráfica de todas las mecánicas. Cada una abre ahora con una lámina dibujada en tinta y pergamino (SVG dentro del motor, 15 en total: cerradura, candado, mesa de combinar, examinar, palancas, secuencia, disco y glifos, mapa, contrarreloj, pistas, juicio, deducción, trampa, forja, pesca y taberna), en tarjeta propia; en las ventanas de Pulso va una franja.
- Dados dibujados con sus puntos, mapa con íconos de cada señal, piezas de la secuencia como losas. El menú de laboratorios muestra la lámina de cada uno.
- `@fondos carpeta` (lectores JS y Python, validador, `build.py`): si existen `assets/fondos/carpeta/*.webp`, reemplazan a las láminas. Prueba nueva `tools/nodetest/laminas.js` en `run.sh`.
- Sin navegador en la sesión: las láminas se revisaron con un rasterizador propio; falta verlas en el teléfono.

## 14-12 · Precuela jugable: etapas 0 y 1 y la primera zona
- Marcelo pidió desarrollar la precuela entera para que sea jugable, al nivel de Sorcery! y Lone Wolf pero con más mecánicas, con movimiento libre por la isla zona por zona, y simular, arreglar y volver a simular hasta que salga limpio.
- Etapa 0: guardado v2 con migraciones, copia `.bak` y rechazo de partidas más nuevas; la trampa del botín ya no mata.
- Etapa 1: reloj de días y fases (`@reloj`, `@tiempo`, `@zona`, cruzar de zona gasta un tramo), eventos por noches, días desde una pista, gente conocida y zona (`@evento`), confianza por personaje (`@afinidad`, «Si Orsa te escucha»), Inteligencia, Carisma y Temple con umbrales, esperar y dormir en lugares seguros.
- Motor nuevo para la apertura: `@decide` (sección invisible que toma la primera opción posible), `@cuenta` (contadores como corazón y don), `@learn elige N` (elegir hechizos en la historia), `@vidamax`, y perder un combate cuyo destino no es un final te deja con 1 de vida en vez de muerto. Todo en los dos lectores, con paridad comprobada.
- Libro: la apertura reemplaza al tutorial de Sorba (§110–§114). Despiertas en el bosque sin lazos (§121–§126), Orsa te rescata y te enseña cuatro días (§127–§132, §159–§182), la isla se abre con el faro cerrado y Orsa aún viva (§184, §185), la noche de las dos luces (§133–§134), la gema en la raíz hueca con sus caminos (confiada, fría, rota o dejada: §135–§137, §183, §186, §198, §199) y Hollin de noche (§138–§139, §189–§196). Aprendiz o deudor se gana; se quitó Sangre de Orsa. Magia y vínculo ya no se eligen al crear el personaje.
- Validador: `@decide` sin opción final libre es error; avisa de opciones «Si …» sin condición entendida; `prologue` en el ruleset para escenas lineales a propósito.
- Simulación (`tools/nodetest/cenizas_sim.js`): 3 rondas. Ronda 1: §135 siempre iba al agujero vacío (faltaba texto en las opciones de `@decide`), perder contra el perro de la apertura mataba, casi todos salían deudores (umbral de Orsa muy alto). Ronda 2: partidas largas sin final; se comprobó que toda sección llega a algún final. Ronda 3 (2 semillas × 500): sin errores ni atascos.
- Pendiente: probar en el teléfono (no había navegador en la sesión); finales 36–39 no llegan a la barcaza; combates fáciles demasiado fáciles en Táctico (`balance_check.py`).

## 14-12 · La portada es un libro que se abre

- Con `portada` en el ruleset (solo Ceniza), el menú de crear personaje se cambia por un libro: tapa gris con broche de brasa, índice (Continuar, Nuevo libro, Finales vistos, Cómo se juega, Ver la invocación, Ajustes y partidas), página «Cómo quieres leer» (modo y dificultad) y ficha.
- Invocación: cuatro versos que se escriben letra a letra; la primera vez la primera línea no se salta. Brillan tres palabras (ceniza, página, sangre); la que tocas se guarda como pista `v_palabra_*` y §121 la recuerda.
- Viaje: animación en lienzo, provisional hasta las ilustraciones: las letras giran hacia un remolino de brasa, caes entre troncos quemados con ceniza subiendo, golpe, «Despiertas.». Con movimiento reducido, solo un fundido.
- Corregido: la dificultad elegida al crear no llegaba a la partida.
- El validador da por entregadas las pistas de la portada. Prueba nueva `tools/nodetest/portada.js`.

## 14-12 · Sin arma al empezar

- La ficha ya no pide arma (`weaponAtCreation: false` en el ruleset): solo nombre, género y atributos. Sin oro ni comida al inicio (`startGold` 0, `startItems` vacío); el oro de una partida baja unos 10.
- §121: despiertas con las manos y los bolsillos vacíos. El claro del muerto (§124) va antes del perro: el perro llega por el olor del cadáver (§123). Peleas con el hacha corta, con una rama quemada (§197, nueva) o con las manos. La ventaja contra el perro es el pan del muerto.
- Motor: la primera arma que recoges se empuña sola. `newGame` no da arma inicial cuando el ruleset lo apaga.
- Simulación 2×500: sin errores ni atascos. Hollin y el Mastín matan más que antes (las armas de clase llegan con la biblioteca): queda para la etapa de equilibrio.

## 14-12 · Atributos fijos en 4, experiencia y niveles

- La ficha pide solo nombre y género: los siete atributos empiezan en 4 (`creation.mode: fixed`), sin tirada ni reparto. Vida 18, Aliento 4.
- El combate se centra en 4 (`combat.center`): `dS()` desplaza los atributos en las fórmulas calibradas para 6, así que un personaje nuevo pelea como antes pelaba uno promedio.
- Experiencia: prueba o peligro superado +1, combate ganado +2 (Hollin +5), pista de misterio nueva +1, misión cumplida +2. Niveles a 5/12/21/32/45: cada uno da +2 de vida máxima y un punto.
- El punto se reparte al dormir, en «El diario de la noche», bajo el texto de la sección. Tope 10 por atributo. Aguante también sube la vida.
- Pendiente para la biblioteca: la clase suma +2 a sus dos atributos clave y permite mover hasta 3 puntos una vez.
- Simulación 2×500: sin errores ni atascos. Nivel mediano 4 al terminar y 5 en finales de victoria, con media isla escrita; el resto de la isla debería llevarlo a 6. Muertes: Mastín ~50, Hollin ~45 de 500.
- Pruebas nuevas: `tools/nodetest/niveles.js`.

## 14-12 · La clase se elige en la biblioteca

- Nueva mesa de los tubos (§329): cuatro tubos con noticias de las órdenes del continente (§330–§333; cada uno gasta un tramo y da una memoria) y un cajón con cuatro discos de cobre (§334). Tomar un disco (§335–§338) da la pista `c_guerrero`, `c_arquero`, `c_asesino` o `c_mago` y la clase, una sola vez.
- Motor: `ruleset.classes` con los dos atributos que pesan. La clase suma +2 a cada uno (`classBonus`, sin pasar del tope) y abre un cambio único de hasta 3 puntos (`classMove`): panel «El sello de tu orden», con «Así me quedo» para cerrarlo. La ficha muestra la clase junto al nivel.
- Falta: el rango extra por la preparación de cada clase, la mesa de estudio del mago y los otros dos caminos a la biblioteca.
- Pruebas: `tools/nodetest/clase.js` (17). Simulación 500: sin errores ni atascos.

## 2026-12-14 · Claude (rescate de Nemotron)
- Respaldo tal cual de los cambios locales de Nemotron: commit c36f1da (etiqueta `nemotron-respaldo`).
- Rescatado y arreglado en `template.html`: error de sintaxis (`return g.}`), `avatarSize` doble, `frame()` y `AFF_NAMES` borrados, viaje por mapa que pasaba el índice de opción como sección, día que avanzaba dos veces, comida que nunca se gastaba (qty NaN), mensajes con HTML que salían escapados, máquina de escribir que mezclaba letras al redibujar.
- Queda activo: máquina de escribir (respeta «reducir movimiento»; no reescribe al redibujar), avatar que camina por el mapa, 10 ranuras de guardado con respaldo, historial de decisiones, mejoras de accesibilidad (ARIA, foco).
- Queda apagado hasta decidir: viaje con comida y fatiga (`RULES.travel`), deshacer (`RULES.undo`), viaje rápido (`RULES.fastTravel`, aún sin efecto real), mapa ilustrado (SVG en `assets/map/`, sin botón).
- Descartado: reparto de puntos, oro 10 y precios nuevos (chocan con «atributos fijos en 4» y «sin nada al empezar»); §200–§210 (copias de §1–§10); `{o|a}` → `o/a` (rompe el género).
- Libro: §187b/§187c → §195/§200 (vigilar el faro, pista m_luz_roja); @evento m_luz_roja misma noche; pista m_tararea.
- `tools/simulate.js`: usa su propio combate, no el motor; sus cifras no valen hasta compararlas.
- Pendiente: 2 pruebas de guardado de `test_engine.py` fallan desde antes (Duet cambió a «sección movida → vuelve al comienzo»); decidir si se activa el viaje con comida.

## 14-12 · Claude · Fuera las ilustraciones, prompts para Gemini
- Marcelo pidió eliminar las ilustraciones actuales y todo lo que las nombra, y dejar un documento con prompts para hacerlas después con Gemini, cuando la historia y las secciones estén cerradas.
- Quitadas 84 imágenes (`assets/enemies` 21, `items` 38, `tiles` 12, `tokens` 2, `battle` 3, `heroes` 4, `spells` 4) y 16 dibujos SVG hechos a mano en `template.html` (4 retratos y 12 objetos, más el alias del ahogado de la cala). Queda `assets/scenes/lab_celda.webp` (laboratorio del motor). El historial de git guarda todo.
- El motor ya tenía respaldo para todo: sin retrato no muestra imagen, el mapa dibuja hexágonos y la ficha como rombo. El libro pesa ~545 KB en vez de ~2 MB.
- Otros libros de prueba (laboratorio, castelmar, bruma) usaban algunas casillas e iconos; ahora muestran el respaldo.
- Nuevo `assets/LEEME.md` con nombres, carpetas y tamaños. Prompts en el Claude Doc «Tierras de Ceniza: prompts de ilustraciones para Gemini».
- Pruebas: `build.py cenizas` bien, `validate_book.py --all` sin errores, `run.sh` todo bien, las 124 secciones se abren en los tres modos. Sin probar en el teléfono.
- Pendiente: Marcelo decide si junta el cambio; quedan sin tocar el arte de la Arena (`tools/arena/art`) y las versiones viejas en `dist_ultima`.

## 2026-12-14 · Claude (motor de texto sin ilustraciones)
- Unida la rama de Duet que quitaba las imágenes de Tierras de Ceniza; además fuera `assets/scenes`, `assets/map` y las 15 láminas dibujadas de las mecánicas (PZART).
- En su lugar: personaje presente como «👤 Nombre»; en combate, icono del enemigo según su nombre (🐺 perro, 🌫 sombra, 🗿 espantajo, 👤 otros) y 🧍 para el jugador. Las mecánicas ya llevaban icono y nombre en su cabecera.
- Todas las mecánicas siguen: @scene sigue funcionando (la lupa y las palancas usan fondo liso). Prueba nueva `tools/nodetest/sin_imagenes.js` (15 laboratorios × 2 modos sin `<img>`).
- Guardado vuelve a versión 2 (la v3 de Nemotron solo añadía campos sin uso). `test_engine.py` actualizado al comportamiento de Duet: sección quitada → vuelve al comienzo; copia .bak avisa con un toast.
- dist/index.html pasa de 2,16 MB a ~0,5 MB.

## 2026-12-15 · Claude (intro Omni Book)
- Marca: **Omni Book** (motor que genera historias); Tierras de Ceniza es el primer libro. Título de la página: «Omni Book · Tierras de Ceniza».
- Portada según los dibujos del autor: universo (estrellas y nebulosa en canvas) → cubo-libro OMNI BOOK con uróboro flotando → al tocarlo crece → libro abierto: título a la izquierda, menú a la derecha (en teléfono una página arriba y otra abajo).
- Menú: Continuar (si hay partida), Nuevo, Cargar (nuevo: última partida y ranuras), Finales vistos (desde aquí se vuelve a leer la invocación), Cómo se juega, Opciones.
- Nuevo → modo → ficha → invocación (palabras que arden) → agujero negro que se traga las letras y al lector → caída → «Despiertas».
- Ranuras de guardado ahora por libro (`bkey()+':slot:N'`).
- Todo con código, sin imágenes; con «reducir movimiento» no hay animación.

## 2026-12-15 · Claude (mapa de tinta estilo Sorcery! + universo de letras)
- Nueva directiva antes de la primera sección: `@lugar Nombre | en=X,Y | icono=🗼 | dentro=Otro | pista=id` (JS y Python iguales; el validador avisa lugares sin @lugar, dentro= inexistente y coordenadas fuera de 0..100).
- Con @lugar, el mapa es la pantalla principal: la figura (peón de tinta) se arrastra por los caminos o se toca el destino (globo con el texto de la opción y «Ir»); al llegar se abre la página del lugar encima; «🗺 Ver el mapa» la cierra y «📖 Lugar» la vuelve a abrir.
- Las opciones que cambian de lugar del mapa salen de la página y se juegan en el mapa; las salas con dentro= se juegan en la página del lugar al que pertenecen (p. ej. todo el interior del faro dentro de «Puerta del Faro»).
- Niebla de tinta que se aparta alrededor de lo visitado; destinos sin visitar se ven como «?»; `pista=` revela un lugar en el mapa al conocer la pista. Libros sin @lugar siguen con el mapa de hexágonos.
- `books/cenizas.txt`: 26 lugares con coordenadas iniciales (sacadas del mapa de hexágonos; el autor debe moverlas para que calcen con su isla) y 23 salas dentro.
- Portada: el universo ahora es de letras flotando (las de la invocación y el título), con algunas que brillan.
- Prueba nueva `tools/nodetest/mapa_tinta.js`; `test_engine.py` compara @lugar entre JS y Python.

## 2026-12-15 · Claude (libro OMNI BOOK animado)
- Video de Gemini (fondo verde) recortado: `assets/omnibook/libro.webm` (VP9 con transparencia, 388×400, bucle de 9 s con fundido, 410 KB), `libro.webp` (cuadro fijo, 37 KB, para Safari/iPhone y «reducir movimiento») y `zumbido.ogg` (sonido del video, 59 KB, suena al tocar el libro si la música está encendida).
- `tools/build.py` los incrusta como `OMNI`; si no están, vuelve el cubo dibujado con código.

## 2026-12-15 · Claude (intro completa con los videos de Gemini)
- `assets/omnibook/`: `libro.webm` (libro cerrado flotando, bucle), `abrir.webm` (se abre, 5,4 s), `libro.webp` y `abierto.webp` (cuadros fijos), `abrir.ogg` (sonido de apertura), `fondo.webp` (galaxia de fondo, 44 KB). Los dos videos usan el mismo encuadre (1120×720 del original), así que el libro no salta al pasar de uno a otro.
- Portada: galaxia de Gemini detrás (gira y respira muy lento) + vía láctea de letras encima, alineada con la galaxia; libro cerrado animado; al tocarlo suena y se abre; al terminar, el menú aparece escrito en las páginas en blanco (izquierda: Omni Book y título; derecha: el menú). En teléfono la cámara se acerca a la página derecha y el título va arriba.
- Sin video (Safari/iPhone, «reducir movimiento»): imagen fija que flota y late, y al tocar se funde con el libro abierto. Si un visor bloquea las imágenes, vuelve el libro dibujado con código.
- dist/index.html ≈ 2,3 MB.
- (10:30) Videos del libro a la resolución completa del original (1120×720, 24 cuadros/s): más nítidos en teléfono. Sin sonido en la intro (fuera `zumbido.ogg` y `abrir.ogg`). dist/index.html ≈ 4 MB.
- (10:50) La tapa ya no se corta al abrirse: recorte de los videos ampliado a 1240×720 (la tapa llega a 48 px del borde del original). En teléfono el libro se achica mientras se abre para caber entero, y la «cámara» lo sigue (el libro abierto queda a la izquierda del centro). Transición más suave: destello del uróboro al tocar, fundido al primer cuadro de la apertura y luego reproduce.
- (11:00) Del último cuadro de la apertura al libro quieto sin saltos: el aviso «Toca el libro» ya no empuja el libro (antes quedaba 38 px más abajo en el índice) y el paso al índice mide dónde terminó el libro y anima desde ahí (en teléfono, el acercamiento a la página derecha). El texto del menú aparece con un fundido.
- (11:10) Menú escrito como tinta sobre las páginas (mezcla «multiplicar», tinta sepia con un leve corrido, título en tinta roja). Las letras de la galaxia ahora giran como un disco rígido alrededor del núcleo, inclinado igual que la galaxia de fondo (una vuelta cada ~5 min); las del lado cercano se ven más grandes y brillantes.
- (11:15) Bucle del libro flotante sin doble imagen: en vez de fundir el final con el comienzo (se veían dos libros encimados), se cortó el video entre dos cuadros casi idénticos (1,88 s y 6,79 s del original) con un fundido de solo 4 cuadros; el salto del bucle es como un cuadro normal. 4,9 s, 800 KB.
- (11:20) Libro abierto más grande en computador (hasta 118 % del ancho o 190 % del alto de la pantalla; crece mientras se abre). Números del menú más adentro de la página derecha; el bloque del título cabe en la página izquierda (sin invadir la tapa). Tinta un poco más absorbida por el papel.
- (11:25) Computador: el libro abierto ya no se corta ni aparece barra de desplazamiento (tamaño limitado a 110 % del ancho / 150 % del alto; sin desplazamiento en portada e índice). Probado en 1163×720, 1457×782 y 1920×1000. Teléfono: el libro se achica rápido al abrirse (se ve entero), muestra el libro abierto completo un momento y luego enfoca la página derecha.

## 2026-12-23 · Claude (La Madriguera, mazmorra de muestra)
- Idea del autor: cada mecánica entra según el lugar del mapa. Primera mazmorra: **La Madriguera** (§400–§421), bajo «Interior del Bosque» (§3). «Bajo las Raíces» NO es del bosque: es la cámara de Orsa bajo el faro (§51) y no se toca.
- Historia: los perros de ceniza nacen de una perra de farero que espera a su dueño. Se la puede matar (Colmillo de la Madre, daga 4) o dormir (Collar de farero: el mastín del balcón deja pasar, §28 → §421 → §31).
- Módulos encendidos en `ashlands.json`: `examinar` (galería), `trampas` (cepos), `combinar` (raíz pálida + sebo = Cebo blanco).
- Enemigos nuevos: Perro ciego de ceniza (débil si sabes que es ciego), Maraña de raíces (débil a hachas), Madre de ceniza (débil con el cebo). Perder ahí no mata: te sacan a la boca (§415).
- Motor: mapa propio por región (`@lugar X | dentro=Y | en=X,Y`, título con `mapa=` en Y). Es la base del mapa grande por secciones.
- Prueba `tools/nodetest/madriguera.js` (25). El bot de `cenizas_sim.js` ya examina, combina y desarma.
- Medido con el bot (modelo simple de combate): Madre de ceniza ≈ 80 % de victorias. Hollin pasa de ≈ 19 % a ≈ 23 % de derrotas: vigilar.
- Pendiente detectado: `sequel()` no lleva al libro 2 los atributos ganados, nivel, experiencia, puntos ni clase.

## 2026-12-23 · Claude (correcciones de historia)
- Lectura completa del libro y simulación. Corregido, con prueba en `tools/nodetest/historia.js` (26):
  - La visita nocturna de Hollin (§138 y siguientes) estaba muerta: el @evento pedía y prohibía la misma pista (heredado de Nemotron). El validador ahora lo marca como error.
  - §195/§200: vigilar el faro la primera noche ya no adelanta la luz roja; la luz flaquea y alguien la sostiene (pista m_luz_flaquea).
  - §178: Orsa decide por lecciones (don 3) y corazón, no por Inteligencia. Vuelven §180 y §181 y la gema fría.
  - Pistas con un solo significado: salvar al marinero = q_marinero_ok, robarle = marinero_muerto, §163 = r_fuego_ajeno. r_compasion, r_codicia y r_escucha ya no se mezclan.
  - Noche del apagón: apagón → bajan dos luces → una hora → luz roja (§133 y §103 coinciden).
  - Regalos reales: Silbato de hueso (§304, ventaja contra el mastín) y suelas de Ilmo (§306, evitan el peligro del muelle).
  - Tesa, Sorba, linterna de Ember, poza y mastín según lo ya ocurrido. Menores: §6, §128, §190, §324.
- Motor: `{si:a+!b|texto}` (varias pistas, `!` = no la sabes) y `adv=` admite varias opciones con coma.
- Pendiente del autor: final nuevo para devolver la gema a la lente (lo promete la nota de §137).
- Medido en simulación: una partida ganada lee ≈ 10.000 palabras y pisa ≈ 110 secciones de 235; el libro entero tiene ≈ 19.600 palabras.

## 24-12-2026 · Omni Book Editor, primera versión (rama claude/omnibook-editor)
- Editor visual en un solo HTML: secciones, opciones con condiciones, reglas, notas para Claude, avisos, probar desde cualquier sección y bocetos con pedido para Gemini.
- El libro sigue siendo el mismo .txt; combina cambios de ambos por sección. Directiva nueva `@nota` (el juego la ignora).
- Herramientas: tools/build_editor.py, tools/libro.py. Prueba: tools/nodetest/editor.js. Guía: motor/GUIA_EDITOR.md.

## 24-12-2026 · Prueba: hojas que se dañan (motor/demos/hojas_danadas.html)
- Idea del usuario: cada personaje es una hoja dibujada que se deteriora al perder vida. El daño se acumula (golpes, veneno, fuego), curar borra parte, y al morir la hoja arde.
- Medidas acordadas: cuerpo 1200×1600, busto 1200×1200, fondo 1600×1200. Un solo dibujo por personaje; hora, bruma, estados y daño son capas por código (WebGL).
- Estilo propuesto: figura negra de cerámica antigua, con adornos inventados de la isla. Aún es prueba: no está en el juego.
- Personajes de ejemplo: 20 en cuerpo completo y busto (motor/demos/personajes.js), según lo que dice el libro. Son guía de estilo; los definitivos los dibuja el usuario. Armar: tools/build_hojas.py → dist/hojas.html.

## 24-12-2026 · Prueba: escena fija y libro que se escribe (motor/demos/escena_libro.html)
- Idea del usuario, como en Sorcery!: arriba la escena con las hojas dibujadas; abajo la página, donde el texto se escribe palabra por palabra y dispara lo que pasa arriba (marcas ⟦x⟧).
- Las mecánicas aparecen en la página, después del texto. Barra fija abajo solo con vida, hora, Mochila, Diario y Mapa.
- En pantalla ancha, escena a la izquierda y página a la derecha.
- Código compartido: hojas_trazo.js, personajes.js, hojas_motor.js. Armar: tools/build_hojas.py → dist/escena_libro.html. Aún no está en el juego.
- Corregido: el Perro de ceniza no tiene ojos (§123).
- Costura como en Sorcery!: cada trozo de texto es un papel que llega, una aguja lo cose al anterior con hilo rojo y luego se escribe. Lo elegido queda cosido como tira; las opciones son papeles sueltos.

## 24-12-2026 · Prueba: carta y brújula (motor/demos/carta.js, dentro de escena_libro)
- Carta topográfica con cuadrícula, curvas de nivel, escala y rosa. Al tocar un lugar da rumbo, contrarrumbo, distancia, pasos, desnivel y cuadrícula: todo calculado de las coordenadas.
- Marcha: se fija el rumbo girando la brújula o el horizonte (el faro y el humo salen en su rumbo real). Error pequeño = llegas al lado; grande = llegas de verdad a otro punto, pierdes 1 de vida y vuelves a tomar rumbo.
- Escala de prueba: 1 unidad de mapa = 20 m; paso = 0,75 m.
- PENDIENTE antes de llevarlo al juego: los @lugar no calzan con §140 («faro al norte, humo de la choza al sur, mar al este»). Hoy la choza queda al NNE del bosque. Hay que recolocar los 26 lugares.

## 24-12-2026 · Pruebas: menús, recorrido libre, planos y runas (no están en el juego)
- motor/demos/menus.html: los 16 menús en papel cosido. Nuevos respecto del juego: tamaño de letra y velocidad del texto; opciones separadas de la Ficha.
- motor/demos/recorrer.html: isla vista desde arriba con camino libre (tocar o arrastrar la figura), línea segmentada, niebla, riscos, zanja, zarzas y pantano. Bloqueos con salida: tablón o runa de fuego.
- Casas en plano (choza y faro) definidas en motor/demos/lugares.js con rectángulos: salas, puertas (llave, viga, grieta), muebles con objetos a la vista, ganzúa (mismas reglas del módulo cerraduras), tablas podridas, alambre y perro ciego que se guía por el ruido. Tiempo: los enemigos solo avanzan cuando te mueves o esperas.
- Sierpe de papel plegado que da vueltas a la isla; si pasa cerca de la orilla, ola y -1.
- Runas (motor/demos/runas.js): 6 poderes del reglamento, un trazo cada una; 5 piedras en la isla y 1 en el faro. Trazo limpio cuesta 1 menos. Alternativa: tocar la runa.
- Armar: tools/build_hojas.py → dist/menus.html, dist/recorrer.html.

## 24-12-2026 · Prueba: La Rada, casas de papel y carta táctica
- motor/demos/pueblo.js: el pueblo alrededor de una bahía. Del libro: Fogón de Brena (quilla volcada), Astillero de Ilmo, Garita del Sereno, Muelle Roto, Refugio del Contrabandista. Inventado para la prueba: Cuartel abandonado (Brena era fogonera del cuartel, §300), dos casas cerradas, el rincón de Tesa en casa de Brena, pozo y cercos.
- Casas de papel plegado que se abren; planos nuevos: brena, ilmo, cuartel (peligroso), cueva (tienda con precios de §46). Gente con horario día/noche y retrato al hablar.
- motor/demos/tactica.js: cuadrícula, alturas, escala, rumbo, contrarrumbo, distancias, pasos, desnivel, perfil del terreno y línea de vista reales. Ejercicio de ubicación con dos señales (resección): error máximo por redondeo 51 m en 200 posiciones, tolerancia 100 m.
- Rumbo pedagógico del usuario: el juego debe enseñar lectura de mapas, lectura comprensiva, deducción y filosofía a través de las mecánicas.

## 24-12-2026 · Prueba: diario, deducción y aptitudes (motor/demos/diario.js, dentro de recorrer)
- Diario en dos partes: «Mis vivencias» (relato en primera persona, por día; la voz cambia con la mejor aptitud) y «Lo que sé» (vi / me dijeron / creo).
- Deducir: se unen dos notas con hilo y se elige qué se sigue. Las conclusiones falsas se aceptan y quedan escritas; se descosen al unirlas con la nota que las contradice. «Todavía no se sigue nada» es una respuesta válida.
- Caso: qué pasó la noche en que se apagó el faro. Al final se escribe la frase y se juzga a Hollin (tres respuestas, ninguna correcta). Revela el giro de la trama.
- Aptitudes: se eligen dos (6), el resto 4. Fuerza forzar; destreza ruido y ganzúa; aguante vida; suerte oro; inteligencia hilos sueltos y contradicciones; carisma testimonios y precios; temple miedo ajeno y coste del fuego. Al dormir sube la más usada (3 usos). En el juego real todas empiezan en 4: decidir.
- Textos nuevos por aprobar: vivencias, confesión de Hollin, «no lo vi, lo oí» de Tesa, una frase de Sorba.
- El motor ya tenía @deduce y juicio (14-12), sin uso en cenizas.

## 24-12-2026 · Prueba: vuelve la costura y el diario es un pergamino
- recorrer.html: la página ya no se reemplaza; cada papel nuevo se cose con aguja e hilo al anterior y lo elegido queda como tira. Se había perdido al integrar el mapa.
- «Mis vivencias» es un pergamino enrollado: cada vivencia es un trozo con su dibujo, cosido delante del jugador al abrir el diario. Las ideas descosidas quedan tachadas con hilo.
- Corregida la ganzúa (una variable tapaba las aptitudes).

## 24-12-2026 · Prueba: batalla, acertijos, La Madriguera y runas por pistas (rama claude/omnibook-capitulo1)
- motor/demos/batalla.js: pelea en escena fija con las hojas que se dañan. Mismas fórmulas del motor. Nuevo: el enemigo muestra un gesto (salta → esquivar, muerde → parar, duda → adelantarse). Tres modos: Pulso (aguja), Táctico (d20), Relato (solo lectura). Vida de los enemigos subida para que duren 3 a 6 turnos. Caer lleva a la choza de Sorba (§126) o a la boca de la madriguera (§415), nunca reinicia.
- Medido con bot (90 peleas por caso, vida 18): perro y ciego ≈ 100 %, Madre en Táctico 38 / 58 / 62 % leyendo bien 33 / 70 / 95 % de los gestos; después se bajó su vida de 34 a 30 sin volver a medir.
- motor/demos/acertijos.js: discos de la armería (538: platos, camas, rayas), canto de las horas del Sereno (memoria → Silbato), caracolas de Tesa (orden), marcas de tiza (descifrar) → entierro con rumbo y distancia reales, compuertas del faro (chasquidos).
- La Madriguera (§400–§418) como plano: 7 salas, cepos, perro ciego, Raigón (+2 vida), la Madre (matar o dormir con cebo).
- Las runas ya no salen en el mapa: se piden pistas a la gente y se llega por rumbo y distancia. La primera pista es un papel con la propia letra del protagonista (idea nueva, por aprobar).

## 24-12-2026 · Capítulo 1 completo de prueba (rama claude/omnibook-capitulo1)
- motor/demos/inicio.js: portada (libro y galaxia del juego real, sacados de template.html y assets/omnibook al armar), nombre y género, reparto de aptitudes, modo y dificultad, invocación, caída vista desde arriba sobre la isla, §121, el claro del muerto (§124), menú, ficha, opciones, guardado automático y tres marcas, finales vistos.
- Aptitudes: 4 en cada una y 4 puntos libres (mínimo 2, máximo 8). Moldes: Brazo firme, Paso ligero, Ojo que lee, Fuego quieto; también al azar.
- Se empieza sin arma: el hacha está en el claro; el arpón, en la armería del cuartel.
- Cierre: tres sellos (Verdad, Decisión, Salida). Tras el juicio se decide la luz: soltar a Orsa, dejarla encendida o quedarse. La barcaza (cala al norte de la Rada) pide brea de Ilmo. Se cruza con el diario y un solo objeto; queda guardado en `omni:legado` para el libro 2. El diario se descarga como archivo.
- Medido (120 peleas por caso, arma inicial): Madre en Táctico 48 % leyendo la mitad de los gestos, 69 % leyendo el 85 %. Pulso 97–98 %: quizá fácil.
- `recorrer.html#prueba` salta la portada (para los tests).
- Textos nuevos por aprobar: nota con la propia letra (muerto y barcaza), soltar a Orsa, dejar la luz, sellos.

## 24-12-2026 · Dificultad en la aguja y fichas de papel
- La dificultad cambia zona, velocidad, tirones y golpe fuera de zona (AGU en batalla.js), y la zona de la ganzúa. La Madre en Pulso, medida: Fácil 100 %, Normal 79 %; en Difícil dio 21 % y después se frenó un poco la aguja sin volver a medir. En Táctico: 88 / 64 / 37 %.
- En la isla, el viajero, la gente y los perros son fichas de papel de pie con base (motor/demos/ficha.js), al estilo de un juego de mesa: caminan a saltitos y se levantan al arrastrarlas. En los planos siguen vistos desde arriba.

## 24-12-2026 · Mochila por casillas, clases, equipo y reglas de Omni Book
- motor/demos/mochila.js: mochila de cuero (ilustración recuperada de la Arena, teñida: assets/omnibook/mochila.webp), 6×5 casillas, tamaños por objeto, arrastrar, girar, ordenar, soltar y recoger del suelo; 10 huecos de equipo; recuerdos y llaves en el bolsillo.
- 10 armas con daño, parada, peso, manos y rasgo; escudo; 13 piezas más de equipo; sangrado y veneno; emboscada; Cerco de sal, Ascua viva, Pulso de brasa (runa nueva en la turbera) y Ruego a la brasa.
- Clases al empezar: Bárbaro, Guerrero, Arquero, Asesino (textos de la Prueba de batallas) y Mago (de la biblioteca del libro).
- Paso entre libros: fardo de 9 casillas, arma en mano, recuerdos y hasta 15 de oro (propuesta). `omni:legado` guarda `poder`.
- motor/REGLAS_OMNI_BOOK.md: reglas de la serie.
- Medido (200 peleas): Madre en Pulso 100 / 78 / 32 %, en Táctico 96 / 69 / 40 % (Fácil / Normal / Difícil).
- Corregido: el diario fallaba al anotar una runa usada en pelea.

## 24-12-2026 · Informe de los cuatro expertos y arreglos
- Corregido: el equipo nuevo no aparecía en la isla (la copia limpia se tomaba antes de añadirlo); la luz se podía decidir dos veces; la partida terminada seguía viva; el menú no pausaba; fardo con objetos soltados; tablón sin llevarlo; anillos repetidos; carreras al entrar y con la ganzúa; el guardado ya incluye perro, sierpe, «Despacio» y charlas, y se separa por libro.
- Combate: vuelve «Recíbelo» (recupera aliento), la parada del enemigo (Pulso) y las tiradas de muerte (Táctico, una vez por pelea). Con arco, esquivar sirve contra una mordida. Daga 2 y Colmillo 3 de daño. Leer mal pesa más en Táctico. En Relato cuentan el arma y la clase.
- Pantalla: en pelea la hoja ocupa el 60 % y las acciones van en dos columnas; Mochila y Runas funcionan durante la pelea; Runas aparece al aprender la primera; confirmación antes de decidir la luz; el libro enseña a medir en la carta y explica el primer gesto mal leído.
- Prueba permanente: tools/prueba_capitulo1.py (13).
- Medido, Madre (200 peleas): Pulso 100 / 76 / 30 %, Táctico 94 / 79 / 57 %.
- Pendiente de decidir con Marcelo: Orsa viva y sus días de enseñanza, Ember, marinero, Mastín; libro como texto con el mapa nuevo; enemigos según el poder.

## 24-12-2026 · Experiencia y lectura en voz alta (solo anotado, sin construir)
- Marcelo decide que dormir no suba puntos: se crece por experiencia. Propone medirla por palabras leídas y leer en voz alta para que el juego marque las palabras. Detalle y viabilidad en motor/REGLAS_OMNI_BOOK.md, sección Experiencia. El capítulo actual todavía sube al dormir.

## 24-12-2026 · Decisiones de Marcelo y prueba de voz
- Las clases se eligen en la biblioteca. Al empezar solo se ordenan las aptitudes: 4 de base y 4 puntos libres. Ya está en el capítulo; falta poner la biblioteca en el mapa para que haya clases.
- Leer en voz alta: optativo en los tres modos; en silencio por defecto.
- motor/demos/voz.html y voz.js: prueba de dos páginas. Compara lo oído con el texto conocido, tolera acentos y errores, no guarda audio. Con errores simulados de 10 a 35 % se termina la página entre el 88 y el 100 % de las veces; hablar de otra cosa no la avanza. Falta probar con una voz real.

## 26-12-2026 · Claude · Las 12 decisiones del 26-12 en el código (rama claude/decisiones-26dic, sale de claude/omnibook-capitulo1)
- Marcelo aceptó las 12 recomendaciones del Claude Doc «Decisiones abiertas de Tierras de Ceniza» y pidió aplicarlas. Nada se unió a main.
- **1. El juego es el Capítulo 1:** docs/COBERTURA_CAPITULO1.md compara por zona qué partes de cenizas.txt ya están. Unir la cadena de ramas a main espera su sí.
- **2. Cinco clases:** motor/demos/biblioteca.js. Losa con plomada en los cimientos del faro → archivo (§320–§338): censo y Sello de plomo, mapa de piedra y Carta de pizarra, libro encadenado (cal; el medallón la evita), escriba con Voz de las cenizas (+4 oro), grieta del descanso de Ember (sello o abrigo), mesa de cinco tubos y cajón de discos. El disco suma +2 a dos aptitudes (tope 10) y abre un cambio único de hasta 3 puntos. Bárbaro = Clanes del Páramo Alto, Fuerza y Temple (texto nuevo, por aprobar). En el libro: §329 y §334 con cinco, §339 y §340 nuevos; rulesets/ashlands.json con la clase barbaro. Validador: 0 errores.
- **3. Experiencia:** motor/demos/experiencia.js. Dormir ya no da puntos. Lectura 1 cada 500 palabras nuevas (cada página una vez, con tiempo mínimo en pantalla: 1,2 s + 0,12 s por palabra, tope 15 s), notas nuevas +1, runas +1, ideas que se sostienen +2, ideas descosidas +1, acertijos +2, juicio acertado +3, luz +2, barcaza +1, peleas 2/1 (Madre 4). Niveles a 5/12/21/32/45: +2 vida y 1 punto, que se pone en la ficha (barras hasta 10). En pelea se sube al terminar. Todo vive en caso (guardar y cargar no cambian).
- **4. Finales a la barcaza:** el farero todavía no cruza; las opciones para que zarpe (y §38, §39 y el final de la gema) están en docs/propuestas/PROPUESTAS_26DIC.md, por decidir.
- **5. Paso entre libros:** template.html, sequel() lleva atributos, vida máxima, nivel, experiencia, puntos, clase y cambio pendiente; pasan el arma empuñada, los especiales y 9 objetos más; llaves no; oro hasta 15. poderDe() al salir; mkCombat ajusta vida, daño y habilidad según el poder antes de la dificultad. Probado en jsdom: poder 12 → enemigo de 20 de vida pasa a 32, daño +2, habilidad +1. El legado del Capítulo 1 ahora guarda nivel, experiencia, puntos, clase y Ember.
- **6. Orsa, Ember, marinero, Mastín:** sin cambios; la biblioteca usa lo del libro (§326–§327).
- **7. Textos por aprobar:** la nota con la propia letra va primero (los tres sitios, en PROPUESTAS_26DIC.md).
- **8. 26 lugares:** propuesta en docs/propuestas/lugares_26.png y en la tabla de PROPUESTAS_26DIC.md, sobre la isla ilustrada y según §140. Marcelo las ajusta.
- **9. Equilibrio:** el Capítulo 1 ya no curaba toda la vida entre combates (solo junto al fuego, comida y tisanas). Medido con un bot nuevo en jsdom (tools-js fuera del repo; jugador que lee bien el 70 % de los gestos; en Pulso, error de toque de 70 ms + 120 ms × tirones), Hacha corta, 60 peleas por caso:
  - Madre, vida 18 / 22 (nivel 1 / 3): Pulso 93–97 / 48–55 / 7–8 % (Fácil / Normal / Difícil); Táctico 87–92 / 60–73 / 40–55 %; Relato 100 / 90–98 / 73–95 %.
  - Perro, vida 18 / 22: Pulso 100 / 98–100 / 70–73 %.
  - No se tocaron números: Pulso depende del modelo de mano y hay que probarlo en el teléfono. Hollin no pelea en el Capítulo 1.
- **10. Mecánicas por lugar:** anotado en las reglas.
- **11. Ilustraciones:** assets/LEEME.md al día; estilo fijado, las de hoy provisionales.
- **12.** «Parada» en la aguja de defensa (batalla.js). Deshacer ya estaba apagado. Técnica de voz al empaquetar. Comercio: tres opciones en PROPUESTAS_26DIC.md.
- motor/REGLAS_OMNI_BOOK.md: las propuestas pasan a decididas.
- Pruebas: tools/prueba_capitulo1.py tiene 25 (antes 13). Aquí no hay Chromium; se corrieron con jsdom y un canvas falso, todas pasan.
- Publicado para probar en el teléfono: artifact «Tierras de Ceniza · Capítulo 1». «Guarda tu diario» no descarga dentro del visor de artifacts (ya pasaba).
- Pendiente: respuestas de Marcelo a PROPUESTAS_26DIC.md; probar en el teléfono; unir a main con su sí; la Arena (prueba aparte) aún dice «Parry».

## 26-12-2026 (mediodía) · Claude · Marcelo aceptó las seis propuestas (rama claude/decisiones-26dic)
- **Nota con la propia letra:** aprobada; sale una sola vez, junto al muerto del claro (se quitó de `llegada`, que es la entrada de prueba).
- **Farero (Capítulo 1):** «Sube tú al pedestal» = tres noches de luz; Hollin sube a relevarte y bajas a la barcaza como en los otros finales. Todos los finales cruzan (`fin` ya no tiene rama sin cruce). Sello de Decisión: «Fuiste la luz tres noches, hasta que Hollin te relevó».
- **Libro:** §36–§39 dejan de ser finales y bajan a la cala (§88 si sabes marinero_muerto; si no, §78), como §77. §36 ya no dice que no te irás; §38 es el relevo (pista r_relevo); §39 es el encargo de Hollin, que calafatea la barcaza (pista r_encargo_hollin). §341 nuevo: devolver la gema a la lente desde §35 si tienes la Gema de brasa fría y la pista s_gema_guarda; la magia de la gema no cruza (pista r_gema_devuelta). Validador: 0 errores; los finales de victoria son ahora solo §80–§82, que siguen al libro 2. Los títulos de `endings` de §36–§39 y `epilogue` en ashlands.json ya no se usan.
- **26 lugares:** posiciones aceptadas, guardadas en `PREVISTOS` (motor/demos/lugares.js) para cuando entre cada zona.
- **Biblioteca y Bárbaro:** textos aprobados.
- **Comercio:** trueque en la Rada (motor/demos/comercio.js). Ilmo cambia brea por pescado fresco o cabo trenzado (la brea ya no está suelta en su banco; hay pescado en casa de Brena); Brena cambia cecina por una rama quemada. La turba entra con la Turbera.
- Pruebas: tools/prueba_capitulo1.py tiene 30, todas pasan (jsdom).
- Pendiente: unir la cadena de ramas a main, cuando Marcelo diga sí.

## 26-12-2026 (tarde) · Claude · Menús según el catastro (rama claude/menus-catastro, sale de claude/decisiones-26dic)
- Marcelo pidió un catastro de los menús que más valoran jugadores y crítica y llevarlo al juego. Catastro completo en el Claude Doc «Catastro de menús para Tierras de Ceniza» (19 juegos y guías, con fuentes). Se tomaron principios, no el aspecto de ningún juego.
- **Seguir leyendo en un toque:** en la portada (libro 3D y de papel) aparece un botón abajo, al alcance del pulgar, con dónde quedaste y hace cuánto. El índice muestra lo mismo bajo «Continuar».
- **Partidas con hora:** foto() guarda `t`; Cargar y las marcas dicen «hace 5 min · nombre. lugar».
- **Atrás:** Escape y el botón atrás del teléfono cierran la capa de arriba (diario, mochila, páginas del menú) y, en la isla sin nada abierto, abren el menú en vez de salir del juego. Pre-juego: cada página vuelve a la anterior (ATRAS en inicio.js).
- **Menú de pausa:** además de lugar, día y vida, muestra nivel, cuánta experiencia falta, sellos ganados y si hay puntos por poner.
- **Opciones:** ajustes rápidos (Lectura cómoda, Sin movimiento, Como viene), «Más contraste» (papel liso y claro, tinta negra, sin tramas) y letra hasta 28.
- **Diario:** tercera pestaña «Mis notas», texto libre de hasta 3000 letras, guardado en caso.mis.
- **Tamaños y contraste:** interruptores, + de la ficha y enlaces a 48 px; números del índice e interruptor apagado pasan de 4,2–4,4 a más de 5,5 a 1; renglón de 1,5 en las páginas.
- Sin cambiar: el combate sigue sin decir el gesto del enemigo (es la mecánica de leer), aunque el catastro valora mostrar la intención.
- Pruebas: tools/prueba_capitulo1.py tiene 39 (9 nuevas); pasan en jsdom. El libro 3D de opciones e índice se revisó en jsdom con WebGL falso (dibuja las zonas nuevas); falta verlo en un teléfono real.

## 26-12-2026 (tarde) · Claude · Sellos propios y acercar el mapa (rama claude/menus-catastro)
- Marcelo pidió el análisis de mapas (sección «Mapas» en el Claude Doc del catastro) y dijo «Construir».
- motor/demos/sellos.js: mantener apretado el mapa 0,55 s abre una caja con seis sellos sin texto (peligro, misterio, volver aquí, gente, recurso, camino), dibujados como disco de papel con figura negra. Otro toque largo sobre un sello lo raspa. También desde la carta táctica: «Pon un sello donde estás». Se guardan en caso.sel ({en, x, y, k}), por isla o por casa.
- Acercar: dos dedos, rueda del ratón o + y − a la derecha del mapa (48 px). ZM de 0,7 a 2,2; la escala de isla y casas es un getter (11·ZM y 27·ZM). El punto bajo los dedos queda fijo. Lejos (ZM < 0,85) solo se leen los nombres de casas y lugares grandes.
- Atrás cierra la caja de sellos. Cómo se juega lo explica.
- Pruebas: 45 (6 nuevas). Toques simulados en jsdom: toque largo abre la caja y no camina; toque corto camina; dos dedos acercan y al soltar no camina; arrastrar mueve el mapa. Falta probarlo con dedos reales.

## 26-12-2026 (tarde) · Claude · La invocación se lee en voz alta (rama claude/menus-catastro)
- Pedido de Marcelo: poder leer en voz alta la invocación del inicio y que «ceniza», «página» y «sangre» brillen, como diciendo «no las olvides».
- motor/demos/invoca_voz.js (VI): «Léela en voz alta» en la página de la invocación (libro 3D y de papel). Las palabras no leídas quedan tenues y se entintan al decirlas (Oido de voz.js). Al terminar, el micrófono se reinicia para que el «sangre» del último verso no cuente, y la palabra que digas es la elegida. «Dejar de escuchar» y los toques siguen funcionando. No toca la opción «Leer en voz alta» del juego.
- Las tres palabras arden siempre como brasa (resplandor que late en papel; resplandor fijo en el libro 3D y con «Sin movimiento»), más fuerte al leerlas.
- Ojo: dentro del visor de Claude el micrófono está bloqueado; el juego avisa y sigue con toques.
- Hoy la palabra elegida solo cambia una frase al despertar en el claro (inicio.js, llegada). Pregunta abierta a Marcelo: darle peso en el juego.
- Pruebas: 48 (3 nuevas), pasan en jsdom.

## 26-12-2026 (tarde) · Claude · La palabra de la invocación pesa (rama claude/menus-catastro)
- Marcelo eligió «una nota en el diario». La vivencia de despertar dice ahora «…mi nombre y de una palabra que no quiero olvidar: «ceniza»».
- Sorba la reconoce: en su charla aparece una vez «Dile la palabra que trajiste»; responde distinto para ceniza, página y sangre y queda una vivencia en el diario. Textos nuevos por aprobar (SORBA_PAL en recorrer.html).
- Pruebas: 50, pasan en jsdom.
- Propuesta pendiente (pedido de Marcelo, 26-12): un encargo de Sorba distinto por palabra, con un objeto distinto de premio.

## 26-12-2026 (tarde) · Claude · Encargos de Sorba según la palabra (rama claude/menus-catastro)
- Marcelo aprobó la propuesta («Construirlo así»). motor/demos/encargos.js: al decirle la palabra, Sorba da un encargo distinto. Ceniza: un puñado de la ceniza del claro → Capucha de ceniza. Página: leerle en voz alta una carta que guarda → Anillo de anzuelo. Sangre: la raíz roja junto al agua negra de la Hondonada → Anillo de hueso. Estado en caso.enc.
- La Turbera aún no está en el capítulo: la raíz crece en la Hondonada mientras tanto.
- Textos nuevos por aprobar: los tres encargos, la carta (firmada «R.», habla de un hijo que cruzó en barcaza) y las respuestas de Sorba. Sin experiencia extra por los encargos.
- Pruebas: 54 (4 nuevas), pasan en jsdom.
