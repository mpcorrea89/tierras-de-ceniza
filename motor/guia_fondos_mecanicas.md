# Fondos de cada mecánica · prompts por libro

Cada mecánica que se ve en pantalla (cerradura, candado, mesa de trabajo, muro de palancas…) tiene un fondo. El fondo cambia con cada libro: en Tierras de Ceniza es un grabado medieval oscuro; en un libro de la Roma antigua sería, por ejemplo, un relieve de mármol o un fresco. Los prompts de esta guía se llenan con la **ficha de arte del libro**, así todos los fondos de un libro salen con el mismo estilo y la misma época.

## Paso 1 · Ficha de arte del libro (se escribe una vez por libro)

| Campo | Qué poner | Tierras de Ceniza | Ejemplo romano |
|---|---|---|---|
| {ESTILO} | técnica y trazo | Grabado al aguafuerte en blanco y negro, achurado denso, xilografía medieval oscura | Ilustración de fresco romano envejecido, pigmentos ocre, terracota y negro, trazo de pincel visible |
| {COLOR} | qué color se permite | Sin color, salvo un acento de brasa o ámbar si hay fuego | Paleta de tierras: ocre, rojo pompeyano, negro; sin azules saturados |
| {EPOCA} | época y lugar | Costa fría de ceniza, faros, aldeas de pescadores, hierro y madera vieja | Roma imperial, siglo I: villas, termas, templos, legiones |
| {MATERIALES} | materiales típicos | hierro forjado, roble ennegrecido, piedra de basalto, cuerda | mármol, bronce, terracota, ladrillo romano, mosaico |
| {SIMBOLOS} | figuras para candados, palancas, sellos | runas, sol, luna, estrella, ola | numerales romanos, águila, laurel, máscaras de teatro |
| {PROHIBIDO} | lo que nunca debe salir | texto escrito, marcos decorativos, criaturas de manual | texto escrito, marcos, anacronismos (pólvora, acero moderno) |

## Paso 2 · Reglas para todo fondo de mecánica

- Encuadre vertical 3:4 para el teléfono, salvo que la mecánica diga otro.
- **Espacio de juego libre:** la zona donde el motor dibuja los controles (ruedas, palancas, ganzúa) va lisa y con poco detalle, para que los controles se lean. Cada plantilla dice dónde.
- Sin texto escrito, sin letras, sin números dibujados (el motor los pone).
- Contraste medio: el motor oscurece o ilumina encima; un fondo muy cargado tapa los controles.
- Archivo: `assets/fondos/<libro>/<mecanica>.webp`, 1024 px de alto como mínimo, webp calidad 75.
- **Cómo lo usa el motor (desde el 14-12):** el libro declara `@fondos <libro>` antes de la primera sección y `tools/build.py` mete las imágenes de esa carpeta en el juego. Cada imagen encabeza su mecánica como una lámina ancha (recorte 8:3 del centro; en las ventanas de Pulso y en el contrarreloj, una franja de 5:1). Por eso lo importante va en la franja horizontal del medio. Si falta una imagen, el motor muestra su lámina dibujada en tinta y pergamino.
- Nombres de archivo: `cerradura`, `candado`, `mesa`, `examinar`, `palancas`, `secuencia`, `pergamino`, `mapa`, `contrarreloj`, `pistas`, `juicio`, `deduccion`, `trampa`, `forja`, `pesca`, `taberna`.

## Paso 3 · Plantillas por mecánica

Cada plantilla se copia, se reemplazan las {LLAVES} con la ficha del libro y se envía al generador de imágenes.

### Cerradura y ganzúa · `cerradura.webp`
Zona libre: el centro, donde va el cilindro con el ojo de la cerradura.
> {ESTILO}. {COLOR}. Primer plano frontal de la placa de una cerradura antigua de {MATERIALES}, propia de {EPOCA}, empotrada en una puerta gruesa. El centro de la placa es liso y redondo, sin ojo de cerradura dibujado. Alrededor, remaches, vetas de la madera y desgaste de años. Luz lateral suave. Sin {PROHIBIDO}.

### Candado de combinación · `candado.webp`
Zona libre: una franja horizontal en el centro, donde el motor pone las ruedas.
> {ESTILO}. {COLOR}. Primer plano de un cofre o una bóveda de {MATERIALES}, propio de {EPOCA}, con un mecanismo de ruedas en el frente. La franja central donde irían las ruedas queda lisa y oscura. Arriba y abajo, adornos con {SIMBOLOS}. Sin {PROHIBIDO}.

### Combinar objetos · `mesa.webp`
Zona libre: el centro de la mesa, donde van los cuatro huecos.
> {ESTILO}. {COLOR}. Vista desde arriba de una mesa de trabajo de {MATERIALES}, propia de {EPOCA}: en los bordes, herramientas, cuencos, trapos y frascos de la época; el centro de la mesa vacío y despejado. Luz de vela o de ventana desde un lado. Sin {PROHIBIDO}.

### Examinar la escena · una ilustración por sección (`@scene`)
No es un fondo genérico: cada sección con puntos tiene la suya (ver el catálogo, «Examinar la escena»).
> {ESTILO}. {COLOR}. {La escena en una frase}, en {EPOCA}. Se ven con claridad y separados: {punto 1 y dónde está}, {punto 2 y dónde está}, {punto 3 y dónde está}. Encuadre horizontal 4:3, sin {PROHIBIDO}.
Después de recibirla, se anota `en=X,Y` de cada punto en el libro.

