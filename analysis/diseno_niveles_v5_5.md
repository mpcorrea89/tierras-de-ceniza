# Diseño de niveles · «El último faro» v5.5 + Rada, Biblioteca y Misterio

Informe de *level design*. Material de partida: `books/cenizas.txt` (107 secciones, 198 transiciones), `rulesets/ashlands.json`, el motor (`template.html`: `buildLayout`, `locOf`, `navInfo`) y `nuevas/rada.txt`, `nuevas/biblioteca.txt` y `nuevas/misterio.txt`. No he tocado ningún archivo fuente.

**Cómo está medido**

- **Grafo:** sale de `tools/metalibro_parse.py`. Las distancias se calculan con una búsqueda en anchura que recuerda el estado del jugador: pistas, objetos clave y misiones.
- **Supuestos optimistas:** el jugador gana los combates y las pruebas, tiene dinero suficiente y no conoce *Voz de las cenizas*.
- **Paso:** una pantalla, es decir, una sección.
- **Hex:** un cambio de lugar en el mapa.
- **Mapa de calor:** 3.000 partidas con un explorador aleatorio que prefiere lo nuevo. Gana el 93 % de los combates normales, el 85 % contra Hollin y el 70 % de las pruebas, y elige 3 hechizos al azar.
- **Plano medido:** el motor coloca los hexágonos solo. Para comprobar dónde, he copiado su algoritmo en Node.

---

## 1. Lugares reales

Hay 37 lugares (`@place`). Uno de ellos, *Oscuridad del Faro*, es un lugar falso que solo agrupa las cuatro muertes. «S» = `@safe` (lugar seguro), «F» = fogón.

### Exterior

| Lugar | Secciones | Notas |
|---|---|---|
| Turbera de Sorba | 110–114 | Tutorial. Tiene fogón en §114, pero no es lugar seguro |
| Bosque Quemado | 1 | Inicio real |
| Interior del Bosque | 3, 66 | |
| Sendero Oculto | 2 | Cruce hacia las dos tiendas |
| Choza de Sorba | 67–70, 91 | S, F. Vende tisana, raíz, **brea** y sal |
| Refugio del Contrabandista | 46–50, 92–96 | S, F. Vende **el rumor (§50 = q_barcaza)** |
| Mirador de Ceniza | 5 | |
| Acantilado | 4 | Peligro (`@hazard`) DES 8 |
| Rocas de la Orilla | 52–55 | Hace falta la caña |
| Base del Faro | 6 | Solo tiene 2 salidas |
| Restos del Barco | 7, 73 | Medallón |
| Puerta del Faro | 8, 9 | |
| Cimientos del Faro | 10, 74 | Peligro con veneno. §74 es S, pero solo con *Voz* |
| Alijo del Náufrago | 45 | Lugar de una sola sección |
| Muelle Roto | 56–59, 102 | Hace falta la caña o `q_barcaza` |
| Cala de la Barcaza | 71–72, 78, 88–90, 97, 100 | |
| Mar de Bruma | 80–82 | Finales de la barcaza |

### Faro por niveles

| Nivel | Lugar | Secciones |
|---|---|---|
| −1 | Sótano del Faro | 11, 75 |
| −1 | Bajo las Raíces | 51, 85, 86 |
| −1 | Bodega Inundada | 27 (Carroñero) |
| −1 | Rincón de la Bodega | 42–44, 64, 87, 98, 99 |
| 0 | Pasillo Interior | 12 (**punto de control**) |
| 0 | Habitaciones del Guardián | 14, 40 |
| 0 | Armario del Guardián | 16, 18, 19 |
| 0→1 | Escalera de Caracol | 13, 77 (§77 es la bajada final) |
| ½ | Cámara del Mecanismo | 20, 22, 23 |
| ½ | Sala de Engranajes | 25 |
| ½ | Cofre del Guardián | 26 |
| 1 | Sala del Pedestal | 15, 17, 65 |
| 1 | Pasillo de las Sombras | 21 (Sombra) |
| 1 | Pasillo Lateral | 24 |
| 2 | Escalera Alta | 28 |
| 2 | Despensa del Guardián | 29 (S) |
| 3 | Balcón de la Linterna | 30 (Mastín) |
| 4 | Linterna Apagada | 31 (punto de control, `noReturn`), 33–39, 41, 76, 79, 83, 84, 101 |
| 4 | Ember Habla | 32 |
| — | Oscuridad del Faro | 60–63 (muertes) |

