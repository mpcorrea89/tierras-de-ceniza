# Debate ronda 1: especialista en historias

Leídos: brief, informe_diseno_2d_prueba, informe_rpg_prueba, informe_historia_prueba, y de los otros dos solo lo necesario (análisis de referentes y estrategia). Sin tocar archivos del proyecto.

---

## 1. Veredictos por punto

### A. Errores técnicos
1. **Scroll. HACER YA.** Es lo primero que nota un jugador nuevo y cuesta 10 minutos. `overflow:hidden` en html/body con las hojas cerradas.
2. **Mochila. HACER YA, ambas.** 12 a 16 (RPG) y además los objetos de misión (tipo `key` y `special`: Aceite, Llave de Orsa, Medallón, Mapa) no ocupan hueco. Una historia no puede quedar bloqueada por una mochila. Aviso si aun así está llena: "No cabe. Suelta algo para llevarte el {objeto}."
3. **Punto de control. HACER YA.** Borrar `:cp` en `newGame` y restaurar PV completos. Lo hago también narrativo: al entrar en §31 el juego dice una línea, no un toast: *"Ember guarda un ascua de ti. Si caes, volverás a este umbral."*
4. **Doble recompensa del marinero. HACER YA, pero no como propone RPG.** No cerrar la bodega (§25). Cerrar solo el marinero tras robarle: en §42 las opciones 43, 64 y 44 pasan a "Si no sabes la pista marinero_muerto". Y añadir bajo la descripción: `{si:marinero_muerto|El hombre ya no respira. Alguien le cerró los ojos mal, y esa mano fuiste tú.}` Así el robo tiene consecuencia, que era el hueco del problema 11 de mi informe.
5. **Duplicados que desaparecen. HACER YA.** Permitir 2 de comida del mismo nombre (RPG). Aviso si se pierde algo: nunca en silencio.
6. **Ñ y tildes. HACER YA.** Mostrar el nombre real del objeto en "Requiere". "cana improvisada" ya es un error de texto visible.

### B. Historia
7. **§34/§39 vs §22/§51. HACER YA.** Texto de §34 con `{no:orsa_viva|...}` y `{si:orsa_viva|«Tú ya lo sabes: te dio lo último que le quedaba.»}`; §39 cierra con "Orsa lo llamó cadena antes de morir; tú acabas de llamarlo alianza."
8. **§27 marinero ahogado. HACER YA.** `{si:medallon|el mismo nudo que llevaba el marinero ahogado de la costa}{no:medallon|un nudo de marinero, igual que los cabos que viste enredados entre los cascos}`.
9. **Ecos de vínculo. HACER YA, una frase por final.** §37 hijo: "Sueltas la llave como ella no pudo soltar la tuya." §38 hijo: "Tienes sus manos; ahora también sus cadenas." §39 deudor: "Le debías una respuesta a Orsa, y esta no es." §38 deudor: "La deuda no se cancela: se hereda." §37 compasión: la frase del marinero viendo apagarse la luz.
10. **Hollin y la luz. HACER YA.** §12: "Al fondo del pasillo, la ceniza del suelo está barrida en una línea recta de pared a pared. Alguien camina por aquí cada noche." §13: "Por las rendijas de la torre se cuela un resplandor rojizo que sube y baja, con el ritmo de un pulso."
11. **Gemma. HACER YA para §34 y §39; §51 después del playtest.** §34 y §39 son contradicciones o incoherencias que un jugador de rol notará. §51 es mejorable pero no rota.

### C. Equilibrio
12. **Hollin y armas. HACER YA solo lo que no cambia el relato.** Checkpoint con PV llenos (punto 3), hacha y maza a 0, texto de Fuerza. **Hollin +1 de habilidad: NO por ahora.** Con el checkpoint corregido ya baja la frustración; el jefe final debe sentirse peligroso, no imposible, y esa decisión se toma con datos del playtest. **creation.max a 5: NO.** Cambia la identidad de los personajes antes de ver datos reales. **Capote de marinero en §6: HACER YA**, pero con frase propia: "De un mástil roto cuelga una capa de marinero, tiesa de sal. Tiene el nombre de alguien cosido en el cuello, borrado a medias." (da un segundo tripulante a la historia). **Oro sin sumidero: SAGA.**

