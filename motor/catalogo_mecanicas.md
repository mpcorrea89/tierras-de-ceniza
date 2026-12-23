# Catálogo de mecánicas de MetaLibro

Meta: el motor tiene todas las mecánicas como módulos opcionales. Al convertir un libro, se eligen las que su historia pide.
Cada mecánica nueva se construye apagada por defecto, para que los libros que ya existen no cambien.

Estado: **Juego** = ya en el motor · **Arena** = probada en la Arena, falta llevarla al motor · **Acordada** = diseñada (plan v6 o `analysis/pendientes_v4.md`) · **Idea** = propuesta nueva.
Esfuerzo: **S** = una sesión · **M** = 2 a 4 sesiones · **L** = 5 o más.

## Base (siempre activas)
| Mecánica | Estado | Directiva |
|---|---|---|
| Secciones, opciones y finales | Juego | `§`, `ve al N`, `@end` |
| Mapa por lugares y terreno | Juego | `@place`, `@terrain` |
| Nombre y género del protagonista | Juego | `{nombre}`, `{o\|a}` |
| Pistas, misiones, memoria, vínculos | Juego | `@clue` (`q_ m_ r_ v_`), `Si sabes...`, `{si:id\|...}` |
| Mochila y objetos (arma, armadura, llave, comida) | Juego | `@item`, `@take`, `@eat` |
| Vida | Juego | `@hp` |
| Tres modos: Relato, Pulso, Táctico | Juego | — |
| Diario, finales vistos, epitafios | Juego | — |

## Módulos opcionales
| Mecánica | Estado | Úsala cuando la historia tiene... | Esfuerzo |
|---|---|---|---|
| Oro y pagos | Juego | dinero, sobornos, tiendas | — |
| Combate | Juego | peleas o criaturas hostiles | — |
| Pruebas de atributo | Juego | saltos, trepar, resistir, convencer | — |
| Peligros y veneno | Juego | trampas, terreno dañino, enfermedad | — |
| Descanso en lugar seguro | Juego (`@safe`) | refugios, posadas, campamentos | — |
| Recetas en una estación | Juego (`@station`) | fogones, alquimia, oficios | — |
| Cadáveres saqueables | Juego (`@corpse`) | campos de batalla, naufragios | — |
| Magia de hechizos | Juego (`@learn`) | magos, rituales, poderes | — |
| Retratos de personajes | Juego (`@npc`) | personajes recurrentes | — |
| Música por emoción | Juego (`@mood`) | siempre que haya cambios de tono | — |
| Punto sin retorno | Juego (`noReturn`) | un viaje que no admite volver | — |
| Daño por dado del arma + bonus | Arena | combate con armas variadas | M |
| Estamina, esquiva y parry | Arena | duelos donde importa el cansancio | M |
| Escudo contra proyectiles y alcance | Arena | arqueros, lanzas, batallas | S |
| Estados: aturdir, sangrar, cegar, veneno | Arena | monstruos con ataques especiales | M |
| Habilidades de jefe | Arena | un villano final o enemigos únicos | S |
| Equipo por casillas | Arena (combate) / Acordada | botín, armaduras, joyas, tesoros | L |
| Sigilo y emboscada | Arena / Acordada | infiltrarse, espiar, cazar, ladrones | M |
| Oscuridad | Acordada (`@dark`) | cuevas, noche, minas | S |
| Arco con flechas contadas | Acordada | cazadores, arqueros, escasez | M |
| Caza | Acordada (`@caza`) | supervivencia en la naturaleza | S |
| Cerraduras y ganzúa | **Juego (módulo `cerraduras`, 13-12)** · `@lock` | cofres, prisiones, robos | — |
| Comercio con venta y regateo | Acordada | mercados, mercaderes, viajes | M |
| Tiradas comunes, Temple y atención pasiva | Acordada | historias con muchas pruebas distintas | M |
| Magia de sangre y arcana (Chispa) | Acordada | magia con costo, pactos | L |
| Oficios y especialidades | Acordada | gremios, profesiones del héroe | M |
| Dos condiciones por opción | Acordada | decisiones con varios requisitos | S |
| Mapa por zonas y pisos | **Juego (primera parte, 23-12)**: mapa propio de una región con `@lugar Sala | dentro=Lugar | en=X,Y` y `mapa=Título` en el lugar padre; faltan pisos y vista general | islas, torres, mazmorras, ciudades | L |
| Compañeros | Idea | aliados que viajan contigo (Ember) | L |
| Reputación con facciones | Idea | bandos, clanes, pueblos rivales | M |
| Tiempo y reloj (días, plazos) | Idea | una amenaza con fecha, viajes largos | M |
| Miedo o cordura | Idea | terror, lo sobrenatural | M |
| Hambre y raciones | Idea | travesías, asedios, naufragios | S |
| Diálogo con actitud | Idea | negociaciones, interrogatorios | M |
| Palabras clave entre libros | Idea | sagas de varios libros | S |
| Acertijos | Idea | esfinges, puertas mágicas, misterios | S |
| Candado de combinación | **Juego (módulo `cerraduras`, `code=`, 13-12)** | códigos escondidos en el texto, cofres, bóvedas | — |
| Combinar objetos | **Juego (módulo `combinar`, `@combine`, 13-12)** | aventuras de ingenio, supervivencia, alquimia | — |
| Examinar la escena | **Juego (módulo `examinar`, `@spot`, 13-12)** | salas con secretos, investigación | — |
| Palancas e interruptores | **Juego (módulo `palancas`, `@levers`, 13-12)** | templos, máquinas, mazmorras | — |
| Ordenar una secuencia | **Juego (módulo `secuencia`, `@sequence`, 14-12, sin probar en teléfono)** | rituales, campanas, estatuas | S |
| Descifrar un mensaje | **Juego (módulo `descifrar`, `@cipher`, 14-12, sin probar en teléfono)** | espías, runas, cartas secretas | M |
| Instrucciones de un mapa | **Juego (módulo `mapa_tesoro`, `@treasure`, 14-12, sin probar en teléfono)** | tesoros, búsquedas | S |
| Contrarreloj por turnos | **Juego (módulo `contrarreloj`, `@countdown`, 14-12, sin probar en teléfono)** | salas que se inundan o se cierran | M |
| Pistas graduales | **Juego (módulo `pistas`, `@hint`, 14-12, sin probar en teléfono)** | cualquier libro con rompecabezas | S |
| Presentar una prueba | **Juego (módulo `juicio`, `@trial`, 14-12, sin probar en teléfono)** | juicios, interrogatorios, discusiones | M |
| Deducción y acusación | **Juego (módulo `deduccion`, `@deduce`, 14-12, sin probar en teléfono)** | misterios, crímenes | L |
| Desactivar una trampa (minijuego) | **Juego (módulo `trampas`, `@disarm`, 14-12, sin probar en teléfono)** | trampas, artefactos | M |
| Forja o pesca (minijuego de ritmo) | **Juego (módulo `oficio`, `@craft`, 14-12, sin probar en teléfono)** | oficios, aldeas, viajes | M |
| Dados de taberna | **Juego (módulo `dados`, `@dice`, 14-12, sin probar en teléfono)** | tabernas, apuestas | M |

