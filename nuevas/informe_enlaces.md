# Informe de enlaces, salidas y pistas — `books/cenizas.txt`

Análisis estático de las 74 secciones de `books/cenizas.txt` (§1–§39 y §41–§75).

---

## 1. Lugares (`@place`) con una sola salida o sin salida para volver atrás

### A. Sin ninguna salida (0 salidas — secciones finales)
- **`Linterna Apagada`** en **§ 36, § 37, § 38, § 39**: finales de victoria (`@end win`). Ninguna salida.
- **`Oscuridad del Faro`** en **§ 60, § 61, § 62, § 63**: finales de muerte (`@end dead`). Ninguna salida.

### B. Tramo final sin vuelta atrás (punto sin retorno desde § 31)
- **`Linterna Apagada`** (**§ 31**): tiene dos opciones mutuamente excluyentes:
  - `Si tienes Aceite de ámbar, vierte el aceite, ve al 32.`
  - `Si no tienes Aceite de ámbar, cruza el balcón y baja por la escalera, ve al 28.`
  - **Efecto:** en cualquier estado el jugador tiene **una sola salida activa**. Si entra en **§ 31** con `Aceite de ámbar`, **no tiene opción para volver atrás** (además el motor vacía el historial `noReturn: [31]`). Si entra sin `Aceite de ámbar`, su única salida es volver a **§ 28** (saltándose `Balcón de la Linterna`, **§ 30**).
- **`Ember Habla`** (**§ 32**): **ninguna salida para volver atrás**. Sus tres opciones avanzan al combate contra Hollin (**§ 41** o **§ 33**).
- **`Linterna Apagada`** (**§ 33** y **§ 41**): combates contra Hollin **sin `flee=`** (sin huida ni retorno; solo `win=34` o `lose=63`).
- **`Linterna Apagada`** (**§ 34**): **una sola salida** (`Acércate a la lente para decidir el destino, ve al 35.`), sin vuelta atrás.
- **`Linterna Apagada`** (**§ 35**): **sin vuelta atrás**; sus cuatro salidas van directo a los finales (**§ 36, § 37, § 38, § 39**).

### C. Lugares sin opción de texto para volver al lugar desde el que se entró (aristas de un solo sentido)
- **`Interior del Bosque`** (**§ 3**, y sub-escena **§ 66**): se entra desde `Bosque Quemado` (**§ 1**), pero **§ 3** solo permite ir a **§ 66** (que tiene una única salida de vuelta a **§ 3**), a `Mirador de Ceniza` (**§ 5**) o a `Sendero Oculto` (**§ 2**). **No tiene opción de texto para regresar a `Bosque Quemado` (§ 1)**.
- **`Mirador de Ceniza`** (**§ 5**): se puede llegar desde `Sendero Oculto` (**§ 2**, `ve al 5`), pero **§ 5** solo tiene salidas hacia `Restos del Barco` (**§ 7**) e `Interior del Bosque` (**§ 3**). **No tiene opción para volver a `Sendero Oculto` (§ 2)**.
- **`Puerta del Faro`** (**§ 8** y **§ 9**):
  - En **§ 8** (al que se llega desde `Base del Faro` **§ 6** o `Restos del Barco` **§ 7**), las salidas van a **§ 9**, `Cimientos del Faro` (**§ 10**) y `Restos del Barco` (**§ 7**). **Desde § 8 no se puede volver directamente a `Base del Faro` (§ 6)** sin pasar antes por **§ 9** (`@hp -1`).
  - En **§ 9**, las salidas van a `Base del Faro` (**§ 6**) y `Cimientos del Faro` (**§ 10**). **Desde § 9 no se puede volver a § 8 ni a `Restos del Barco` (§ 7)**.
