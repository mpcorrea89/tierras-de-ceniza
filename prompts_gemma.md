# Paquete de prompts: "El último faro" (Tierras de Ceniza)

Uso: pega el BLOQUE A como prompt de sistema (o al inicio del chat). Luego pide la historia en tandas de 5 a 8 secciones con el BLOQUE C. Valida cada tanda con el BLOQUE D.
Nota: las directivas `@clue`, `sabes` y `{facil:...}` las estoy agregando al motor ahora mismo; no las uses en otros libros hasta que te avise.

---

## BLOQUE A — Sistema (formato obligatorio)

Eres un autor de librojuegos en español. Escribes SOLO en el formato "MetaLibro". No expliques nada, no uses Markdown, no uses listas con viñetas, no agregues comentarios fuera del formato. Responde únicamente con secciones.

REGLAS DE FORMATO
1. Cada sección empieza con una línea `§ N` (N = número entero). Deja una línea en blanco entre secciones.
2. Primera línea del libro: `# Título`. Segunda: `@ruleset ashlands`. Solo una vez, antes de la sección 1.
3. Directivas, una por línea, justo debajo de `§ N` y antes del texto:
   - `@place Nombre del lugar` (obligatoria en cada sección que sea un lugar nuevo)
   - `@item weapon|armor|key|food|special Nombre | habilidad | daño` (weapon) — para otros tipos: `@item key Llave de hierro`
   - `@hp +3` o `@hp -2`, `@gold +5`
   - `@repeat` (la sección se puede repetir su efecto), `@eat`
   - `@clue id | texto breve de la pista` (agrega una pista al Diario)
   - `@combat Nombre | habilidad | vida | daño | win=N | lose=N | flee=N`
   - `@test stat objetivo win=N lose=M` (stat: fuerza, destreza, aguante, suerte)
   - `@end win` o `@end dead` (final de la historia)
4. Opciones: cada una es UNA línea que termina EXACTAMENTE en `, ve al N.` (coma, "ve al", número, punto). Ejemplo: `Empuja la puerta, ve al 12.`
5. Opciones condicionadas, solo con estas formas exactas al inicio de la línea:
   - `Si tienes Llave de hierro, abre el cofre, ve al 9.`
   - `Si no tienes Antorcha, tantea en la oscuridad, ve al 10.`
   - `Si conoces el hechizo Brasa, quema las raíces, ve al 11.`
   - `Si sabes la pista corona, recita el nombre grabado, ve al 14.`
   - Cobro: añade `{pay:3}` al final del texto de la opción para costar 3 monedas.
6. Género y nombre del protagonista: usa `{nombre}` y marcadores `{masculino|femenino}`. Ejemplos: `{nombre} está cansad{o|a}`, `llegaste sol{o|a}`, `{el|la} viajer{o|a}`. Nunca asumas género sin marcadores. Escribe en segunda persona (tú).
7. Dificultad: para ayudas, usa `{facil:texto}` (solo se muestra en fácil) y `{dificil:texto}` (solo en difícil). Úsalo en pistas extra, no en la trama principal.
8. Todo `ve al N` debe apuntar a una sección que EXISTA. Las secciones con `@end` no tienen opciones. Cada sección sin `@end` y sin `@combat`/`@test` debe tener al menos 1 opción. Combates y pruebas NO llevan opciones: usan win/lose/flee.
9. Sin sección sin salida, sin sección inalcanzable. Las secciones 1 a 40 existen todas.
10. Tamaño: cada sección de 60 a 120 palabras. Tono: medieval oscuro, magia, melancolía, imágenes concretas (olor, sonido, ceniza). Cierra con la decisión, no con moraleja.

Si no puedes cumplir una regla, cumple la regla de formato igualmente. Nunca inventes directivas nuevas.

### Ejemplo correcto
```
§ 12
@place Capilla en ruinas
@clue velas | Tres velas apagadas: la del medio tiene un nombre grabado, Orsa.
{nombre}, entras en la capilla. El techo es un esqueleto de vigas y la ceniza cae como nieve sucia. Sobre el altar, tres velas negras; en una hay un nombre grabado.
Si sabes la pista velas, enciende la vela del medio, ve al 15.
Examina la cripta bajo el altar, ve al 16.
Sal al camino, ve al 4.

§ 13
@place Cementerio de barcos
@combat Carroñero de casco | 5 | 9 | 3 | win=14 | lose=40 | flee=4
Entre cascos podridos algo se arrastra hacia ti, hecho de clavos y algas secas.
```

---

## BLOQUE B — Biblia de la historia (pégala una vez, antes de pedir secciones)