Dentro de la torre no hay ningún fogón. El único lugar seguro es la Despensa, a 14 pasos de §1.

---

## 2. Distancias

### Desde el inicio

«110» y «1» = pasos mínimos / cambios de hex.

| Lugar | 110 | 1 | Ruta mínima desde §1 |
|---|---|---|---|
| Bosque Quemado | 1/1 | 0/0 | — |
| Interior del Bosque · Acantilado | 2/2 | 1/1 | 1→3 · 1→4 |
| Sendero · Mirador · Base | 3/3 | 2/2 | |
| Restos · Puerta · Refugio · Choza | 4/4 | 3/3 | |
| Cimientos | 5/5 | 4/4 | 1→4→6→8→10 |
| Sótano | 6/6 | 5/5 | |
| **Pasillo Interior** | 7/7 | 6/6 | |
| Escalera de Caracol · Habitaciones | 8/8 | 7/7 | |
| Sala del Pedestal · Armario | 9/9 | 8/8 | |
| Cámara del Mecanismo · Pasillo de las Sombras | 11/10 | 10/9 | |
| Pasillo Lateral | 12/11 | 11/10 | Solo huyendo de la Sombra |
| Muelle Roto | 12/10 | 11/9 | Necesita el rumor: 1→3→2→46→50→46→2→5→7→8→10→56 |
| **Sala de Engranajes** | 13/11 | 12/10 | |
| Cala de la Barcaza | 13/11 | 12/10 | Igual que el Muelle, +1 |
| Bodega · Escalera Alta · Bajo las Raíces | 14/12 | 13/11 | Raíces: rumor o diario |
| Despensa · Balcón · Rincón de la Bodega | 15/13 | 14/12 | |
| **Linterna Apagada** | 16/14 | 15/13 | |
| Cofre del Guardián | 19/15 | 18/14 | Llave del Armario |
| Ember Habla | 19/17 | 18/16 | Exige pasar antes por el aceite (Despensa) |
| Alijo del Náufrago | 21/18 | 20/17 | Mapa de la bodega, y volver abajo |
| Rocas de la Orilla | 25/21 | 24/20 | Caña de la bodega, y volver afuera |
| **Decisión en la lente (§35)** | 22 | 21 | |
| Mar de Bruma (§80) | 41/31 | 40/30 | Todo el encargo de la barcaza |

### Entre los nudos principales

Con todas las pistas en el bolsillo; v5.5 tal cual.

| desde \ a | Bosque | Sendero | Choza | Refugio | Restos | Cimient. | Pasillo | Engran. | Linterna | Muelle | Cala |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Bosque | · | 2 | 3 | 3 | 3 | 4 | 6 | 11 | 14 | 4 | 5 |
| Sendero | **7** | · | 1 | 1 | 2 | 4 | 6 | 11 | 14 | 3 | 4 |
| Choza | **8** | 1 | · | 2 | 3 | 5 | 7 | 12 | 15 | 4 | 5 |
| Restos | 5 | 3 | 4 | 4 | · | 2 | 4 | 9 | 12 | 1 | 2 |
| Cimientos | 5 | 5 | 6 | 6 | 2 | · | 2 | 7 | 10 | 1 | 2 |
| Pasillo | 7 | 7 | 8 | 8 | 4 | 2 | · | **5** | 8 | 3 | 4 |
| Engranajes | 8 | 8 | 9 | 9 | 5 | 3 | **1** | · | 3 | 4 | 5 |
| Muelle | 6 | 4 | 5 | 5 | 1 | 1 | 3 | 8 | 11 | · | 1 |
| Cala | 7 | 5 | 6 | 6 | 2 | 2 | 4 | 9 | 12 | 1 | · |

