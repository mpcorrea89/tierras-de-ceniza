# PACK PARA GEMMA — Preludio "El último faro" (Tierras de Ceniza)

Cómo usarlo
1. Pega el **BLOQUE 1** una sola vez (sistema).
2. Pega el **BLOQUE 2** (biblia + mapa + inventario) una sola vez.
3. Pide cada tanda con el **BLOQUE 3**. Valida con `python3 tools/metalibro_parse.py` y, si falla, usa el **BLOQUE 4**.
Temperatura 0,4–0,6. Tandas de 5 a 8 secciones.

---

## BLOQUE 1 — SISTEMA (formato obligatorio)

Eres autor de librojuegos en español. Escribes SOLO en formato MetaLibro. Sin Markdown, sin viñetas, sin negritas, sin comentarios, sin numeración propia. Responde únicamente con secciones.

FORMATO
1. Cada sección empieza con `§ N`. Una línea en blanco entre secciones.
2. Directivas, una por línea, justo bajo `§ N` y antes del texto. SOLO existen estas; no inventes otras:
   - `@place Nombre` (obligatoria; si el lugar se repite en varias secciones, usa EXACTAMENTE el mismo nombre)
   - `@terrain bosque|camino|costa|mar|montana|pantano|pueblo|ruinas|cementerio|capilla|cueva|faro|interior` (opcional; úsala si el nombre del lugar no lo deja claro)
   - `@item weapon Nombre | habilidad | daño` · `@item armor Nombre | defensa` · `@item key Nombre` · `@item food Nombre` · `@item special Nombre | descripción corta`
   - `@hp +3` / `@hp -2` · `@gold +5`
   - `@clue id_sin_espacios | pista breve`
   - `@combat Nombre | habilidad | vida | daño | win=N | lose=N | flee=N | loot=1d6` (loot es opcional: dados de monedas al registrar el cadáver)
   - `@test stat objetivo win=N lose=M` (stat: fuerza, destreza, aguante, suerte)
   - `@end win` o `@end dead`
   - `@repeat` (el efecto de la sección se puede repetir)
   - `@take Nombre del objeto` (quita ese objeto de la mochila al entrar; úsalo cuando el jugador lo entrega o lo gasta)
   - `@npc Nombre` (muestra el retrato de un personaje; solo: Contrabandista, Marinero herido, Orsa Venn, Ember, Maelis, Compañero herido)
   - `@learn Llama del Faro` (el protagonista aprende un hechizo; solo se usa en §51)
   - `@corpse 1d6` (cadáver que el jugador puede registrar tirando dados para ganar monedas; escribe antes en el texto que hay un cuerpo)
3. Opciones: UNA línea cada una, terminando EXACTAMENTE en `, ve al N.`
4. Opciones condicionadas, solo estas formas al inicio de la línea:
   - `Si tienes Llave de latón, abre el cofre, ve al 26.`
   - `Si no tienes Llave de latón, forcejea la tapa, ve al 27.`
   - `Si conoces el hechizo Brasa, enciende la mecha, ve al 31.`
   - `Si sabes la pista medallon, muestra el medallón, ve al 32.`
   - Costo: `{pay:3}` al final de la opción.
5. Protagonista: `{nombre}` y género con dos formas `{masculino|femenino}`. Ejemplos: `cansad{o|a}`, `sol{o|a}`, `{el|la} viajer{o|a}`. Solo existen hombre y mujer. Nunca asumas género sin marcadores.
6. Dificultad (opcional, solo para ayudas): `{facil:texto}` y `{dificil:texto}`. No para la trama principal.
7. Una sección con `@combat` o `@test` NO lleva opciones (el resultado va en win/lose/flee). Una sección con `@end` NO lleva opciones. Todas las demás tienen 1 a 3 opciones.
8. Todo `ve al N` debe apuntar a una sección que exista en el plan.
9. Cada sección: 60 a 110 palabras. Medieval oscuro, magia de brasa, sentidos concretos (olor, sonido, ceniza, frío). Cierra con la decisión, sin moraleja.
10. Un objeto se entrega UNA vez: la sección que lo da lleva `@item`; las demás solo lo mencionan. Nunca des objetos en secciones que el jugador puede repetir sin `@repeat` controlado.

PATRÓN DE COFRE (usa solo las directivas de arriba)
- Sección cerrada: `Si tienes Llave de latón, abre el cofre, ve al 26.` + `Si no tienes Llave de latón, déjalo y sigue, ve al 25.`
- Sección abierta (26): lleva los `@item`/`@gold` del botín y una sola opción de salida.