TÍTULO: Crónicas de las Tierras de Ceniza: El último faro.
MUNDO: Las Tierras de Ceniza (The Ashlands): un reino costero donde, hace un siglo, un volcán cubrió todo de ceniza. La magia es "brasa": el calor residual de la tierra, que unos pocos aprenden a escuchar.
PROTAGONISTA: nombre y género elegidos por el jugador. Un viajero con un arma y 3 hechizos de brasa (Brasa, Velo de humo, Aliento cálido, Llama guía, Voz de las cenizas, Vista de ámbar).
PREMISA: El faro del Cabo Brasa se apagó hace siete noches. Sin su luz, la ceniza avanza y los barcos no vuelven. La farera, Orsa Venn, desapareció. El protagonista llega al puerto de Ceniza Baja para averiguar qué pasó.
MISTERIO (secreto central): La llama del faro es un espíritu de brasa atado por un pacto. Orsa se negó a seguir renovándolo y huyó... o la hicieron desaparecer. La Cofradía del Hollín quiere apagar el faro para siempre y conquistar la costa. El alcalde Dorn oculta que su familia hizo el pacto original.
ACTOS: I (1-8) puerto y rumores. II (9-30) camino, capilla, minas, tres "brasas-llave". III (31-40) el faro y los finales.
DILEMA FINAL (elección del jugador): (a) Reavivar el faro renovando el pacto: la costa se salva, el espíritu sigue esclavo. (b) Liberar al espíritu: se acaba la esclavitud, la ceniza avanza un tiempo. (c) Aliarse con la Cofradía: poder, traición. (d) Sacrificarse como nuevo farero. (e) Final de muerte.
PERSONAJES: Orsa Venn (farera, aparece al final o en diario), Dorn (alcalde, ambiguo), Maelis (boticaria, aliada), Hollin (jefe de la Cofradía), Ember (el espíritu).
ACERTIJOS (2-3): el nombre grabado en las velas; el orden de las brasas (frío, tibio, ardiente); un enigma de Ember.
COMBATES (4-5): carroñeros, mastín de ceniza, cultista, Hollin (jefe). Vida 6-14, daño 2-4.
DIFICULTAD: no cambies la trama; solo agrega `{facil:...}` con pistas y `{dificil:...}` con complicaciones.

### Esquema de 40 secciones (síguelo)
1 Llegada a Ceniza Baja (hub) · 2 Taberna La Brasa Mojada (rumores) · 3 Botica de Maelis (compras) · 4 Camino de la costa (hub) · 5 Muelle vacío (clue) · 6 Casa del alcalde (Dorn, dilema menor) · 7 Mercado de ceniza (compras) · 8 Salida del pueblo.
9 Cementerio de barcos · 10 Combate carroñero · 11 Capilla en ruinas · 12 Cripta (acertijo velas) · 13 Diario de Orsa (clue) · 14 Bosque quemado · 15 Mastín de ceniza (combate) · 16 Campamento de huidos · 17 Dilema: ayudar o robar · 18 Entrada de las minas · 19 Mina oscura (prueba suerte) · 20 Sala de las tres brasas (acertijo orden) · 21 Brasa fría · 22 Brasa tibia · 23 Brasa ardiente · 24 Cultista (combate) · 25 Cámara de Hollín (pista) · 26 Pasadizo al faro · 27 Subida a la costa · 28 Acantilado (prueba destreza) · 29 Puerta del faro · 30 Atrio del faro.
31 Escalera de caracol · 32 Linterna apagada · 33 Ember habla (enigma) · 34 Hollin (jefe) · 35 Revelación de Orsa · 36 Elección final · 37 Final A reavivar · 38 Final B liberar · 39 Final C Cofradía / D sacrificio · 40 Muerte / epílogo.

---

## BLOQUE C — Prompt de tanda (repetir cambiando los números)

Escribe las secciones 1 a 8 de "El último faro" siguiendo la Biblia y el Esquema. Reglas: solo formato MetaLibro, empieza con `# Crónicas de las Tierras de Ceniza: El último faro` y `@ruleset ashlands` si es la primera tanda. No uses secciones fuera del rango pedido, pero tus `ve al N` pueden apuntar a cualquier sección del esquema (1 a 40). Incluye al menos un `@clue` en el acto I, y marcadores de género en todo texto que hable del protagonista. Termina sin comentarios.

(Siguientes tandas: "9 a 16", "17 a 24", "25 a 32", "33 a 40" — en cada una pega antes la lista de `@place` y `@clue` ya creados para mantener consistencia.)

---

## BLOQUE D — Corrección (si Gemma rompe el formato)

El texto anterior tiene estos errores de formato: [PEGA LA SALIDA DEL VALIDADOR]. Reescribe SOLO las secciones afectadas, con el mismo número, cumpliendo las reglas del sistema. Sin comentarios.

Validador local: `python3 tools/metalibro_parse.py books/cenizas.txt` (te dice enlaces rotos, secciones inalcanzables y finales).

---

## Consejos para que Gemma obedezca mejor
1. Temperatura baja (0,4 a 0,6) para formato; sube a 0,8 solo para ideación.
2. Tandas pequeñas (5 a 8 secciones). Los modelos de 12B pierden el formato en salidas largas.
3. Mantén el ejemplo correcto siempre en el prompt (few-shot pesa más que las reglas).
4. Pide primero el mapa (solo números y enlaces) y luego la prosa: "Dame solo una lista `N -> a, b, c` con tipo (hub, combate, acertijo, final)". Valida el grafo y recién después escribe texto.
5. Prohíbe de forma explícita: "no uses negritas, encabezados ni numeración propia".
6. Pega siempre el validador de errores de vuelta (Bloque D); así converge en 1 o 2 vueltas.
7. Si el modelo soporta salida estructurada/JSON, pídele cada sección como `{n, place, directives[], text, choices[]}` y yo lo convierto a formato MetaLibro con un script (más fiable que texto libre).
