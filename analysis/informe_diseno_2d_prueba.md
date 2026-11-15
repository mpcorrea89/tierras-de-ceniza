# Informe de diseño 2D · prueba jugada
MetaLibro "El último faro" (`dist/MetaLibro_beta_cenizas_v2.html`), viewport 390x800, Chromium/Playwright con toques reales. No se tocó ningún archivo del proyecto.

**Qué se jugó:** creación por UI (vínculo "Sangre de Orsa") → §1 → §3 (botín, Voz de las cenizas) → §46 tienda (Cecina + Capa) → §7 → bodega: Carroñero (§27) → marinero (§64, caña) → pesca en §53 con dados en pantalla → viaje rápido por mapa → Mastín (§30) → checkpoint §31 → Hollin: muerte (§63) → "Volver al punto de control" → Hollin débil (§41) → final §38 (victoria). Mochila, Diario, Ficha y Libro abiertos en varios momentos. 0 errores de consola, 0 scroll horizontal.

Salvedades: la "ruta B" la interpreté como bosque → refugio del contrabandista. Para forzar la muerte bajé la vida a 4 antes de §33. Capturas en `/tmp/s/`.

---

## 5 fortalezas
1. **Identidad visual sólida.** Grabado en tinta sobre pergamino, enemigos, NPC (contrabandista) y bolsa ilustrada coherentes entre sí; tipografía Cinzel + serif con letra capitular.
2. **Texto legible.** Cuerpo ~18 px, buen contraste, columna estrecha. Las opciones miden 46-65 px de alto: cómodas al pulgar.
3. **Opciones informativas.** ✓ en visitadas, 🔒 con motivo ("Requiere: no tener aceite de ámbar"), costo visible ("Cuesta 5 monedas", "Hechizo: −1 de vida"), texto corto al releer con "📖 Releer".
4. **Batalla clara.** Enemigo arriba derecha, jugador abajo izquierda, menú 2x2 de botones grandes (161x62 px) con subtítulo útil ("ataque +6", "−2 de vida"), Huir se desactiva con razón, sacudida al recibir golpe, enemigo en gris al morir.
5. **Sistemas que funcionan y se sienten diegéticos.** Dados con puntos y animación, viaje rápido por toque ("Viajas hasta Sala del Pedestal."), mapa con niebla y X roja de muertes, vínculo con Orsa que cambia el texto, punto de control restaura bien.

---

## Problemas (12, priorizados)

### ALTO
**1. La hoja cerrada queda accesible al deslizar la página.** Causa: `#sheet` usa `translateY(105%)` y html/body no tienen `overflow:hidden`; el documento mide 1451 px con ventana de 800 (medido tras abrir y cerrar Ficha). Repro: abrir Ficha, cerrar, arrastrar el dedo sobre cabecera/pestañas: todo sube y asoma la hoja y el contenido de Ficha/Libro. En captura: `bug_scroll_sheet.png`.

**2. En batalla el menú no se ve al entrar.** Causa: el combate se dibuja debajo del texto del nodo (texto + escena ~300 px + log + menú ≈ 2 pantallas) y la bandeja de 44 px tapa el borde inferior. Repro: §30 o §27: al entrar solo se ve el texto y media escena. Además el submenú de Magia aparece debajo del 2x2 y queda medio oculto (`b4_b_magia.png`).

**3. Ritmo de la batalla: 3 toques por ronda.** Causa: Atacar → "Toca para lanzar" → (800 ms) → "toca para continuar". Una pelea de 3-4 rondas son 10-12 toques y ~2,5 s de espera por ronda aun jugando rápido (medido: 2,4 s la de 1 ronda, 7,4 s la de 4).

**4. Feedback de daño y curación pobre.** Causa: `render()` reconstruye todo el HTML, así que la transición de la barra (`transition:width`) nunca se anima; no hay número flotante; curar (Usar provisión, Aliento cálido) solo cambia el número del HUD sin destello. Solo el golpe tiene sacudida.

### MEDIO
**5. Overlay de dados.** El fondo al 88 % deja ver el texto de la página detrás del título (`15c_dados_inicio.png`, texto solapado). Muestra "= 7" pero no el modificador ni el objetivo (la prueba era 7+4 vs 7), así que el resultado se entiende hasta cerrar. Dos toques obligatorios.

**6. Zonas táctiles <44 px.** Medido: pestañas inferiores 78x38, "⤢ Mapa" 67x26, ✕ de hojas 30x28, "Usar" 47x28, steppers −/+ de creación 34x34, Hombre/Mujer 108x39, "Repartir al azar" 32 px.

**7. Mapa.** (a) Mini-mapa de 150 px: etiquetas encimadas sobre los hexágonos y bajo el botón "Mapa". (b) Mapa grande: "Ver todo" deja la mitad inferior vacía y corta etiquetas en el borde ("Refugio del Contraban…", "Bodega Inun…"). (c) Tocar un lugar visitado sin camino de vuelta (desde §64 al refugio §46, rutas de un solo sentido) no hace nada y no avisa. Repro: §64 → Mapa → Ver todo → tocar Refugio.

**8. Mochila.** La imagen de la bolsa ocupa ~480 px; el detalle del objeto y el botón Usar quedan al borde de la pantalla y obligan a hacer scroll (`30_mochila_detalle.png`). Algunos objetos (Provisión, Linterna) usan emoji y otros ilustración de grabado: mezcla de estilos.

**9. Cierre de muerte/final y checkpoint sin ceremonia.** Entrar a §31 guarda el punto de control sin aviso. Muerte y victoria son un titular + 2-3 botones del mismo rojo; no hay resumen (finales vistos, explorado, misterios), que solo aparece en la hoja Libro. No hay transición entre nodos (corte seco).