- **`Armario del Guardián`** (**§ 16, § 18, § 19**): se entra desde `Habitaciones del Guardián` (**§ 14**), pero **no tiene salida de regreso a `Habitaciones del Guardián` (§ 14)**. Su única salida de lugar devuelve directamente a `Pasillo Interior` (**§ 12**, desde **§ 16** y **§ 19**). Además, **§ 18** tiene **una sola salida** (`ve al 19`) y **§ 19** tiene **una sola salida** (`ve al 12`).
- **`Sala del Pedestal`** en **§ 65**: tras vencer a la Sombra de Ceniza en **§ 21** (`win=65`), **§ 65** tiene **una sola salida** (`Baja por la trampilla, ve al 20.`), sin permitir regresar a **§ 15** ni bajar por `Escalera de Caracol` (**§ 13**).
- **`Pasillo de las Sombras`** (**§ 21**): se entra al fallar la prueba de **§ 17** (`lose=21`). **No tiene salida de vuelta a `Sala del Pedestal` (§ 15 / § 17)**; ganar lleva a **§ 65** (`ve al 20`) y huir lleva a `Pasillo Lateral` (**§ 24**).
- **`Pasillo Lateral`** (**§ 24**): se entra huyendo de **§ 21** (`flee=24`). Permite escapar por un conducto a `Pasillo Interior` (**§ 12**) o volver al combate (**§ 21**), pero **una vez en `Pasillo Interior` (§ 12) no existe camino de vuelta a `Pasillo Lateral` (§ 24)**.
- **`Cámara del Mecanismo`** (**§ 20, § 22, § 23**):
  - Se entra bajando por la trampilla desde `Sala del Pedestal` (**§ 15**, **§ 17** `win=20`, o **§ 65**), pero **ni § 20, ni § 22, ni § 23 tienen salida para volver a subir a `Sala del Pedestal` (§ 15)**.
  - **§ 22** tiene **una sola salida** (`Cierra el cuaderno, ve al 23.`).
  - Desde **§ 23** se cruza la puerta de hierro hacia `Sala de Engranajes` (**§ 25**) o se retrocede a `Pasillo Interior` (**§ 12**), pero **ni § 25 ni § 12 tienen opción para volver a `Cámara del Mecanismo` (§ 23)** (para regresar hay que rodear por **§ 12 → § 13 → § 15 → § 20**).

### D. Lugares y secciones de fondo de saco con una sola salida
- **`Choza de Sorba`** (**§ 67, § 68, § 69, § 70**): como lugar, solo sale de vuelta a `Sendero Oculto` (**§ 2** desde **§ 67**). Las secciones de compra **§ 68, § 69 y § 70** tienen **una sola salida** (`ve al 67`).
- **`Refugio del Contrabandista`** (**§ 46, § 47, § 48, § 49, § 50**): como lugar, solo sale de vuelta a `Sendero Oculto` (**§ 2** desde **§ 46**). Las secciones **§ 47, § 48, § 49 y § 50** tienen **una sola salida** (`ve al 46`).
- **`Rocas de la Orilla`** (**§ 52, § 53, § 54, § 55**): como lugar, solo vuelve a `Acantilado` (**§ 4**). **§ 54** y **§ 55** tienen **una sola salida** (`ve al 4`), y **§ 52** se queda con una sola salida (`ve al 4`) tras activar la pista `pesca_rocas`.
- **`Muelle Roto`** en **§ 58** y **§ 59**: tras la prueba de pesca de **§ 57**, tanto **§ 58** como **§ 59** tienen **una sola salida** (`Vuelve a los restos del barco, ve al 7.`), sin opción directa a **§ 56** ni a `Cala de la Barcaza` (**§ 71**).
- **`Cala de la Barcaza`** (**§ 71, § 72**): como lugar, solo vuelve a `Muelle Roto` (**§ 56**). **§ 72** tiene **una sola salida** (`ve al 56`), y **§ 71** también si no llevas `Brea`.
- **`Alijo del Náufrago`** (**§ 45**): **una sola salida** (`Vuelve a los cimientos, ve al 10.`).
- **`Bajo las Raíces`** (**§ 51**): **una sola salida** (`Regresa al pasillo, ve al 12.`).
- **`Cofre del Guardián`** (**§ 26**): **una sola salida** (`Vuelve a la sala de engranajes, ve al 25.`).
- **`Bodega Inundada`** (**§ 27**) y **`Rincón de la Bodega`** (**§ 42, § 43, § 44, § 64**): como lugar, solo vuelve a `Sala de Engranajes` (**§ 25**). **§ 43, § 44 y § 64** tienen **una sola salida** (`ve al 25`, sin volver a **§ 42**). Si robas en **§ 44** (`q_marinero_fail`), la opción de bajar desde **§ 25** a **§ 27** se cierra para siempre.
- **Sub-secciones de `Voz de las cenizas` con una sola salida:** **§ 66** (`ve al 3`), **§ 73** (`ve al 7`) y **§ 74** (`ve al 10`).

