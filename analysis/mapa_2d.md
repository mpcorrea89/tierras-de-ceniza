# El mapa como navegación · diseño 2D móvil

**Veredicto: HÍBRIDO ligero. NO como navegación principal.**
Nota: el código está en `/home/claude/metalibro/template.html` (no existe `dist/template.html`).

## Por qué no reemplazarlo
- **Lo que cuenta el libro (65 secciones, 33 lugares):** de 95 opciones, 68 (72 %) cambian de lugar y 27 (28 %) ocurren dentro del mismo lugar (comprar, responder a Ember, decidir en la lente). Esas 27 no son movimiento y no caben en un hexágono.
- **El mapa no es geográfico.** `buildLayout` coloca cada lugar con una búsqueda por anchura y un hash: la vecindad entre hexágonos no significa "se puede ir". Hay salidas de un solo sentido (lo vi: §64 al refugio no tiene vuelta; tocar el hex no hacía nada).
- **Un lugar contiene varias secciones** (Linterna Apagada: 9; Refugio: 5). Tocar un hex no dice a cuál ir.
- Las opciones llevan condiciones y costes ("Si tienes Caña…", `{pay:5}`). El texto las explica; un hexágono no.
- **Sorcery!** (el referente) usa el mapa como centro porque sus libros son un viaje geográfico. Fabled Lands es mundo abierto de 14-91 horas. Este preludio es de 1-2 horas con 65 secciones.
- Mapa primero exigiría escribir coordenadas a mano en cada libro y romper el flujo con Gemma. Esfuerzo alto, riesgo alto.

## Diseño híbrido: "salidas en el mapa"
El texto con opciones sigue siendo la fuente de verdad. El mapa es un segundo control para las 72 % que son movimiento.

**Pantalla (390x800).** Se mantiene el texto abajo y el mapa arriba. La franja pasa de 150 a 176 px y se aleja menos: hexágonos con S=32 (59 px de ancho, mayor que 44 px). Se ven el lugar actual y sus salidas. Tocar la franja abre el mapa completo como hoy.

**Salidas.** Las que salen de la sección actual, tomadas de `nodeEdges`, se resaltan con aro ámbar de 3 px y latido suave. Cada una dibuja su línea de ruta. Las bloqueadas llevan candado y trazo discontinuo.

**Cómo se toca (2 pasos, sin tocar por accidente).**
1. Tocar una salida: sube una tarjeta sobre el texto, con el texto de la opción ("Sube hacia el balcón exterior"), el coste ("Cuesta 5 monedas", "Hechizo: -1 PV") y un botón "Ir" de 56 px.
2. "Ir" ejecuta `go(i)`: exactamente la misma función que la opción de texto.
Si dos opciones llevan al mismo lugar, la tarjeta muestra las dos como botones.

**Niebla (3 estados).**
- Desconocido: no se dibuja.
- Salida sin visitar: hex oscuro con "?" (ya existe).
- Visitado: grabado a color.

**Ubicación.** Ficha del jugador con halo dorado y la etiqueta del lugar actual solo (las demás aparecen al tocar, para evitar el solape de etiquetas que vi).

**Puntos de interés.** Una insignia de 14 px por hex, solo si hay algo pendiente, con una prioridad: combate sin resolver (espadas rojas) > personaje (busto) > botín (punto dorado) > prueba (dado). Sin más iconos.

**Viaje rápido (lo que ya existe).** Se conserva. El hex visitado muestra "n pasos" y la ruta iluminada. Aviso "No hay camino de vuelta desde aquí" cuando no hay ruta (hoy no avisa).

**Zoom.** En 390 px: S mínimo de 27 (hex de 47 px) en el mapa grande; hoy "Ver todo" baja a S=23 (40 px, bajo el mínimo táctil). Si no caben todos, "Ver todo" abarca solo lo visitado y se arrastra. Sin pellizco obligatorio.

**Convivencia con el texto.** Las opciones que equivalen a un movimiento llevan un pequeño hexágono dibujado a la izquierda y se iluminan en el mapa al pulsarlas. Las 27 opciones locales solo existen en el texto. El texto de la sección se sigue leyendo siempre: el mapa nunca se salta la lectura.

## Esfuerzo y riesgos
| Opción | Esfuerzo |
|---|---|
| Híbrido ligero (salidas resaltadas, tarjeta de confirmación, insignias, avisos, S mínimo) | **Medio** (~150 líneas: reutiliza `mapTap`, `travelPath`, `nodeEdges`) |
| Mapa como navegación principal | **Alto** (coordenadas por libro, varias secciones por hex, condiciones y costes en UI, reescribir pruebas) |

Riesgos del híbrido:
- Que las salidas queden lejos en pantalla por el diseño automático; se mitiga con la línea de ruta y centrando en actual + salidas.
- Doble camino de entrada (texto y mapa): ambos llaman a `go(i)`, así que no hay lógica duplicada.
- Accesibilidad: el lector de pantalla no usa el mapa; las opciones de texto siguen siendo completas.
- Aglomeración en pantallas pequeñas: tarjeta y mini-mapa no deben tapar la primera opción de texto.

## Duda para el dueño
**¿La saga completa será un mundo recorrible (regiones con trayectos libres) o seguirá siendo una cadena de escenas como el preludio?** Si es mundo abierto, vale la pena pensar un mapa con coordenadas escritas a mano para esos libros y dejar el híbrido como paso previo; si no, el híbrido ligero es suficiente.