**10. Onboarding.** Creación sin ilustración de portada, 14 puntos sin recomendación, nada explica la "bandeja de dados": ocupa 44 px fijos y muestra la última tirada vieja ("Registras el cuerpo Tú ⚀") en todas las pantallas. La hoja Libro mezcla herramientas de desarrollo (JSON, importar texto) con lo de jugador.

### BAJO
**11. Pulido de Diario/HUD.** Huecos grandes tras cada encabezado, cinco "???" iguales, "Sin misiones todavía" vacío; la barra roja de vida siempre llena el HUD; "Releer" tiene poco contraste sobre pergamino.

**12. Accesibilidad.** Sin `aria-label` en ✕ y botones de solo emoji, sin `prefers-reduced-motion`, textos de 10,8 px en la bandeja, sin foco visible, íconos emoji (✨🏃🎒) que rompen la estética de grabado.

---

## Propuestas implementables (HTML/CSS/JS sin librerías)

| # | Propuesta | Esfuerzo |
|---|---|---|
| 1 | `html,body{overflow:hidden;overscroll-behavior:none}` y `#sheet:not(.open){visibility:hidden}` | Bajo |
| 2 | Al entrar en combate: `document.querySelector('.battle').scrollIntoView({block:'start'})` dentro de `#story`; mostrar el submenú de Magia en lugar del 2x2 (o encima) | Bajo |
| 3 | En combate, `attack()` tira solo (sin "Toca para lanzar") y el overlay se cierra a los ~900 ms tras el resultado; tocar acorta la espera. Dejar el modo manual en pruebas y en dados físicos | Bajo-medio |
| 4 | Guardar el HP previo y pintar la barra con ancho viejo → nuevo en el siguiente frame; chip flotante "−5"/"+4" (CSS `@keyframes float`) sobre la tarjeta; destello verde en la barra al curar | Medio |
| 5 | `#diceov` a `rgba(10,6,3,.96)`; línea final "7 +4 = 11 vs 7 · ¡éxito!" en verde/rojo; tocar en cualquier parte | Bajo |
| 6 | `min-height:44px` en `#tabs button`, `.mbtn`, `.xbtn`, `.mini`, `.stepper button`, `.skill`, `.ghost` (padding, no tamaño de letra) | Bajo |
| 7 | Toast "No hay camino de vuelta desde aquí" al tocar un destino inalcanzable; centrar vertical en `fitAll`; en el mini-mapa mostrar solo la etiqueta del lugar actual | Medio |
| 8 | Bolsa con `max-height:42vh`, detalle y Usar fijos bajo ella; unificar iconos | Bajo |
| 9 | Toast "Punto de control guardado" al fijar `G.cp`; fundido de 200 ms entre nodos (`opacity` en `.page`); pantalla final con 3 datos (finales x/4, explorado %, misterios) y un solo botón principal | Medio |
| 10 | Ocultar la bandeja hasta la primera tirada o reducirla a un chip; presets de atributos ("Guerrero", "Equilibrado", "Sabio") junto a "Repartir al azar"; plegar "Libro e importación" bajo "Avanzado" | Medio |
| 11-12 | `aria-label` en ✕/emoji, `@media (prefers-reduced-motion)`, foco visible, fuente mínima 12 px, `Releer` en tinta oscura | Bajo |

---

## Orden recomendado (8 pasos)
1. Bug del scroll de documento (#1), 10 minutos.
2. Zonas táctiles 44 px (#6).
3. Auto-scroll al combate y submenú de Magia visible (#2).
4. Dados: opacidad, resultado completo, auto-lanzar en combate (#3, #5).
5. Feedback de daño/curación con números flotantes y barras animadas (#4).
6. Mapa: aviso de "sin camino", centrado y etiquetas (#7).
7. Mochila (detalle visible) y aviso de checkpoint + pantalla final (#8, #9).
8. Onboarding mínimo y pulido de accesibilidad (#10-12).

Fuera de alcance a propósito: no agregar mecánicas, tutoriales largos ni música.

---

## Recursos gráficos extra (solo si se quiere reforzar lo ya existente)
- **Portada/título:** "Engraving-style ink illustration of a ruined lighthouse on a cliff above an ash sea, glowing ember in the lantern, parchment background, portrait 4:5".
- **Iconos de menú de batalla (4):** "Set of four black ink engraved icons on transparent background: crossed sword, flame hand, running boot, leather satchel, consistent line weight".
- **Iconos de objetos faltantes (Provisión, Linterna, Pescado fresco, Poción):** "Single engraved ink item icon on transparent background, aged parchment tint, 128x128, subject: [objeto]".
- **Marco de hoja/diálogo:** "Seamless torn-parchment border with ink flourishes, dark brown, 9-slice friendly".
- **Viñetas de cierre:** "Ink engraving vignette, lone cloaked figure before a dead lantern, ash falling" (muerte) y "...lantern lit with warm ember glow" (victoria).
- **Fondo de batalla de interior:** "Engraved ink background of a flooded lighthouse cellar, wide, low contrast, left-lower area empty for a character".

---

## Resumen en 5 líneas
1. Estética y legibilidad del texto son lo mejor del juego; opciones, bloqueos y releer están muy bien resueltos.
2. El bug más importante es técnico: al cerrar una hoja el documento sigue siendo desplazable y asoma el panel oculto.
3. La batalla es clara pero lenta (3 toques por ronda) y su menú queda fuera de pantalla al entrar.
4. Falta feedback de daño y curación (barras sin animar, sin números) y ceremonia en checkpoint, muerte y final.
5. Con 8 pasos, casi todos de esfuerzo bajo, se mejora mucho sin añadir contenido ni mecánicas.
