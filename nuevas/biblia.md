# Biblia de «El último faro» (`books/cenizas.txt` + `rulesets/ashlands.json`)

Documento extraído únicamente de lo que está escrito en `books/cenizas.txt` (74 secciones: §1–§39 y §41–§75) y `rulesets/ashlands.json`. No se inventan secciones, pistas ni objetos.

---

## 1. Personajes

| Nombre | Dónde aparece (§) | Qué sabe | Qué quiere |
|---|---|---|---|
| **Protagonista (`{nombre}`)** | §1–§75 (creación en `ashlands.json`) | Es nativo de la isla (`v_nativo`, §1): conoce a Sorba, las raíces pálidas (§2, §3, §5) y el lodo negro o «pudrición» (§10). Reconoce la luz del faro según su vínculo con Orsa (`v_discipulo`, `v_hijo`, `v_deudor`, §1). | Llegar hasta la ventana alta del faro donde ha prendido una luz color brasa tras años apagado (§1) y decidir qué hacer con Ember y el faro (§35). |
| **Orsa Venn** | `@npc` en §51. Diario en §22. Mencionada/rastro en §1, §20, §23, §28, §34, §36–§39, §50, §58, §66, §75 | Sabe que no hay otra orilla visible desde la torre (Día 61, §22), que ató a Ember con su sangre por amor al faro y miedo a la oscuridad (Día 212 y 340, §22), que el pacto es una cadena (§22, §51) y que Hollin la cuidó cuarenta años creyendo que «cuidar es retener» (§51). | Que el protagonista suba a la linterna, hable con Ember y tome su propia decisión sin dejarse mandar ni por Ember ni por Hollin (§22, §51). Al entregar la `Llave de Orsa` y el hechizo `Llama del Faro`, busca apagarse en paz (§51). |
| **Ember** | En escena: §31, §32, §34, §35, §36–§38, §41. Mencionado: §22, §28, §29, §51 | Conoce el acertijo de su naturaleza («Una brasa», §32). Sabe que Orsa lo ató por amor, que lo entendió tarde y que se estaba muriendo (§34). Sabe cuál era la relación de Orsa con el protagonista (§34) y que la luz vista en §1 la encendió él mismo para llamarlo (§34). | Despertar con el `Aceite de ámbar` (§29, §31), poner a prueba a quien sube (§32), prestar su fuego contra Hollin si aciertas (§41) y que el protagonista decida frente a la lente (§34–§35). |
| **Hollin** | `@combat` en §33 y §41. En escena: §34, §35, §37, §39, §63. Rastro/mención: §12, §14, §22, §51, §58 | Sabe cómo mantener encendido el faro (§63) y que cuidó a Orsa durante cuarenta años después de que la antigua guarnición los dejara solos (§33, §41, §58). Siempre decía a Orsa que «no hay otra forma» (§22). | Impedir que el protagonista se apropie de Ember («Esa brasa no es tuya», §33, §41, §63) o, tras ser derrotado, pactar para seguir manteniendo el faro encendido «otra noche más de lo mismo, y ya no estar solo» (§39). |
| **Marinero herido** | `@npc` en §42, §43, §64. En escena: §44. Ecos: §25, §36, §37, §39 | Sabe que el `Carroñero de casco` (§27) era su compañero de guardia, perdido hace tres noches (§42), a quien pertenecía la caña de pescar (§43). Sabe dónde escondió un alijo bajo una piedra marcada en los Cimientos (§43, §64 → §45). | Algo caliente o cinco monedas para calmar la fiebre de sus venas y comer un día más (§42, §64), y que su compañero —o quien lleve su caña— «pesque en paz» (§43). |
| **Contrabandista** | `@npc` en §46, §47, §48, §49, §50. Rastro (linterna tapada): §2 | Vio a Orsa Venn bajar bajo las raíces del faro y no volver a subir (§50). Sabe que los peldaños de la escalera de caracol ceden por el centro y que hay que pegar el pie al muro (§50 → §13). Sabe que hay una barcaza varada en la cala pasado el muelle (§50 → §56/§71). | Comerciar en su cueva a cambio de monedas (§46–§50) sin hablar más de la cuenta por miedo a lo que vio (§50). |
| **Sorba (la raicera)** | `@npc` en §67, §68, §69, §70. Mencionada: §1, §2 | Reconoce al protagonista como nativo de la isla y lleva la cuenta de lo que fía en una tablilla con muescas (§1, §67, §68). Sabe que las raíces pálidas solo curan el veneno hervidas en fogón de turba (el suyo o el del contrabandista) y que no deben masticarse (§69). | Vender tisana de raíz, raíces pálidas y brea (sin preguntar si es «para madera que flota o madera que se hunde», §67–§70) y cobrar lo fiado. |
| **Sombra de Ceniza** | `@combat` en §21. Derrotada: §65. Muerte: §60 | — (Criatura esquelética envuelta en mantos de ceniza en el Pasillo de las Sombras). | Buscar la garganta del protagonista y robarle todo el calor del cuerpo (§21, §60). |
| **Carroñero de casco** | `@combat` en §27. Muerte: §61. Rastro/mención: §6, §42, §43 | Era el compañero de guardia del marinero herido, desaparecido tres noches atrás (§42). Lleva un cabo con nudo de marinero (§27). | Acechar entre los cascos hundidos de la Bodega Inundada (§27, §61). |
| **Mastín de ceniza** | `@combat` en §30. Muerte: §62 | — (Bestia con ojos como brasas y baba negra en el Balcón de la Linterna). | Cerrar el paso entre el balcón exterior y la sala de la linterna (§30, §62). |
| **Viajero muerto** | `@corpse` en §3; habla en §66 (`Voz de las cenizas`) | Susurra que la luz del faro volvió a encenderse la misma noche en que la farera dejó de subir, y que «bajo las raíces ya no pesa nada» (§66). | — (Cadáver junto a un tronco caído). |
| **Marinero ahogado** | `@corpse` en §7; habla en §73 (`Voz de las cenizas`). Mencionado: §27 | Recuerda que cosió dos o tres monedas en el forro de su chaqueta para que la mar no se las llevara (§73). Lleva el mismo nudo que el Carroñero (§27). | — (Cadáver entre las tablas rotas del barco encallado). |
| **Esqueleto del guardián** | `@corpse` en §24 | Dejó (o murió junto a) la inscripción tallada a golpes en la piedra: «No mires hacia abajo cuando el faro parpadee» (§24). | — (Esqueleto con daga oxidada y bolsita en el Pasillo Lateral). |