## Cómo se desarrolla cada mecánica (una a la vez)
1. Ficha: media página con qué hace, cómo se escribe en el libro y cómo se ve en Pulso, Táctico y Relato. El autor la aprueba.
2. Demo suelta: una página solo con la mecánica (como `motor/demos/ganzua.html`). El autor la prueba y pide ajustes en una sola lista.
3. Motor: se integra como módulo apagado por defecto, con su laboratorio en `motor/labs/`.
4. Pruebas: validador, paridad de parsers y partidas en Node. Se anota en este catálogo y en `BITACORA.md`.

## Cómo se enciende un módulo
En el ruleset: `"modules": ["cerraduras"]`. Sin esa línea el motor ignora la directiva y el validador avisa.

### Cerraduras (`@lock`)
`@lock Nombre | key=Llave | pick=8 | force=10 | trap=3 | win=N | lose=M` (opcionales `tool=Ganzúa`, `nivel=1..4`)
- Llave: abre siempre. Forzar: 2d6 + Fuerza ≥ force; si falla, daño de 1 a trap, nunca mata.
- Ganzúas: objeto `@item material Ganzúa` (se apilan hasta 9 en un hueco; se encuentran de a 2 o 3).
- Pulso: minijuego táctil (la mecánica de Skyrim, con estilo MetaLibro). Arrastrar para elegir el ángulo, mantener GIRAR. Si el ángulo es malo la cerradura se traba, el teléfono vibra y la ganzúa se gasta; trabada mucho rato, se rompe. Soltar no rompe nada. Abrir no lleva a `lose`; quedarse sin ganzúas o dejarlo cierra esa opción en esta visita.
- Niveles: `nivel=` o, si falta, según pick (≤7 sencilla, 8–9 firme, 10–11 recia, ≥12 maestra). Zona buena 36/24/14/8 grados, más ancha con Destreza; aguante 1,4/1,1/0,85/0,65 s + 0,05 s por punto de Destreza. Simulado con Destreza 5: ganzúas rotas por cerradura 0,1 / 0,3 / 0,8 / 2,0.
- Táctico (o dados físicos): 2d6 + Destreza ≥ pick; si falla, se rompe una ganzúa y lleva a `lose`. Relato abre solo.
- La sección debe tener otra opción para irse. Ejemplo en `books/laboratorio.txt` §17–§20.
- Candado de combinación: `@lock Nombre | code=714 | intentos=3 | pista=c_id | simbolos=runas | ayuda=1 | win=N | lose=M`. Ruedas que se giran deslizando el dedo; igual en Pulso y Táctico. Relato abre solo si tienes la pista; si no, muestra las ruedas. Con la pista, el texto del @clue aparece como recuerdo. `ayuda=1` dice cuántas ruedas van bien. Acabar los intentos lleva a `lose`. El validador avisa si el código no aparece en otra sección ni en una pista. Demo: `motor/demos/candado.html`; laboratorio: `motor/labs/lab50_candado.txt`.

