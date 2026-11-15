# Debate ronda 1 · diseño 2D / UX móvil

Base: mi prueba jugada (`informe_diseno_2d_prueba.md`) y una comprobación nueva: con 16 objetos la mochila muestra "16/12" y la cuadrícula dibuja solo 12 casillas (el resto queda sin verse). Lo leído de otros: `informe_rpg_prueba.md`, `informe_historia_prueba.md`, `analisis_juegos_similares.md`, `estrategia_lanzamiento.md`.

---

## 1. Veredicto por punto

### A. Técnicos
1. **HACER YA.** `html,body{overflow:hidden;overscroll-behavior:none}` y `#sheet:not(.open){visibility:hidden}`. 10 minutos.
2. **HACER YA, ambas.** Subir a 16 NO basta: la cuadrícula de la bolsa solo pinta 12 casillas. Pasar a 4 columnas x 4 filas (casillas de ~52 px) o dejar que los objetos "especial" (Aceite, Llave, Caña) no ocupen casilla. Y si algo no cabe: abrir la Mochila con el texto "Mochila llena: suelta algo para llevar Aceite de ámbar" y un botón Soltar por objeto. Perder un objeto clave sin decisión del jugador es el peor fallo de UX posible.
3. **HACER YA.** `toCheckpoint` con vida llena (acuerdo con RPG) y `localStorage.removeItem(bkey()+':cp')` en `newGame`. Aviso visible al guardar: toast "Punto de control guardado" 2 s.
4. **HACER YA** con la línea condicional de RPG en §25. Sin cambio visual.
5. **HACER YA.** Si un objeto no entra o ya existe, mensaje en el recuadro de notas: "Ya llevas una Poción de calor: la segunda se queda aquí." Las raciones deben apilarse (`x2`) en la mochila.
6. **HACER YA.** Es un fallo de la plantilla (normalización del aviso "Requiere"): mostrar el nombre original del objeto, no el normalizado.

### B. Historia (solo lo que toca a la interfaz)
7-11. **Sin voto de fondo; lo decide Historia.** Mi límite de UX: primer pantallazo = ~90-110 palabras antes de la primera opción. Los textos de reemplazo de §34/§39/§51 deben respetarlo; si pasan de 150 palabras, la opción queda 2 pantallas abajo. 11: **HACER YA**, con Gemma, §34/§39/§51 primero.

### C. Equilibrio
12. **HACER YA, solo datos** (acuerdo con RPG), pero **con una condición**: las simulaciones de RPG son con dados. Si entra el pulso (21), hay que volver a simular. Hollin +1 de habilidad lo decide RPG con el pulso activado y desactivado. Escribir el texto de Fuerza/Destreza: "+1 daño cada 2 puntos", visible en creación.

### D. Magia
13. **Llama guía: HACER YA, pero en versión mínima** (1 PV, fuera de combate): botón "Lanzar" en Ficha como Aliento; durante esa sección, las opciones a lugares no visitados llevan una brasa dibujada (SVG de 10 px) a la izquierda en vez de ✓. Es una sola clase CSS `.choice.ember::before`. **Vista de ámbar: quitarla del preludio** (`hidden:true`, ya soportado) y guardarla para la saga: una elección vacía rompe la confianza en la creación.
14. **SAGA.** Exige pantalla de tienda con venta, precios y confirmaciones. Hoy hay 35 de oro sin uso: mejor un único gasto más tarde en el preludio que un sistema entero.

### E. Experiencia
15. **HACER YA.** (a) al entrar en combate, desplazar `#story` hasta el bloque `.battle` y plegar el texto de la sección en 2 líneas con "Releer"; (b) el submenú de Magia reemplaza el 2x2 mientras está abierto, con botón "Volver" de 44 px; (c) quitar de 3 a 2 toques por ronda (ver 21).
16. **HACER YA, versión corta.** Barra con ancho previo→nuevo y números flotantes (`-5` rojo, `+4` verde, 700 ms); destello verde al curar; toast de punto de control; pantalla de muerte/victoria con 3 datos (finales n/4, explorado %, misterios n/6). Sin música ni partículas.
17. **HACER YA.** `min-height:44px` en pestañas, ✕, "Mapa", Usar y steppers; aviso "No hay camino de vuelta desde aquí" al tocar un destino sin ruta; detalle de Mochila con la bolsa a 42vh.
18. **Por idea:**
    - Riesgo en palabras en el botón de prueba: **HACER YA**, "Prueba de Suerte · necesitas 7+ (arriesgada)". Texto de dos palabras según probabilidad 2d6: >=80 % "segura", 45-79 % "arriesgada", <45 % "desesperada".
    - Reintento de un toque con pista: **HACER YA** en la muerte: botón principal "Reintentar desde §31" y una línea bajo el titular, p. ej. "Hollin cae antes con la luz de la lente" (texto del libro, no del motor).
    - Epitafios: **HACER YA** una línea por muerte (4), reutilizando el texto de §60-§63; galería de finales completa: **SAGA**.
    - Mapa como medidor de progreso: **NO tocar**, ya funciona; solo añadir "32/65 explorado" en el mapa grande.
    - Ajustes de lectura: **HACER YA** solo el tamaño de letra (A- / A / A+: 16/18/21 px) y reducir movimiento. Tema sepia/oscuro: **SAGA**.

