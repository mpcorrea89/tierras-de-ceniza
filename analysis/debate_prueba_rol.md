# Debate ronda 1: experto en rol

Fuentes leídas: brief, informes de diseño 2D, historia, mi informe de prueba, referentes y lanzamiento. Simulaciones nuevas en `analysis/prueba_rpg/mech.py` y `mech2.py` (nada del proyecto tocado). Base: build y ruta de mi informe (bosque, capa+cecina, sin Orsa), 600-800 partidas por celda. Mi bot juega mejor que una persona media.

## 1. Veredicto por punto

**A. Errores técnicos**
1. Scroll: **HACER YA.** Bug de 2 líneas; el 2D lo midió (1451 px). Lo hace el motor, no afecta al equilibrio.
2. Mochila: **HACER YA, ambas.** `inventoryLimit` 12→16 y, además, aviso en rojo "Mochila llena: suelta algo" con el objeto clave marcado como no-descartable. El tope por sí solo deja el hueco si se añaden objetos en la saga.
3. Punto de control: **HACER YA.** Restaurar PV = máximo (no mitad) y `localStorage.removeItem(bkey()+':cp')` en `newGame`. Aviso al guardarlo (ver 16).
4. Marinero: **HACER YA.** En §25: "Si no sabes la pista m_tripulacion, baja a la bodega por la trampilla, ve al 27." Una línea; de paso resuelve la contradicción de finales.
5. Comida duplicada: **HACER YA.** No deduplicar objetos `food` en `applyEffect`; si algo se descarta, mensaje "No cabe / ya lo llevas".
6. Tildes en bloqueadas: **HACER YA** (texto, coste cero). Sin impacto en reglas.

**B. Historia** (no es mi área; solo anoto impacto en reglas)
7. Orsa §34/§39: **HACER YA.** Es texto; las banderas (`orsa_viva`) ya existen.
8. §27 marinero ahogado: **HACER YA** con `{si:medallon|...}` como propone historia.
9. Ecos del vínculo: **HACER YA** (una frase por final).
10. Hollin en §12/§13: **HACER YA**, solo texto.
11. Gemma: **HACER YA** en §34, §39, §51 como dice historia. No cambia reglas.

**C. Equilibrio**
12. **HACER YA**, con este paquete (todos valores de datos):
- Hacha y Maza `atk` -1→**0**.
- Velo de humo coste 2→**1**.
- Capote de marinero armadura 1 en §6.
- Hollin +1 de habilidad (§33: 9, §41: 8), **solo si** entra el cambio de Hacha/Maza. Sin él, Guerrero sube de 83 % a 96 % y la partida es un paseo.
- Descripción de Fuerza: "+1 de daño cada 2 puntos".
- `creation.max` 8→5: **NO por ahora.** No lo probé; con D≥5 ya saturado, subir enemigos es más seguro que recortar la creación. Si Ágil sigue en 100 %, probarlo en la saga.
- Oro sin dónde gastarse: **NO tocar** en el preludio; con 14 gastables, la tienda ya funciona. La venta de objetos (14) lo resuelve en la saga.

**D. Magia**
13. Llama guía con 🔥: **HACER YA, versión mínima.** Cuesta 1 PV por uso y resalta opciones a lugares no visitados. Da sentido a una de las 3 elecciones muertas. Vista de ámbar: **SAGA** y mientras tanto ocultarla del selector del preludio (hoy es una trampa de elección: -17 pp en Equilibrado si eliges 3 hechizos inútiles).
14. Vender al contrabandista: **SAGA.** Convertiría el oro sobrante en decisiones, pero exige un segundo sumidero y revisar precios.

**E. Experiencia**
15. Batalla (3 toques, menú fuera de pantalla): **HACER YA.** Es el mayor lastre de ritmo; con la barra de timing (21) el combate llevaría un toque más, así que conviene reducir primero a 1-2 toques por ronda. Auto-scroll al `.battle` y submenú de magia sobre el 2x2.
16. Feedback (barras, números flotantes, aviso de PC): **HACER YA solo lo barato:** transición de barras, número flotante de daño/curación, "Punto de control guardado" al entrar en §31. Resumen de muerte: SAGA.
17. Botones <44 px: **HACER YA.** Accesibilidad y vale para la barra de timing.
18. Ideas de referentes: tiradas señalizadas (riesgo en palabras): **HACER YA** ("Prueba arriesgada: ~58 %" en §17); reintento de un toque con pista: **HACER YA** (ya existe el PC; añadir una línea de pista del Diario). Galería de finales y epitafios: **SAGA.** Mapa como medidor y ajustes de lectura: **SAGA.**