### Combinar objetos (`@combine`)
`@combine A + B (+ C, D) = tipo Objeto | usos=N | deja=Obj | conserva=Obj | donde=estación | fallo=quema N | pista=c_id | separar=si`
- Se enciende con `"modules": ["combinar"]`. La línea puede ir en cualquier sección (la receta es de todo el libro).
- Ingredientes (2 a 4) por nombre o por tipo: `#hierba` acepta cualquier objeto con esa etiqueta (`@item material Salvia #hierba`). Orden libre.
- Resultado: `pocion` (`cura=`, `vida=`), `arma` (`daño=`, `habilidad=`), `armadura` (`def=`), `herramienta` (`efecto=`), `material` o `comida`. En pociones, `usos=` es la cantidad; en lo demás se muestra.
- `conserva=` la herramienta no se gasta. `deja=` lo que queda al gastarse. `donde=` exige estar en una sección con `@station`; si no, `fallo=quema N` quita N de vida (nunca mata) o muestra el texto. `separar=si` deja deshacer el objeto en la mochila.
- Recetario en el diario: la receta se conoce con la `pista=` o al descubrirla probando. En la mochila, «🧪 Combinar» abre la mesa con «Preparar» para las conocidas. En una estación aparecen como «🔥 Preparar».
- Una mezcla que no existe: «No encajan» (con `"combineFail": "pierde"` en el ruleset se pierde un ingrediente).
- Igual en Relato, Pulso y Táctico. Las recetas de `@station` del ruleset (Cenizas) siguen iguales.
- El validador avisa: módulo apagado, ingredientes o etiquetas que ningún @item da, estación o pista inexistentes, `conserva=` fuera de los ingredientes, `separar=si` con tipos, recetas repetidas, menos de 2 o más de 4 ingredientes.
- Demo: `motor/demos/combinar.html`; laboratorio: `motor/labs/lab51_combinar.txt`; prueba en Node: `tools/nodetest/combinar.js`.

### Examinar la escena (`@spot`)
`@scene archivo` (una por sección) y `@spot Nombre | texto=lo que lees | en=X,Y | pista=c_id:Texto | objeto=tipo Nombre | oro=N | ir=N | requiere=Objeto | oculto=c_id | prueba=atributo N | falla=texto | trampa=N | aviso=c_id`
- Se enciende con `"modules": ["examinar"]`. Varias líneas `@spot` en una sección forman la escena (6 o menos en el teléfono).
- Bajo el texto aparece «🔍 Examinar» con un botón por punto. Cada punto se mira una vez por partida y lo encontrado queda escrito en la página, en el tono del libro.
- `pista=` anota una pista; `objeto=` da un objeto (`llave`, `pocion`, `arma`, `herramienta`, `material`…); `oro=` monedas; `ir=N` deja un botón para pasar a otra sección.
- `oculto=c_id`: el punto solo aparece si sabes esa pista (saber premia). `requiere=Linterna`: sin el objeto el punto queda a la vista pero «muy oscuro».
- `prueba=destreza 8`: Relato lo encuentra sin prueba; Táctico tira 2d6 + atributo ≥ N; Pulso abre la lupa: la ilustración de la sección en penumbra (o cada punto como figura si no hay), y se arrastra la lupa hasta el brillo antes de que se apague la vela (el atributo agranda la lupa; la dificultad acorta la vela). Si falla, se lee `falla=` y el punto queda mirado.
- `trampa=N` quita N de vida al examinar (nunca mata); con la pista `aviso=` se esquiva.
- **Ilustración de la escena.** `@scene archivo` usa `assets/scenes/archivo.webp` (también .png o .jpg), que `build.py` incrusta en el HTML. En Pulso la lupa recorre ese dibujo en penumbra y el brillo cae donde dice `en=X,Y` del punto (porcentaje del ancho y del alto, con un pequeño desvío al azar). Sin `@scene`, o si falta el archivo, la lupa dibuja figuras simples con el nombre de cada punto: ningún libro se queda sin jugar.
- **Regla al convertir un libro:** toda sección con `@spot` que lleve `prueba=` pide su ilustración. El prompt de arte sigue la guía de estilo del libro (en Cenizas, grabado en blanco y negro) y **nombra cada punto para que se vea en el dibujo**, separado de los demás y sin texto escrito. Plantilla: «[estilo del libro]. [La escena en una frase]. Se ven con claridad y separados: [punto 1, dónde está], [punto 2, dónde está]… Encuadre horizontal 4:3, sin texto». Cuando llega la imagen, se mira dónde quedó cada punto y se anota `en=X,Y` en el libro.
- El validador avisa: módulo apagado, falta `texto=`, `ir=` a una sección que no existe, pistas u objetos que no existen, `prueba=` mal escrita, más de 6 puntos, `@scene` sin archivo, `en=` fuera de 0 a 100, puntos con prueba sin `en=` y secciones con prueba sin `@scene`. Lo encontrado cuenta como obtenido en esa sección.
- Demo: `motor/demos/examinar.html`; laboratorio: `motor/labs/lab52_examinar.txt`; prueba en Node: `tools/nodetest/examinar.js`.