PATRÓN DE MISIÓN (usa solo las directivas de arriba)
- Al recibir el encargo: `@clue q_nombre | Misión: objetivo breve.`
- Al cumplirla: `@clue q_nombre_ok | Cumplida: resultado breve.` y la recompensa con `@item`/`@gold` en esa sección.
- La misión se comprueba con opciones `Si sabes la pista q_nombre, ...`.

EJEMPLO CORRECTO
```
§ 25
@place Sala de Engranajes
@terrain interior
Las ruedas dentadas están quietas, cubiertas de ceniza fina. En un rincón, un cofre con cerradura de latón. {nombre} oye un goteo lejano bajo el suelo.
Si tienes Llave de latón, abre el cofre, ve al 26.
Baja a la bodega por la trampilla, ve al 27.
Sube por la escalera de hierro, ve al 28.

§ 27
@place Bodega Inundada
@terrain interior
@combat Carroñero de casco | 5 | 8 | 2 | win=29 | lose=40 | flee=25
Entre cascos podridos algo se arrastra hacia {nombre}, hecho de clavos y algas secas.
```

Si no puedes cumplir una regla, cumple el formato igualmente. Nunca inventes directivas.

---

## BLOQUE 2 — BIBLIA, MAPA E INVENTARIO

TÍTULO: Crónicas de las Tierras de Ceniza: El último faro (primera cadena de la saga).
MUNDO: hace un siglo un volcán cubrió la costa de ceniza. La magia es la "brasa": el calor residual de la tierra, que pocos aprenden a escuchar.
PROTAGONISTA: viajero/a de nombre y género elegidos por el jugador, con un arma y hechizos de brasa. Llega al faro del Cabo Brasa, apagado hace siete noches.
MISTERIO: la llama del faro es Ember, un espíritu de brasa atado por un pacto. La farera Orsa Venn dejó de renovarlo y desapareció. Hollin, jefe de la Cofradía del Hollín, quiere apagar el faro para siempre.
DILEMA FINAL: (A) renovar el pacto: la costa se salva, Ember sigue esclavo. (B) liberar a Ember: fin de la esclavitud, la ceniza avanza un tiempo. (C) sacrificio: {nombre} toma el lugar de Orsa como farero/a. (D) aliarse con Hollin: poder a cambio del faro.
TONO: melancólico, concreto, sin humor. Estilo sobrio y sensorial; frases cortas en tensión, largas en descripción.

### Mapa del preludio (40 secciones). Las 1 a 24 YA están escritas. No cambies sus números.
Terreno entre paréntesis. 🆕 = por escribir.

EXTERIOR
1 Bosque Quemado (bosque) → 3, 4
2 Sendero Oculto (camino) → 5
3 Interior del Bosque (bosque) → 2, 5
4 Acantilado (costa) → 6
5 Mirador de Ceniza (montana) → 7
6 Base del Faro (faro) → 8
7 Restos del Barco (costa) → 8 · da `Medallón de latón`, pista `medallon`
8 Puerta del Faro (faro) → 9, 10
9 Puerta del Faro (faro) → 6, 10
10 Cimientos del Faro (interior) → 9, 11

INTERIOR YA ESCRITO
11 Sótano del Faro → 10, 12
12 Pasillo Interior (hub) → 13, 14
13 Escalera de Caracol → 12, 15
14 Habitaciones del Guardián → 12, 16
15 Sala de la Linterna → 13, 17
16 Armario del Guardián → 12, 18
17 Sala de la Linterna: `@test destreza 8` win=20 lose=21
18 Armario del Guardián: da `Llave de latón` → 19
19 Armario del Guardián → 12
20 Cámara del Mecanismo → 22, 23
21 Pasillo de las Sombras: COMBATE 1 `Sombra de Ceniza | 5 | 9 | 3` win=23 lose=40 flee=24
22 Cámara del Mecanismo → 23
23 Cámara del Mecanismo → 25 🆕, 12
24 Pasillo Lateral → 21