---

## 2. Lugares (`@place`)

| Nombre (`@place`) | Secciones (§) | Terreno (`@terrain`) | Conexiones (Entradas → Salidas) |
|---|---|---|---|
| **Bosque Quemado** | §1 | *(bosque por nombre)* | **Entra de:** inicio, §4.<br>**Sale a:** §4 (`Acantilado`), §3 (`Interior del Bosque`). |
| **Sendero Oculto** | §2 | *(camino por nombre)* | **Entra de:** §3, §46, §67.<br>**Sale a:** §67 (`Choza de Sorba`), §46 (`Refugio del Contrabandista`), §5 (`Mirador de Ceniza`), §3 (`Interior del Bosque`). |
| **Interior del Bosque** | §3, §66 | `interior` (en §66) / *(bosque en §3)* | **Entra de:** §1, §2, §5, §66.<br>**Sale a:** §66 (`Interior del Bosque`, con `Voz de las cenizas`), §5 (`Mirador de Ceniza`), §2 (`Sendero Oculto`). *(Sin salida directa a §1)*. |
| **Acantilado** | §4 | *(costa por nombre)* | **Entra de:** §1, §6, §52, §54, §55.<br>**Sale a:** §52 (`Rocas de la Orilla`, con `Caña improvisada del marinero`), §6 (`Base del Faro`), §1 (`Bosque Quemado`). |
| **Mirador de Ceniza** | §5 | *(montana por nombre)* | **Entra de:** §2, §3, §7.<br>**Sale a:** §7 (`Restos del Barco`), §3 (`Interior del Bosque`). *(Sin salida directa a §2)*. |
| **Base del Faro** | §6 | *(faro por nombre)* | **Entra de:** §4, §9.<br>**Sale a:** §4 (`Acantilado`), §8 (`Puerta del Faro`). |
| **Restos del Barco** | §7, §73 | *(costa por nombre)* | **Entra de:** §5, §8, §56, §58, §59, §73.<br>**Sale a:** §73 (`Restos del Barco`, con `Voz de las cenizas`), §56 (`Muelle Roto`, con `Caña improvisada del marinero`), §8 (`Puerta del Faro`), §5 (`Mirador de Ceniza`). |
| **Puerta del Faro** | §8, §9 | *(faro por nombre)* | **Entra de:** §6 (a §8), §7 (a §8), §8 (a §9), §10 (a §9).<br>**Sale a:** desde §8 → §9 (`Puerta del Faro`), §10 (`Cimientos del Faro`), §7 (`Restos del Barco`); desde §9 → §6 (`Base del Faro`), §10 (`Cimientos del Faro`). |
| **Cimientos del Faro** | §10, §74 | *(interior por nombre)* | **Entra de:** §8, §9, §11, §45, §74, §75.<br>**Sale a:** §74 (`Cimientos del Faro`, con `Voz de las cenizas`), §45 (`Alijo del Náufrago`, con pista `tesoro`), §11 (`Sótano del Faro`), §9 (`Puerta del Faro`). |
| **Sótano del Faro** | §11, §75 | *(interior por nombre)* | **Entra de:** §10, §12.<br>**Sale a:** §75 (`Sótano del Faro`, con `Voz de las cenizas`), §12 (`Pasillo Interior`), §10 (`Cimientos del Faro`). |
| **Pasillo Interior** | §12 | *(interior por nombre)* | **Entra de:** §11, §13, §14, §16, §19, §23, §24, §25, §51, §75.<br>**Sale a:** §51 (`Bajo las Raíces`, con `diario_orsa` o `rumor_contrabandista`), §11 (`Sótano del Faro`), §13 (`Escalera de Caracol`), §14 (`Habitaciones del Guardián`). |
| **Escalera de Caracol** | §13 | *(interior por nombre)* | **Entra de:** §12, §15.<br>**Sale a:** §15 (`Sala del Pedestal`), §12 (`Pasillo Interior`). |
| **Habitaciones del Guardián** | §14 | *(interior por nombre)* | **Entra de:** §12.<br>**Sale a:** §12 (`Pasillo Interior`), §16 (`Armario del Guardián`). |
| **Armario del Guardián** | §16, §18, §19 | *(interior por nombre)* | **Entra de:** §14 (a §16).<br>**Sale a:** desde §16 → §12 (`Pasillo Interior`), §18 (`Armario del Guardián`); desde §18 → §19; desde §19 → §12 (`Pasillo Interior`). *(No vuelve a §14)*. |
| **Sala del Pedestal** | §15, §17, §65 | `faro` (en §65) / *(interior en §15, §17)* | **Entra de:** §13 (a §15), §21 `win=65` (a §65).<br>**Sale a:** desde §15 → §17 (`@test`), §20 (`Cámara del Mecanismo`, con pista `medallon`), §13 (`Escalera de Caracol`); desde §17 → `win=20` (`Cámara del Mecanismo`), `lose=21` (`Pasillo de las Sombras`); desde §65 → §20 (`Cámara del Mecanismo`). |
| **Pasillo de las Sombras** | §21 | *(interior por nombre)* | **Entra de:** §17 (`lose=21`), §24.<br>**Sale a:** `win=65` (`Sala del Pedestal`), `lose=60` (`Oscuridad del Faro`), `flee=24` (`Pasillo Lateral`). |
| **Pasillo Lateral** | §24 | *(interior por nombre)* | **Entra de:** §21 (`flee=24`).<br>**Sale a:** §12 (`Pasillo Interior`), §21 (`Pasillo de las Sombras`). |
| **Cámara del Mecanismo** | §20, §22, §23 | *(interior por nombre)* | **Entra de:** §15, §17 (`win=20`), §65.<br>**Sale a:** desde §20 → §22, §23; desde §22 → §23; desde §23 → §25 (`Sala de Engranajes`), §12 (`Pasillo Interior`). *(No vuelve a §15)*. |
| **Sala de Engranajes** | §25 | `interior` | **Entra de:** §23, §26, §27 (`flee=25`), §28, §29, §42, §43, §44, §64.<br>**Sale a:** §26 (`Cofre del Guardián`, con `Llave de latón`), §27 (`Bodega Inundada`, si no tienes `q_marinero_fail`), §28 (`Escalera Alta`), §12 (`Pasillo Interior`). *(No vuelve a §23)*. |
| **Cofre del Guardián** | §26 | `interior` | **Entra de:** §25.<br>**Sale a:** §25 (`Sala de Engranajes`). |
| **Bodega Inundada** | §27 | `interior` | **Entra de:** §25.<br>**Sale a:** `win=42` (`Rincón de la Bodega`), `lose=61` (`Oscuridad del Faro`), `flee=25` (`Sala de Engranajes`). |
| **Rincón de la Bodega** | §42, §43, §44, §64 | `interior` | **Entra de:** §27 (`win=42`).<br>**Sale a:** desde §42 → §43 (con `Poción de calor`), §64 (`{pay:5}` si no `q_marinero_ok`), §44 (si no `q_marinero_ok`), §25 (`Sala de Engranajes`); desde §43, §44 y §64 → §25 (`Sala de Engranajes`). |
| **Escalera Alta** | §28 | `interior` | **Entra de:** §25, §29, §30 (`flee=28`), §31 (si no tienes `Aceite de ámbar`).<br>**Sale a:** §29 (`Despensa del Guardián`), §30 (`Balcón de la Linterna`), §25 (`Sala de Engranajes`). |
| **Despensa del Guardián** | §29 | `interior` (`@safe`) | **Entra de:** §28.<br>**Sale a:** §25 (`Sala de Engranajes`), §28 (`Escalera Alta`). |
| **Balcón de la Linterna** | §30 | `faro` | **Entra de:** §28.<br>**Sale a:** `win=31` (`Linterna Apagada`), `lose=62` (`Oscuridad del Faro`), `flee=28` (`Escalera Alta`). |
| **Linterna Apagada** | §31, §33, §34, §35, §36–§39, §41 | `faro` | **Entra de:** §30 (`win=31`), §32 (a §33 o §41).<br>**Sale a:** desde §31 → §32 (`Ember Habla`, con `Aceite de ámbar`) o §28 (`Escalera Alta`, sin `Aceite de ámbar`); desde §33 y §41 → `win=34`, `lose=63` (`Oscuridad del Faro`); desde §34 → §35; desde §35 → §36, §37 (con `Llave de Orsa`), §38, §39; §36–§39 son `@end win`. |
| **Ember Habla** | §32 | `faro` | **Entra de:** §31.<br>**Sale a:** §41 (`Linterna Apagada`, respuesta «Una brasa»), §33 (`Linterna Apagada`, respuestas «La luz» o «El calor»). |
| **Oscuridad del Faro** | §60, §61, §62, §63 | `interior` | **Entra de:** §21 (`lose=60`), §27 (`lose=61`), §30 (`lose=62`), §33/§41 (`lose=63`).<br>**Sale a:** ninguna (`@end dead`). |
| **Alijo del Náufrago** | §45 | `interior` | **Entra de:** §10 (con pista `tesoro`).<br>**Sale a:** §10 (`Cimientos del Faro`). |
| **Refugio del Contrabandista** | §46, §47, §48, §49, §50 | `cueva` (`@safe`, `@station fuego` en §46) | **Entra de:** §2 (a §46).<br>**Sale a:** desde §46 → §47 (`{pay:5}`), §48 (`{pay:8}`), §49 (`{pay:2}`), §50 (`{pay:3}`), §2 (`Sendero Oculto`); desde §47–§50 → §46. |
| **Bajo las Raíces** | §51 | `interior` | **Entra de:** §12 (con `diario_orsa` o `rumor_contrabandista`).<br>**Sale a:** §12 (`Pasillo Interior`). |
| **Rocas de la Orilla** | §52, §53, §54, §55 | `costa` | **Entra de:** §4 (con `Caña improvisada del marinero`).<br>**Sale a:** desde §52 → §53 (si no `pesca_rocas`), §4 (`Acantilado`); desde §53 → `win=54`, `lose=55`; desde §54 y §55 → §4 (`Acantilado`). |
| **Muelle Roto** | §56, §57, §58, §59 | `costa` | **Entra de:** §7 (con `Caña improvisada del marinero`), §71, §72.<br>**Sale a:** desde §56 → §57 (si no `pesca_muelle`), §71 (`Cala de la Barcaza`, con `q_barcaza`), §7 (`Restos del Barco`); desde §57 → `win=58`, `lose=59`; desde §58 y §59 → §7 (`Restos del Barco`). |
| **Choza de Sorba** | §67, §68, §69, §70 | `pueblo` (`@safe`, `@station fuego` en §67) | **Entra de:** §2 (a §67).<br>**Sale a:** desde §67 → §68 (`{pay:4}`), §69 (`{pay:3}`), §70 (`{pay:4}`), §2 (`Sendero Oculto`); desde §68–§70 → §67. |
| **Cala de la Barcaza** | §71, §72 | `costa` | **Entra de:** §56 (con pista `q_barcaza`).<br>**Sale a:** desde §71 → §72 (con `Brea`), §56 (`Muelle Roto`); desde §72 → §56 (`Muelle Roto`). |

