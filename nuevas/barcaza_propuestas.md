# Propuestas de Cierre Jugable para la Barcaza (`§56`, `§71`, `§72`)

> **Regla `SOLO AGREGAR`:** Ninguna de las tres propuestas borra ni reescribe líneas existentes de `books/cenizas.txt`. Todas las secciones, pistas y objetos que ya existen en el libro se citan con su identificador real; todo número de sección, pista u objeto propuesto se marca explícitamente como **`[NUEVO]`**.

---

## Estado actual en `books/cenizas.txt`

1. **Obtención de la misión y materiales:**
   - En `§ 50` (`Refugio del Contrabandista`), pagar `{pay:3}` otorga `@clue q_barcaza | Misión: una barcaza vieja yace varada en una cala junto al muelle. Reparada, podría cruzar el agua.`
   - En `§ 70` (`Choza de Sorba`), pagar `{pay:4}` otorga `@item special Brea | Sella el casco de una barcaza`.
2. **Reparación:**
   - En `§ 56` (`Muelle Roto`), la opción `Si sabes la pista q_barcaza, sigue la orilla hasta la cala, ve al 71.` lleva a `§ 71` (`Cala de la Barcaza`).
   - En `§ 71`, `Si tienes Brea, sella la juntura de proa, ve al 72.` lleva a `§ 72`, que consume `@take Brea` y otorga `@clue q_barcaza_ok | Cumplida: la barcaza está sellada y amarrada en la cala. El viaje es para otra historia.`
3. **Impacto actual en los finales (`§36`–`§39`):**
   - `q_barcaza_ok` solo activa una frase condicional `{si:q_barcaza_ok|...}` en `§ 36`, `§ 37`, `§ 38` y `§ 39`, sin permitir subir a la barcaza ni zarpar en ninguna sección.

---

## Propuesta A — Un final extra corto (~150 palabras)

### 1. Qué pistas u objetos exige
- **Requisito obligatorio para elegir el final:** pista `q_barcaza_ok` (conseguida en `§ 72` tras obtener `q_barcaza` en `§ 50` y usar `Brea` de `§ 70` en `§ 71`).
- **Variantes de texto reactivas (`{si:...}` con pistas existentes):**
  - `orsa_viva` (`§ 51`), `q_marinero_ok` (`§ 43` / `§ 64`), `r_compasion` (`§ 43` / `§ 64`), `r_codicia` (`§ 44`), `v_discipulo` (`§ 1`), `v_hijo` (`§ 1`), `v_deudor` (`§ 1`), `v_nativo` (`§ 1`).
- **Secciones nuevas:** solo 1 (`§ 76 [NUEVO]`). No requiere pistas ni objetos nuevos.

### 2. Qué cambia en los finales (sin quitar nada del libro)
- `§ 36`, `§ 37`, `§ 38` y `§ 39` se mantienen intactos letra por letra (incluidas sus frases `{si:q_barcaza_ok|...}`).
- En `§ 35` (`Linterna Apagada`), debajo de las 4 elecciones actuales (`36`, `37`, `38`, `39`), **se agrega una quinta elección** exclusiva para quien reparó la barcaza:
  ```text
  Si sabes la pista q_barcaza_ok, da la espalda a la lente y baja a la cala para zarpar, ve al 76 [NUEVO].
  ```
- Representa la **quinta vía ante el dilema del faro**: negarse tanto a renovar la cadena de Ember (`§ 36` / `§ 38` / `§ 39`) como a gobernar la isla, dejando a Hollin atrás y usando la barcaza que preparaste en `§ 72`.

### 3. Texto de ejemplo (`§ 76 [NUEVO]` — 152 palabras de prosa)

