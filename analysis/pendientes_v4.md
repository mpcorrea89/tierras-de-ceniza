# Pendientes para v4

## Imágenes
- Orsa Venn (§51): rehacer. Debe verse encadenada a la pared (argollas en ambas muñecas), cuerpo debilitado, ojos claros y vivos, cámara estrecha bajo raíces, pequeña brasa en el suelo. Prompt de Gemini ya redactado (versión cuerpo completo y medio cuerpo). Revisar luego el resto de imágenes contra el texto.

## Guía al jugador
- Aviso antes del punto sin retorno (§31).
- Candados con pista legible (hoy sale «rumor_contrabandista», con guion bajo).
- Entrada alternativa al Refugio del Contrabandista (§46, hoy solo desde §1).
- Diario: lugares sin explorar con pista sin spoilers; marcador «?» con pistas pendientes en el mapa.

## Historia por personaje
- Diario como crónica con la voz del personaje y epílogo final según decisiones, vínculo, marcas y misterios.

## Diferidos de v3
- Inspiración (Suerte), ventaja/desventaja, galería de finales con epitafios, huida gratis en Relato, Hollin +1 tras pruebas humanas.

## Ganzúa (idea tipo Dark and Darker) — consenso de expertos 2D y rol
- Versión mínima: 1 ganzúa (en sección opcional, no en camino crítico), 1 cofre (§26 Cofre del Guardián: llave O ganzúa O forzar).
- Resolver con prueba de Destreza obj. 8 (2d6: ~42% sin bonus, ~72% con +3); Pulso reutiliza la barra con zona dorada calibrada a esas probabilidades; Relato abre solo.
- Forzar con Fuerza obj. 10; fallo = trampa 1d3. Suerte: repetir una vez (opcional).
- Fallo nunca bloquea el progreso. Sin @lock genérico en v4 (usar prueba existente).
- Minijuego: barra (v4) o dial circular (si se ve pobre): aguja 1,6–2 s, zona ~45°, retraso aleatorio 0,6–1,8 s, tolerancia ~70 ms, vibración/sonido, reduced-motion = botón único.
- Saga: ganzúas múltiples, botín mejor en cofres cerrados, cerraduras de distinto nivel, trampas visibles en la descripción.

## Precisión unificada (consulta a expertos 2D y rol)
- Una regla única: Precisión = Destreza + propiedad del arma; ensancha la zona buena de las barras. Daño inverso por arma (suma Precisión+daño constante).
- Valores propuestos (a simular): lanza +2 (daño −1), espada larga +1 (ref.), hacha 0 (daño +1), maza −1 (daño +2), arpón −2 (daño +3; sirve para pesca). 1 punto ≈ +3% zona buena y ≈ +0,25 ataque en Dados.
- Calibrar para que la media del Pulso ≈ la de Dados (Normal ~42%); techo de modificador +2/+3; barra nunca >±6% de zona sobre la base. Relato ignora la barra.
- Fuerza = daño y «forzar» (obj. 10). Suerte = reintento de una barra fallida (1/escena) o +2% al Crítico.
- Tres presentaciones, un solo código: barra (combate), dial (ganzúa), ventana de tiempo/flotador (pesca).
- Presupuesto: 6–10 timings por sesión de 10 min, máx. 2–3 seguidos; auto-resolver si se pasa de ~12. Peleas triviales = tirada rápida.
- v4: ataques + ganzúa (+ pesca opcional). Saga: esquivar jefes, hechizos de ataque, trampas.
- Feedback: hit-stop 80 ms, número flotante, vibración (acierto corta, crítico doble, fallo nada), zona con forma además de color.

## Ganzúa — mecánica APROBADA por el usuario (demo dial dos fases)
- Dial circular. Aguja 1,25 s por vuelta (más rápida que la 1.ª demo de 1,8 s).
- La zona dorada NO se ve hasta que la aguja se acerca (aparece ~75° antes; se oculta justo tras pasar).
- Posición aleatoria en cada fase. Tamaño según dificultad: Fácil 56°, Normal 44°, Difícil 34°, Experto 26°; Destreza ±3° por punto sobre/bajo 6 (mín. 14°).
- Dos fases: fase 1 zona ancha; si aciertas sigues y la fase 2 es 55% del tamaño. Fallar en cualquiera = ganzúa rota.
- Pendiente de decidir: límite de 3 vueltas por fase (paciencia) para evitar esperar sin riesgo.
- Cofre del Guardián (§26): dificultad Fácil/Normal. En modo Dados: prueba de Destreza (obj. 8); Relato: se abre solo.
- Pesca: demo aprobada (ventana de tiempo con flotador, tirón falso, Precisión ensancha la ventana, pez grande en el primer tercio).
- Armas: demo del dial para golpe; propuesta barra en combate (se repite) y dial en eventos raros. Precisión por arma a simular: daga +2/2, lanza +1/3, arco +1/3, espada 0/3, hacha −1/4, maza −2/5, arpón −1/4.
- Feedback de combate (comentario de Sebastián): número de daño grande, sacudida de pantalla, borde rojo, barra de vida con estela, vibración, vida baja parpadea, registro con el daño en rojo.