---

## 3. Objetos (`@item` y `startItems` / `skills`)

| Nombre | Tipo | Dónde se consigue | Para qué sirve |
|---|---|---|---|
| **Espada larga** / **Hacha de mano** / **Lanza corta** / **Arco de caza** / **Maza de hierro** / **Daga curva** | `weapon` | Creación de personaje (`rulesets/ashlands.json`) | Arma inicial equipada según la habilidad elegida (daño 2 a 4, afinidad +2 si coincide con tu habilidad, −2 si no). |
| **Provisión** | `food` | Inventario inicial (`rulesets/ashlands.json`; llamada «pan duro» en §1) | Cura 4 de vida al usarla desde la mochila (`food.heal = 4`). |
| **Linterna** | `special` | Inventario inicial (`rulesets/ashlands.json`; mencionada en §1) | Descripción: «Ilumina los lugares oscuros». Uso narrativo (sin opción condicionada en `books/cenizas.txt`). |
| **Tisana de raíz** | `potion` (`veneno \| 2`) | 1 en inventario inicial (`ashlands.json`); compra en §68 (`{pay:4}`, `@repeat`); receta en `@station fuego` (§46 y §67) | Cura el estado envenenado (`poison`) y recupera 2 de vida. Se fabrica con 2 `Raíz pálida` en una estación de fuego. |
| **Raíz pálida** | `material` | §2 (×1), §3 (×2), §5 (×1), y compra en §69 (×2 por `{pay:3}`, `@repeat`) | Ingrediente de receta (`need: "raiz"`, `n: 2`): en un lugar con `@station fuego` (§46 o §67) permite preparar 1 `Tisana de raíz`. |
| **Capote de marinero** | `armor` (`def=1`) | §6 (`Base del Faro`) | Otorga +1 de Defensa (no se apila con otras armaduras; el motor usa el máximo). |
| **Medallón de latón** | `special` | §7 (`Restos del Barco`, junto con `@clue medallon`) | Descripción: «Una llama extinguida grabada». La pista asociada `medallon` abre el pedestal en §15 → §20 sin tirada y da ventaja (`adv=medallon`) en el combate de §27. |
| **Llave de latón** | `key` | §18 (`Armario del Guardián`) | Abre el cofre de la `Sala de Engranajes` en §25 (`Si tienes Llave de latón, abre el cofre, ve al 26.`). |
| **Poción de calor** | `food` | §26 (`Cofre del Guardián`) y §47 (`Refugio del Contrabandista`, `{pay:5}`) | Puede consumirse como comida (+4 de vida) o entregarse al `Marinero herido` en §42 → §43 (`@take Poción de calor`) para salvarlo. |
| **Aceite de ámbar** | `special` | §29 (`Despensa del Guardián`) | Requisito en §31 (`Si tienes Aceite de ámbar, vierte el aceite, ve al 32.`) para despertar a Ember y avanzar al clímax. |
| **Mapa del tesoro** | `special` | §43 y §64 (`Rincón de la Bodega`, al ayudar al marinero) | Descripción: «Marca una piedra suelta en los Cimientos del faro». Es decorativo; la opción en §10 → §45 comprueba la pista `tesoro` (que se entrega en las mismas §43 y §64). |
| **Caña improvisada del marinero** | `special` | §43 y §64 (`Rincón de la Bodega`, al ayudar al marinero) | Desbloquea bajar a `Rocas de la Orilla` en §4 (`ve al 52`) y caminar al `Muelle Roto` en §7 (`ve al 56`). |
| **Arpón del náufrago** | `weapon` (`lanza \| 4`) | §45 (`Alijo del Náufrago`) | Arma equipable de tipo `lanza` con daño base 4. |
| **Capa gruesa de ceniza** | `armor` (`def=1`) | §48 (`Refugio del Contrabandista`, `{pay:8}`) | Otorga +1 de Defensa (equivalente en valor al `Capote de marinero` de §6, ya que las armaduras no se suman). |
| **Cecina** | `food` | §49 (`Refugio del Contrabandista`, `{pay:2}`) | Cura 4 de vida al consumirse desde la mochila. |
| **Llave de Orsa** | `key` | §51 (`Bajo las Raíces`) | Requisito en §35 (`Si tienes Llave de Orsa, suelta a Ember con la llave, ve al 37.`) para alcanzar el final liberador (§37). |
| **Pescado fresco** | `food` | §54 (`Rocas de la Orilla`, pesca exitosa) y §58 (`Muelle Roto`, pesca exitosa) | Cura 4 de vida al consumirse desde la mochila. |
| **Brea** | `special` | §70 (`Choza de Sorba`, `{pay:4}`) | Requisito en §71 (`Si tienes Brea, sella la juntura de proa, ve al 72.`), donde se consume (`@take Brea`) y completa la misión `q_barcaza_ok`. |