Desde la Linterna no se vuelve si llevas aceite: §31 solo ofrece bajar a quien no lo tiene.

Sin pistas, el Muelle y la Cala no se alcanzan desde ninguna parte.

**Tres asimetrías se ven a simple vista:**

1. **El bosque es de sentido único.** De §3 no se vuelve a §1, así que Sendero→Bosque son 7 pasos.
2. **La torre es un bucle de sentido único.** Pasillo→Engranajes cuesta 5–6 pasos, por Pedestal y Cámara. Engranajes→Pasillo cuesta 1.
3. **El Muelle y la Cala solo existen si ya tienes la caña o el rumor.**

---

## 3. Idas y vueltas largas

La referencia es la ruta directa de §1 a la lente: **21 pasos**.

| Encargo | Hoy | Extra | Atajo más barato | Con el atajo |
|---|---|---|---|---|
| **Reparar la barcaza**: rumor §50 → brea §70 → cala §71–72 → lente | 35 | +14 (3 + 4 monedas) | Entrada de la Rada por §7. Ilmo da `q_barcaza` gratis, sin pasar por el Refugio | **31** |
| La misma, si te enteras tarde (desde Engranajes, sin rumor) | 41 | +20 | Además, **boca de la bodega**: §42→71 y, con `m_tripulacion`, §71/§72→42. Ya está en el texto: «la bodega da a las rocas» (§81) | **30** |
| La misma, con la brea ya en la mano, desde la bodega | 24 | — | Boca de la bodega | **11** |
| Cofre de latón: llave en §18, cofre en §26 | 18 | +11 si llegas a §25 sin la llave | §12: «Si tienes Llave de latón, … ve al 25». Hace de doble sentido el 25→12 que ya existe | **12** |
| Botella y Hollin soldado: §58/§102 → §83 | 32 (por el fallo de la caña, §7) · 42 si se arregla | +11/+21 | Boca de la bodega: la caña se consigue en la bodega | **36** |
| Llave de Orsa → final §37 | 29 | +8 | No hace falta: el rumor está fuera y barato | 29 |
| Alijo (mapa de la bodega → §45) | 20 | 5 bajando + 10 subiendo | No vale la pena: es un premio menor | 20 |
| Choza → Acantilado (pescar en las Rocas) | 7 | +3 | §3: «Vuelve al camino del bosque quemado, ve al 1.» | **4** |

**El atajo que más rinde es la boca de la bodega.** Une la parte baja de la torre con la cala, que hoy están a 9–13 pasos, y cuesta 3 líneas de opción. Es coherente con §81 y no rompe nada: para usarla hay que haber vencido al Carroñero.

---

## 4. Mapa de calor

Porcentaje de partidas que pisan cada lugar. «Recom.» = integración recomendada (§5–§6). «Gemini» = las entradas tal como vienen en `nuevas/`.

| Lugar | v5.5 | Recom. | Gemini |
|---|---|---|---|
| Bosque, Puerta, Cimientos, Sótano, Pasillo, Escalera de Caracol, Pedestal | 99–100 | 97–100 | 96–100 |
| Cámara del Mecanismo · Engranajes | 96–98 | 95–97 | 94–97 |
| Restos · Mirador · Interior · Escalera Alta | 86–88 | 84–89 | 86–93 |
| Despensa · Bodega · Habitaciones · Acantilado · Base | 80–82 | 80–85 | 79–85 |
| Choza · Refugio | 63 | 61–62 | 66 |
| Linterna Apagada (llegar al jefe) | 70 | 68 | 68 |
| Bajo las Raíces · Cofre · Ember Habla | 50 | 47–49 | 45–51 |
| **Muelle Roto** | **38** | 72 | 78 |
| Alijo | 31 | 30 | 29 |
| Pasillo de las Sombras | 27 | 24 | 21 |
| **Cala de la Barcaza** | **23** | 66 | 64 |
| Rocas de la Orilla | 16 | 20 | 20 |
| Pasillo Lateral | 4 | 3 | 2 |
| Rada (Astillero / Fogón / Escaleras / Garita) | — | 75 / 61 / 60 / 45 | 81 / 80 / 74 / 72 |
| Biblioteca | — | ~0 (+ el epílogo, que la simulación no cubre) | 3 |