```text
§ 76 [NUEVO]
@place Cala de la Barcaza
@terrain costa
@end win
Retiras la mano del cristal sin girar la llave ni tocar la brasa. Detrás de ti, Hollin abre la boca para llamarte, pero no le queda aire en el pecho para seguirte escaleras abajo. Cruzas el pasillo frío, sales por la grieta del sótano y corres por el Muelle Roto hasta la cala oculta tras la roca. La barcaza te espera donde la dejaste, con la proa negra de brea seca y el remo apoyado en el banco. Cortas el cabo del marinero de un tajo, empujas la quilla sobre los guijarros y saltas a bordo cuando el agua te cubre las botas. {si:q_marinero_ok|Desde las tablas del muelle, el marinero que salvaste levanta su farol dos veces para despedirte.}{si:r_codicia|Las monedas robadas en la bodega te golpean el muslo a cada palada.} A tu espalda, la torre queda a oscuras entre las nubes bajas. Hundes el remo en el mar negro y pones proa hacia la otra orilla.
```

---

## Propuesta B — Una escena de cruce de 3 secciones (`§ 76 [NUEVO]` a `§ 78 [NUEVO]`)

### 1. Qué pistas u objetos exige
- **Para iniciar el cruce:** pista `q_barcaza_ok` (`§ 72`, que exige `q_barcaza` de `§ 50` y `Brea` de `§ 70`).
- **Para premiar la exploración previa durante las 3 secciones (Regla de oro 4: *Saber premia*):**
  - Pista `m_guarnicion` (`§ 58`, mensaje en la botella pescada en el Muelle Roto) o el hechizo `Llama del Faro` (`@learn Llama del Faro` en `§ 51`): permiten orientar la proa en `§ 76 [NUEVO]`.
  - Pista `diario_orsa` (`§ 22`, donde Orsa anotó la cuenta de las olas hasta el horizonte): actúa como `avoid=diario_orsa` en el `@hazard` de navegación de `§ 77 [NUEVO]`.
  - Pista `q_marinero_ok` (`§ 43` / `§ 64`) y pista `r_fuego` (`§ 51`): aportan variantes narrativas durante la travesía y el desembarco.
- **Elementos nuevos:** 3 secciones (`§ 76 [NUEVO]`, `§ 77 [NUEVO]`, `§ 78 [NUEVO]`). Cero objetos o pistas nuevas.

### 2. Qué cambia en los finales (sin quitar nada del libro)
- **Opción de enganche 1 (desde `§ 35`, recomendada para no tocar `@end win` en `§ 37`):** Se añade en `§ 35` la opción:
  ```text
  Si sabes la pista q_barcaza_ok, baja a la cala y cruza el mar hacia la otra orilla, ve al 76 [NUEVO].
  ```
- **Opción de enganche 2 (desde `§ 72` tras descubrir la verdad en el faro):** Sin cambiar nada en `§ 36`–`§ 39`, se añade en `§ 72` (`Cala de la Barcaza`) una opción condicionada a haber leído el diario de Orsa (`diario_orsa`, `§ 22`) o hablado con Orsa (`orsa_viva`, `§ 51`):
  ```text
  Si sabes la pista diario_orsa, desamarra la barcaza y rema mar adentro, ve al 76 [NUEVO].
  ```
  *(Cumple la Regla de oro 7: en `§ 76 [NUEVO]` se avisa antes de soltar amarras y aún se permite volver al muelle `ve al 56` si el jugador se arrepiente antes de cruzar).*

### 3. Texto de ejemplo (`§ 76 [NUEVO]`, `§ 77 [NUEVO]`, `§ 78 [NUEVO]`)