---

## 4. Pistas (`@clue` y vínculos del motor)

| ID de pista | Dónde se da | Dónde se usa |
|---|---|---|
| `v_nativo` | §1 (`@clue`) | Bloques de texto `{si:v_nativo\|...}` en §2, §3, §5 y §10; ventaja de combate `adv=v_nativo` contra la `Sombra de Ceniza` en §21. |
| `v_discipulo` | Creación de personaje (`bonds` en `ashlands.json`) | Bloques de texto `{si:v_discipulo\|...}` en §1, §34, §37, §38 y §51. |
| `v_hijo` | Creación de personaje (`bonds` en `ashlands.json`) | Bloques de texto `{si:v_hijo\|...}` en §1, §34, §36, §37, §38 y §51. |
| `v_deudor` | Creación de personaje (`bonds` en `ashlands.json`) | Bloques de texto `{si:v_deudor\|...}` en §1, §34, §38, §39 y §51. |
| `medallon` | §7 (`@clue`) | Opción en §15 (`Si sabes la pista medallon, encaja el medallón en el hueco del pedestal, ve al 20.`); texto `{si:medallon\|...}` y `{no:medallon\|...}` en §27; ventaja de combate `adv=medallon` contra el `Carroñero de casco` en §27. |
| `diario_orsa` | §22 (`@clue`) | Opción en §12 (`Si sabes la pista diario_orsa, busca la trampilla bajo las raíces, ve al 51.`). |
| `m_pacto` | §22 (`@clue`) | Bloque de texto `{si:m_pacto\|...}` en el final §39, y contador de misterios del Diario. |
| `q_aceite` | §28 (`@clue`) | Solo registro de misión en el Diario (el requisito en §31 comprueba el objeto `Aceite de ámbar`). |
| `q_aceite_ok` | §29 (`@clue`) | Solo registro de misión cumplida en el Diario. |
| `m_hollin` | §33 y §41 (`@clue`) | Solo registro de misterio en el Diario. |
| `orsa_pacto` | §34 (`@clue`) | Solo registro de pista en el Diario. |
| `m_tripulacion` | §42 (`@clue`) | Solo registro de misterio en el Diario. |
| `q_marinero` | §42 (`@clue`) | Solo registro de misión en el Diario. |
| `tesoro` | §43 y §64 (`@clue`) | Opción en §10 (`Si sabes la pista tesoro, busca la piedra marcada, ve al 45.`). |
| `r_compasion` | §43 y §64 (`@clue`) | Bloques de texto `{si:r_compasion\|...}` en los finales §36 y §37. |
| `q_marinero_ok` | §43 y §64 (`@clue`) | Condición negativa en dos opciones de §42 (`Si no sabes la pista q_marinero_ok` para ir a §64 o §44). |
| `r_codicia` | §44 (`@clue`) | Bloques de texto `{si:r_codicia\|...}` en §25 y en los finales §36, §37 y §39. |
| `marinero_muerto` | §44 (`@clue`) | Solo registro en el Diario (no se invoca en opciones ni en `{si:...}`). |
| `q_marinero_fail` | §44 (`@clue`) | Condición negativa en §25 (`Si no sabes la pista q_marinero_fail, baja a la bodega por la trampilla, ve al 27.`). |
| `rumor_contrabandista` | §50 (`@clue`) | Opción en §12 (`Si sabes la pista rumor_contrabandista, recuerda su rumor y busca bajo las raíces, ve al 51.`) y evasión automática del peligro (`avoid=rumor_contrabandista`) en la `Escalera de Caracol` (§13). |
| `q_barcaza` | §50 (`@clue`) | Opción en §56 (`Si sabes la pista q_barcaza, sigue la orilla hasta la cala, ve al 71.`). |
| `orsa_viva` | §51 (`@clue`) | Bloques `{si:orsa_viva\|...}` y `{no:orsa_viva\|...}` en §34 (diálogo de Ember). |
| `orsa_consejo` | §51 (`@clue`) | Solo registro de pista en el Diario. |
| `m_orsa` | §51 (`@clue`) | Solo registro de misterio en el Diario. |
| `r_fuego` | §51 (`@clue`) | Ventaja de combate `adv=r_fuego` contra el `Mastín de ceniza` en §30 y bloque `{si:r_fuego\|...}` en el final §38. |
| `pesca_rocas` | §54 y §55 (`@clue`) | Condición negativa en §52 (`Si no sabes la pista pesca_rocas, lanza la caña, ve al 53.`) para limitar la pesca a un intento. |
| `pesca_muelle` | §58 y §59 (`@clue`) | Condición negativa en §56 (`Si no sabes la pista pesca_muelle, lanza la caña, ve al 57.`) para limitar la pesca a un intento. |
| `m_guarnicion` | §58 (`@clue`) | Solo registro de misterio en el Diario. |
| `m_viajero` | §66 (`@clue`) | Solo registro de misterio en el Diario. |
| `q_barcaza_ok` | §72 (`@clue`) | Bloques de texto `{si:q_barcaza_ok\|...}` en los cuatro finales (§36, §37, §38 y §39). |
| `v_marinero_voz` | §73 (`@clue`) | Solo registro en el Diario. |
| `v_lodo_voz` | §74 (`@clue`) | Solo registro en el Diario. |
| `v_goteo_voz` | §75 (`@clue`) | Solo registro en el Diario. |