### Contenido escondido en v5.5

Secciones que pisa menos del 10 % de las partidas:

- **Desenlace de la barcaza** (§76–82, §88–90, §97, §100, §101): **≈0,1 %**. Es la quinta salida del libro, y un bloque de 13 secciones que casi nadie lee. Sellar la barcaza (§72) llega al 6 %.
- **Hollin soldado** (§83 y §84): 3 % y 1 %.
- **Final §37**: 4 %.
- **Pasillo Lateral** (§24): 3 %.
- **Botella** (§102): 9 %.
- **Contenido de *Voz*** (§66, §73–75, §85): solo para el ~30 % que elige el hechizo.

**El cuello de botella de la torre funciona.** Casi todo el mundo pasa por los siete lugares del eje central. El contenido opcional cuelga de la costa (muelle, cala), que está cerrada con llave. **La Rada abre esa costa:** el Muelle pasa del 38 al 72 % y la Cala del 23 al 66 %. Aun así, el desenlace de la barcaza solo sube al 0,5–1 %, porque el resto de la cadena sigue siendo larga.

---

## 5. Dónde encaja la Rada

### Entradas propuestas

| Entrada | Encaje | Medido | Veredicto |
|---|---|---|---|
| §6 Base del Faro | Está en la ruta más corta (1→4→6→8) | Fogón a 3 pasos. Barcaza 34 (−1) | Correcta, pero rinde poco. «El humo de los cascos» choca con §6: allí los cascos están hundidos, no varados. Y Base y Fogón no pueden ser contiguos (ver §8) |
| **§7 Restos del Barco** | El «golpe de martillo entre botes volcados» encaja con el barco | Astillero a 4 pasos. **Barcaza sellada en 12 (antes 17), lente con barcaza en 30–31 (antes 35)**. El Sereno paga el medallón un paso después de cogerlo | **La mejor** |
| §56 Muelle Roto | — | Rada a 12 pasos. El Muelle exige caña o `q_barcaza`, y es justo lo que da Ilmo: un círculo | Mala como entrada. Vale como vuelta, porque §303→56 ya existe |

### Mejor entrada única: §7

1. Pone la Rada donde la deja la cartografía: a sotavento, entre los Restos y el Muelle.
2. Une las dos ramas del exterior: la del bosque (Mirador→Restos) y la de la puerta (Puerta→Restos, por §8).
3. Le da al medallón un pago inmediato con el Sereno.
4. Acorta la barcaza 5 pasos y 3 monedas.

§6 solo ahorra un paso.

### ¿Acorta algún trayecto?

Sí. Ilmo da `q_barcaza`, y la Rada sale al Muelle sin condiciones. Medido:

- Muelle: de 11 a **5–6** pasos.
- Barcaza sellada: de 17 a **12**.
- Zarpar (§80): de 40 a **35–36**.
- Las Escaleras de Tesa, de §4 a §10, recortan además un paso a la ruta principal: de 21 a **20**.

### Efectos secundarios

1. **Fallo nuevo y fallo viejo con la caña.** §56→57 («lanza la caña») no pide la caña. Hoy ya se pesca sin ella si llegas al Muelle con el rumor. Con la Rada lo hará todo el mundo. Arreglo: «Si tienes Caña improvisada del marinero, lanza la caña, ve al 57.»
2. **Ilmo no vende la brea.** Está bien así: obliga a visitar a Sorba, y Ilmo la nombra.