### D. Magia
13. **Llama guía: HACER YA, por texto, no por código.** Mismo patrón que Voz en §3: en §12, "Si conoces Llama guía, la llama se tuerce hacia las raíces y te lleva sola, ve al 51" (cuesta 1 PV al elegir). **Vista de ámbar: HACER YA, también por texto:** en §14, "Si conoces Vista de ámbar, mira la mano de hollín, ve al 67" con una sección nueva de 3 líneas: el ámbar muestra una figura alta, apoyada en la pared, que mira hacia la torre, y da la pista `m_hollin`. Así el hechizo no está muerto y se adelanta a Hollin (punto 10). El marcado con 🔥: **SAGA.**
14. **Venta de objetos: SAGA.** El oro sobra, pero venderlo no resuelve nada sin un sumidero con historia.

### E. Experiencia y retención
15. **Batalla: HACER YA.** Auto-scroll al combate y quitar un toque por ronda (la barra de timing, punto 21, reemplaza el "toca para lanzar").
16. **Feedback: HACER YA** barras animadas y resumen en muerte/victoria con epitafio (ver 18). El resto SAGA.
17. **Botones <44 px y aviso del mapa: HACER YA.** Aviso de mapa con voz del mundo: "No hay camino de vuelta desde aquí."
18. **Ideas de referentes:** epitafios y galería de finales **HACER YA** (8 líneas, el coste es mínimo y da el motivo de rejugar). Reintento de un toque con pista **HACER YA** ("Ember te enseñó algo: el acertijo habla de lo que queda cuando el fuego se apaga"). Tiradas señalizadas **HACER YA** solo en etiquetas ("Prueba de Suerte, arriesgada"). Mapa como medidor **SAGA**. Ajustes de lectura (tamaño de letra) **HACER YA**: es el público lector.

Epitafios propuestos para las cuatro muertes: §60 "Ceniza entre la ceniza." §61 "El mar se llevó lo que el faro no quiso." §62 "Nadie encendió el faro esa noche." §63 "Esa brasa no era tuya." Para las cuatro victorias: §36 "La luz sigue, el precio también." §37 "Sin faro, pero libre." §38 "Cadenas heredadas." §39 "Una alianza que sabe a ceniza."

### F. Lanzamiento
19. **Antes del playtest (en este orden):** (1) 3, 2, 4, 5 y 1 (todo lo que bloquea o miente al jugador); (2) 7, 8, 10, 6 y reescritura de §34/§39; (3) 15 y 17; (4) modo relato mínimo (20); (5) epitafios, galería de finales y ajustes de letra (18); (6) barra de timing como **opción experimental** en el playtest, para pedir opinión. **Puede esperar:** 9 si falta tiempo (no rompe nada), 11 para §51, 12 (Hollin), 13 marcado 🔥, 14, mapa-medidor y el resto del feedback.

### G. Mecánicas nuevas (mi foco)

**20. MODO RELATO. HACER YA (versión mínima).**

*Es un interruptor distinto de la dificultad.* Un nivel de dificultad cambia cuánto te cuesta ganar; el modo relato quita la posibilidad de fracasar por dados y lo que queda es una historia con decisiones. Se activa al crear personaje y en ajustes, se puede apagar a mitad de partida. No es un selector de niveles: es una casilla.

*Cómo se cuenta cuando no mueres.* Aquí está lo importante para el tono. Las cuatro muertes (§60 a §63) son de lo mejor del libro: no hay que tirarlas. Propongo que en modo relato **se muestre el texto de la muerte como una visión**, con una línea previa nueva y única para todas: *"El fuego de Ember te enseña lo que habría pasado."* Después del texto de muerte aparece: *"Parpadeas. Sigues en pie, con el aliento de otro."* y el juego devuelve al jugador al inicio del combate con PV llenos. Ventajas: (1) el jugador sigue leyendo el mejor texto de cada combate; (2) encaja con el mundo (Ember, el fuego, la luz que llama), no suena a "game over suavizado"; (3) mantiene la amenaza: sabe qué le espera; (4) no hay que escribir texto nuevo salvo dos líneas.

*Reglas exactas (tabla):*

