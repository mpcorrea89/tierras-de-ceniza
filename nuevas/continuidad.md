# Informe de continuidad, repeticiones e hilos abiertos — `books/cenizas.txt`

Revisión estática sobre `books/cenizas.txt` (§1–§39 y §41–§75) y `nuevas/biblia.md`. Solo informe; no se reescribe ningún texto.

---

## 1. Contradicciones de hechos, lugares, objetos o descripciones físicas

1. **Qué está encerrado y dónde: la base vs. la linterna (§22 vs. §31, §35, §37, §51)**
   - En **§ 22**, la pista `@clue diario_orsa` afirma: *«El diario de Orsa revela que el faro no emite luz para guiar, sino para mantener a algo encerrado en la base»*.
   - Sin embargo, el propio texto de **§ 22** dice que *«Si el pacto muere conmigo, la luz se apaga y Ember queda libre»*, Ember está encerrado arriba del todo en el pedestal de la `Linterna Apagada` (**§ 31, § 35, § 37**), y quien está encadenada en la base (**§ 51**, `Bajo las Raíces`) es Orsa Venn.

2. **El paradero de la Llave de Orsa (§22 vs. §51)**
   - En **§ 22** (última entrada del diario, en `Cámara del Mecanismo`), Orsa escribe antes de bajar: *«Dejo la llave donde la encontrará quien deba decidir»* (dando a entender que la esconde en algún lugar antes de encadenarse).
   - En **§ 51** (`Bajo las Raíces`), Orsa conserva la `Llave de Orsa` encima y te la entrega en mano (*«Te da una llave de hierro, fría»*).

3. **Estado de la luz del faro: apagado desde hace años vs. encendido hace tres noches vs. apagado al llegar arriba (§1, §5 vs. §13, §15 vs. §28, §31 vs. §37, §66)**
   - **§ 1:** El faro *«Lleva años apagado»* y en ese instante prende en la ventana más alta una luz color brasa que *«No parpadea. Espera»*.
   - **§ 5 (`Mirador de Ceniza`):** Al mirar el faro desde fuera, tiene *«las ventanas vacías, negras, todas vueltas hacia ti»* (sin luz en la ventana alta).
   - **§ 13 (`Escalera de Caracol`):** Por las rendijas se cuela *«un resplandor rojizo que sube y baja con el ritmo de un pulso»* (ahora sí late/parpadea).
   - **§ 28 y § 31 (`Escalera Alta` / `Linterna Apagada`):** En **§ 28**, `q_aceite` dice que sin `Aceite de ámbar` Ember *«no prende»*, y en **§ 31** la sala es un vacío oscuro donde Ember duerme como *«una brasa del tamaño de un puño, casi negra, que no se mueve»*.
   - **§ 66:** El viajero muerto asegura que *«La luz volvió… la noche en que la farera dejó de subir»*.
   - **§ 37:** El final dice que en la cala el marinero *«ve apagarse la luz y, por primera vez en tres noches, no tiene miedo»*, implicando que la luz llevaba tres noches encendida.

4. **Acceso imposible a la Bodega Inundada y barcos hundidos dentro del sótano (§8, §9, §10 vs. §25, §27, §42, §43, §45 vs. §37)**
   - La puerta del faro (**§ 8, § 9**) está cerrada por dentro y tú entras arrastrándote por una grieta estrecha en los cimientos (**§ 10**).
   - Sin embargo, en la `Bodega Inundada` (**§ 27**, a la que se baja por trampilla desde **§ 25**), hay *«cascos podridos de los barcos hundidos»* (**§ 27, § 61**) dentro de una bodega interior, además del `Marinero herido` (con la pierna destrozada) y su compañero perdido allí hace tres noches (**§ 42**).
   - Ese mismo marinero herido escondió un arpón fuera, bajo una piedra de los `Cimientos del Faro` (**§ 43, § 64 → § 45**), y en el final **§ 37** aparece ya en la cala exterior (*«En la cala, el marinero de la bodega ve apagarse la luz»*) pese a no poder caminar en **§ 42**.

