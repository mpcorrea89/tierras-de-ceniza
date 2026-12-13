# Resumen de Entrega para Claude (`P13 completado`)

Documento de relevo técnico y narrativo para que Claude valide con el parser (`tools/metalibro_parse.py` / `tools/build.py`), calibre con simulación e integre en `books/cenizas.txt` y `rulesets/ashlands.json` cuando el usuario lo autorice.
**Nota:** No se ha editado `books/cenizas.txt` ni `rulesets/ashlands.json`.

---

## 1. Archivos creados en `nuevas/` (12 archivos)

| Archivo | Tarea / Código | Contenido |
|---|---|---|
| `nuevas/informe_enlaces.md` | Análisis de enlaces | Auditoría de `books/cenizas.txt`: `@place` con una sola salida o sin retorno, destinos inexistentes (0) y pistas `@clue` huérfanas. |
| `nuevas/biblia.md` | Biblia canónica | Tablas completas de personajes, lugares, objetos, pistas, cronología y contradicciones de `books/cenizas.txt` y `rulesets/ashlands.json`. |
| `nuevas/continuidad.md` | Continuidad | 10 contradicciones de hechos/lugares/objetos, 12 frases/imágenes repetidas y 10 hilos abiertos con cita de secciones. |
| `nuevas/epitafios.txt` | Finales y muertes | 8 párrafos de cierre de 80–120 palabras (`SOLO AGREGAR`) para los 4 finales (`§36`–`§39`) y las 4 muertes (`§60`–`§63`), clasificados por tono. |
| `nuevas/barcaza_propuestas.md` | Cierre de barcaza | 3 propuestas escalonadas para cerrar `§56`/`§71`/`§72`: **A)** final corto (`§76 [NUEVO]`), **B)** cruce de 3 secciones (`§76`–`§78 [NUEVO]`), **C)** puente al Libro 2 (`§76`–`§80 [NUEVO]`). *(Su borrador preliminar está en `nuevas/cierre_barcaza.txt`).* |
| `nuevas/misterio.txt` | Misterio (3 versiones) | 3 secciones nuevas (`§ NUEVO-A`, `§ NUEVO-B`, `§ NUEVO-C`) sobre la misma noche con contradicción clave y juego limpio. *(Su borrador preliminar numerado `§80`–`§83` está en `nuevas/misterio_tres_versiones.txt`).* |
| `nuevas/rada.txt` | **P7 completado** | 4 secciones nuevas (`§ 300` a `§ 303`) para los 4 personajes de La Rada: Brena la fogonera, Ilmo el calafate, Tesa la niña y El Sereno. |
| `nuevas/esquema_biblioteca.txt` | **P8 (esquema)** | Esquema estructural de 6 secciones (`§ 84` a `§ 89`) para la Biblioteca bajo la isla (pendiente de aprobación para redactar P9). |
| `nuevas/hechizos_reglas.json` | **P10 completado** | Propuesta de 12 hechizos nuevos (6 de `sangre` y 6 `arcanos` con reserva de `Chispa`) para calibración por simulación. |
| `nuevas/prompts_arte.md` | **P11 completado** | Prompts de imagen en grabado B/N (con acento puntual de brasa donde aplica) y nombres de archivo sugeridos para todos los lugares nuevos. |
| `nuevas/entrega_para_claude.md` | **P13 completado** | Este documento de síntesis y control de integración. |

---

## 2. Cuántas secciones nuevas hay

En total hay **entre 8 y 12 secciones nuevas ya redactadas en formato MetaLibro** (según qué propuesta de la barcaza se elija: A=1, B=3 o C=5), más **6 secciones en esquema** para la Biblioteca:

1. **La Rada (`nuevas/rada.txt`) — 4 secciones redactadas:**
   - `§ 300` (`@place Fogón de Brena`)
   - `§ 301` (`@place Astillero de Ilmo`)
   - `§ 302` (`@place Escaleras de la Rada`)
   - `§ 303` (`@place Garita del Sereno`)
2. **El Misterio de la misma noche (`nuevas/misterio.txt`) — 3 secciones redactadas:**
   - `§ NUEVO-A` (`@place Habitaciones del Guardián` — parte de guardia de Hollin; falta asignarle número definitivo al integrar, p. ej. `§ 81`).
   - `§ NUEVO-B` (`@place Refugio del Contrabandista` — testimonio de las dos linternas; p. ej. `§ 82`).
   - `§ NUEVO-C` (`@place Cámara del Mecanismo` — mitad arrancada de la última página del diario de Orsa; p. ej. `§ 83`).
3. **Cierre de la barcaza (`nuevas/barcaza_propuestas.md`) — 1, 3 o 5 secciones redactadas (mutuamente excluyentes según elija el usuario):**
   - **Opción A:** 1 sección (`§ 76 [NUEVO]`).
   - **Opción B:** 3 secciones (`§ 76 [NUEVO]` a `§ 78 [NUEVO]`).
   - **Opción C:** 5 secciones (`§ 76 [NUEVO]` a `§ 80 [NUEVO]`).