**F. Lanzamiento**
19. **Imprescindible antes del playtest cerrado:** 2, 3, 4, 5 (los que pueden perder una partida o romper el final), 1 y 15 (primera impresión), 12 (equilibrio). **Puede esperar:** 13, 14, 16 a 18, la barra de timing y todo el 22. Orden: ver mi TOP 8.

**G. Mecánicas nuevas**

### 20. Modo relato
**Es un interruptor distinto de los niveles de dificultad.** Un nivel de dificultad ordena el reto (fácil/normal/difícil) y se compite en él. El modo relato **no puntúa el reto**: apaga la parte táctica y mantiene el tono. Se elige al crear el personaje, se puede cambiar en cualquier momento y se anota en el Libro ("Leído en modo relato"). No hay ladder; hay un solo interruptor.

**Reglas exactas (cada línea es un parámetro):**
- Daño recibido: **×0,5 redondeado hacia abajo, mínimo 1** (3→1, 2→1). Con capa: se aplica primero la capa (3→2→1).
- **Rescate en vez de muerte:** al llegar a 0 PV en combate no hay §60-§63. Texto: "Caes. Alguien, o algo, te levanta." Vuelves con **50 % de PV**, el enemigo **conserva su vida** (no pierdes el progreso). Sin límite de rescates.
- **Fuera de combate**: las trampas de cadáver (−1 PV) y §9 siguen, pero no matan (mínimo 1 PV).
- **Huida**: gratis (0 PV) y disponible también contra Hollin.
- **Pruebas** (§17, pesca): la tirada se mantiene, el objetivo baja **−3** (§17: 8→5; rocas 7→4; muelle 8→5). Fallar sigue teniendo consecuencia narrativa.
- **Punto de control**: se mantiene, restaura a vida llena y no hace falta usarlo.
- **Magia y comida**: sin cambios. Aliento sigue limitado, para que cuidar los recursos siga siendo una decisión.
- **Finales de muerte** (§60-§63): se pueden ver desde la galería, no jugando. El libro sigue teniendo 8 finales; en relato se leen 4 + epitafios.
- **Combate resuelto en automático (variante opcional "leer sin tocar"):** un botón "Dejar que luche" ejecuta las rondas y muestra el log como texto; el jugador gana siempre y pierde del 20 al 40 % de sus PV según el enemigo. No es necesaria en el preludio (se juega con 1 toque), pero cabe en la saga.

**Cómo cambian las probabilidades (política razonable, 600 partidas por celda):**

| Variante | Guerrero hacha | Equilibrado | Ágil |
|---|---|---|---|
| Base (1.er intento) | 81 % | 96 % | 100 % |
| A: solo daño ×0,5 | 98,2 % | 100 % | 100 % |
| B: ×0,5 + rescate | **100 %** | 100 % | 100 % |
| C: solo rescate | **100 %** | 100 % | 100 % |

Con el rescate no hay muertes definitivas (100 % de victorias). La variante A sola ya casi lo garantiza, pero un jugador sin comida ni Aliento todavía puede caer; B es la que cumple "sin muertes definitivas". Con B, el rescate sustituye al PC, por lo que **en relato no se muestra la pantalla "Has caído"**.

**Riesgo de traición del tono:** la muerte es parte del libro (§60-§63 son de lo mejor del texto, según historia). La solución no es esconderlas: en relato, el rescate dice "Esto es lo que habría pasado:" + 1 frase del final de muerte, y sigues. Así se lee sin perder la amenaza.

### 21. Barra de timing al atacar
**Diseño: MODIFICA la tirada 2d6, no la sustituye.** Se tiran los dados igual (más fácil de auditar y de desactivar) y la zona de la barra suma un modificador. Así el sistema de rol sigue siendo la base y la barra es un "+/-" por habilidad.

**Barra y velocidad:**
- Barra horizontal de **320 px de ancho por 56 px de alto** (cabe en 390 px con 35 px de margen), aguja que va y viene.
- **Velocidad: 1,2 s por recorrido completo** (ida), se aumenta a **1,0 s** contra Hollin. Más lento que eso aburre, más rápido discrimina por reflejos y no por ojo.
- El toque es en **cualquier parte de la pantalla** (no en un botón pequeño), mínimo 48 px de alto, para que quepa en el pulgar.
- La aguja arranca en un punto **aleatorio** y con **retardo de 0,3 s** (no se puede pulsar al instante), para evitar el truco de "tap-tap" con ritmo fijo.