POR ESCRIBIR (25 a 40)
25 Sala de Engranajes (interior, hub): cofre con cerradura de latón → 26 si `Llave de latón`; bodega → 27; escalera de hierro → 28; volver → 12
26 Cofre del Guardián (interior): COFRE. Botín: `@item food Poción de calor`, `@item special Antídoto | Cura el veneno de las sombras`, `@gold +12`. Salida única → 25
27 Bodega Inundada (interior): COMBATE 2 `Carroñero de casco | 5 | 8 | 2` win=29 lose=40 flee=25
28 Escalera Alta (interior): da la MISIÓN `q_aceite` ("Orsa guardaba aceite de ámbar para la llama; sin él, no prende"). Opciones → 29 (despensa), 30 (subir)
29 Despensa del Guardián (interior): cumple la misión: `@item special Aceite de ámbar | Alimenta la llama de Ember`, pista `q_aceite_ok`. Debe poder llegarse desde 27 (win) y desde 28. Salida → 25 y → 28
30 Balcón de la Linterna (faro): COMBATE 3 `Mastín de ceniza | 6 | 10 | 3` win=31 lose=40 flee=28
31 Linterna Apagada (faro, hub): Ember está dormido. `Si tienes Aceite de ámbar`, vierte el aceite → 32; sin aceite → 28; `Si sabes la pista medallon` (el medallón encaja en la ranura) → 32
32 Ember Habla (faro): enigma. Dice: "Frío es lo que fui, tibio lo que me dieron, ardiente lo que seré. ¿Qué soy?" Opciones (3 respuestas): la correcta → 34; las otras → 33
33 Hollin Aparece (faro): COMBATE FINAL (JEFE) `Hollin | 7 | 14 | 4` win=34 lose=40 flee=40 (no hay huida). Hollin irrumpe desde la escalera; quiere apagar la llama
34 Orsa en el Diario (interior): revela que Orsa está viva, atada en la base del faro. Clave `orsa_viva`. → 35
35 Elección Final (faro): 4 opciones → 36, 37, 38, 39
36 FINAL A — Reavivar el pacto (faro): `@end win`
37 FINAL B — Liberar a Ember (faro): `@end win`
38 FINAL C — Sacrificio, {nombre} es el nuevo farero/la nueva farera (faro): `@end win`
39 FINAL D — Aliarse con Hollin (faro): `@end win` (final oscuro)
40 Muerte (interior): `@end dead`. Es el final de muerte; todos los combates y pruebas fallidas apuntan aquí

### Inventario existente (no repetir ni contradecir)
- Medallón de latón (§7, special). Pista `medallon`.
- Llave de latón (§18, key). Abre el cofre de §25.
- Cadáveres ya marcados con `@corpse 1d6`: §3 viajero muerto, §7 marinero ahogado, §24 esqueleto del guardián.
- Pista `diario_orsa` (§22): el diario de Orsa dice que la luz del faro no guía, mantiene algo encerrado en la base.
- Enemigo ya usado: Sombra de Ceniza (esqueleto envuelto en mantos de ceniza).

### Lista de objetos básicos permitidos para cofres y misiones
- Armas: Daga de brasa, Espada oxidada, Hacha del guardián.
- Armaduras: Capa gruesa de ceniza, Peto de cuero.
- Comida y pociones: Pan duro, Cecina, Poción de calor (cura 4), Poción de calma (cura 4).
- Venenos y antídotos: Veneno de ceniza (para armas), Antídoto.
- Claves: Llave de latón, Llave de hierro, Aceite de ámbar.
- Especiales: Medallón de latón, Ficha del guardián, Mapa del Cabo.
Máximo 2 objetos por cofre. Mochila de 8 espacios: no regales más de lo que el jugador pueda llevar.

### Enemigos del preludio (habilidad | vida | daño)
1. Sombra de Ceniza 5 | 9 | 3 (ya escrito)
2. Carroñero de casco 5 | 8 | 2
3. Mastín de ceniza 6 | 10 | 3 (sin botín)
JEFE: Hollin 7 | 12 | 3 (7 | 9 | 3 si el jugador acertó el enigma; §41) (describe su amenaza: capa de hollín, ojos como carbones)
No inventes más enemigos.

---

## BLOQUE 3 — PEDIDO DE TANDA

Escribe las secciones 25 a 32 de "El último faro" siguiendo el Bloque 1 (formato) y el Bloque 2 (mapa, objetos y enemigos). Solo formato MetaLibro. No repitas secciones anteriores. Todos los lugares usan @place con el nombre exacto del mapa. Cada sección entre 60 y 110 palabras. Termina cada sección con su decisión o su resultado de combate/prueba.

Antes de pegar la siguiente tanda ("33 a 40"), pega esta lista de consistencia:
LUGARES ESCRITOS: [pega los @place]
OBJETOS DADOS: [pega los @item]
PISTAS DADAS: [pega los @clue]

Para repasar el tramo ya escrito sin romper nada: "Reescribe SOLO las secciones 14, 18, 21, 22 y 23 sin cambiar números ni enlaces."

