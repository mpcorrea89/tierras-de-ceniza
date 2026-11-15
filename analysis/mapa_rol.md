# Mapa como navegación principal: opinión de rol

Simulación: `analysis/prueba_rpg/mapa_sim.py` (1 500 partidas por celda, sin tocar el proyecto).

## Veredicto: HÍBRIDO, y solo en la saga

- **Preludio: NO cambiar.** El equilibrio que medí depende de que la ruta controle qué enemigos ves y cuándo. Hay 2 combates obligatorios y 2 opcionales, y ninguno es aleatorio.
- **Saga: HÍBRIDO.** El mapa elige el destino (toque en hexágono). Dentro de cada lugar se mantiene la sección con texto y opciones. Los puntos clave (jefes, escenas, tienda) siguen siendo secciones fijas.
- **Para el preludio, una versión mínima sí vale:** que tocar un hexágono visitado cuente como un "ve al N" (ya existe como viaje rápido). Sin coste, sin encuentros. Es mejora de interfaz, no de reglas.

## Qué aporta

- Sensación de mundo y exploración libre, que es lo que hizo especial a Sorcery! (el mapa como medidor de progreso, según su autor).
- Decisiones de ruta con coste (comida y peligro), que hoy no existen.
- Rejugabilidad: el orden de lugares cambia.

## Qué rompe

1. **Control de dificultad.** Hoy sabes qué enemigo viene. Con encuentros aleatorios, el jugador débil se encuentra más combates y el hábil los esquiva.
2. **Economía.** No hay experiencia, así que farmear solo da oro (~3 por encuentro), y el oro hoy no tiene sumidero (ya medido: ganancias de ~35, gastable ~14). Farmear no rompe la fuerza del personaje, pero sí infla el oro y se convierte en un "no hay nada que hacer".
3. **Recursos.** Con movimiento libre, la comida y el Aliento (4 por partida) se gastan en caminar, no en decidir. Mi simulación lo cuantifica abajo.
4. **Orden de jefes.** Con mapa libre, el jugador puede ir a Hollin antes de buscar el aceite. Hay que bloquearlo con requisitos (como ahora §31 exige aceite).
5. **Escritura.** 65 secciones con 1-3 salidas cada una se reescribirían como hexágonos con varios eventos: coste de contenido alto.

## Reglas propuestas (saga)

**Coste de movimiento (por hexágono nuevo o ya visitado):**
- Terreno llano y camino: **0,25 de comida** (1 ración por 4 hexágonos). Sin ración, **−1 PV cada 4 hexágonos** (como el `meal.penalty` existente, pero 1 en vez de 3).
- Terreno difícil (ceniza profunda, costa rocosa): **0,5**.
- Viaje rápido entre lugares ya visitados: **gratis** si hay camino sin enemigos pendientes; si no, cuenta los hexágonos.
- Las secciones de interior (faro) no cuestan comida: es la parte de ruta controlada.

**Contador de peligro:**
- +1 por hexágono nuevo al aire libre (+2 en terreno difícil, +0 en interior y caminos explorados).
- Al llegar a **4**: encuentro y el contador vuelve a 0. Cualquier lugar seguro (refugio, interior) lo pone a 0 y **no cuenta al entrar**.
- Tabla por `@terrain` (d6): **costa**: 1-3 Merodeador (hab 4/6 PV/daño 2), 4-5 Carroñero (5/8/2), 6 evento sin combate. **bosque/ceniza**: 1-2 Merodeador, 3-5 Sombra reducida (5/7/3), 6 botín.
- **Los enemigos de azar nunca superan hab 5 / 8 PV / daño 3.** Los jefes quedan fuera del azar.
- Tope de **3 encuentros aleatorios por zona** y ninguno después de §28 (cerca del faro): así se acota el desgaste.