## Parry (consulta a expertos 2D y rol)
- Consenso: no duplicar barras en un mismo asalto (Parar sustituye al ataque/Pulso); fallo sin castigo extra; Relato lo anula/automático; sin timing en Dados.
- Síntesis propuesta: acción «Parar» que solo aparece cuando el enemigo telegrafía un golpe fuerte (Mastín: embestida; Hollin: golpes telegrafiados). Pulso = ventana corta (0,45 s; 0,6 s Hollin) con aviso (destello + anillo + vibración); Dados = 2d6 + ceil(Des/2)+1 + bono de parada del arma vs 2d6 + habilidad enemiga.
- Éxito: anula el daño del asalto (+2 al siguiente ataque como contraataque, opcional). Empate: daño baja a 1. Fallo: defensa normal.
- Bono de parada por arma (rol): escudo +2, espada +1, daga +1, pesadas −2. Límite: 2 usos por combate (3 con escudo). Guardia no se apila con Parar.
- Hollin: golpe pesado telegrafiado cada 3 asaltos que no se puede parar (para no romper el balance, objetivo 80–87%).
- Sombra y Carroñero: sin parry. Suerte = repetir una parada fallada (1/combate).
- Diferencia entre expertos: 2D prefiere ventana reactiva; rol prefiere acción de turno. Se resuelve con «Parar» como acción que aparece solo ante golpe telegrafiado.
- Recortes sugeridos por rol (NO adoptar sin playtest): quitar afinidad ±2, fusionar zonas Flojo/Normal, Precisión en 3 niveles.
- v4 mínimo: solo Mastín y Hollin, éxito/fallo simple (anula daño), sin contraataque ni rotura de guardia.

## Réplica tras parry y guardia enemiga (idea del usuario, análisis propio — sin consultar aún a expertos)
- Réplica: parry exitoso = anula daño + ataque rápido automático (sin tirada ni barra) por la mitad del daño base del arma (mín. 1, sin bonus de Fuerza). Máx. 2 parries por combate → como mucho ~5–6 de daño extra; en Hollin limitar (sólo si el parry fue en zona perfecta o 1 réplica por combate).
- Alternativa más simple: +2 al siguiente ataque (propuesta del experto de rol).
- Enemigos que paran (con sentido narrativo): Carroñero (casco) y Hollin (humano). Sombra de Ceniza y Mastín NO (esqueleto/bestia).
- Guardia enemiga: se telegrafía («Hollin cubre con el antebrazo»); en ese asalto tu daño baja −2 (mín. 1) salvo Crítico, o hay que acertar Certero+ para dañar. Es el espejo del parry.
- Estructura de asalto legible: golpe normal → atacas; golpe fuerte → Parar; guardia → ataque ligero o esperar/rodear. Máximo 3 tipos por enemigo.
- v4: réplica (sí), guardia enemiga solo en Hollin. Resto, v5.

## Réplica y guardia — veredicto de expertos 2D y rol
- Réplica automática (sin botón extra, avisada en el botón: «Parar → réplica»), secuencia ~600 ms: chispa+anillo, hit-stop 80 ms, pausa 120 ms, tajo con número dorado «RÉPLICA −N», vibración doble. Descartar «+2 al siguiente ataque».
- Daño de réplica: rol recomienda daño base COMPLETO del arma sin Fuerza (con la mitad, Parar en Hollin vale 0,67 de daño frente a 1,7 de atacar: no compensa); 2D acepta cualquiera. Decidir con simulación (10.000 combates).
- Límites: 2 réplicas en Mastín, 1 en Hollin (o solo con parada perfecta).
- Guardia: solo Hollin, cada 4.º asalto (nunca el del golpe pesado, que es cada 3.º), daño −2 (mín. 1); se ignora con Crítico del Pulso o natural ≥10 en Dados; en Relato opción narrativa. Pasiva (sin nueva decisión) para no sobrecargar. Quitar guardia del Carroñero.
- Estimación rol: Hollin 87% → ~91% con 1 réplica; con guardia ~86%.
- Telegrafiado por forma, no solo color: golpe fuerte = rojo, icono espada/rayo, borde dentado, «¡GOLPE FUERTE!»; guardia = azul/gris, icono escudo, borde continuo, «CUBRE». Botón Parar ≥56 px en zona del pulgar. Reduced-motion: sin hit-stop ni destellos, texto «Réplica −N».