5. **El «cabo del marinero» inexistente en el inventario (§72 vs. §7, §27, §43)**
   - En **§ 72** (`Cala de la Barcaza`), el texto afirma incondicionalmente: *«Amarras la barcaza a una roca con el cabo del marinero»*. Ninguna sección entrega un cabo (en **§ 27** se menciona un cabo en el cinto del Carroñero y en **§ 43/§ 64** el marinero entrega una caña y un mapa, pero se puede llegar a **§ 72** con `q_barcaza` de **§ 50**, la caña y la `Brea` de **§ 70** sin haber recogido jamás ningún cabo).

6. **El mecanismo zumba y hace temblar las paredes, pero al lado las ruedas apenas se mueven (§20, §23, §65 vs. §25)**
   - En **§ 23** (`Cámara del Mecanismo`), *«El mecanismo zumba sin parar y las paredes tiemblan contra tu hombro… Por el suelo sube una vibración que te hace flaquear la rodilla»* (incluso si entraste desde **§ 20** sin tocar la palanca de **§ 22**).
   - Justo al cruzar la puerta de hierro hacia **§ 25** (`Sala de Engranajes`), *«Las ruedas dentadas giran con una lentitud enferma»* y el silencio permite oír *«un goteo lejano bajo el suelo de piedra»*.

7. **Geometría vertical del Sótano, el Pasillo y Bajo las Raíces (§10, §11 vs. §12, §51)**
   - Entras por los cimientos (**§ 10**) al `Sótano del Faro` (**§ 11**, de piedra mojada), de ahí sales arriba al `Pasillo Interior` de azulejos (**§ 12**), pero en el suelo de **§ 12** asoman raíces de árboles y se abre una trampilla hacia abajo (`Bajo las Raíces`, **§ 51**) donde debería estar el sótano de piedra (**§ 11**).

8. **Doble entrega de objetos únicos del marinero (§42 → §64 y luego §42 → §43)**
   - Si en **§ 42** pagas 5 monedas (**§ 64**), el marinero te da `Mapa del tesoro` y `Caña improvisada del marinero` (*«lo único que le queda»*, **§ 64**) y activa `q_marinero_ok`. Si vuelves a bajar desde **§ 25** con una `Poción de calor`, la primera opción de **§ 42** (`Si tienes Poción de calor, dásela, ve al 43.`) sigue disponible y en **§ 43** el marinero vuelve a darte el pergamino, la caña y 5 monedas.

9. **Cantidad de monedas cosidas en el forro del marinero ahogado (§73)**
   - En **§ 73**, la voz del cadáver dice: *«Dos monedas… tres… las cosí en el forro»*, pero la directiva otorga `@gold +4` (además del `@corpse 1d6` de **§ 7**).

10. **Dos armaduras con idéntica defensa pero distinto coste y promesa (§6 vs. §48)**
    - En **§ 6** obtienes gratis `@item armor Capote de marinero | 1`. En **§ 48** pagas 8 monedas por `@item armor Capa gruesa de ceniza | 1` bajo la promesa *«Aguanta golpes»*, pero en el motor ambas dan `def=1` y no se suman.

---

## 2. Frases o imágenes repetidas casi iguales en distintas secciones

1. **Entrada, retrato y frase de Hollin (§33 vs. §41, y eco en §51 y §63):**
   - **§ 33:** *«Por la escalera sube una figura envuelta en una capa de hollín pegada a la piel, y tiene los ojos como dos trozos de carbón sin brillo. «Cuidé de ella cuarenta años. Esa brasa no es tuya», dice, con voz de piedras que ruedan en un pozo.»*
   - **§ 41:** *«Entonces sube una figura por la escalera, envuelta en una capa de hollín. Tiene los ojos como dos trozos de carbón. «Cuidé de ella cuarenta años. Esa brasa no es tuya», dice, con voz de piedras que ruedan en un pozo.»*
   - **§ 51:** *«Hollin me cuidó cuarenta años»* (y pistas `m_hollin` en **§ 33 / § 41**: *«Hollin cuidó de Orsa cuarenta años»*).
   - **§ 63:** *««Esa brasa no era tuya», dice.»*

2. **Oír solo tu propia respiración (§12 vs. §59):**
   - **§ 12:** *«Oyes tu propia respiración y nada más.»*
   - **§ 59:** *«Recoges el sedal despacio y oyes tu propia respiración, nada más.»*