### F. Lanzamiento
19. **Imprescindible antes del playtest:** 1, 2, 3, 4, 5, 6, 15, 17 y el aviso de checkpoint (16). Con eso un jugador de D&D no se topa con bugs que parezcan "el juego es injusto". **Puede esperar:** 7-11 si el tester sabe que es beta (pero 34/39 sí, son el final), 13, 14, 18 galería. Orden: (1) 1+3+4+5, (2) 2, (3) 15+17, (4) 16, (5) 12 con datos, (6) 21 si se aprueba, (7) 20, (8) historia.

### G. Mecánicas nuevas

**20. MODO RELATO: HACER YA, como interruptor distinto de la dificultad.** No es dificultad: esta cambia números dentro del mismo sistema; Relato quita el sistema de combate. El dueño dijo "sin niveles", y esto es una opción de accesibilidad de lectura, como el tamaño de letra.

Interfaz móvil (detalle en la sección 4):
- Selector de tres opciones en la creación, abajo del vínculo, y modificable en Ficha: **Dados** (clásico) | **Pulso** (timing) | **Relato**. Un solo control, sin submenús.
- En Relato el botón del menú de batalla pasa a ser un único botón ancho "Resolver el combate" (56 px). Un toque: se anima 3 s (sacudidas + barras bajando + 3 líneas de log) y aparece "Victoria · continuar". No se pierde el arte ni la sensación de pelea; el jugador ve cuánta vida le costó.

Reglas exactas propuestas (RPG puede ajustarlas):
- Combate: siempre se gana. Pérdida de PV del jugador = `max(1, ceil(daño del enemigo x rondas esperadas x 0.5))`, con rondas = `ceil(PV enemigo / daño medio del jugador)`. Nunca baja de 1 PV.
- `lose` del combate se redirige a `win` (nadie muere en §21/§27/§30/§33/§41).
- Huir: gratis (0 PV) y sin reinicio de PV del enemigo.
- Pruebas 2d6: se tiran 3d6 y se descartan el menor (ventaja). Las ramas de fallo siguen existiendo.
- Daño fuera de combate (trampas, hambre, §9): x0.5 redondeando hacia arriba, mínimo 1; piso de 1 PV.
- Hechizos: cuestan 0 PV (si no, el jugador que quiere leer no puede usarlos).
- Punto de control: sin cambios (§31 sigue guardando), pero no hace falta.
- Finales: se anotan como "visto en Relato" en la galería para no devaluar el logro.

Tono: la tensión se conserva en la pantalla de resolución con textos del libro (p. ej. "Hollin te deja de rodillas junto a la lente"). No es un modo "fácil": es "sin riesgo de muerte".

**21. BARRA DE TIMING: HACER YA, como modificador sobre el 2d6 (no lo reemplaza) y opcional.** Diseño completo en la sección 4 de este documento. Resumen: 2 toques por ronda (Atacar, parar la aguja), la aguja da un modificador de -2 a +3 al ataque y una zona de guardia que baja el daño recibido a cambio de golpear peor. Los dados se tiran solos después. Si hay que recortar alcance: lanzarlo solo en el preludio, con los 4 combates, y sin zonas distintas por enemigo.

**22. OTRAS MECÁNICAS (máx. 5, por impacto/esfuerzo):**
1. **Ventaja/desventaja en pruebas** (preludio, esfuerzo bajo): 3d6 y se queda con los 2 mejores (o peores). Casos de uso: ventaja con Voz de las cenizas o medallón; desventaja con herida o miedo. Es lo que el público D&D reconoce al instante. Interfaz: un chip "ventaja" sobre los dados y el tercer dado atenuado.
2. **Suerte que se gasta** (preludio, bajo): 1 punto de "Chispa" por partida, a gastar para repetir una tirada de prueba o combate ya hecha. Botón en el overlay de dados. Da uso a Suerte (hoy inerte según RPG).
3. **Descanso corto con coste** (preludio, bajo): en refugios (§46, §12) "Descansar: +4 PV, consume 1 ración". Da valor a la comida y al oro. Es una opción de texto, sin sistema nuevo.
4. **Estado "Herido"** (saga, medio): -1 al ataque hasta curarte; icono en el HUD. Un solo estado, no una lista.
5. **Compañero** (saga, alto): Ember/Hollin aparecen en la tarjeta de batalla. Es contenido, no preludio.
**Rechazo:** reacciones/contraataque (se solapa con la guardia del pulso), objetivos de combate distintos a matar (requieren contenido nuevo), miedo/sangrado a la vez (sobrecarga).