**Zonas (sobre 100 de ancho) y modificador:**

| Zona | Ancho | Efecto |
|---|---|---|
| Guardia | 12 % | Atacas con −2; el golpe enemigo de esta ronda recibe **−1 de daño** (mín. 1) |
| Flojo | 23 % | Ataque −2 |
| Normal | 40 % | Sin cambios |
| Certero | 18 % | Ataque +2 |
| Crítico | 7 % | Ataque +3 y **+2 de daño** si aciertas |

Orden en la barra: Guardia · Flojo · Normal · Certero · Crítico · Normal · Flojo (simétrica, con la zona crítica pequeña en el centro; la Guardia solo en el extremo, para que sea una decisión y no un accidente).

**Cómo cambia el equilibrio (800 partidas por celda; 'q' = probabilidad de apuntar bien a la zona alta, resto al azar):**

| Jugador | Guerrero hacha | Equilibrado | Ágil |
|---|---|---|---|
| Dados (sin barra) | 82,4 % | 94,4 % | 100 % |
| Barra, aguja al azar | 87,2 % | 96,8 % | 100 % |
| Barra, jugador medio (q=0,35) | 96,4 % | 99,5 % | 100 % |
| Barra, hábil (q=0,7) | 99,4 % | 100 % | 100 % |
| Hábil + Guardia con PV≤35 % | 97,8 % | 99,9 % | 100 % |
| Torpe + Guardia con PV≤35 % | 87,4 % | 96,8 % | 100 % |

Lecturas:
- Con la aguja "al azar" la barra ya **regala +3 a +5 pp** a los builds débiles (el daño extra del crítico y la Guardia valen más de lo que cuesta el −2). Hay que **compensarlo**: si entra la barra, subir Hollin +1 hab (ya propuesto) y **no** subir además el daño del crítico.
- La habilidad mueve **12 pp** al Guerrero (87→99) y 3 pp al Equilibrado: **premia al jugador de habilidad sin castigar al que falla**. Aun fallando siempre, la barra nunca baja de la tasa de dados.
- La Guardia funciona como seguro, no como estrategia: pierde una tirada ofensiva. Para el jugador hábil rinde menos que atacar (97,8 vs 99,4). Es una opción táctica real solo con PV bajos.

**Móvil y accesibilidad:**
- Toque en toda la pantalla; objetivo de 48 px; sin doble toque.
- Opción "Barra lenta" (1,8 s) y **"Sin barra"** (se usa solo la tirada de dados). Respetar `prefers-reduced-motion`: sin animación, la zona se elige con 3 botones (Guardia / Normal / Fuerte) que fijan Guardia, 0 y +1.
- Para jugadores con dados físicos, la barra se apaga sola.

**Repetitividad (la crítica a Lone Wolf):**
- Con la barra, cada ronda cuesta 1 toque más (Atacar → barra → resultado). Con 3-4 rondas por pelea es tolerable, pero **sumado a los 3 toques actuales del 2D es demasiado**: antes hay que reducir la ronda a "toca Atacar y la barra aparece en el acto", y la tirada de dados se resuelve sola.
- Para romper la monotonía: la velocidad y el orden de zonas **cambian por enemigo** (el Mastín: aguja rápida y zona crítica ancha; Hollin: aguja lenta pero zona normal estrecha y Guardia ancha). El Carroñero (fácil) puede ser "sin barra".
- Solo en combates importantes (Mastín, Hollin); el resto con dados. Así hay 2-3 barras por partida, no 10.

**Desactivación:** se desactiva con "Sin barra" (ajustes), con dados físicos, y **siempre en modo relato** (en relato la barra se sustituye por "Dejar que luche" y sin zona de Guardia).

### 22. Otras mecánicas (máx. 5, por impacto/esfuerzo)
1. **Inspiración (Suerte gastable). Preludio. Esfuerzo bajo, impacto alto.**
   - Cargas = `floor(Suerte/3)` (mín. 1). Gastar 1: relanzar tus 2d6 de una ronda o una prueba tras ver el resultado.
   - Resuelve que **Suerte sea inútil** (el problema 7 de mi informe).
   - Sim: 1 carga por partida, usada con PV≤60 %: Guerrero 81→83 %, Equilibrado 96→96,5 %. Es un "seguro" suave, no un desbalance.
   - UI: un botón "Inspiración (1)" junto a la tirada.