---

## 5. Cronología de la historia (ordenada según el texto)

1. **Hace cuarenta años — El pacto y la marcha de la guarnición:**
   - Orsa Venn ata a Ember al faro mediante un pacto de sangre, por amor al faro y por miedo a quedarse sola con la oscuridad (§22, §34, §51).
   - Al sellarse el pacto, la antigua guarnición abandona el faro y arroja o pierde en el agua una botella con el mensaje: *«La guarnición abandona el faro. Orsa ha sellado el pacto. Dejamos a Hollin con ella. Que Dios la ayude»* (§58).
   - Hollin se queda cuidando de Orsa durante cuarenta años (§33, §41, §51).
2. **Durante los años del pacto — El diario de Orsa Venn:**
   - En algún momento antes de retirarse, Orsa enseña a leer el fuego a su discípulo, deja una señal para su hijo/a o salva la vida a su deudor/a (`ashlands.json`, §1, §34, §51).
   - **Día 61 (§22):** Ningún barco llega; Orsa cuenta las olas hasta el horizonte y anota que *«no hay otra orilla»*.
   - **Día 212 (§22):** Ember deja de hablar; cada noche Orsa renueva el pacto con su sangre y cada noche tarda más en despertar.
   - **Día 340 (§22):** Orsa comprende que ató a Ember *«como se ata a un perro»*; Hollin insiste en que *«no hay otra forma»*.
