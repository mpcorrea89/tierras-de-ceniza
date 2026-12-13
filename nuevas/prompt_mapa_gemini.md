# Prompts para generar el mapa de la isla con Gemini

Fuente: `analysis/cartografia_v5_5.md` (ficha para el ilustrador) y `analysis/diseno_niveles_v5_5.md` (plano medido).
Uso: pega el PROMPT 1 adjuntando `guia_mapa_isla.png`. Cuando la isla te guste, pega el PROMPT 2 en el mismo chat adjuntando `guia_mapa_cabo.png` y la imagen de la isla que salió (como referencia de estilo).
Los croquis se regeneran con `python3 tools/guia_mapa.py`.
Los nombres de los lugares los pone el juego encima del mapa: por eso el dibujo va SIN texto y con espacio libre en cada lugar para un marcador tocable.

---

## PROMPT 1 · La isla entera

```
Te adjunto un CROQUIS DE POSICIONES: respeta dónde está cada lugar, pero NO copies sus textos, números, círculos ni su estilo plano; es solo una guía.

Ilustra un mapa antiguo de una isla de fantasía oscura, en estilo de grabado en tinta negra y sepia sobre papel crema envejecido, con achurado fino para el relieve, como un grabado de cartógrafo del siglo XVI. Sin color, salvo un único punto de brasa naranja en la ventana más alta del faro.

FORMATO: vertical 2:3, pensado para la pantalla de un teléfono. Orientación con el levante (este) arriba.

LA ISLA: forma de lágrima, unas tres horas y media a pie de punta a punta. La punta fina queda arriba (cabo del faro) y la parte ancha abajo (turbera). El terreno sube hacia arriba: abajo es llano y húmedo; arriba es meseta que termina en acantilado sobre el mar.

LUGARES (de abajo hacia arriba), cada uno con un dibujo pequeño y reconocible:
1. Abajo, la Turbera: llanura de zanjas de turba cortada, algunas chozas bajas de turba humeando; en su borde superior, una choza más grande con humo (la de la raicera).
2. En el centro-izquierda, el Bosque Quemado: troncos negros sin hojas, un sendero apenas marcado en línea de puntos que lo cruza.
3. En el centro-derecha, la boca de una cueva entre rocas (refugio de un contrabandista).
4. Arriba a la izquierda, un mirador de piedras planas sobre una cresta.
5. Arriba a la derecha, el acantilado con piedras cayendo al mar.
6. En la punta superior, el cabo con el FARO: torre alta, negra y algo torcida, dibujada de perfil.
7. Alrededor del cabo, en pequeño: cascos de barcos hundidos al pie del faro, los restos de un barco encallado, un muelle de madera roto que se mete en el agua y una cala escondida detrás de un paredón de roca.

EL MAR: "mar de ceniza", agua quieta y gris con líneas de oleaje paralelas; alrededor de la isla, a poca distancia de la costa de arriba, un banco de bruma dibujado como una banda punteada y densa. Una flecha de corriente sale del cabo hacia la bruma.

DETALLES: rosa de los vientos pequeña en una esquina (con el norte hacia la izquierda), escala gráfica vacía, cartela decorativa VACÍA para el título.

IMPORTANTE:
- NO escribas ningún texto, letra ni número en el mapa (los nombres los pone el juego).
- Deja alrededor de cada lugar un espacio despejado del tamaño de una moneda, para poner encima un marcador tocable.
- No dibujes otra isla, otra costa ni otros faros: más allá de la bruma solo hay niebla.
- Nada de estilo cómic, colores vivos ni 3D: solo grabado.
```

---

## PROMPT 2 · Recuadro de detalle del cabo del faro

```
Te adjunto un CROQUIS DE POSICIONES del cabo (respeta dónde está cada lugar, pero NO copies sus textos, números ni círculos) y el mapa anterior como referencia de estilo.

Usando como referencia de estilo el mapa anterior, ilustra ahora el DETALLE del cabo del faro, como una cartela ampliada de un mapa antiguo: mismo grabado en tinta negra y sepia sobre papel crema, achurado fino, sin color salvo el punto de brasa en la ventana del faro.

FORMATO: vertical 2:3. Orientación con el levante arriba (el mar abierto y la bruma arriba; la tierra abajo). Todo cabe en unos 400 metros.

DISPOSICIÓN (respeta estas posiciones):
- Centro-derecha: el FARO, alta torre de piedra negra algo torcida, vista desde arriba en ángulo, con una puerta de hierro grande a la derecha de su base.
- A los pies del faro, hacia arriba: la Base del Faro, rocas con cascos de barcos hundidos que asoman como dientes; a su derecha, rocas con espuma (barlovento).
- Arriba a la izquierda del faro: los Restos del Barco, un casco encallado con las costillas al aire.
- Más a la izquierda, arriba: el Muelle Roto, tablas podridas que se hunden en agua negra y quieta, con una garita de techo de chapa en su arranque.
- En el extremo izquierdo, arriba: la Cala de la Barcaza, una pequeña ensenada escondida detrás de un paredón de roca, con una barcaza vieja varada.
- Entre los restos del barco y el muelle, al pie del acantilado: una playa de cantos con quillas volcadas, un ballenero boca abajo con humo saliendo por debajo (un fogón), un toldo de velas remendadas (un astillero).
- En el flanco izquierdo del faro: una grieta en los cimientos con barro negro.
- Abajo, de izquierda a derecha: el borde del acantilado y una ladera; unos escalones tallados en la roca bajan desde el acantilado hacia la playa.
- Abajo a la izquierda, apenas insinuado: el mirador de piedras planas y el comienzo del bosque quemado.

IMPORTANTE:
- NO escribas ningún texto, letra ni número.
- Deja un espacio despejado del tamaño de una moneda en cada lugar nombrado, para poner encima un marcador tocable.
- No dibujes túneles ni pasadizos (son secretos del juego).
- Solo grabado: nada de colores vivos, cómic ni 3D.
```