```text
§ 76 [NUEVO]
@place Cala de la Barcaza
@terrain costa
El casco calafateado con la brea de Sorba aguanta tu peso sin que entre una sola gota por la juntura de proa. Tomas el remo con las dos manos. Delante de la cala se levanta un banco de niebla gris que tapa el horizonte; si desamarras y entras en él, la corriente te sacará de la bahía y ya no podrás regresar a la isla. {si:q_marinero_ok|A lo lejos, en el Muelle Roto, ves la silueta del marinero de la bodega apoyado en un poste: alza la mano hacia el sur, señalándote por dónde sale la marea limpia.}
Si sabes la pista m_guarnicion, sigue el rumbo que tomó la antigua guarnición al evacuar la isla, ve al 77 [NUEVO].
Empuja la barcaza con el remo y entra en el banco de bruma, ve al 77 [NUEVO].
Deja la barcaza amarrada por ahora y vuelve al muelle, ve al 56.

§ 77 [NUEVO]
@place Mar de Ceniza
@terrain costa
@hazard vigor 8 | dmg=2 | avoid=diario_orsa | know=Recuerdas la cuenta del diario de Orsa en la cámara del mecanismo: nueve olas cortas y una larga que empuja hacia afuera. Ajustas el golpe de remo al compás y cruzas la resaca sin agotarte. | fail=Una ola negra rompe contra el costado y te arranca el remo de las manos un segundo; el esfuerzo por enderezar la proa te desgarra los hombros. | ok=Clavas el remo a tiempo cuando la corriente intenta atravesar la barcaza y sales del remolino con los brazos ardiendo.
La costa del faro desaparece detrás de una cortina de ceniza húmeda que se pega a la madera de los bancos. Aquí el agua no tiene espuma: golpea la quilla con un sonido sordo de barro removido. Remas contando tus propias respiraciones para no perder el norte mientras la linterna sujeta en la proa alumbra apenas dos metros de mar oscuro. {si:r_fuego|La brasa que Orsa te dejó en el pecho se calienta cada vez que la proa apunta al sur, guiándote entre los escollos sumergidos.} Al cabo de una hora, el olor a sal podrida se corta de golpe y el viento trae olor a pino mojado.
Sigue remando hacia la línea oscura de la costa, ve al 78 [NUEVO].

§ 78 [NUEVO]
@place Otra Orilla
@terrain costa
@end win
La quilla raspa contra una playa de grava limpia y se detiene con un crujido seco. Saltas al agua hasta los tobillos y arrastras la barcaza fuera del alcance de la marea. Cuando miras atrás, el banco de bruma se cierra sobre el canal y del faro de Orsa ya solo queda una mancha gris en mitad del horizonte. {si:v_deudor|Nadie cruzará este mar para reclamarte lo que debías.}{si:v_hijo|Dejas atrás la tumba de tu madre, pero llevas su sangre a una costa donde el cielo no escupe ceniza.}{si:v_discipulo|Guardas la linterna en el cinto: lo que aprendiste en la torre servirá donde aún quede leña seca.} Sobre el acantilado de esta tierra nueva arde una hoguera de leña verdadera, y junto a ella alguien se pone en pie al verte subir desde la arena.
```

---

## Propuesta C — Un puente jugable hacia el Libro 2 (`§ 76 [NUEVO]` a `§ 80 [NUEVO]`)

### 1. Qué pistas u objetos exige
- **Requisitos existentes en el libro:**
  - Pista `q_barcaza_ok` (`§ 72`, tras `q_barcaza` en `§ 50` y `Brea` en `§ 70`).
  - Pistas/objetos de tu recorrido en el Libro 1 que el puente verifica y transforma en consecuencias para el Libro 2:
    - `Llave de Orsa` (`§ 51`) / `orsa_viva` (`§ 51`) / `r_fuego` (`§ 51`) / hechizo `Llama del Faro` (`§ 51`).
    - `q_marinero_ok` (`§ 43` / `§ 64`), `r_compasion` (`§ 43` / `§ 64`) o `r_codicia` (`§ 44`).
    - `m_guarnicion` (`§ 58`), `diario_orsa` (`§ 22`), `medallon` (`§ 9`) y objeto `Medallón de latón` (`§ 9`).
- **Pistas nuevas marcadas como `[NUEVO]` (para guardar el estado del mundo de cara al Libro 2):**
  - `@clue q_ember_libre [NUEVO]` (se activa si vienes de liberar a Ember en `§ 37`).
  - `@clue q_pacto_renovado [NUEVO]` (se activa si vienes de renovar el pacto en `§ 36`).
  - `@clue v_marinero_aliado [NUEVO]` (si salvaste al marinero con `q_marinero_ok` y lo subes a la barcaza en `§ 77 [NUEVO]`).