3. **Años previos al inicio — La bajada de Orsa y el apagón del faro:**
   - **Último día del diario (§22):** Orsa, muriéndose (`m_pacto`), decide bajar a las raíces para que si el pacto muere con ella la luz se apague y Ember quede libre, dejando la llave para quien deba decidir.
   - El contrabandista ve a Orsa bajar bajo las raíces del faro y no volver a subir (§50). Las paredes del sótano recuerdan sus pasos con una lámpara mientras tarareaba para no oír el agua (§75).
   - La noche en que Orsa deja de subir, según el viajero muerto, la luz vuelve a encenderse (§66), aunque el faro pasa años considerado apagado (§1) mientras Hollin camina cada noche por el pasillo interior barriendo una línea recta en la ceniza y apoyando su mano de hollín en las paredes (§12, §14).
4. **Hace una luna:**
   - Sorba la raicera le fía al protagonista un frasquito de `Tisana de raíz` y apunta la deuda en su tablilla (§1, §67).
5. **Hace tres noches — El naufragio / la bodega:**
   - El compañero de guardia del marinero herido se pierde en la bodega inundada y se convierte en (o es) el `Carroñero de casco` (§27, §42). Durante tres noches el marinero herido teme la luz en la cala (§37, §42).
6. **Esta noche — El presente del libro (§1 a §75):**
   - El protagonista camina hambriento por el `Bosque Quemado` y ve encenderse en la ventana más alta una luz color brasa: es Ember llamándolo (§1, §34).
   - Explora la costa, el bosque, la choza de Sorba (§67), el refugio del contrabandista (§46) y entra al faro por los cimientos (§10–§11).
   - En el interior puede hallar el diario de Orsa (§22), ayudar o robar al marinero herido en la bodega (§42–§44, §64), pescar y sellar la barcaza en la cala (§52–§59, §71–§72), y bajar bajo las raíces donde Orsa Venn le entrega la `Llave de Orsa`, le transmite su brasa (`Llama del Faro`) y muere en paz mientras sus cadenas se deshacen en ceniza (§51).
   - Recoge el `Aceite de ámbar` en la despensa (§29), vence al `Mastín de ceniza` en el balcón (§30) y despierta a Ember en la `Linterna Apagada` (§31–§32).
   - Se enfrenta a Hollin y lo derrota (§33 o §41 → §34).
   - Ember revela la verdad (§34) y el protagonista toma una de las cuatro decisiones en §35: renovar el pacto (§36), soltar a Ember con la llave (§37), convertirse en el nuevo farero (§38) o pactar con Hollin (§39).