3. **La «pasta gris» en paredes y cuenco (§11 vs. §14):**
   - **§ 11:** *«Las paredes sudan una pasta gris.»*
   - **§ 14:** *«En la mesa hay un cuenco con una pasta gris, seca, que aún guarda la marca de la cuchara.»*

4. **La linterna tapada con un paño (§2 vs. §46 y §50):**
   - **§ 2:** *«Entre las raíces, algo tapado con un paño deja escapar un hilo de luz amarilla. Alguien escondió ahí una linterna»*.
   - **§ 46:** *«Tiene una linterna tapada con un paño, de modo que la luz apenas sale»*.
   - **§ 50:** *«se tapa la boca con el paño de la linterna.»*

5. **Metáfora de costillas / esqueleto para estructuras (§5 vs. §13 vs. §56):**
   - **§ 5:** *«un casco de barco encallado enseña las costillas.»*
   - **§ 13:** *«La escalera de hierro sube en espiral, retorcida como las costillas de un animal enorme.»*
   - **§ 56:** *«El muelle es un esqueleto de madera podrida que se hunde en el agua quieta.»*

6. **Agua negra, aceitosa y sin reflejo (§56 vs. §57 vs. §59, más «agua negra» en §37, §61, §71):**
   - **§ 56:** *«El agua tiene un brillo aceitoso, negro, y no devuelve el reflejo de nada.»*
   - **§ 57:** *«El sedal se pierde en el agua aceitosa.»*
   - **§ 59:** *«El agua es un espejo negro y no se mueve. Ni un pez, ni un reflejo.»*
   - Además, la expresión exacta *«agua negra»* se repite en **§ 37, § 56, § 61 y § 71**.

7. **El pez plateado en las dos pescas (§54 vs. §58):**
   - **§ 54:** *«sacas un pez plateado que late desesperado sobre la piedra.»*
   - **§ 58:** *«un pez plateado se debate en el anzuelo»*.

8. **Nieve gris / nieve de ceniza que nadie ha pisado (§2 vs. §5 vs. §7):**
   - **§ 2:** *«una nieve gris que nadie ha pisado.»*
   - **§ 5:** *«La ceniza ha caído en capas finas y parejas sobre las piedras planas, como las hojas de un libro. Nadie las ha pisado.»*
   - **§ 7:** *«Tu mano busca apoyo en la nieve de ceniza»*.

9. **Prendas «duras de sal» y descripción de botas en restos/cadáveres (§3 vs. §6 vs. §7):**
   - **§ 3:** *«yace un viajero muerto, con la bolsa de cuero aún atada al cinto y las botas puestas.»*
   - **§ 6:** *«un capote de marinero, duro de sal pero entero»*.
   - **§ 7:** *«yace un marinero ahogado, con la ropa dura de sal y las botas sin atar.»*

10. **Dibujos/grabados de olas sin conexión entre sí (§12 vs. §18):**
    - **§ 12:** *«Los que quedan tienen olas azules sobre blanco»*.
    - **§ 18:** *«una llave antigua con olas grabadas en el tallo»*.

11. **Contar las olas hasta el horizonte (§22 vs. §38):**
    - **§ 22:** *«Conté las olas hasta el horizonte por si había otra orilla.»*
    - **§ 38:** *«cuentas las olas hasta el horizonte. Aún no es tu hora de zarpar.»*

12. **Entrega de la caña y el pergamino (§43 vs. §64):**
    - **§ 43:** *«te da un trozo de pergamino, una caña con el sedal enrollado y unas monedas de cobre.»*
    - **§ 64:** *«A cambio te da un trozo de pergamino y una caña de madera, lo único que le queda.»*

---

## 3. Hilos abiertos: lo que se promete o se insinúa y nunca se resuelve

1. **La criatura que golpea la Puerta del Faro desde dentro y el olor a carne podrida (§8, §9)**
   - En **§ 8**, algo mantiene cerrada la puerta principal *«por dentro»*. En **§ 9**, al empujarla con el hombro, *«dentro algo grande golpea la otra cara, un solo golpe seco, como respuesta… Por el borde se cuela un aire que huele a grasa vieja y a carne podrida»*. Al entrar al faro por los cimientos (**§ 10–§ 12**), jamás se ve qué había detrás de ese portón ni quién dio el golpe.