---

## Si Gemini se equivoca, pide la corrección en una línea
- Pone texto: «Quita todo el texto y los números del mapa; déjalo sin rótulos.»
- Le salen colores: «Solo tinta negra y sepia sobre papel crema; el único color es el punto de brasa del faro.»
- Mueve un lugar: «Mueve [lugar] a [posición], igual que en la lista.»

- Copia los números o círculos del croquis: «El croquis era solo una guía de posiciones: borra los números, círculos y textos.»

---

## Segundo intento (17-11): corrección sobre la primera imagen de Gemini

Problemas del primer resultado: copió el encabezado del croquis, puso rótulos (uno en inglés), la rosa de los vientos con el norte arriba y una vista en perspectiva con el terreno cortado.

Opción A — en un chat NUEVO de Gemini, adjunta `guia_mapa_isla_sin_texto.png` (croquis sin letras) y la imagen buena como referencia de estilo, y pega:

```
Te adjunto dos imágenes. La primera es un croquis SIN texto con la silueta de la isla y la posición de cada lugar (faro arriba, acantilado a la derecha, losas del mirador a la izquierda, bosque de troncos en el centro, cueva a la derecha, choza con humo debajo del bosque, turbera con zanjas y chozas abajo, bruma arriba). La segunda es un mapa anterior: copia SOLO su estilo de grabado, no su composición.

Dibuja la isla como un MAPA PLANO visto desde arriba (vista cenital, como una carta náutica antigua), no en perspectiva ni con el terreno cortado. Grabado en tinta negra y sepia sobre papel crema, achurado fino; sin color salvo un punto de brasa en la ventana del faro.

Formato vertical 2:3. Silueta de lágrima exactamente como el croquis: punta fina arriba con el faro, parte ancha abajo con la turbera.

Rosa de los vientos pequeña abajo a la derecha con la ESTRELLA DEL ESTE apuntando ARRIBA y el norte hacia la izquierda. Cartela vacía para el título.

PROHIBIDO: cualquier letra, palabra o número en el mapa (ni en la rosa de los vientos); cualquier texto copiado de las imágenes adjuntas. Deja un pequeño espacio despejado junto a cada lugar.
```

Opción B — en el MISMO chat, sobre la imagen que ya salió:

```
Mantén el estilo de grabado, pero corrige:
1. Borra TODO el texto: el encabezado de arriba, «Bruma», «Mar de ceniza», «Mirador de Ceniza», «Bosque Quemado», «Smuggler' Cave». Ninguna letra ni número en el mapa.
2. Vista cenital plana, como carta náutica antigua: sin perspectiva, sin bordes del terreno cortados ni acantilados en 3D.
3. Rosa de los vientos con el ESTE arriba (el norte a la izquierda), sin letras.
4. Añade debajo del bosque una choza más grande de turba con humo (la de la raicera), separada de las chozas bajas de la turbera.
```

---

## Cuarto intento (17-11): EL QUE FUNCIONÓ — sin texto

Clave: pedirlo como «ilustración de fondo para videojuego», describir cada lugar por cómo se ve (sin nombrarlo) y adjuntar SOLO `guia_mapa_isla_sin_texto.png`. Prompt usado: ver la conversación del 17-11 (versión «Ilustración de fondo para un videojuego…»).

Revisión del cartógrafo: se acepta con 3 ediciones, una por mensaje:
1. «Sustituye los campos de cultivo de abajo por una turbera: terreno llano y encharcado con zanjas estrechas de turba cortada llenas de agua negra y montones de turba apilada. Convierte las casas de madera en chozas bajas de turba con humo. No cambies nada más.»
2. «Baja el faro: colócalo al pie del acantilado de la derecha, sobre rocas a ras del agua, con cascos de barcos hundidos asomando a su alrededor. Que sea un faro con linterna arriba, no un torreón almenado, y algo inclinado. No cambies nada más.»
3. «Invierte la flecha: que salga del faro hacia la niebla. No cambies nada más.»

Marcadores tocables propuestos (imagen de 687×1024; ~77 px = 44 px en un teléfono de 390 px):
Faro/cabo (435,200) · Restos del barco (330,270) · Mirador (235,385) · Acantilado (520,400) · Sendero (390,470) · Bosque Quemado (265,560) · Cueva del contrabandista (470,555) · Choza de Sorba (355,665) · Turbera (330,820). Revisar al tener la imagen final.