---

## 2. Dónde discrepo

- **RPG, "no hay que tocar nada más que datos y 3 líneas de motor" (resumen punto 5).** Estoy de acuerdo en las 3 líneas, pero "mochila 12 a 16" no es un cambio de datos: la cuadrícula de la bolsa solo muestra 12 casillas (lo comprobé). Es un cambio de interfaz.
- **RPG, "Hollin hab 8 a 9" (sección 6 cambio 6).** Lo calculó con dados puros. Con pulso, un jugador hábil gana en media +1 por asalto. Ajustar Hollin solo después de simular ambos modos; la base canónica debe ser el modo Dados.
- **RPG, "Voz es solo texto, hechizo muerto".** Para mí no está muerto: es el único hechizo narrativo, y encaja con el modo lector. No lo quitaría; sí quitaría Vista de ámbar.
- **Estrategia de lanzamiento / referentes** ponen "pulir sensación de combate, sin eventos de tiempo rápido" por las críticas a Lone Wolf. Mi diseño es distinto: el pulso no decide la pelea sola (los dados siguen), es opcional y solo toca el ataque. Dicho esto, el riesgo de repetición existe; lo trato en la sección 4.
- **Historia, "reescribir con Gemma §34, §39, §51 primero".** De acuerdo. Mi única exigencia es de longitud (ver punto 7-11) y que los textos no usen nombres de objeto sin tildes.

---

## 3. TOP 8 final

1. Bug de scroll y visibilidad de la hoja (1).
2. Mochila: arreglar la cuadrícula a 16 y avisar/soltar antes de perder un objeto clave (2, 5).
3. Punto de control: vida llena, borrar al empezar partida, aviso al guardar (3, 16).
4. Batalla: auto-scroll al combate, submenú de Magia sin tapar, 2 toques por ronda (15).
5. Zonas táctiles de 44 px, aviso de "sin camino" en el mapa, Usar visible (17).
6. Feedback: números flotantes, barras animadas, curación, pantalla de muerte/victoria con resumen (16, 18).
7. Modo Relato (20) junto con tamaño de letra (18). Es lo que más amplía público con poco código.
8. Pulso (21), una vez cerrados los puntos 1-7 y con simulación de equilibrio hecha.

---

## 4. Diseño concreto de interfaz para 20 y 21

### 4.1 Selector de estilo (creación y Ficha)
- Tarjeta "Cómo quieres combatir", 3 botones de 56 px de alto, ancho 1/3: **Dados**, **Pulso**, **Relato**, con una línea debajo: "Tiras 2d6", "Dados y un golpe a tiempo", "Resuelve sin morir".
- Valor por defecto: **Dados** (baseline para público D&D y para el equilibrio). Primer combate: un recuadro de ayuda de 1 vez "Puedes cambiarlo en Ficha".
- Se guarda en `G.style` y viaja en el guardado.

### 4.2 Barra de timing (modo Pulso)

**Flujo por ronda (2 toques):**
1. Tocar "Atacar". El menú 2x2 se oculta y aparece el panel de pulso (mismo hueco, 150 px de alto, para que nada salte).
2. Tocar el panel para parar la aguja. Los dados (jugador y enemigo) se tiran solos con la animación actual, ya sin pedir "Toca para lanzar". Si hay dados físicos, se pide el valor como hoy.

**Disposición del panel (390 px de ancho, 12 px de margen):**
- Barra: 350 px x 32 px, esquinas de 6 px, borde de tinta. La aguja: línea de 4 px que sobresale 10 px arriba y abajo, con triángulo.
- Toda el área del panel (350 x 150) es el botón de parar. Mínimo 44 px de alto en cualquier caso; aquí supera 140 px. Se pulsa con el pulgar sin precisión.
- Rótulo encima: "Toca para golpear" (16 px).

**Zonas (de izquierda a derecha, % de la barra y píxeles sobre 350):**

| Zona | Ancho | Píxeles | Prob. si paras al azar | Efecto en el ataque | Efecto en lo que recibes |
|---|---|---|---|---|---|
| Guardia | 8 % | 28 | 16 % (las dos puntas) | -3 | daño enemigo -1 (mín. 1) |
| Flojo | 10 % | 35 | 20 % | -2 | sin cambio |
| Normal | 13 % | 45 | 26 % | 0 | sin cambio |
| Certero | 14 % | 49 | 28 % | +1 | sin cambio |
| Crítico | 10 % | 35 | 10 % (centro) | +3 y +1 de daño | sin cambio |