### Palancas e interruptores · `palancas.webp` (o `@scene` de la sección)
Zona libre: una franja horizontal en la mitad, donde el motor pone las palancas en sus rieles.
> {ESTILO}. {COLOR}. Un muro de {MATERIALES} de {EPOCA}, de frente. En la mitad, una franja lisa de piedra donde saldrían las palancas, sin palancas dibujadas. Sobre la franja, {SIMBOLOS} tallados, uno por palanca, separados. Arriba, una cadena o un engranaje que se pierde en la sombra. Sin {PROHIBIDO}.

### Ordenar una secuencia · `secuencia.webp`
Zona libre: una fila horizontal en la mitad, donde van las piezas que se ordenan (campanas, estatuas, losas).
> {ESTILO}. {COLOR}. Un santuario de {EPOCA}, de frente, con una repisa o un altar largo de {MATERIALES} vacío en la mitad. Detrás, {SIMBOLOS} grabados en el muro. Luz cenital tenue. Sin {PROHIBIDO}.

### Descifrar un mensaje · `pergamino.webp`
Zona libre: casi toda la superficie, donde el motor escribe el mensaje cifrado.
> {ESTILO}. {COLOR}. Un soporte de escritura propio de {EPOCA} (pergamino, tablilla de cera, papiro), visto desde arriba, sin nada escrito. Bordes gastados, un sello roto con {SIMBOLOS} en una esquina. Sin {PROHIBIDO}.

### Instrucciones de un mapa · `mapa.webp`
Zona libre: el centro, donde el motor traza el recorrido.
> {ESTILO}. {COLOR}. Un mapa dibujado a mano propio de {EPOCA}, sin nombres ni letras, con costas, caminos y colinas apenas esbozados. Una rosa de los vientos pequeña en una esquina. Sin {PROHIBIDO}.

### Contrarreloj por turnos · `contrarreloj.webp`
Zona libre: la parte baja, donde el motor muestra el nivel que sube (agua, arena, humo).
> {ESTILO}. {COLOR}. Una sala cerrada de {MATERIALES} en {EPOCA}, vista desde dentro, con la puerta sellada al fondo. Por las juntas del muro empieza a entrar {agua, arena o humo}. Sensación de encierro. Sin {PROHIBIDO}.

### Presentar una prueba · `juicio.webp`
Zona libre: el tercio de abajo, donde van las pruebas que se eligen.
> {ESTILO}. {COLOR}. Un lugar de juicio o interrogatorio propio de {EPOCA}: un estrado o una mesa alta de {MATERIALES}, quien juzga en sombra, la sala vacía. Sin {PROHIBIDO}.

### Deducción y acusación · `deduccion.webp`
Zona libre: el centro, donde el motor pone a los sospechosos y las pistas.
> {ESTILO}. {COLOR}. Una pared o una mesa de {MATERIALES} de {EPOCA} donde alguien reunió notas, objetos y retratos sin rostro, unidos por hilos. El centro despejado. Sin {PROHIBIDO}.

### Desactivar una trampa · `trampa.webp`
Zona libre: el centro, donde va el mecanismo que se desarma.
> {ESTILO}. {COLOR}. El interior abierto de una trampa de {MATERIALES} de {EPOCA}: resortes, dientes y cuerdas tensas alrededor de un hueco central vacío. Luz de una sola fuente. Sin {PROHIBIDO}.

### Forja o pesca · `forja.webp` y `pesca.webp`
Zona libre: la franja de abajo, donde va la barra de ritmo.
> {ESTILO}. {COLOR}. {Una fragua con yunque y fuego / un muelle con aguas oscuras} propio de {EPOCA}, de {MATERIALES}. Movimiento en el fuego o en el agua. Sin {PROHIBIDO}.

### Dados de taberna · `taberna.webp`
Zona libre: el centro de la mesa, donde ruedan los dados.
> {ESTILO}. {COLOR}. Vista desde arriba de una mesa de taberna de {EPOCA}, de {MATERIALES}, con jarras, monedas de la época y restos de comida en los bordes; el centro libre. Sin {PROHIBIDO}.

## Ejemplo lleno · palancas en un libro romano
> Ilustración de fresco romano envejecido, pigmentos ocre, terracota y negro, trazo de pincel visible. Paleta de tierras: ocre, rojo pompeyano, negro; sin azules saturados. Un muro de mármol y ladrillo romano de un templo de la Roma imperial, siglo I, de frente. En la mitad, una franja lisa de piedra donde saldrían las palancas, sin palancas dibujadas. Sobre la franja, un águila, una corona de laurel, una máscara de teatro y un numeral tallados, uno por palanca, separados. Arriba, una cadena de bronce que se pierde en la sombra. Sin texto escrito, sin marcos, sin anacronismos.

## Cómo entra en el flujo de conversión
1. Al leer el libro se escribe su ficha de arte (paso 1).
2. Se encienden sus mecánicas (catálogo, «Cómo se eligen»).
3. Por cada mecánica encendida se llena su plantilla y se pide el fondo; por cada sección con `@spot` y prueba se pide su `@scene`.
4. Los archivos van a `assets/fondos/<libro>/` y `assets/scenes/`. Si falta uno, el motor usa su fondo dibujado: ningún libro queda sin jugar.