**Descanso:**
- Solo en lugares marcados (`@rest`): campamento, refugio. Cuesta **1 ración** y cura **+6 PV**, una vez por lugar. Sube el contador de peligro en +2.
- En sitios no seguros, descansar es una prueba (Aguante o Destreza) y puede traer encuentro.
- Sin descanso gratuito (sería curación infinita).

## Simulación: cuánto pesa el desgaste antes de los jefes

Política razonable; hasta 8 encuentros aleatorios de la tabla anterior entre la tienda y el Mastín. La victoria cuenta Mastín y Hollin (§41), con capa, 2 raciones, Aliento y sin Orsa.

| Encuentros antes del Mastín | Guerrero hacha | Equilibrado | Ágil |
|---|---|---|---|
| 0 (como hoy) | 85 % | 97 % | 100 % |
| 2 | 78 % | 94 % | 100 % |
| 4 | 72 % | 94 % | 100 % |
| 6 | 64 % | 90 % | 100 % |
| 8 | 48 % | 83 % | 100 % |
| 4 + descanso (+6 PV por ración) | 71 % | 93 % | 100 % |
| 4 con enemigos fuertes (hab 6/9 PV/daño 3) | **20 %** | **64 %** | 100 % |

Lecturas:
- Con enemigos de la tabla (hab ≤5), cada **2 encuentros cuestan ~6 pp** al Guerrero y ~2 al Equilibrado. Cuatro encuentros mantienen el 94 % del Equilibrado. El rango razonable es 2-4 por partida.
- Con enemigos fuertes el sistema colapsa (Guerrero 20 %): **el techo de la tabla aleatoria es un parámetro crítico**.
- El descanso a costa de una ración **no ayuda** (−1 pp): la ración vale lo mismo en combate (4 PV gratis). Para que descansar tenga sentido, el campamento debería dar **+6 PV sin gastar ración** pero ser escaso (máx. 1 por zona), no ilimitado.
- Ágil (D≥5) no nota nada: otra vez la Destreza lo satura todo. Si hay mapa libre, esta debilidad del diseño se amplifica, así que conviene el paquete de equilibrio antes del mapa.
- Los encuentros dan ~3 oro cada uno (12 con 4). Sin sumidero en la saga, ese oro no sirve; hay que añadir la venta o compra (punto 14) antes de añadir encuentros.

## Esfuerzo

| Parte | Esfuerzo |
|---|---|
| Hexágono táctil = "ve al N" en lugares visitados (preludio) | **Bajo** (motor ya tiene viaje rápido) |
| Coste de comida por movimiento, contador y tablas por terreno | **Medio** (motor: contador, tabla, `@rest`; datos: tablas) |
| Reescribir el libro como lugares con eventos libres | **Alto** (contenido) |
| Reequilibrar jefes y economía con el mapa libre | **Medio-alto** (nuevas simulaciones, requisitos de orden) |

## Riesgos

1. **Desequilibrio por varianza:** más combates = más muertes aleatorias. Con mi tabla, Guerrero pierde 6 pp por cada 2 encuentros. Mitigación: tope de 3 por zona y techo hab 5.
2. **Farmeo de oro e inflación:** no hay XP, pero el oro se acumula. Mitigar con tope por zona, no con sumideros nuevos todavía.
3. **Orden de jefes:** requisitos en datos (aceite, llave) para Hollin y Mastín.
4. **Repetitividad:** la crítica a los librojuegos con combate. Con encuentros genéricos se acusa de relleno; mejor eventos con texto que combate.
5. **Preludio de tarde:** 1-2 h con 65 secciones es una promesa de lectura corta; con mapa libre, la duración se vuelve impredecible.

## Duda para el dueño

¿Quieres que explorar **tenga riesgo** (encuentros, comida) o que el mapa sea solo una **forma cómoda de elegir adónde ir**? Con riesgo gana la sensación de mundo, pero entra el desequilibrio y el modo relato necesitaría apagar los encuentros. Sin riesgo es barato y seguro, y se puede hacer ya.