4. **Biblioteca bajo la isla (`nuevas/esquema_biblioteca.txt`) — 6 secciones en esquema (pendientes de prosa P9):**
   - `§ 84` a `§ 89` (`Umbral del Archivo` y `Biblioteca Bajo la Isla`).
5. **Epitafios (`nuevas/epitafios.txt`) — 0 secciones nuevas:**
   - Son 8 párrafos de cierre para añadir al final de las secciones existentes `§36`–`§39` y `§60`–`§63`.

---

## 3. Pistas (`@clue`) y Objetos (`@item`) NUEVOS introducidos

### 3.1. Pistas NUEVAS (`@clue`)

| ID de pista `[NUEVO]` | Archivo y sección donde se da | Dónde se usa / Efecto propuesto |
|---|---|---|
| `m_parte_hollin` | `nuevas/misterio.txt` (`§ NUEVO-A`) | Texto reactivo `{si:m_parte_hollin\|...}` al confrontar a Hollin en `§ 33` / `§ 41`. |
| `m_testigo_cala` | `nuevas/misterio.txt` (`§ NUEVO-B`) | Texto reactivo `{si:m_testigo_cala\|...}` al confrontar a Hollin en `§ 33` / `§ 41`. |
| `m_hoja_arrancada` | `nuevas/misterio.txt` (`§ NUEVO-C`) | Texto reactivo `{si:m_hoja_arrancada\|...}` y ventaja de combate propuesta `adv=m_hoja_arrancada` contra Hollin en `§ 33` / `§ 41`. |
| `r_rumor_brena` | `nuevas/rada.txt` (`§ 300`) | Pista de recurso/aviso sobre el lodo de los cimientos (`§ 10`) y la ronda nocturna del pasillo (`§ 12`). |
| `m_secreto_brena` | `nuevas/rada.txt` (`§ 300`, declarada en cabecera) | Registro del secreto de Brena al mostrarle `m_guarnicion` (`§ 58`). |
| `m_secreto_ilmo` | `nuevas/rada.txt` (`§ 301`, declarada en cabecera) | Registro del secreto de Ilmo al saber `m_tripulacion` (`§ 42`). *(Además, `§ 301` otorga la pista existente `q_barcaza`).* |
| `r_guia_tesa` | `nuevas/rada.txt` (`§ 302`) | Pista de guía hacia los cimientos (`§ 10`); puede usarse como `avoid=r_guia_tesa` alternativo en el `@hazard` de `§ 4` o `§ 13`. |
| `m_secreto_tesa` | `nuevas/rada.txt` (`§ 302`, declarada en cabecera) | Registro del secreto de Tesa al saber `diario_orsa` (`§ 22`). |
| `r_parada_sereno` | `nuevas/rada.txt` (`§ 303`) | Enseñanza de parada defensiva; propuesta como `adv=r_parada_sereno` o reducción del primer golpe en combate (`§ 27` / `§ 30`). |
| `m_secreto_sereno` | `nuevas/rada.txt` (`§ 303`, declarada en cabecera) | Registro del secreto de El Sereno al tener `medallon` (`§ 7`). |
| `v_marinero_aliado` | `nuevas/barcaza_propuestas.md` (Propuesta C, `§ 77 [NUEVO]`) | Se activa si tienes `q_marinero_ok` y subes al marinero a la barcaza; modifica `§ 79 [NUEVO]` y `§ 80 [NUEVO]` de cara al Libro 2. |
| `q_barcaza_lista` | `nuevas/cierre_barcaza.txt` (borrador previo, `§ 77`) | Solo si se usara la variante con vela del borrador preliminar. |
| `m_censo_brasas`, `m_primer_pacto`, `m_mapa_rada`, `v_escriba_voz` | `nuevas/esquema_biblioteca.txt` (`§ 86`–`§ 89`) | Propuestas en el esquema de la Biblioteca (aún en fase de esquema P8). |

### 3.2. Objetos NUEVOS (`@item`)
- **En `nuevas/rada.txt`, `nuevas/misterio.txt` y `nuevas/barcaza_propuestas.md` (Propuestas A, B y C):** **0 objetos `@item` nuevos** (se reutilizan estrictamente los objetos y pistas existentes en `books/cenizas.txt` para no ensuciar el inventario).
- **En el esquema `nuevas/esquema_biblioteca.txt` (solo si se aprueba P8/P9):** propuestos `@item material Sello de plomo` (`§ 86`) y `@item special Carta de pizarra` (`§ 88`).
- **En el borrador preliminar `nuevas/cierre_barcaza.txt` (Propuesta 3):** propuesto `@item special Vela de lona` (`§ 76`).

---

## 4. Enlaces que quedan sin resolver (puntos de enganche con `books/cenizas.txt`)