2. **El segundo diario con páginas pegadas en las Habitaciones del Guardián (§14)**
   - En **§ 14** hay *«Un diario abierto, con las páginas pegadas por la humedad y la grasa»* junto al cuenco con la cuchara y la silla volcada. Nunca se puede despegar ni leer, ni se aclara de quién era.

3. **El susurro que viene de las paredes y las tallas desconocidas de la caja (§16)**
   - En **§ 16** (`Armario del Guardián`), la caja de la llave tiene *«tallas que no reconoces. Al moverla oyes un susurro. No sale de la caja: viene de las paredes»*. No vuelve a explicarse quién susurra en los muros ni qué significan las tallas.

4. **La advertencia «No mires hacia abajo cuando el faro parpadee» (§24)**
   - En **§ 24** (`Pasillo Lateral`), alguien talló con prisa en la piedra: *«No mires hacia abajo cuando el faro parpadee»*. El faro nunca parpadea durante la subida ni en la linterna, y no existe ninguna sección, peligro ni evento asociado a mirar hacia abajo.

5. **La trenza de pelo rubio atada con hilo rojo en la bolsa del marinero (§44)**
   - En **§ 44**, dentro de la bolsa robada al marinero herido hay *«un botón de hueso y una trenza de pelo rubio atada con hilo rojo»* que devuelves a su sitio sin saber por qué. No se vuelve a mencionar a quién pertenecía ni reaparece en los ecos de `r_codicia`.

6. **La antigua guarnición y el origen del Medallón de latón (§7, §15, §27, §58)**
   - En **§ 7** recoges un `Medallón de latón` con una llama extinguida grabada que hace hormiguear tus dedos, encaja en el pedestal de **§ 15** y da ventaja contra el Carroñero en **§ 27**. En **§ 58** pescas una botella donde *«La guarnición»* dice haber abandonado el faro cuando Orsa selló el pacto dejando a Hollin con ella. Nunca se explica qué era esa guarnición ni cuál es su vínculo con el medallón o con el ahogado.

7. **La barcaza reparada y la costa al otro lado de la bruma (§50, §70, §71, §72 y §36–§39)**
   - La misión `q_barcaza` (**§ 50**) te lleva a comprar `Brea` (**§ 70**) y calafatear la barcaza en la cala (**§ 71–§ 72**), pero la pista `q_barcaza_ok` declara explícitamente: *«El viaje es para otra historia»*, y en los finales (**§ 36–§ 39**) no se puede zarpar. Asimismo, **§ 37** deja abierto quién mira apagarse la luz *«Al otro lado del agua, en una tierra que no conoces»*.

8. **La deuda apuntada en la tablilla de Sorba (§1, §67, §68)**
   - En **§ 1** se menciona que Sorba te fió una tisana hace una luna; en **§ 67** Sorba dice *«Tú preguntas cuánto debes»* junto a una tablilla llena de muescas y en **§ 68** hace una muesca nueva, pero no hay opción para pagar la deuda ni consecuencia por las muescas.

9. **Lo que se movía entre los troncos del bosque (§3)**
   - En **§ 3**, *«Algo se movía entre los troncos; giras la linterna y solo hay ceniza amontonada, quieta»*. Nunca aparece qué criatura o persona te observaba en el bosque.

10. **Catorce pistas del Diario que no se usan en ninguna opción ni texto condicional**
    - Las pistas `q_aceite` (**§ 28**), `q_aceite_ok` (**§ 29**), `m_hollin` (**§ 33, § 41**), `orsa_pacto` (**§ 34**), `m_tripulacion` (**§ 42**), `q_marinero` (**§ 42**), `marinero_muerto` (**§ 44**), `orsa_consejo` (**§ 51**), `m_orsa` (**§ 51**), `m_guarnicion` (**§ 58**), `m_viajero` (**§ 66**), `v_marinero_voz` (**§ 73**), `v_lodo_voz` (**§ 74**) y `v_goteo_voz` (**§ 75**) se entregan con `@clue`, pero ningún nodo del libro las comprueba después.