---

## 2. Números de sección a los que se llega pero que no existen

- **Ninguno (0 enlaces rotos).**
- Todas las salidas de opciones (`ve al N`) y de combates/pruebas (`win=N`, `lose=N`, `flee=N`) en las 74 secciones apuntan a secciones existentes dentro de `books/cenizas.txt`.
- *Nota de numeración:* La sección **§ 40** no existe en el archivo (el listado salta de **§ 39** a **§ 41** porque la antigua muerte única §40 se separó en **§ 60, § 61, § 62 y § 63**), pero ningún enlace apunta ya a `40`.

---

## 3. Pistas (`@clue`) que se piden en alguna opción pero nunca se dan

- **En opciones (`Si [no] sabes la pista X`): Ninguna.** Todas las pistas requeridas en opciones se otorgan mediante `@clue` en alguna sección del libro:
  - `tesoro`: pedida en **§ 10** → se da en **§ 43** y **§ 64**.
  - `diario_orsa`: pedida en **§ 12** → se da en **§ 22**.
  - `rumor_contrabandista`: pedida en **§ 12** (y en `avoid=` de **§ 13**) → se da en **§ 50**.
  - `medallon`: pedida en **§ 15** (y en `adv=` de **§ 27**) → se da en **§ 7**.
  - `q_marinero_fail`: pedida en **§ 25** → se da en **§ 44**.
  - `q_marinero_ok`: pedida en **§ 42** → se da en **§ 43** y **§ 64**.
  - `pesca_rocas`: pedida en **§ 52** → se da en **§ 54** y **§ 55**.
  - `pesca_muelle`: pedida en **§ 56** → se da en **§ 58** y **§ 59**.
  - `q_barcaza`: pedida en **§ 56** → se da en **§ 50**.

### Observaciones adicionales sobre pistas en `books/cenizas.txt`
1. **Pistas usadas en bloques `{si:id|...}` que no tienen `@clue` en el archivo de texto:**
   - `v_discipulo` (usada en **§ 1, § 34, § 37, § 38, § 51**), `v_hijo` (usada en **§ 1, § 34, § 36, § 37, § 38, § 51**) y `v_deudor` (usada en **§ 1, § 34, § 38, § 39, § 51**) no se dan con `@clue` en `books/cenizas.txt`, sino que las inyecta el motor al crear el personaje a partir de `bonds` en `rulesets/ashlands.json`.
2. **Hueco de condición en § 42 (`q_marinero_ok`):**
   - En **§ 42**, las opciones de pagar 5 monedas (`ve al 64`) y de robar (`ve al 44`) bloquean repetir si ya tienes `q_marinero_ok`, pero la primera opción (`Si tienes Poción de calor, dásela, ve al 43.`) solo comprueba el objeto. Si el jugador ayuda primero con 5 monedas (**§ 64**) y luego vuelve a bajar a la bodega desde **§ 25** llevando una `Poción de calor`, puede volver a activar **§ 43** (doble recompensa).
3. **Pistas que se dan con `@clue` pero no se comprueban en ninguna opción ni bloque `{si:...}` (solo informativas en el Diario):**
   - `q_aceite` (**§ 28**), `q_aceite_ok` (**§ 29**), `m_hollin` (**§ 33, § 41**), `orsa_pacto` (**§ 34**), `m_tripulacion` (**§ 42**), `q_marinero` (**§ 42**), `marinero_muerto` (**§ 44**), `orsa_consejo` (**§ 51**), `m_orsa` (**§ 51**), `m_guarnicion` (**§ 58**), `m_viajero` (**§ 66**), `v_marinero_voz` (**§ 73**), `v_lodo_voz` (**§ 74**) y `v_goteo_voz` (**§ 75**).