| Cosa | Normal | Relato |
|---|---|---|
| PV máximos | los actuales | +6 |
| Daño que recibes | el actual | -1 por golpe (mínimo 1) |
| Daño que haces | el actual | +1 por golpe |
| Pruebas (§17, pesca) | objetivo 8 / 7 / 8 | objetivo -2 |
| Huir | -2 PV, reinicia al enemigo | gratis, el enemigo conserva su vida |
| Curación al cambiar de lugar nuevo | no | +2 PV (tope máximo) |
| 0 PV en combate | sección de muerte, final | visión + vuelta al inicio del combate con PV llenos |
| Punto de control | solo en §31 | al entrar a cada combate |
| Botón "Dejar que el faro decida" | no existe | resuelve el combate sin tirar: ganas, pierdes 1/3 de tus PV actuales, y se lee una línea del enemigo derrotado |
| Finales de muerte | cuentan en la galería | se anotan como "Visión", no como final |

Las líneas de enemigo derrotado (4 nuevas): Sombra "Se deshace en ceniza fina, como si hubiera esperado años a que alguien la mirara." Carroñero "El casco rueda por el agua negra y se queda quieto con un sonido de campana." Mastín "Se echa sobre el balcón y la brasa de sus ojos se va apagando, despacio, como una vela de sala de espera." Hollin: no se auto-resuelve. Su combate pasa a **"Hollin cae solo si quieres que caiga"**: en relato, §41/§33 terminan en §34 sin tirada (la tensión de ese encuentro es moral, no de dados). Evitar "como si" repetido: lo dejo en la propuesta a Gemma.

*Qué conserva la tensión.* No es la probabilidad de morir, es la incertidumbre de las decisiones: Orsa, el marinero, el pacto. Esa parte queda intacta. Y la visión de muerte sigue incomodando: el jugador ve lo que podría pasar.

*Textos que cambian:* ninguno del libro. Solo UI: las secciones de muerte reciben el prefijo de visión, el hueco de epitafio dice "Visión". Si el dueño no quiere "visión" y prefiere un desmayo simple, hay que escribir 4 líneas de rescate. Lo desaconsejo: se pierde el mejor texto.

**21. BARRA DE TIMING. HACER YA como prototipo opcional; no como único modo.**

*Cómo refuerza el relato.* La aguja se convierte en el pulso del faro. Hay una frase en el libro que lo permite: la inscripción de §24, "No mires hacia abajo cuando el faro parpadee". El jugador ataca "entre dos latidos". Crítico = "el parpadeo": el golpe entra cuando la luz se apaga. Cada zona tiene su verbo en el registro de combate, con prosa breve, para que no sea solo un número: flojo "Golpeas tarde." Normal "Entras limpio." Certero "Aciertas en el hueco." Crítico "El faro parpadea y tú ya estás dentro."

*Combinación con 2d6: modifica, no sustituye.* El sistema 2d6 opuesto está validado por las 12 000 partidas del RPG. La barra suma o resta al total de ataque antes de comparar, así el dado sigue importando.

| Zona | Ancho (de 100) | Efecto |
|---|---|---|
| Flojo | 36 (18 + 18 en los extremos) | ataque -2 |
| Normal | 32 (16 + 16) | 0 |
| Certero | 20 (10 + 10) | ataque +1 |
| Crítico | 12 (centro) | ataque +2 y +1 de daño si ganas el asalto |

En una barra de ~300 px el crítico mide ~36 px: pulsable. Efecto máximo sobre la tirada: de -2 a +2, o ±17 puntos de probabilidad de ganar el asalto; la media sigue siendo 0 si el jugador pulsa al azar (valor esperado: 0,36×-2 + 0,2×1 + 0,12×2 = -0,28). Ligeramente negativo a propósito: el que no mira pierde un poco; el que apunta, gana. El RPG debe verificarlo con el bot.

*Guardia.* **No como zona: como botón aparte junto a la barra** ("Guardia"), porque una zona de precaución dentro de la misma barra se pulsa por error y castiga sin que el jugador lo decida. Al elegir Guardia no hay barra: ataque -2, daño que recibes -1 (mínimo 1) en ese asalto. Si el dueño insiste en zona: dos tramos de 8 en los extremos, con el mismo efecto, y los demás anchos se recortan.

*Velocidad.* Cruce completo (de extremo a extremo) en 1,6 s en Sombra y Carroñero; 1,3 s en Mastín; 1,1 s en Hollin. El enemigo tiene personalidad en su ritmo. La aguja arranca en un punto aleatorio y la velocidad varía ±15% por ronda para evitar que se aprenda de memoria. Con combates de 2 a 4 rondas, la repetición es poca; las críticas a Lone Wolf (tirar en la tabla sin implicación) aquí quedan mitigadas porque la barra *es* una decisión de ejecución.

