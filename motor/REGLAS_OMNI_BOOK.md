# Reglas de Omni Book

Valen para todos los libros. Las dictó Marcelo el 24-12-2026. Si algo nuevo las contradice, se pregunta antes.

## La serie
1. **Lo que nunca cambia:** el inicio (libro en la galaxia, se abre, palabras, caída), el mapa, la forma de jugar, la mochila y los menús. Lo único que cambia de un libro a otro es la historia y su lugar.
2. **Libros de origen:** punto de partida. Aquí se crea el personaje. «Tierras de Ceniza» es uno.
3. **Libros de progresión:** historias que siguen a un libro de origen. Cada uno es una localidad. Uno de progresión también puede seguir a otro de progresión. No crean personaje: reciben el que llega.
4. **Dificultad de los libros de progresión:** los enemigos se calculan con las habilidades actuales del personaje.
5. **Entre libros se pasa parte de los objetos y del oro, nunca todo.**

## Paso entre libros (decidido 26-12)
| Pasa siempre | Pasa si cabe | No pasa |
|---|---|---|
| Aptitudes, vida, clase, runas, cicatrices, diario, sellos | Un fardo de 9 casillas con lo que elijas | El resto de la mochila |
| El arma que empuñas | | Llaves y herramientas de ese libro |
| Recuerdos (no pesan) | | Oro por encima de 15 |

Requisito para avanzar: los tres sellos (Verdad, Decisión, Salida). Nadie queda bloqueado: un sello que falta cruza en blanco y pesa en el libro siguiente.
**Decidido (26-12):** todos los finales cruzan en la barcaza. Quien sube al pedestal es la luz tres noches y Hollin lo releva; el pacto con Hollin (§39) zarpa con su encargo; devolver la gema a la lente es un final propio (§341) y su magia no cruza.
En el motor (template.html) se llevan el arma empuñada, los objetos especiales y los primeros 9 objetos; la elección del fardo está en el Capítulo 1.

## Enemigos según el personaje (decidido 26-12)
- `poder` = lo que crecieron las aptitudes sobre 32 + daño del arma sobre 3 + armadura + vida extra / 2 + runas / 2. Ya se guarda en `omni:legado`.
- Vida del enemigo × (1 + 0,06 × poder), con tope de × 1,9. Daño +1 cada 5 de poder. Habilidad +1 cada 6, máximo +2.
- Se compensa cerca del 70 % de lo que creció el personaje, no todo: quien crece debe notarlo.
- El poder se mide una vez, al entrar al libro. Así subir una aptitud dentro del libro siempre conviene.
- La dificultad elegida (Fácil, Normal, Difícil) se aplica después.

## Experiencia
- **Decidido (24-12):** dormir no da puntos. Se sube de nivel al juntar experiencia, en ese momento (si hay pelea, al terminarla).
- **Decidido (26-12):** la base son las palabras leídas (1 cada 500 nuevas; cada página cuenta una vez y con un tiempo mínimo en pantalla). Se suma comprender (1 a 3), descubrir y decidir (1 a 2) y pelear (2 la primera vez con cada enemigo, 1 la segunda; la Madre 4).
- **Niveles:** a los 5, 12, 21, 32 y 45 de experiencia (la misma tabla del motor). Cada nivel da +2 de vida máxima y 1 punto de aptitud, que se pone en la ficha.
- **Topes (decidido 26-12):** 8 al crear; 10 en total, con niveles y clase.
- **Leer en voz alta:** opcional y apagado al principio (Opciones). El juego escucha y marca las palabras leídas; no da ventaja sobre leer en silencio.
  - **Decidido (24-12):** se puede activar en los tres modos y es optativa. Leer en silencio viene por defecto y da la misma experiencia. Nadie pierde por no tener micrófono, por su acento, por leer despacio o por no poder hablar.
  - El juego conoce el texto: no transcribe, compara lo oído con las palabras de la página y perdona errores.
  - El audio no se guarda. El micrófono se enciende con un botón y se ve cuando escucha.
  - Navegador: Chrome en Android y Safari en iPhone lo permiten a medias; en Chrome el audio va a un servidor. APK y iPhone: complemento de Capacitor con reconocimiento en el teléfono. Alternativa propia sin internet: Vosk, unos 40 MB por idioma.
  - **Decidido (26-12):** la técnica se elige al empaquetar la app, después de probar con una voz real.

## Jugar
- **Tres modos, misma historia:** Pulso (aguja), Táctico (dados) y Relato (lectura). Todo lo que pide una prueba tiene versión en los tres.
- **Tres dificultades que se noten:** cambian la vida y el daño del enemigo y también la aguja: tamaño de la zona, velocidad y tirones.
- **Leer es jugar:** el enemigo muestra un gesto antes de golpear. El texto no dice cuál es. Nunca se resuelve solo con reflejos o suerte.
- **Fallar abre otro camino.** No reinicia el libro.
- **Las cosas importantes no salen solas en el mapa.** Se encuentran con pistas, rumbo y distancia.
- **El mapa se lee como uno real:** norte, rumbo, distancia, alturas.
- **Atributos al empezar (decidido 24-12):** puntos base iguales (4 en cada aptitud) y 4 libres; el jugador los ordena como quiera.
- **Clases (decidido 24-12 y 26-12):** cinco, que se eligen en la biblioteca, dentro de la historia, no al empezar. Cada disco suma +2 a dos aptitudes y abre un cambio único de hasta 3 puntos:
  - Guerrero, de los Juramentados: Fuerza y Aguante.
  - Arquero, de los Sauces Hondos: Destreza e Inteligencia.
  - Asesino, de la Cofradía del Silencio: Destreza y Suerte.
  - Mago, de la Escuela de la Lente: Inteligencia y Temple.
  - Bárbaro, de los Clanes del Páramo Alto: Fuerza y Temple.
- **Vida (decidido 26-12):** no se cura toda la vida entre combates. Se cura descansando junto a un fuego, con comida y con tisanas.
- **Mecánicas (decidido 26-12):** cada mecánica entra según el lugar, al poner cada zona en el Capítulo 1.
- **Deshacer (decidido 26-12):** apagado. Fallar abre otro camino.
- **Palabras (decidido 26-12):** «Parada», nunca «Parry», en todo el juego.
- **Comercio (decidido 26-12):** la tienda del contrabandista y trueque con la gente de la Rada (Ilmo: brea por pescado o cabo; Brena: comida por leña o turba).
- **Mochila de cuero por casillas:** cada objeto ocupa su tamaño real. Los recuerdos y llaves van en el bolsillo y no ocupan.
- **El fuego se paga con vida.**

## Verse
- Figura negra sobre papel (estilo fijado el 26-12). Las ilustraciones que hay hoy son provisionales y se rehacen al cerrar cada zona (assets/LEEME.md). Las hojas de los personajes se rompen, se envenenan y arden.
- En el mapa, los personajes son fichas de papel de pie. En los planos de las casas se ven desde arriba.
- **Lugares (decidido 26-12):** los 26 lugares del libro tienen posición en la isla del Capítulo 1 (motor/demos/lugares.js, PREVISTOS).
- El texto se escribe y se cose. Lo elegido queda como tira. El diario es un pergamino cosido.
- Sin términos ni criaturas de D&D. Sin copiar arte de otros juegos.
