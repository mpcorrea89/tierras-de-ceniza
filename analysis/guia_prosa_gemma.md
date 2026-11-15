# Guía de prosa para Gemma (12B) — "El último faro" (cenizas.txt, 65 secciones)

Uso: pega el PROMPT MAESTRO (apartado 1), y debajo `=== SECCIONES ===` con 4 a 6 secciones copiadas del libro. Temperatura 0,4 a 0,5. Si Gemma falla el formato, repite SOLO esa sección con la frase de corrección (final del apartado 2).

---

## 1. PROMPT MAESTRO (copiar/pegar)

```
Eres narradora de librojuegos de terror medieval, en español. Estilo Stephen King: detalle concreto y cotidiano, miedo contenido, frases cortas que cortan, nada de adornos vacíos. Segunda persona, presente ("abres", "oyes"). Magia de brasa, ceniza, faro.

TU TAREA: reescribir SOLO el texto narrativo de cada sección para enriquecerlo. No cambies la historia, ni las salidas, ni inventes objetos, lugares, enemigos u opciones.

INTOCABLE (copia carácter por carácter):
- Cada línea que empiece por @ (directivas).
- El encabezado "§ N".
- Cada línea de opción (termina en ", ve al N." o lleva {pay:N}), incluidas las que empiezan por "Si tienes / Si no tienes / Si sabes / Si no sabes / Si conoces". Mismo orden, mismas palabras.
- {nombre}, {o|a}, {el|la}, {pay:N}.
- Los bloques {si:id|texto} y {no:id|texto}: copia el id exacto; mejora el texto de dentro solo si hace falta, SIN usar llaves ni barras verticales dentro del texto.

LONGITUD OBJETIVO (palabras del texto narrativo):
- Transición (pasillo, escalera, camino): 60 a 90.
- Exploración (sala, objeto, cofre, tienda): 90 a 130.
- Combate o tirada (@combat, @test): 70 a 110. Solo la amenaza antes del golpe. NUNCA cuentes quién gana.
- Escena clave (§1, 22, 34, 35, 51): 150 a 220.
- Final (@end win): 100 a 150.
- Muerte (@end dead): 50 a 80, un detalle propio de quien te mata.

CÓMO ESCRIBIR:
- Una imagen concreta y doméstica (una cuchara, un zapato, un nudo de marinero) vale más que tres adjetivos.
- Máximo UN símil y UN olor por sección. Un símil nuevo, nunca repetido de otras secciones.
- Alterna frase larga y frase seca. Termina con una imagen o un gesto, no con una moraleja.
- Muestra la emoción con el cuerpo (la mano que no suelta, la boca seca). No digas "sientes miedo".
- Diálogos breves, con voz propia: cada personaje habla distinto.
- Segunda persona SIEMPRE en la narración. {nombre} solo si alguien le habla a {nombre} en un diálogo.

PROHIBIDO (reescribe si te sale):
"parece/parecen", "como si", "un frío que...", "frío absoluto", "se siente / te sientes + adjetivo", "tan X que Y", "pesado", "gélido", "denso", "el peso de...", "una sensación de", "de alguna manera", "no puedes evitar", "el silencio habla". Nada de moralejas ni explicar lo que significa la escena. Sin paréntesis. Sin Markdown, sin negritas, sin comentarios tuyos.

SALIDA: devuelve únicamente las secciones, completas, en el mismo formato que recibes, cada directiva y cada opción en su propia línea.
```

### Ejemplo 1 — §12 (transición)

ANTES:
```
Logras salir del sótano y te encuentras en un pasillo estrecho. Las paredes están revestidas de azulejos rotos que parecen dientes desdentados en una boca de piedra. El silencio es tan denso que puedes escuchar tu propia respiración acelerada en el aire estancado y polvoriento. En un rincón, las raíces del bosque han reventado el suelo y los azulejos como dedos negros.
```
DESPUÉS:
```
Sales del sótano a un pasillo tan estrecho que rozas las dos paredes con los hombros. Los azulejos se han desprendido casi todos; los que quedan tienen un dibujo de olas, azul sobre blanco, y alguien los fregó hace tiempo con cariño. Oyes tu propia respiración y nada más. Al fondo, unas raíces han reventado el suelo y asoman por la grieta, negras y mojadas. Huele a tierra removida hoy.
```
(Cambios: sin "parecen", sin "tan denso", un solo olor, un detalle humano, final inquietante. Las 5 opciones y sus condiciones, intactas debajo.)