---

## Contradicciones detectadas en el texto (con secciones)

1. **Dónde está lo encerrado y qué hace la luz (§22 vs §31/§35/§51):**
   - La pista `@clue diario_orsa` en **§ 22** afirma: *«El diario de Orsa revela que el faro no emite luz para guiar, sino para mantener a algo encerrado en la base»*.
   - Sin embargo, el texto del propio diario en **§ 22** dice lo contrario sobre el estado de la luz (*«Si el pacto muere conmigo, la luz se apaga y Ember queda libre»*), Ember está encerrado arriba del todo en la lente (**§ 31, § 35, § 37**), y quien está encadenada en la base (**§ 51**, `Bajo las Raíces`) es la propia Orsa Venn.
2. **Dónde dejó Orsa su llave (§22 vs §51):**
   - En la última entrada de su diario (**§ 22**), Orsa escribe antes de bajar: *«Dejo la llave donde la encontrará quien deba decidir»* (como si la hubiera escondido en el faro antes de bajar).
   - En **§ 51**, en cambio, Orsa tiene la `Llave de Orsa` consigo bajo las raíces y te la entrega en mano antes de morir.
3. **Cuándo se apagó o se encendió la luz del faro (§1 vs §37 vs §66):**
   - **§ 1** dice que el faro *«Lleva años apagado»* y que la luz color brasa prende en ese mismo instante frente a ti.
   - **§ 66** (el viajero muerto) dice que *«La luz volvió… la noche en que la farera dejó de subir»*.
   - **§ 37** dice que, cuando apagas el faro al liberar a Ember, el marinero de la bodega *«ve apagarse la luz y, por primera vez en tres noches, no tiene miedo»*, dando a entender que el faro llevaba al menos tres noches encendido.