## Peligros del ambiente (feedback de amigo tester, 11/11)
- Idea: tiradas automáticas en primera visita a lugares peligrosos (casa dañada, escalera faro, acantilado, suelo podrido). Fallo = 1-3 PV + texto propio.
- Suerte (derrumbes, trampas) o Destreza (trepar, cruzar) según el caso. 2d6+atributo vs obj 6-8.
- Reglas: solo 1ª visita; nunca baja de 1 PV; evitable con pista/objeto; Relato daño x0.5; Pulso: sin minijuego en v4.
- Directiva propuesta: `@hazard destreza 7 | dmg=1d3 | text=... | avoid=id` (ambos parsers: py + JS).
- Poner 4-5 peligros en el prelude; probar con bot que no rompa balance/cobertura.

## Isla de un continente inexplorado (veredicto 4 expertos, 11/11)
- Decisión: el jugador SABE que es una isla (pitch, portada, mapa, §4); el continente es promesa sin explicar ("tierra sin trazar").
- Texto: §4 línea de costa/bruma; entrada en el diario de Orsa ("no hay otra orilla"); finales: cambiar "el mundo queda en penumbra" por "esta isla" + línea gancho "al otro lado del agua...". Mención previa de agua/cala en §52. Fijar un solo borde de costa (Carroñero habla de "cascos de la costa").
- UI (prioridad): costa/borde de mar en el mapa + niebla "?" sobre lo desconocido + etiqueta "Isla N%"; brújula; portada con silueta de isla y faro; subtítulo "Las Tierras de Ceniza · Libro I".
- Saga: pasa atributos, objeto emblemático, vínculos y marcas; no oro/consumibles/armas. Definir razón para que el Farero pueda partir en libro 2. Cada isla con regla propia (aquí: la luz mantiene la cadena).
- Estado Envenenado: 1 PV/sección, no mata, cura con antídoto/hierbas/refugio; lodo negro §10, pasta gris §11; Relato suave.
- Peligros v4 (rol): §4 Des 8 dmg1; §13 Suerte 8 dmg1; §18 Suerte 8 dmg2 (pista nueva diario_guardian); §56 Des 7 dmg1. Empezar con 3.

## Veneno, Sorba y barcaza (literatura + rol + 2D, 11/11)
- Jugador NATIVO (pista `nativo`); náufrago = marinero §42. Empieza con 1 antídoto/tisana y conoce a Sorba.
- NPC Sorba la raicera (choza de turba, §2 humo; fía a nativos). Contrabandista §46 revende caro. Nuevas §67-§73 (choza, tienda, raíz pálida, fabricar, barcaza varada, reparar, amarre).
- Veneno: Aguante 2d6 vs obj 7-9; 1 PV/sección, mín 1, dura 5 secc (Relato 3), no acumula; cura: antídoto, Aliento, lugares @safe (§29, §46). Chip ☠ N + toast + borde verde.
- Antídoto tipo `potion` (no food). 4 oro, stock 2. Receta: 2 (lit/2D) o 3 (rol) raíces — decidir; fabricar en @station fuego (§29, §46) con botón Preparar en bolsa.
- Veneno en §10, §11, §14, §27, §56 (rol citó "186*" = error; verificar). Verificar causa de §27 en texto.
- Barcaza: DECISIÓN PENDIENTE — (lit) misión con gancho, viaje en libro 2, eco en cada final; (rol) 5º final "Zarpar" excluyente. Hitos: rumor 3 oro, casco (tablones §7 + brea, Destreza 8), diario de Orsa + aceite de ámbar, zarpar (aviso sin retorno).
- Directivas: @hazard status=veneno, @status cure, @station, receta en ashlands.json; parsers py+JS en paridad.

## Ajuste del autor: raíces = cura necesaria (11/11)
- El veneno NO expira solo (Relato sí, 3 secc). Se sale con antídoto/raíz preparada; fallback: lugares @safe (§29, §46) para no dejar bloqueos.
- Ser oriundo = saber dónde hay raíces: pista `nativo` marca 🌿 en mapa/sección donde hay raíces y da la receta desde el inicio. Origen no nativo (futuro) no la tendría.
- Raíces en §2, §3, §5 (+ refuerzo: se reponen? no; 3-4 por partida). Sorba vende antídoto/raíz.