*Táctil.* Cualquier parte de la pantalla de combate cuenta como pulsación (no hay que acertar un botón). Vibración corta en crítico. Una pulsación sustituye el actual "toca para lanzar": el combate pasa de 3 toques a 2 por ronda, lo que además responde al punto 15.

*Desactivación.* Ajuste "Combate: barra / solo dados". En modo relato la barra se desactiva por defecto (zona normal fija) o puede mantenerse con crítico ancho (25%) y flojo con modificador 0. Para accesibilidad, ajuste "Aguja lenta" (x0,6) y respeta `prefers-reduced-motion` (aguja parada: elegir zona con tres botones).

*Precaución.* Probar solo con dedos reales antes de decidir. Si el playtest dice que molesta, el interruptor "solo dados" ya existe y no se pierde nada.

**22. OTRAS MECÁNICAS (máx. 5, por impacto/esfuerzo).**
1. **Ventaja/desventaja en pruebas (D&D). PRELUDIO.** Tira 3d6 y se quedan los dos mejores/peores. Usos con lo que ya hay: ventaja en la pesca con Suerte alta o al haber ayudado al marinero (r_compasion); desventaja en §17 si no hay medallón. Esfuerzo bajo, el público D&D lo entiende al instante, y da función a las marcas r_*.
2. **Una brasa de suerte. PRELUDIO.** Una vez por partida, el jugador puede relanzar una tirada (se enciende "Brasa" en el HUD, se gasta). Quita frustración sin niveles de dificultad y sin guardar/cargar para repetir dados.
3. **Rendirse a tiempo. SAGA.** Objetivos de combate distintos a matar: Hollin con "Bajar el arma" cuando le quedan 4 PV o menos si se conoce m_hollin. Es el mejor uso de la historia, pero requiere escribir 1-2 secciones; guárdalo para el capítulo 2.
4. **Cicatrices (legado entre capítulos). SAGA.** Las marcas r_* y el final del preludio se exportan como código corto y modifican el capítulo siguiente. Es lo que más retiene a quien terminó el preludio.
5. **Compañero (Ember). SAGA.** Un compañero que habla en el combate. Solo cuando el sistema de saga lo necesite.

**Rechazadas:** estados (sangrado, miedo; sobrecarga para un libro de 65 secciones), descanso corto con coste (la comida ya hace de descanso), reacciones/contraataque separados (Guardia ya lo cubre), reputación (las marcas ya lo hacen).

---

## 2. Dónde discrepo

- **RPG, cambio 4 (§25 con `m_tripulacion`).** Cierra la bodega entera y borra la oportunidad de volver y ayudar al marinero tras decir que no. Prefiero cerrar solo el marinero tras el robo (punto 4), que además da peso al robo.
- **RPG, Hollin +1 de habilidad.** Lo aceptaría después del playtest, con el checkpoint ya corregido. No subir dureza y arreglar un bug a la vez: no sabremos qué funcionó.
- **RPG, "bajar creation.max a 5 (a probar)".** No: cambia lo que el jugador cree que es su personaje.
- **2D, "no agregar mecánicas".** Entiendo el alcance, pero el dueño pidió mecánicas; el modo relato y la barra son dos interruptores sobre lo existente, no sistemas nuevos.
- **2D, pantalla final con 3 datos.** De acuerdo, pero además un epitafio de una línea. Es lo que se comparte.

## 3. TOP 8 (orden de prioridad)

1. Punto de control (3), mochila (2), doble recompensa del marinero (4) y duplicados (5): quitan bloqueos y mentiras.
2. Scroll (1) y botones de 44 px (17).
3. Reescritura de §34 y §39 con los `{si:orsa_viva}` (7).
4. Líneas de continuidad: §27 (8), §12 y §13 (10), Capote (12), ñ/tildes (6).
5. Modo relato mínimo con visión de muerte (20).
6. Combate: auto-scroll, un toque menos, barra de timing opcional (15, 21).
7. Epitafios, galería de finales y ajustes de letra (18).
8. Ecos de vínculo por final y los usos de Llama guía/Vista de ámbar por texto (9, 13).

## 4. Una duda solo para el dueño

En el modo relato, ¿quieres que el jugador *pueda ver las muertes como visión* (lo que propongo) o prefieres que el relato sea una versión "sin sombras", donde Ember nunca muestra la derrota? Cambia la cantidad de texto nuevo a escribir y el carácter del modo: uno es "leer sin riesgo", el otro es "leer una historia más amable".