4. **Cómo y dónde llegó el marinero herido (§27/§42/§43 vs §8/§10 vs §37):**
   - La puerta principal del faro está bloqueada por dentro (**§ 8, § 9**) y tú entras arrastrándote por una grieta estrecha en los cimientos (**§ 10**), pero en la bodega interior (**§ 42**) hay un marinero con la pierna destrozada cuyo compañero se perdió allí hace tres noches (**§ 42**), que además escondió un arpón bajo una piedra de los Cimientos (**§ 43, § 45**).
   - En el final **§ 37** (`{si:r_compasion|...}`), ese mismo marinero herido aparece ya fuera del faro (*«En la cala, el marinero de la bodega ve apagarse la luz»*) sin que en **§ 43** o **§ 64** pudiera caminar.
5. **Dos armaduras que no se suman y mismo valor con distinto precio (§6 vs §48):**
   - En **§ 6** recoges gratis el `Capote de marinero` (`@item armor Capote de marinero | 1`). En **§ 48** el contrabandista vende por 8 monedas la `Capa gruesa de ceniza` (`@item armor Capa gruesa de ceniza | 1`) diciendo *«Aguanta golpes»*, pero en las reglas (`ashlands.json` / motor) ambas dan Defensa 1 y no se acumulan, por lo que comprarla tras pasar por **§ 6** no tiene efecto mecánico.
6. **Doble entrega de recompensa del marinero (§42 → §64 y luego §42 → §43):**
   - En **§ 42**, si ayudas al marinero pagando 5 monedas (**§ 64**), obtienes `q_marinero_ok`, la `Caña improvisada del marinero` y el `Mapa del tesoro`. Como la opción 1 de **§ 42** (`Si tienes Poción de calor, dásela, ve al 43.`) solo comprueba el objeto y no `q_marinero_ok`, al volver a bajar desde **§ 25** con una `Poción de calor` el marinero vuelve a pedir ayuda y entrega por segunda vez la caña, el mapa y +5 de oro en **§ 43**.