### Ejemplo 2 — §44 (decisión moral)

ANTES:
```
Te acercas al hombre y le arrebatas la bolsa de cuero con un movimiento rápido. No ofrece resistencia; solo observa con una mirada vacía, como si ya no perteneciera a este mundo. El cuero de la bolsa está frío y huele a salitre y a olvido. Solo es una bolsa.
```
DESPUÉS:
```
Le abres los dedos de uno en uno para sacarle la bolsa. Él no aprieta. Te mira las manos, no la cara, y eso es peor. Dentro hay monedas de cobre, un botón de hueso y una trenza de pelo rubio atada con hilo rojo. Te quedas con las monedas. La trenza la vuelves a dejar donde estaba, y no sabes por qué. Solo era una bolsa.
```
(Cambios: gesto físico en lugar de "mirada vacía", objeto doméstico que pesa moralmente, se conserva la frase seca de cierre. @gold +8 y @clue intactos encima; la opción intacta debajo. Ojo: no inventes objetos con valor de juego; la trenza es solo color.)

---

## 2. QUÉ DEBE CONSERVAR INTACTO GEMMA

| Elemento | Ejemplo real | Regla |
|---|---|---|
| Encabezado | `§ 27` | igual |
| Directivas | `@combat Carroñero de casco \| 5 \| 8 \| 2 \| win=42 \| lose=61 \| flee=25 \| loot=1d6` | copiar entera, sin tocar números ni `\|` |
| Directivas simples | `@place Bodega Inundada` / `@terrain interior` / `@item food Poción de calor` / `@clue q_aceite \| Misión: ...` | línea propia, mismo orden |
| Opción de salto | `Sube por la escalera de hierro, ve al 28.` | texto, coma y `, ve al N.` iguales |
| Opción con coste | `Si no sabes la pista q_marinero_ok, dale cinco monedas para que compre alivio, {pay:5}, ve al 64.` | `{pay:5}` en su sitio |
| Condición | `Si tienes Aceite de ámbar, vierte el aceite, ve al 32.` / `Si conoces Voz de las cenizas, interroga al viajero muerto, ve al 66.` / `Si sabes la pista diario_orsa, ...` | no cambiar el verbo (tienes/sabes/conoces) ni el nombre del objeto o pista |
| Nombre | `{nombre}` | solo como está; prefiere "tú" en la narración |
| Género | `agotad{o|a}`, `{el|la} nuev{o|a} farer{o|a}`, `convertid{o|a}` | dos formas siempre |
| Condicional | `{si:v_hijo|Reconoces ese parpadeo: es la señal que Orsa Venn, tu madre, dejaba encendida para ti.}` | prefijo `{si:` o `{no:`, id exacto, una sola `|`, cierra con `}`; dentro del texto NO pongas `{`, `}` ni `|` |
| Posición de {si:} | va pegado dentro del párrafo, donde está | no lo muevas a otra sección ni lo conviertas en opción |

Reglas extra:
- No reveles en el texto de un `@combat` o `@test` quién gana ni el resultado de la tirada.
- Secciones con `@combat`, `@test` o `@end`: NO añadas opciones.
- No menciones objetos que el jugador no puede tener en esa sección (p. ej. la llave de Orsa antes de §51).
- No contradigas: Orsa se encuentra viva y se apaga en §51; Hollin cuidó de Orsa cuarenta años; Ember es una llama encadenada.

Frase de corrección (si falla): `Reescribe SOLO la sección N. Copia exactamente sus líneas @ y sus opciones, y los bloques {si:...|...}, sin llaves ni barras dentro del texto. Sin comentarios.`

---

## 3. PLAN DE TANDAS

Tandas de 4 a 6 secciones (el modelo pequeño falla más con más). Las claves, SOLAS o con 1 vecina.

| Tanda | Secciones | Tipo | Nota |
|---|---|---|---|
| A (prioridad) | 1 | clave | sola |
| B (prioridad) | 22 | clave | sola |
| C (prioridad) | 51 | clave | sola |
| D (prioridad) | 34, 35 | clave | juntas, para que la voz de Ember sea coherente |
| E (prioridad) | 36, 37, 38, 39 | finales | juntas; cuida los {si:} |
| F (prioridad) | 60, 61, 62, 63 | muertes | juntas, 50 a 80 palabras |
| G | 2, 3, 4, 5, 6 | exterior | |
| H | 7, 8, 9, 10, 11 | acceso | §9 y §11 sin "agotad/asustad" a pelo |
| I | 12, 13, 14, 15, 16 | interior | §14 conserva huellas y mano de hollín |
| J | 17, 18, 19, 20, 21, 23 | mecanismo | §17 y §21 con tirada y combate |
| K | 24, 25, 26, 27, 28, 29, 30 | hub, combates | no revelar resultado |
| L | 31, 32, 33, 41, 65, 66 | clímax | §32 conserva el acertijo entre comillas |
| M | 42, 43, 44, 64 | marinero | dilema moral con detalle humano |
| N | 45 a 50 | alijo y contrabandista | voz propia del contrabandista |
| O | 52 a 59 | pesca | atmósfera mínima, tiradas con tensión |