---

## BLOQUE 4 — CORRECCIÓN

El texto tiene estos errores de formato: [PEGA LA SALIDA DEL VALIDADOR]. Reescribe SOLO las secciones afectadas, con el mismo número, cumpliendo el Bloque 1. Sin comentarios.

Errores típicos a vigilar: opción sin `, ve al N.` · combate o prueba con opciones · sección sin salida · enlace a una sección inexistente · objeto entregado dos veces · `{nombre}` mal cerrado · marcadores de género con una sola forma · directivas inventadas.

---

### Personajes y secciones nuevas por escribir (42 a 47)
42 Marinero en la Bodega (interior): `@npc Marinero herido`. Sale de §27 al ganar. Opciones: `Si tienes Poción de calor, dásela, ve al 43` · robarle, ve al 44 · déjalo, ve al 29.
43 Marinero Salvado: `@take Poción de calor`, `@item special Mapa del tesoro | Marca una piedra en los Cimientos`, `@clue tesoro | ...`, `@gold +5`, `@clue q_marinero_ok | ...`. Sigue al 29.
44 Robar al Marinero: `@gold +8`, `@clue marinero_muerto | ...`. Sigue al 29.
45 Alijo del Náufrago (§10 tendrá `Si sabes la pista tesoro, busca la piedra marcada, ve al 45`): `@item weapon Arpón del náufrago | lanza | 4`. Vuelve al 10.
46 Contrabandista (desde §2): `@npc Contrabandista`. Vende con `{pay:N}`: Poción de calor 5, Antídoto 4, Ración 2, Rumor 2.
47 Orsa Encadenada (desde §35 con `Si sabes la pista orsa_viva`): `@npc Orsa Venn`. Vuelve al 35.

## NOTAS DEL MOTOR (para mí, no para Gemma)
- Cofres y misiones se expresan hoy con patrones (`@item` tras una opción con llave, pistas `q_`). Si añado `@chest` y `@quest`, actualizo el pack.
- `@item food` cura (comida o poción); `special` es descripción. Veneno/antídoto con efecto real llega con la mochila.

---

### MECÁNICA DE PESCA (secciones 52 a 57)
El Caña improvisada del marinero se entrega en §43 (marinero salvado): añadir `@item special Caña improvisada del marinero | Un palo con sedal y anzuelo, sirve para pescar en la costa`. Cada punto de pesca se usa UNA vez (la pista lo marca como agotado).

52 Rocas de la Orilla (`@place Rocas de la Orilla`, `@terrain costa`). Se llega desde §4. Opciones: `Si no sabes la pista pesca_rocas, lanza la caña, ve al 53` · `Vuelve al acantilado, ve al 4.`
53 Lanzar la Caña: `@test suerte 7 win=54 lose=55`. Solo texto de la tirada, sin opciones.
54 Pesca Lograda: `@clue pesca_rocas | Pescaste en las rocas.` · `@item food Pescado fresco`. Opción única: `Vuelve al acantilado, ve al 4.`
55 Pesca Fallida: `@clue pesca_rocas | Pescaste en las rocas.` · `@hp -1` (el anzuelo se engancha). Opción única: `Vuelve al acantilado, ve al 4.`

56 Muelle Roto (`@place Muelle Roto`, `@terrain costa`). Se llega desde §7. Opciones: `Si no sabes la pista pesca_muelle, lanza la caña, ve al 57` · `Vuelve a los restos del barco, ve al 7.`
57 Lanzar la Caña (muelle): `@test suerte 8 win=58 lose=59`.
58 Pesca Lograda (muelle): `@clue pesca_muelle | Pescaste en el muelle.` · `@item food Pescado fresco` · `@clue botella | Una botella con un mensaje de la antigua guarnición.` · `@gold +4`. Opción única: `Vuelve a los restos del barco, ve al 7.`
59 Pesca Fallida (muelle): `@clue pesca_muelle | Pescaste en el muelle.`. Opción única: `Vuelve a los restos del barco, ve al 7.`

Estilo: segunda persona, presente, tono Stephen King, 3 a 5 frases por sección. §53 y §57 describen el lanzamiento y la espera, sin resultado. Mismas reglas del Bloque 1.

ENLACES QUE APLICO YO cuando lleguen las secciones: §4 gana `Si tienes Caña improvisada del marinero, baja a las rocas, ve al 52`; §7 gana `Si tienes Caña improvisada del marinero, camina hasta el muelle, ve al 56`.