### ¿Lugar seguro demasiado temprano?

No, si se entra por §7: a 5 pasos, frente a los 3 de la Choza y el Refugio. Con §6 quedaría a 3, igual que ellas. El problema no es la profundidad, es que sobra: sería el cuarto fogón del exterior y la torre sigue sin ninguno.

Mantén `@safe`: con él, el veneno de §10 se cura en 4 pasos en vez de 6. Quita `@station fuego`: §69 dice que solo hay dos fogones, el de Sorba y el del contrabandista. Así lo propuso también `cartografia_v5_5.md` (R1).

### Lo que hay que limpiar antes de pegar

- **Marcas que el motor lee mal.** En `@clue r_rumor_brena [NUEVA] | …` el parser toma como id `r_rumor_brena [nueva]`. Hay que borrar los `[NUEVA]`.
- **Comentarios `#` dentro de una sección.** El motor los muestra como texto. Si llevan «ve al N», además crean opciones nuevas: el regex `GOTO` no está anclado al principio de la línea. Pegar `rada.txt` o `biblioteca.txt` tal cual mete opciones fantasma hacia §300, §301, §303, §51 y §320.
- **Premios solo en la prosa.** Monedas, sal, espátula, cuero y silbato no existen como `@item` ni `@gold`. Las pistas `r_rumor_brena`, `r_guia_tesa` y `r_parada_sereno` no se usan en ningún sitio. Arreglo barato, con un `adv=` o `avoid=` por pista:
  - `adv=r_parada_sereno` en el Mastín (§30): el propio Sereno habla del «perro de ceniza».
  - `avoid=r_guia_tesa` en §4.
  - `avoid=r_rumor_brena` en §10, contra el veneno del lodo.
- **Secretos que llegan tarde.** Los de Brena (`m_guarnicion`), Ilmo (`m_tripulacion`) y Tesa (`diario_orsa`) se desbloquean con pistas que están dentro de la torre. Además, el de Tesa («baja pronto a las raíces») llega cuando el diario ya te abrió §51. Hay dos salidas:
  - aceptarlos como recompensa de vuelta, que sale barata con la boca de la bodega;
  - o pasar la condición de Tesa a `medallon` y hacer que su secreto abra §12→51 con una pista nueva.

---

## 6. Biblioteca (§320–327)

### ¿Entrar desde §34 tras vencer a Hollin?

**No es buen ritmo.**

- §34 está después del jefe, pero antes del desenlace. Ember acaba de decir «te llamaba a ti», y §35 mete prisa: «la brasa sigue encogiendo».
- Meter ahí 6–8 pantallas de archivo sin combate aplaza el clímax.
- Además, §326 plantea una segunda «primera elección verdadera», que compite con la lente.
- Y es un salto físico: de lo alto de la torre a bajo las raíces sin escalera.

### ¿Salida a §76, a §78 o vuelta a §35?

**La salida a §76, tal como está escrita, tiene un fallo grave.** §76 está en la Linterna («palma aún caliente del cristal»), así que es otro salto físico. Y al entrar desde §34 nadie ha elegido aún, así que no existe `v_fin_faro`. El camino 327→76→101→77→78 deja **zarpar sin `q_barcaza_ok`**, con la barcaza sin sellar.

| Salida | Problema | Cuándo vale |
|---|---|---|
| §78 directo | Se salta el desvío de §77/§79 (`r_codicia`→§88, el ahogado). No comprueba `q_barcaza_ok`. En el epílogo permitiría **zarpar dos veces** y cobrar la secuela después de otro final | Solo si a la biblioteca se llega desde la propia salida (§77/§79) |
| Vuelta a §35 | Otro salto físico | Es la única salida segura si la entrada es §34 o el epílogo |