Como `books/cenizas.txt` no se ha editado, las secciones nuevas tienen sus salidas de retorno listas (`ve al 4.`, `ve al 6.`, `ve al 7.`, `ve al 10.`, `ve al 14.`, `ve al 22.`, `ve al 46.`, `ve al 50.`, `ve al 56.`), pero **faltan añadir las opciones de entrada en `books/cenizas.txt`** cuando Claude integre:

1. **Entradas hacia La Rada (`nuevas/rada.txt`, `§ 300`–`§ 303`):**
   - En `§ 6` (`Base del Faro`): añadir `Acércate al humo de los cascos varados en la Rada, ve al 300.`
   - En `§ 7` (`Restos del Barco`): añadir `Sigue el golpe de martillo entre los botes volcados, ve al 301.`
   - En `§ 4` (`Acantilado`) o `§ 10` (`Cimientos del Faro`): añadir `Baja por los peldaños tallados en la roca hacia la Rada, ve al 302.`
   - En `§ 56` (`Muelle Roto`): añadir `Habla con el viejo de capote gris apostado en la garita del muelle, ve al 303.`
2. **Entradas y numeración definitiva de `nuevas/misterio.txt` (`§ NUEVO-A`, `§ NUEVO-B`, `§ NUEVO-C`):**
   - Asignar números enteros definitivos a `NUEVO-A`, `NUEVO-B` y `NUEVO-C` (p. ej. `§ 81`, `§ 82`, `§ 83` o `§ 310`–`§ 312`).
   - En `§ 14` (`Habitaciones del Guardián`): añadir `Examina el parte de guardia clavado junto al diario húmedo, ve al NUEVO-A.`
   - En `§ 50` (`Refugio del Contrabandista`): añadir `Pregúntale qué más vio la noche en que Orsa bajó a las raíces, ve al NUEVO-B.`
   - En `§ 22` (`Cámara del Mecanismo`): añadir `Busca en el forro del cuaderno el trozo de página arrancado, ve al NUEVO-C.`
   - En `§ 33` y `§ 41` (`Linterna Apagada`): añadir los bloques `{si:m_parte_hollin|...}`, `{si:m_testigo_cala|...}`, `{si:m_hoja_arrancada|...}` y `adv=m_hoja_arrancada` en `@combat Hollin`.
3. **Entrada hacia el cierre de la barcaza (`nuevas/barcaza_propuestas.md`):**
   - En `§ 35` (`Linterna Apagada`) —o al pie de `§ 36`/`§ 37` si se elige la Propuesta C y el parser permite transición de final a epílogo—: añadir `Si sabes la pista q_barcaza_ok, da la espalda a la lente y baja a la cala para zarpar, ve al 76.`
4. **Correcciones de continuidad pendientes en `books/cenizas.txt` (documentadas en `nuevas/informe_enlaces.md` y `nuevas/continuidad.md`):**
   - En `§ 15` (`Sala del Pedestal`), cuando ya tienes la pista `medallon`, la opción `ve al 20` salta el combate de `§ 21`, pero desde `§ 20`/`§ 23`/`§ 25` no hay camino de bajada a `§ 12` salvo que abras `§ 21` → `§ 24` → `§ 12` o que se desbloquee la vuelta en `§ 23`/`§ 25`.
   - En `§ 42` (`Rincón de la Bodega`), la primera opción (`Si tienes Poción de calor, dásela, ve al 43.`) permite cobrar dos veces la recompensa del marinero si antes se le pagaron 5 monedas (`§ 64`, `q_marinero_ok`).

---

## 5. Decisiones que se necesitan del usuario

1. **Cierre de la barcaza (`nuevas/barcaza_propuestas.md`):** ¿Qué propuesta quieres integrar en el libro: **A** (1 sección, final corto en `§76`), **B** (3 secciones de cruce `§76`–`§78`) o **C** (5 secciones `§76`–`§80` como puente jugable a Puerto Salitre / Libro 2)?
2. **Esquema de la Biblioteca bajo la isla (`nuevas/esquema_biblioteca.txt` — Punto 8 / Punto 9):**
   - ¿Apruebas el esquema de 6 secciones (`§ 84` a `§ 89`, conectadas desde `§ 11` Sótano y `§ 24` Pasillo Lateral) para que redactemos ya su texto definitivo (Punto 9)?
   - ¿Prefieres que la Biblioteca sea un santuario puramente de exploración/misterio (con el `@hazard` de cal viva en `§ 87`) o quieres añadir un combate/guardián dentro?
3. **Hechizos nuevos (`nuevas/hechizos_reglas.json` — P10):** ¿Se integran los 12 hechizos (6 de `sangre` + 6 `arcanos` con reserva de `Chispa`) en el Libro 1 o se reservan parte de ellos para la Biblioteca / Libro 2 tras la calibración de Claude?
4. **Contradicciones del texto base (`nuevas/continuidad.md`):** ¿Autorizas a Claude a corregir en `books/cenizas.txt` el texto de `@clue diario_orsa` en `§ 22` (*«encerrado en la base»* vs Ember en la lente) y el duplicado de recompensa del marinero en `§ 42`?