## Layout móvil: mapa y combate (11/11)
- Hoy: #mapwrap fijo 150px; #story scrollea; .battle (300px) va DENTRO del scroll → se va con el texto.
- Mapa: cámara que sigue al jugador con zoom ~1.5x en los mismos 150px (mapa completo en ⤢).
- Texto: lectura con mapa fijo; al hacer scroll opcional el mapa colapsa a franja (nombre del lugar) y se expande al tocar.
- Mecánicas (combate, dial ganzúa, pesca, tienda): panel anclado arriba (sticky) que reemplaza al mapa mientras dura; el log/texto scrollea debajo; botones de acción fijos abajo. Al terminar vuelve el mapa.

## ESTADO v4.1 (entrega 1, 11/11) — HECHO
- Motor: @hazard (Destreza/Suerte/Aguante, 2d6 visible, mín 1 PV, <30% PV daño 1, Relato objetivo -3 y daño x0.5), Envenenado (1 PV/sección, no expira; Relato 3 secc; @safe cura), @station + recetas (ashlands.json), pociones/ingredientes apilables, botón Preparar, chip ☠, efectos de daño (número grande, sacudida, borde rojo, estela, vibración, parpadeo PV bajo, log en rojo), panel de combate anclado (#bw) que sustituye al mapa, mapa con zoom 1.5x.
- Libro: isla (§1, §4, diario §22, finales §37), nativo (v_nativo), tisana inicial, raíces §2/§3(x2)/§5, peligros §4, §10 (veneno), §13 (evitable con rumor §50), §56; Sorba §67-70; barcaza §71-72 (misión q_barcaza, hook en finales).
- Bot 120 partidas: 77% victorias (antes 82%); cobertura 50/65 (+§67-72 no alcanzados por el bot).
## PENDIENTE (entrega 2)
- Ganzúa dial, pesca ventana, Precisión por arma, parry/réplica/guardia Hollin.
- Escenarios (assets/scenes) y avatares (assets/avatars) en el motor; imagen Orsa desvaneciéndose (events_src) al morir en §51.
- 🌿 en el mapa para nativo; aviso antes de §31; textos de candados legibles; diario "lugares sin explorar".

## Armas con identidad (rol + 2D, 11/11)
- Escalado con tope: daga daño 3+min(2,floor(Des/3)); arco 3+min(2,floor((Des+Fue)/4)); lanza Fue/3 (hoy Fue/2 la hace la mejor); resto Fue/2.
- Gracias: espada=mejor parada+réplica completa; hacha=ignora guardia Hollin; lanza=empate 1 daño; arco=disparo inicial gratis, no para, esquiva +1; maza=aturde con dobles (1/6); daga=puñalada margen>=5 (+2), parada -1 y ventana 0,30 s; arpón=garfio -1 hab (máx -2).
- Parar: 2d6+ceil(Des/2)+1+bono vs 2d6+hab; bonos espada +1, lanza 0, daga -1, hacha/maza/arpón -2, arco no. Esquivar (arco/daga): sin réplica, 2 usos. 2D: esquiva a saga; rol: esquiva arco en v4 -> decidir.
- Pulso por arma: barra y botón distintos (Acuchillar/Disparar/Tajar/Hachazo/Machacar/Estocada/Arponear); 4 botones máx [Arma][Parar][Magia][Objeto], Huir a menú.
- Poise/Aplomo: a la SAGA (ambos expertos). Maza cubre el hueco con Aturdir por dobles.
- Antes de fijar: simular 10.000 combates por arma (build 4/4/4/3 y 8/1) y ajustar lanza y daga.

## Feedback tras probar v4.1 + d20 (11/11, 4+2 expertos)
- Círculo (dial SVG) sustituye a la barra: ataque, parada, ganzúa, pesca; UN componente dial(config); +4°/punto de Precisión. Zonas: Crítico +3/+2daño, Certero +2, Normal 0, Flojo -2, Guardia -2 atq/-1 daño recibido. Una sola 2d6 con el modificador; sin pulso = Flojo. Tutorial con zona visible la 1ª vez. Relato ignora; botones alternativos.
- Encuentro por pasos: Señal -> Contacto -> Combate; @ambush enemigo|jugador|ninguno (spot=, avoid=); emboscada enemiga: primer golpe parable (ventana +50%); emboscada jugador: asalto gratis +2 sin respuesta; Hollin sin emboscada jugador; 4-5 en el libro. Cinta "¡TE EMBOSCAN!"/"TIENES LA INICIATIVA".
- Responsivo: <600 full; 600-1024 max 720; >=1024 max 960 (2 col opcional); dial clamp(180px,56vmin,320px).
- Mapa: tap solo a adyacente; portal (@portal, coste 1 oro/objeto, espiral dorada, confirmación) con pista; veneno: máx 3 ticks al retroceder; aviso antes de §31; repetir bot.
- d20: NO sustituir 2d6; modo opcional "Dramático" experimental al final (mod=stat-3, CA=2*hab-2+bono, ventaja=3d6 mejores 2 también en 2d6). Dos balances = coste alto.
- Orden entrega 2: mapa adyacente+portales, CSS responsivo, dial ataque (+@ambush/parry), ganzúa, pesca, armas, simular 10.000.

## Sigilo y carga (idea del autor, 11/11) — a validar con expertos
- Sigilo = valor derivado (no es 5º atributo): Destreza + arma (daga +2, arco +1, espada/lanza 0, hacha/maza/arpón -2) - carga (armadura def + floor(objetos/6)) - 2 si llevas la linterna encendida.
- En el paso "Contacto": opción "Avanzar con sigilo" = 2d6 + Sigilo vs Percepción del enemigo (Sombra 7, Carroñero 8, Mastín 9; Hollin no). Éxito -> @ambush jugador; fallo -> te ve (@ambush enemigo); opción "Avanzar normal" -> sin tirada, ambush ninguno salvo spot.
- Gracias: daga = golpe por la espalda +2 daño en el asalto gratis; arco = primer disparo gratis. Relato: sigilo automático.

## Veredicto sigilo y extremos (rol + 2D, 11/11)
- Sigilo EN DADOS (no círculo): 2d6 + Sigilo vs Percepción 8/9/10 (Sombra/Carroñero/Mastín), Hollin inmune. Sigilo = min(Des,4+)... tope +4 de Destreza + bono arma (daga +2, arco +1, pesadas -2) - carga (armadura def x2 + floor(objetos/4)).
- Linterna: no existe como estado -> usar @dark en pasajes oscuros: DESVENTAJA (3d6 peores 2) en vez de -2 fijo. Ventaja (3d6 mejores 2) si el enemigo duerme. +-1,46 de media.
- Extremos del 2d6 (dobles 6/1): RECHAZADOS (duplican Crítico del círculo). Dobles solo en un futuro modo Dramático sin círculo.
- UI: línea Sigilo en ficha con desglose; botón "Avanzar con sigilo · Sigilo N"; chips ⚖ y 🔦; cintas "PASAS INADVERTIDO"/"¡TE HAN OÍDO!" (reutiliza cinta @ambush); etiqueta flotante "Por la espalda +2" (daga).
- Entrega 2: gracia solo daga (+2); arco (disparo gratis) a saga. Percepción oculta hasta avistar.
- Efecto estimado en victoria: +6/+10 puntos con Des media-alta; simular antes de fijar.

## ⚠ DIAL APROBADO = ÚNICO DIAL (11/11, el autor lo recordó con captura)
- Se implementa EXACTAMENTE la demo aprobada (dos fases, aguja 1,25 s Normal, zona oculta hasta ~75° antes y oculta tras pasar, posición aleatoria por fase, Fácil 56°/Normal 44°/Difícil 34°/Experto 26°, Destreza ±3° por punto sobre/bajo 6 mín 14°, fase 2 = 55%, 2 indicadores ○○). Reemplaza la propuesta de dial con 5 sectores (Crítico/Certero/Flojo/Guardia) de los expertos.
- Ataque: fase 1 acertada = Certero (+2 atq); fase 2 acertada = Crítico (+3 atq, +2 daño); fallar fase 1 = Flojo (-2 atq). Parada: misma mecánica con zona menor. Pesca/ganzúa: éxito = ambas fases.

## MODELO DE DOS FACTORES (11/11, decisión del autor: "fuerza vs precisión", como lanzar un balón)
- PRECISIÓN = dial (Destreza + propiedad del arma; habilidad del enemigo achica la zona) -> decide SI y CÓMO impacta (Flojo/Certero/Crítico). No suma daño plano.
- FUERZA = equipo + dados (arma + dado + Fuerza, - armadura) -> decide CUÁNTO daño.
- PARRY = dial. HUIDA = dados (sin dial). Ganzúa/pesca = dial.
- Pendiente: calibrar con simulación (quitar tirada opuesta 2d6 de ataque; modificadores del dial como multiplicador de fuerza).