### Palancas e interruptores (`@levers`)
`@levers Nombre | code=arriba,abajo,arriba | intentos=3 | pista=c_id | win=N | lose=M | trampa=N | aviso=c_id` y, por palanca y en orden, `@lever Nombre | en=X,Y | inicio=arriba | dura=fuerza 9`. Opcional `@scene archivo` (el muro o la máquina).
- Se enciende con `"modules": ["palancas"]`. Sin `@lever`, las palancas se llaman I, II, III… según `code=`.
- Se mueven las palancas y se acciona el mecanismo. Bien: se abre `win`. Mal: «oyes N chasquidos de M» (cuántas están en su sitio: se razona leyendo), se gasta un intento y salta la trampa (nunca mata; con la pista `aviso=` se esquiva). Sin intentos se traba y lleva a `lose`, que debe ser otro camino.
- Con la pista `pista=` aparece «📜 Colocar según la pista» (saber premia).
- **Relato:** un toque por palanca, intentos sin límite, sin trampa; las duras ceden solas.
- **Táctico:** un toque por palanca; una palanca `dura=fuerza 9` pide 2d6 + Fuerza ≥ 9 (si falla, no cede y se puede insistir).
- **Pulso:** «Ir al muro de las palancas»: el muro (la `@scene` si existe, o piedra dibujada) con cada palanca en `en=X,Y`. Se arrastra cada mango con el dedo hasta el tope, como al tirar de verdad; las duras resbalan y vuelven si vas rápido (el atributo da más margen). Instrucción en una línea: «Arrastra cada palanca hasta el tope; las duras, despacio». Sin dial ni aguja.
- El validador avisa: módulo apagado, `@lever` sin `@levers`, `code=` vacío o con valores que no son arriba/abajo, número de `@lever` distinto de `code=`, `win`/`lose` que no existen o faltan, intentos/trampa no numéricos, pistas inexistentes, `en=` fuera de 0 a 100, `dura=` mal escrita, `inicio=` inválido, más de 6 palancas, sección sin otra salida.
- Demo: `motor/demos/palancas.html`; laboratorio: `motor/labs/lab53_palancas.txt`; prueba en Node: `tools/nodetest/palancas.js`.

## Cómo se eligen al convertir un libro
1. La biblia del libro marca las señales (¿hay dinero?, ¿hay magia?, ¿hay viaje largo?).
2. Cada señal enciende los módulos de la columna "Úsala cuando...".
3. El libro declara sus módulos en su ruleset; los demás quedan apagados.