**Recomendación**

- **Entrada A, en el camino de salida.** En §77 («Bajas…») y en §79 (bajas con la brasa), añade: «Si sabes la pista orsa_viva, desvíate a las raíces antes de salir, ve al 320». En ese punto ya están garantizados `q_barcaza_ok`, `r_abandono`/`r_brasa_libre` y la ausencia de `v_fin_faro`. El túnel tiene sentido y §326 («inclina tu linterna») gana fuerza si llevas dentro la Brasa de Ember.
- **Entrada B, en el epílogo.** En §51: «Si sabes la pista v_fin_faro, examina la losa…, ve al 320». Es justo lo que promete el texto del epílogo: «lo que quedó sin abrir, sigue ahí». Es el público más grande y no estorba al ritmo.
- **Salidas de §327.** El motor admite una sola condición por opción, así que hacen falta dos escalones:
  - En §327: «Si sabes la pista v_fin_faro, sube al pasillo, ve al 12.» y «Si no sabes la pista v_fin_faro, cruza el postigo, ve al 328.»
  - En una §328 nueva y mínima (el túnel, lugar Cala de la Barcaza): «Si sabes la pista r_codicia, … ve al 88.» y «Si no sabes la pista r_codicia, … ve al 78.»

  Así el epílogo nunca zarpa y el ahogado de §88 sigue esperando a quien robó.
- **No añadas 327 a `noReturn`.** Desde §78 ya no hay vuelta atrás.
- **Las opciones de §326 y §327 son de mentira:** las tres llevan al mismo sitio sin efectos distintos. Si cada una apunta a una sección mínima con `@clue r_archivo_…`, el legado (`legacy.clues` incluye `r_`) se lo lleva solo al Libro 2.

### 6 bis. Misterio (NUEVO-B y NUEVO-C)

- **Ids.** «§ NUEVO-B» no es un id válido: el parser solo acepta números, así que el texto se pegaría a la sección anterior. Usa **§103 (B) y §104 (C)**, que están libres. NUEVO-A sobra: la v5.5 ya tiene el parte en §40.
- **B, desde §50.** Cuesta 0 en el mapa: es el mismo lugar. Ya pagaste 3 monedas en §50 y está a 5 pasos del inicio. Señala a Hollin muy pronto, pero como rumor sin prueba está bien. Hay que cambiar una frase: «Si él te dice que no bajó» remite al parte de NUEVO-A, que no existe. Debe ser «Si te dice que ella bajó sola, miente», que choca a propósito con §83 y §84.
- **C, desde §22.** Está en el eje principal y cuesta 0 en el mapa. Ponle la condición «Si sabes la pista m_testigo_cala, busca en el forro…». Así se forma la cadena rumor de fuera → prueba de dentro.
- **Premio.** `adv=m_hoja_arrancada` en §33 y §41. Solo lo consigue quien juntó B y C, porque el motor admite una sola condición por opción y un solo `adv`.

---

## 7. Problemas de jugabilidad, por gravedad