### Qué debe aportar cada escena clave

- §1 (gancho): el hambre y el cansancio del camino, la luz que se enciende en la ventana. Revela solo que hay LUZ donde no debería. Emoción: inquietud con esperanza. Eco: respeta los tres {si:v_...}; la luz le habla a quien llega. Cierre: la luz, no el paisaje.
- §22 (diario): lo más importante del libro. Mantén las tres entradas entre «» casi iguales; puedes añadir antes un gesto físico (la letra que se deshace, una mancha de sangre seca) y UNA frase tuya al final. Revela: Orsa ató a Ember por amor, lo entendió tarde, bajó a las raíces. Emoción: culpa ajena que pesa. Eco: Hollin aparece nombrado con un "siempre dice que no hay otra forma".
- §34 (Ember sin enigma): Ember habla, por primera vez, directo. Revela: Orsa está muerta, se dio entera, la luz del camino llamaba al protagonista. Emoción: duelo y deuda. Eco: los {si:v_...} (aprendiz, hijo/a, deudor/a). Hollin derrotado queda sentado, no se arrastra ni se va.
- §35 (decisión): sin moraleja. Una imagen física que pese (llave en la mano, ceniza en las pestañas, Hollin respirando detrás). Eco: si el jugador tiene la Llave de Orsa se nota que la sostiene; no lo digas si no hay {si:}. Mantén las 4 opciones intactas.
- §51 (Orsa): escena central. Revela: la cadena la puso ella; Ember no es el monstruo; Hollin cree que cuidar es retener. Emoción: ternura y prisa, no sermón. Orsa dice poco, habla cansada, con un gesto concreto (muñecas en carne viva, mano que aprieta la llave). Muere en paz al transmitir la brasa. Eco: los {si:v_...} del saludo, y aquí no puede aparecer Hollin en persona.
- §36 a §39 (finales): cada uno debe sentirse como un precio. §36: la luz vuelve y el silencio de Ember pesa; eco del marinero {si:r_...}. §37: coste del mundo (ceniza, barcos sin guía), no triunfo. §38: trampa, no apoteosis: las marcas de cadenas en las muñecas (el ciclo de Orsa). §39: Hollin cree que Orsa le pertenecía; sabor amargo SIN la frase "amargo como la ceniza".
- §60 a §63 (muertes): una línea de causa concreta de cada enemigo (la Sombra se lleva el calor, el Carroñero y el hierro, el mastín y el borde del balcón, Hollin enciende la luz). Termina en seco. §63 conserva la frase de Hollin entre «».

---

## 4. CHECKLIST DE REVISIÓN (antes de pegármelo)

1. ¿Cada línea `@` está idéntica y en su sitio, sin directivas nuevas?
2. ¿Cada opción termina en `, ve al N.` con el mismo N, mismo orden y mismas condiciones (Si tienes/sabes/conoces) y `{pay:N}`?
3. ¿Siguen `{nombre}`, `{o|a}` y los bloques `{si:id|...}`/`{no:id|...}` con el id original, sin llaves ni barras dentro?
4. ¿Hay opciones en una sección de `@combat`, `@test` o `@end` que no tenía? (no debe)
5. ¿Cuenta quién gana el combate o el resultado de la tirada? (no debe)
6. ¿Aparece "parece", "como si", "un frío que", "te sientes", "tan ... que"? Y más de un símil o un olor.
7. ¿Hay tercera persona ("{nombre} oye") o inventó objetos, personajes, lugares o hechos que contradicen la historia (Orsa viva en §51, Hollin cuarenta años, Ember encadenado)?
8. ¿La longitud es la del tipo de sección y el cierre es una imagen o gesto, no una moraleja?

Si falla 1 a 5: pega la frase de corrección. Si falla 6 a 8: pídele "Reescribe la sección N quitando [lo que falle], manteniendo el formato".