### 2. Qué cambia en los finales (sin quitar nada del libro)
- **Respeto total al texto actual de `§ 36`–`§ 39`:**
  - `§ 38` (*Eres el nuevo farero*) y `§ 39` (*Pacto con Hollin*) permanecen como finales cerrados en la isla, coherentes con sus propias frases actuales (`§ 38`: *«Aún no es tu hora de zarpar»*; `§ 39`: *«La barcaza se pudre en su cala: Hollin no te dejará usarla»*).
  - En `§ 36` (*Pacto renovado*) y `§ 37` (*Ember liberado*), el jugador que **no** tenga `q_barcaza_ok` termina su partida normalmente en `§ 36` o `§ 37`.
  - Para el jugador que **sí** reparó la barcaza (`q_barcaza_ok`), se conserva todo el texto de `§ 36` y `§ 37` y se añade al pie una opción de continuación hacia el epílogo jugable (o bien se ofrece desde `§ 35` / `§ 36` / `§ 37` cuando el motor soporte transición de final a epílogo):
    - Al pie de `§ 36`: `Si sabes la pista q_barcaza_ok, baja a la cala antes de que amanezca y zarpa hacia la otra orilla, ve al 76 [NUEVO].`
    - Al pie de `§ 37`: `Si sabes la pista q_barcaza_ok, baja a la cala y sigue la estela de Ember por el mar, ve al 76 [NUEVO].`
    *(Nota técnica para Claude: si el parser exige que una sección con `@end win` no tenga opciones salientes, el desvío con `Si sabes la pista q_barcaza_ok...` se coloca en `§ 35` llevando a `§ 76 [NUEVO]` tras soltar a Ember con `Llave de Orsa`, dejando `@end win` en `§ 80 [NUEVO]`).*

### 3. Texto de ejemplo (`§ 76 [NUEVO]` a `§ 80 [NUEVO]`)

```text
§ 76 [NUEVO]
@place Cala de la Barcaza
@terrain costa
Bajas de la torre con el olor a bronce todavía pegado a la ropa y llegas a la cala cuando las primeras luces grises clarean sobre el agua. La barcaza cabecea sujeta al cabo del marinero; la brea de Sorba mantuvo seco el fondo toda la noche. {si:q_marinero_ok|Junto a la proa te espera el marinero de la bodega, apoyado en un remo roto a modo de muleta. «Oí el ruido allá arriba», dice sin levantar la voz. «Si vas a cruzar a Puerto Salitre, conozco los bajos de la entrada. Un remo más nunca estorba.»}{si:r_codicia|En la orilla no hay nadie; solo un par de gaviotas muertas flotando entre las tablas del muelle.}
Si sabes la pista q_marinero_ok, ayuda al marinero a subir a la barcaza, ve al 77 [NUEVO].
Desamarra en solitario y empuja la barcaza mar adentro, ve al 78 [NUEVO].

§ 77 [NUEVO]
@place Cala de la Barcaza
@terrain costa
@clue v_marinero_aliado [NUEVO] | El marinero de la bodega cruzó contigo hacia la otra orilla.
Agarras al marinero por el brazo sano y lo acomodas en el banco de popa con la caña y su hatillo. Él escupe en el agua negra, toma el achicador de madera y señala una franja de mar más clara entre dos agujas de roca. «Por ahí salieron las chalupas de la guarnición hace cuarenta años», dice. «No mires atrás cuando pasemos el arrecife.»
Toma los remos y enfila el canal entre las rocas, ve al 78 [NUEVO].

§ 78 [NUEVO]
@place Canal de la Bruma
@terrain costa
@hazard suerte 8 | dmg=1 | avoid=m_guarnicion | know=Gracias a la nota que pescaste en la botella del muelle, sabes que la corriente abre un canal limpio al sur del bajío. Pasas sin rozar las piedras. | fail=Una aguja sumergida raspa la quilla con un chirrido que te sacude las rodillas; el agua helada te salpica la cara antes de que logres librar el escollo. | ok=Viras el remo de babor en el último segundo y el casco pasa a un palmo de la roca negra.
La niebla se abre a medida que te alejas de la Rada del Esqueleto. Arriba, las nubes de ceniza empiezan a romperse en jirones altos. {si:orsa_viva|Sobre las olas vuela una última chispa roja de Ember, abriendo un surco de aire tibio que empuja la barcaza hacia el sur.}{no:orsa_viva|A tu espalda, el destello del faro corta la bruma a intervalos fijos, cada vez más pequeño sobre el horizonte.} El agua bajo la quilla deja de ser espesa como el aceite y vuelve a golpear la madera con espuma blanca.
Si conoces Llama del Faro, alza una chispa en la palma para responder a las señales de la costa lejana, ve al 79 [NUEVO].
Rema sin hacer señales hasta tocar el embarcadero de piedra, ve al 79 [NUEVO].

§ 79 [NUEVO]
@place Embarcadero de Piedra
@terrain costa
Un espigón de piedra labrada sale a tu encuentro entre la bruma. No está podrido como el Muelle Roto: tiene argollas de hierro limpio y faroles de aceite apagados tras el turno de noche. Un vigía con capote gris baja los escalones con una lanza corta en la mano y se detiene al ver la brea fresca de tu proa. «Nadie cruza desde la isla del faro desde los tiempos de Orsa Venn», dice, clavando la vista en tu cinto. {si:medallon|Reconoce el medallón de latón con las olas grabadas y baja la punta de la lanza dos dedos. «Ese sello era de nuestra vieja guarnición», murmura.}{si:v_marinero_aliado|El marinero levanta la cara desde la popa y llama al vigía por su nombre; el guardia abre los ojos y echa mano a la soga para amarraros.}
Salta al espigón y entrega el cabo de amarre, ve al 80 [NUEVO].

§ 80 [NUEVO]
@place Umbral de Puerto Salitre
@terrain pueblo
@end win
Pisas tierra firme y las piernas te tiemblan un instante por la falta del balanceo. A tu espalda queda el canal que separa las dos costas; delante sube un camino empedrado hacia las murallas bajas de Puerto Salitre, donde las chimeneas humean con leña seca y nadie conoce todavía tu nombre. {si:r_fuego|Bajo tus costillas sigue ardiendo la brasa de Orsa, lista para lo que espera tierra adentro.}{si:v_marinero_aliado|El marinero se apoya en tu hombro al subir el primer tramo: «En la posada del puerto nos deben tres noches de sueldo», dice.}{si:r_codicia|Aprietas la bolsa de monedas en el cinto y buscas con la vista el callejón más oscuro antes de que el vigía haga más preguntas.} La historia del último faro termina en esta orilla. La tuya acaba de cruzar el agua.
```