| # | Gravedad | Problema | Arreglo más barato |
|---|---|---|---|
| 1 | **Grave** | El mapa automático rompe la contigüidad. En la v5.5, **17 pares de lugares enlazados no son vecinos** en el plano: la Escalera de Caracol a 6 hex del Pasillo, la Escalera Alta a 7 de Engranajes, la Linterna pegada a la Cala. *Oscuridad del Faro* une cuatro pisos, y el Pasillo tiene 8 vecinos, para 6 lados. Con la Rada y la biblioteca tal como vienen: **29 pares** | Cambia el `@place` de las muertes al lugar donde mueres: §60 Pasillo de las Sombras, §61 Bodega, §62 Balcón, §63 Linterna. §77 pasa a Puerta del Faro. Funde los lugares de una sección: Cofre en Engranajes, Ember Habla en Linterna, Alijo en Cimientos, Armario en Habitaciones, Umbral en Raíces. Baja a **8 pares en v5.5 y 14 con todo integrado**. Lo que queda lo causa el algoritmo voraz del motor. A largo plazo: coordenadas fijas (`@hex q,r`) con el plano del §8 |
| 2 | **Grave** | §327→§76 deja zarpar sin barcaza sellada, y en el epílogo permitiría zarpar dos veces | §6 de este informe: entradas por §77/§79 y por el epílogo, y salidas con condición |
| 3 | **Grave** | Las cabeceras «§ NUEVO-x», las marcas `[NUEVA]` en los ids y las líneas `#` con «ve al N» crean secciones rotas y opciones fantasma | Limpiar antes de pegar. Ids 103/104 |
| 4 | Media | Se pesca en el Muelle sin caña (§56→57). Ya pasa con el rumor y se generaliza con la Rada | Añade «Si tienes Caña improvisada del marinero,» a §56→57 |
| 5 | Media | El desenlace de la barcaza no lo ve casi nadie (0,1 %). La cadena es: 3 monedas → 4 monedas → 14 pasos extra → elegir §76→§101→§77 | Ilmo (entrada §7) y la boca de la bodega (§42↔§71) |
| 6 | Media | La torre es un bucle de sentido único. La llave del cofre cuesta 11 pasos de vuelta | §12→25 «Si tienes Llave de latón» |
| 7 | Media | Las Escaleras de Tesa no pueden ser contiguas a la vez al Fogón/Astillero y a Acantilado/Cimientos (demostrado en el §8) | Sácalas de la Rada como paso Acantilado↔Cimientos: entradas en §4 y §10, salidas a 4 y 10. Quita 300/301↔302 |
| 8 | Media | Los premios de la Rada son solo prosa, y sus pistas `r_` no sirven para nada | `adv`/`avoid` (§5) |
| 9 | Media | Biblioteca después del jefe y antes del desenlace: aplaza el clímax | §6 |
| 10 | Leve | El bosque es de sentido único: Sendero→Bosque son 7 pasos | §3→§1 |
| 11 | Leve | El Fogón de Brena contradice §69 («dos fogones») | Quita `@station` en §300 |
| 12 | Leve | §300→§6 «Regresa a la base» no puede ser contiguo (en el plano, Base y Fogón quedan a 4 hex) | Cámbialo por «Vuelve a los restos del barco, ve al 7» |
| 13 | Leve | §24 dice «trepa por un conducto … hasta el pasillo», pero el Pasillo está un piso más abajo | «Baja por un conducto» |

---

## 8. Plano medido

### Exterior

Coordenadas hexagonales axiales (x = q, y = r). Los 6 vecinos de una casilla son (±1,0), (0,±1), (+1,−1) y (−1,+1). Para dibujarlo: px = √3·(x + y/2), py = 1,5·y. Es un plano topológico. Arriba a la derecha está barlovento (Rocas, Acantilado); abajo a la izquierda, sotavento (Rada, Muelle, Cala).

| Lugar | x | y | | Lugar | x | y |
|---|---|---|---|---|---|---|
| Rocas de la Orilla | 4 | 0 | | Mirador de Ceniza | 1 | 3 |
| Turbera de Sorba | 2 | 1 | | Puerta del Faro | 2 | 3 |
| Bosque Quemado | 3 | 1 | | Cimientos del Faro | 3 | 3 |
| Acantilado | 4 | 1 | | Restos del Barco | 1 | 4 |
| Choza de Sorba | 0 | 2 | | Muelle Roto | 2 | 4 |
| Sendero Oculto | 1 | 2 | | **Astillero de Ilmo** | 0 | 5 |
| Interior del Bosque | 2 | 2 | | **Garita del Sereno** | 1 | 5 |
| Base del Faro | 3 | 2 | | Cala de la Barcaza | 2 | 5 |
| **Escaleras de la Rada** | 4 | 2 | | **Fogón de Brena** | 0 | 6 |
| Refugio del Contrabandista | 0 | 3 | | Mar de Bruma | 1 | 6 |