2. **Ventaja y desventaja en pruebas. Preludio. Esfuerzo bajo, impacto medio.**
   - Tirar 3d6 y quedarse con los 2 mejores (ventaja) o los 2 peores (desventaja). Equivale a ≈ +1,5 / −1,5 puntos de media.
   - Solo en pruebas (§17, pesca): ventaja con Linterna o con la pista "tesoro"; desventaja si vas herido (<50 % PV).
   - Reglas compartidas con D&D: el público de mesa las entiende sin leer. Etiqueta "Ventaja" en la tirada.
3. **Estado "Sangrado". Saga (un caso en el preludio: Mastín). Esfuerzo medio, impacto medio.**
   - Pierdes 1 PV al final de cada ronda hasta que comas/uses Aliento, o pasen 3 rondas.
   - Un solo uso en el preludio (mordida del Mastín cuando gana una ronda con diferencia ≥4) para presentar el sistema. Resto en la saga.
   - Cuidado: toca la curación; no usar junto con el modo relato.
4. **Objetivo de combate distinto a matar. Saga. Esfuerzo medio-alto.** Hollin: "apagar la lente en 5 rondas" o "resistir hasta que Ember hable". Se pueden representar con `@combat ... turns=5`; requiere motor y balance nuevos. Para el preludio es sobrecarga.
5. **Compañero (Hollin como aliado en el final o un NPC). Saga. Esfuerzo alto.** Requiere dos barras, reparto de daño, decisiones. No para el preludio.

**Rechazadas:** descanso corto con coste (con comida de 4 PV y Aliento ya hay curación suficiente; añadiría un sumidero que el preludio no necesita); reacciones y contraataque (la Guardia de la barra de timing ya cubre esa fantasía, y el motor ya tiene empates sin efecto); estado "miedo" (sin sitio narrativo todavía).

## 2. Dónde discrepo

- **Diseño 2D, propuesta 3 (combate con toques mínimos) vs. barra de timing.** Su informe quiere bajar a 1 toque por ronda; la barra añade uno. Ambas pueden convivir solo si la tirada de dados es automática. Si el dueño exige barra en todos los combates, bajo mi apoyo: sería repetitivo.
- **2D, "Usar" en el borde y botones <44 px:** de acuerdo, pero la barra necesita un objetivo de 48 px.
- **Historia, problema 6 (§37 seco):** de acuerdo. Mi cambio de equilibrio no le quita peso a la victoria "buena": con Hollin +1 y hacha/maza a 0, el final más difícil sigue siendo accesible a todos los builds.
- **Lanzamiento, "ocho finales":** con modo relato los 4 finales de muerte no se ven jugando. Hay que decir "4 finales y 4 muertes" o "8 finales (4 de muerte, que el modo relato cuenta como epitafios)". Si no, se promete lo que no existe.
- **Referentes (Sorcery!, Lone Wolf):** su combate por gesto/tiempo es de lo más recordado, pero también de lo más criticado de repetitivo en FF y Lone Wolf. Por eso restrinjo la barra a 2-3 combates y le doy un interruptor.

## 3. TOP 8 final

1. **Mochila 16 + aviso** (A2): evita el único bloqueo real de la partida.
2. **Punto de control: vida llena y borrado al empezar** (A3).
3. **Cierre del exploit del marinero y comida duplicada** (A4 y A5): dos líneas.
4. **Paquete de equilibrio** (C12): hacha/maza 0, Velo 1 PV, Capote en §6, Hollin +1.
5. **Combate de 1 a 2 toques y menú visible** (E15, E17): requisito previo a cualquier barra.
6. **Modo relato B (daño ×0,5 + rescate)**: es la mecánica con más impacto para el lector, coste de código bajo (un parámetro por regla).
7. **Inspiración basada en Suerte** (G22-1): arregla una stat muerta y añade tensión de decisión.
8. **Barra de timing, solo Mastín y Hollin, con "Sin barra"** (G21): después de 5 y de calibrarla con el paquete 4.

## 4. Duda que solo el dueño puede resolver

¿La barra de timing debe poder **cambiar el resultado de un combate** (como ahora: +12 pp para el hábil) o solo **dar espectáculo** (modificadores de ±1, sin impacto real en la victoria)? Con lo primero, el rol de dados queda subordinado a la habilidad manual y los jugadores con dados físicos o con poca coordinación pierden; con lo segundo, es un adorno. Mi recomendación es lo primero, acotado a Mastín y Hollin, pero es una decisión de identidad del juego.