---

## Tabla comparativa de las 3 propuestas

| Criterio | Propuesta A (Final extra corto) | Propuesta B (Cruce de 3 secciones) | Propuesta C (Puente al Libro 2) |
|---|---|---|---|
| **Secciones nuevas** | 1 (`§ 76 [NUEVO]`) | 3 (`§ 76`–`§ 78 [NUEVO]`) | 5 (`§ 76`–`§ 80 [NUEVO]`) |
| **Pistas/objetos existentes que usa** | `q_barcaza_ok` (`§72`), `q_marinero_ok`, `r_codicia`, `v_*` | `q_barcaza_ok` (`§72`), `m_guarnicion` (`§58`), `diario_orsa` (`§22`), `r_fuego` (`§51`), `q_marinero_ok` | `q_barcaza_ok` (`§72`), `q_marinero_ok` (`§43`/`§64`), `m_guarnicion` (`§58`), `medallon` (`§9`), `orsa_viva` / `r_fuego` / `Llama del Faro` (`§51`), `r_codicia` (`§44`) |
| **Pistas/objetos `[NUEVO]`** | Ninguno | Ninguno | `v_marinero_aliado [NUEVO]` (y opcionalmente `q_ember_libre [NUEVO]` / `q_pacto_renovado [NUEVO]`) |
| **Qué cambia en `§35`–`§39`** | Añade 1 opción en `§35` hacia `§76 [NUEVO]`; `§36`–`§39` intactos | Añade 1 opción en `§35` (o en `§72` con `diario_orsa`) hacia `§76 [NUEVO]`; `§36`–`§39` intactos | Conecta el desenlace del faro (`§35` / `§36` / `§37` con `q_barcaza_ok`) con un epílogo interactivo rumbo a Puerto Salitre; `§38` y `§39` intactos |