```
y0                          ·     ·     ·     ·   [Rocas]
y1                        ·     ·  [Turb ][BosQ ][Acant]
y2                    [Choza][Send ][IntB ][Base ][EscR ]
y3                 [Refug][Mira ][Puert][Cimie]  ·
y4                     ·  [Resto][Muell]  ·     ·
y5                 [Astil][Garit][Cala ]  ·     ·
y6                    [Fogón][Mar  ]  ·     ·     ·
```

**Comprobado:**

- Los 18 enlaces exteriores de la v5.5 tienen distancia 1.
- En la Rada son contiguos ocho enlaces: 300↔301, 300↔303, 301↔303, 301↔7, 303↔56, 303→7, 302↔4 y 302↔10.
- **No pueden ser contiguos** (lo he comprobado con una búsqueda exhaustiva: con todo el exterior de la v5.5, como mucho caben 8 de los 12 enlaces de la Rada):
  - 300→6: distancia 4;
  - 300↔302: distancia 4;
  - 301↔302: distancia 4;
  - 301→56: distancia 2.

  Este último se puede quitar sin perder nada, porque se pasa por la Garita.

### Faro por niveles

Cuadrícula local por piso, con la torre centrada en (0,0). Las uniones verticales comparten (x,y) o pasan por la escalera.

| Nivel | Lugar | x | y | Une con |
|---|---|---|---|---|
| −3 | Biblioteca Bajo la Isla (321–327) | −1 | 1 | Umbral (↑). Túnel → Cala (exterior 2,5) |
| −2 | Umbral del Archivo (320) | −1 | 1 | Raíces (↑), Biblioteca (↓) |
| −1 | Sótano del Faro | 0 | −1 | Grieta de los Cimientos (exterior 3,3), Pasillo (↑) |
| −1 | Bajo las Raíces | −1 | 1 | Pasillo (↑, trampilla bajo las raíces) |
| −1 | Bodega Inundada | 1 | 0 | Engranajes (↑, trampilla), Rincón |
| −1 | Rincón de la Bodega | 2 | 0 | Bodega. Propuesta: boca a la Cala |
| 0 | Pasillo Interior | 0 | 0 | Sótano, Raíces, Habitaciones, Escalera de Caracol; Engranajes (↔, si se aplica el arreglo) |
| 0 | Habitaciones (+ Armario) | −1 | 0 | Pasillo |
| 0→1 | Escalera de Caracol | 0 | 1 | Pasillo (0), Pedestal (1) |
| ½ | Cámara del Mecanismo | 0 | 0 | Pedestal (↑, trampilla), Engranajes, Pasillo |
| ½ | Sala de Engranajes (+ Cofre) | 1 | 0 | Cámara, Bodega (↓), Escalera Alta (↑), Pasillo |
| 1 | Sala del Pedestal | 0 | 0 | Escalera de Caracol, Cámara (↓), Pasillo de las Sombras |
| 1 | Pasillo de las Sombras | 1 | 1 | Pedestal, Pasillo Lateral |
| 1 | Pasillo Lateral | 2 | 1 | Sombras; conducto ↓ al Pasillo |
| 2 | Escalera Alta | 1 | 0 | Engranajes (↓), Despensa, Balcón (↑) |
| 2 | Despensa del Guardián | 0 | 0 | Escalera Alta |
| 3 | Balcón de la Linterna | 1 | 0 | Escalera Alta (↓), Linterna (↑) |
| 4 | Linterna Apagada (+ Ember Habla) | 0 | 0 | Balcón. Salida final por §77 → Puerta → Cala |

Si el motor llega a admitir coordenadas fijas, basta con dibujar cada nivel como una capa aparte, conmutable, y el exterior como la capa 0. Así ningún enlace del libro deja de ser contiguo.