Orden en la barra: Guardia, Flojo, Normal, Certero, **Crítico**, Certero, Normal, Flojo, Guardia (simétrico, el centro es lo mejor y los extremos son prudentes).
- Valor esperado con parada aleatoria: -0,3 al ataque. Un jugador atento que apunte al centro obtiene alrededor de +1 a +1,5. Por eso hay que volver a simular el equilibrio.
- Se suma a `pa` en `attack()`: `pa = 2d6 + stat + arma + afinidad + mod_pulso`. El daño recibido en guardia es `max(1, d - armadura - 1)`.

**Velocidad y tolerancia:**
- Aguja en onda triangular (velocidad lineal, no senoidal, así las probabilidades son legibles): recorrido de un extremo al otro en **1 400 ms** (250 px/s). Enemigos más fuertes: 1 400 ms - 40 ms por cada punto de habilidad por encima de 5 (Carroñero 1 400, Mastín 1 360, Hollin 1 280). Nunca por debajo de 1 100 ms.
- Compensar la latencia táctil: leer la posición con la marca de tiempo del evento `pointerdown` menos 60 ms.
- Posición y sentido iniciales aleatorios en cada ronda, y +-10 % de variación de velocidad, para que no se pueda tocar "de memoria" por ritmo.
- Si no se toca en 2 recorridos completos (~2,8 s), se detiene sola donde esté. Nunca se queda colgado.

**Feedback visual:**
- La zona acertada se ilumina y sube un rótulo de 22 px (Cinzel) sobre la barra: "Crítico", "Certero", "Normal", "Flojo", "Guardia" durante 700 ms.
- Distinción sin depender del color: cada zona tiene un patrón de trazos (Guardia: escudo pequeño; Flojo: líneas finas cruzadas; Normal: liso; Certero: rayas oblicuas; Crítico: estrella dorada) y su nombre se lee en la barra a 11 px.
- Parada de 80 ms ("hit-stop") en Certero y Crítico: ambas figuras se congelan y luego sacuden. Crítico añade un destello blanco 120 ms sobre la tarjeta del enemigo y número de daño en dorado.
- Guardia: la figura del jugador se inclina hacia atrás y aparece un icono de escudo junto al nombre; el número que recibes sale como "-1 guardia".
- Chip persistente "+1 certero" junto al total de los dados en el overlay, para ver cómo cuenta.

**Feedback háptico** (`navigator.vibrate`, solo si existe y el ajuste "Vibración" está activo; iOS Safari no lo soporta, así que nada depende de él):
- Flojo: 8 ms. Normal: 12 ms. Certero: 25 ms. Crítico: [30, 40, 60]. Guardia: [10, 30, 10]. Sin vibración al cruzar zonas (cansa y gasta batería).

**Accesibilidad y alternativa sin timing:**
- Selector Dados/Pulso/Relato: quien no quiera timing juega con dados idénticos a hoy.
- "Pulso asistido" en Ficha: la aguja va a la mitad de velocidad (2 800 ms por recorrido) y las zonas Certero y Crítico se ensanchan un 40 %. Para manos que tiemblan o pantallas lentas.
- `prefers-reduced-motion` o "Reducir movimiento": en vez de aguja, tres botones de 56 px, "A la defensiva" (guardia), "Normal" y "A fondo" (+1 ataque, +1 al daño que recibes). Misma lógica, sin movimiento.
- Un toque simple, sin mantener ni arrastrar. `aria-live="polite"` anuncia la zona y el resultado.
- El texto y el patrón de cada zona garantizan que no se depende del color.

**Repetitividad (la crítica a Lone Wolf):**
- Solo afecta al ataque (no a magia, huir, mochila). El preludio tiene 4 combates y 2-4 rondas cada uno, ~12 paradas en total: no llega a cansar.
- Variedad barata: velocidad por enemigo, posición/sentido aleatorios, y variación de velocidad por ronda.
- Para la saga (no ahora): zonas distintas por arma (daga: crítico ancho y certero estrecho; hacha: aguja lenta y Crítico +2 de daño) y por enemigo.
- Riesgo de equilibrio: el pulso dado a un jugador hábil sube su ventaja. Por eso el valor base de las simulaciones es el modo Dados, y el pulso se afina para que el jugador medio quede en 0.

**Esfuerzo:** Pulso medio (1 panel nuevo, 1 `requestAnimationFrame`, 25 líneas en `attack()`); Relato bajo-medio (flag `G.style`, 4 ramas en motor: combate, huida, pruebas, daño de entorno); selector bajo.

---

## 5. Una duda solo del dueño

**¿Quieres que el modo Relato tenga el mismo valor para los "finales vistos" y el diario que el modo Dados, o debe quedar marcado aparte ("visto en Relato")?** Cambia cómo se presenta la galería y cuánto "logro" tiene terminar el libro sin riesgo de muerte; yo lo marcaría aparte, pero es una decisión de identidad del juego.