### Los diez acertijos (14-12, `@sequence` `@cipher` `@treasure` `@countdown` `@hint` `@trial` `@deduce` `@disarm` `@craft` `@dice`)
Hechos de una vez para que Marcelo los pruebe juntos en el laboratorio (lab54 a lab63). Comparten una base: `intentos=N` (Relato sin límite), `win=N`, `lose=M` (fallar abre otro camino), `trampa=N` con `aviso=c_id` (nunca mata; con la pista se esquiva), `pista=c_id` (botón que lo resuelve) y `da=` (premio: `tipo Nombre`, `c_id:Texto`, `oro N`, separados por `;`). El estado de cada acertijo queda en `G.pz` y se guarda.
Desde el 14-12 cada una sigue a su gemela en el juego mejor valorado (tabla completa en `motor/referentes_mecanicas.md`).
- **Secuencia** (Ocarina of Time) `@sequence Nombre | orden=A, B, C | pista=c_id`: se tocan las piezas en orden y el avance se ve en notas; al equivocarse dice cuántas acertaste. La pista te enseña el orden y lo hace sonar, pero lo repites tú (en Relato lo resuelve). En Pulso, sin repetidas, se arrastran a una repisa; con repetidas (campanas), se tocan con sonido.
- **Descifrar** `@cipher Nombre | texto= | tipo=cesar N|espejo|glifos | clave=c_id | letras=c_id:LETRAS | prueba=atributo N`: César y espejo se corren con un disco. Con `tipo=glifos` (Chants of Sennaar) cada letra es un glifo fijo: se toca y se le da letra, la palabra se fija cuando está entera bien y no se gastan intentos; `letras=` da algunas. Al descifrar ganas una pista con el mensaje.
- **Mapa** (Red Dead 2) `@treasure Nombre | tam=6 | inicio=X,Y | meta=X,Y | marcas=X,Y:Roca;… | mapa=c_id | niebla=no | boceto=no`: «Mirar el boceto» dibuja las señales y la ✕; en Pulso y Táctico solo ves las casillas cercanas. Se cava; al fallar dice frío, tibio o caliente.
- **Contrarreloj** (Majora's Mask) `@countdown Nombre | turnos=4 | lose=N | mitad=texto | final=texto` y `@countdown fin`: cada sección nueva gasta un turno; la barra se ve siempre, avisa a la mitad y en el último turno se pone roja. Relato: dos turnos más.
- **Pistas** (Layton) `@hint Texto | costo=N`: de la más vaga a la más clara; la tercera es la súper pista. Se pagan con «Moneda de pista» (se esconden en `@spot … | objeto=objeto Moneda de pista`) y si no hay, con oro. En Relato son gratis.
- **Juicio** (Ace Attorney) `@trial` + `@claim Frase | prueba=c_id u Objeto | mas= | revela=c_id:Texto | si=`: se pasa de frase en frase con ◀ ▶, «Insistir» saca `mas=` (y `revela=`), y solo las frases con `prueba=` mienten. Ganas al demostrarlas todas; presentar donde no miente gasta un intento. Pulso: se arrastra la tarjeta sobre la frase.
- **Deducción** (Golden Idol) `@deduce Nombre | frase=[culpable] … | culpable=X` + `@option culpable | opciones=A, B:c_id`: una palabra con `:c_id` aparece solo al saber esa pista (en Relato, todas); avisa cuántas faltan. «Casi» si falla una pieza. Pulso: fichas a los huecos.
- **Trampa** (Baldur's Gate 3) `@disarm Nombre | herramienta=Objeto | gasta=si | prueba=destreza 8 | pasos=3`: sin la herramienta no se puede (Relato sí); al lograrlo se gasta. Táctico: una tirada por paso; Pulso: la herramienta por un canal sin tocar los bordes.
- **Oficio** `@craft Nombre | tipo=forja|pesca | prueba=fuerza 7 | da= | mejor=`: forja como Kingdom Come 2 (el hierro se enfría, golpes en marcas distintas, fuelle, grietas en frío; dos calentadas o menos sin grietas da `mejor=`); pesca como Stardew (mantener al pez en la barra; si nunca se escapa, `mejor=`). Táctico, una tirada (4 de más da `mejor=`); Relato, sale bien.
- **Dados** (Farkle de Kingdom Come) `@dice Nombre | rival= | apuesta=5 | meta=1500 | juego=suma`: seis dados, apartas los que puntúan (1 = 100, 5 = 50, tríos, escaleras) y decides anotar o seguir; una tirada sin puntos pierde la ronda. Con Suerte 6 o en Relato, una tirada de la suerte por partida. `juego=suma` deja el juego de tres dados anterior.
**Láminas (14-12):** cada mecánica (también cerraduras, combinar, examinar sin `@scene` y palancas sin `@scene`) se abre con una lámina dibujada en tinta y pergamino; los dados se dibujan con sus puntos, el mapa con íconos (roca, árbol, barca, cueva, pozo, torre, cruz, puente, casa, agua) y la secuencia con losas de piedra. Un libro con `@fondos carpeta` usa sus propias imágenes de `assets/fondos/carpeta/` (ver `guia_fondos_mecanicas.md`).
Pendiente: probarlos en el teléfono.
