# Informe de diseño: "El último faro" (MetaLibroEngine) — equilibrio, economía, agencia y reglas

Datos: 300 partidas del bot (sim_300), Monte Carlo original, y un port a Python del motor (`analysis/py/`) validado contra el motor real (combates aislados: 40 casos x 800 tiradas, desviación <=4 pp salvo 2 casos dentro del ruido; rutas completas: Python y JS real coinciden dentro de ~3 pp). Todo lo escrito está en `analysis/py/` y `analysis/libro_cenizas_propuesta.txt`; no se tocó libro, motor ni datos originales.

## 0. Advertencias sobre los datos originales (sesgos del bot)
| Sesgo | Efecto |
|---|---|
| Los 4 personajes del bot suman 15-17 puntos de atributos; el punto-buy real da 18 (base 1 x4 + pool 14). | Subestima al jugador real. |
| El bot nunca visita la tienda (§46-50), ni pesca, ni alijo. Roba al marinero siempre. | Gasta 0 de oro; sus 49 monedas finales (media) son inútiles. |
| Lanza Brasa 1 vez por combate y nunca Aliento cálido. | No ve que la magia domina. |
| En §17 fuerza la tirada a 1+1: solo Ilse (D6) la supera y se salta la Sombra. | Ilse 90,7 % vs Garrit 57,3 % con estadísticas de combate idénticas (ataque y daño iguales): artefacto, no diseño. |
| Los 700 intentos de la corrida previa "huyen" del jefe. | Huir de Hollin = muerte, cifras bajas. |

## 1. Equilibrio de combate
### 1.1 Resultado del bot (300 partidas, victoria = llegar a §35)
| Arquetipo (F/D/A/S, espada) | Victoria | Muertes |
|---|---|---|
| Brenna Equilibrado 4/4/4/3 | 56,0 % | |
| Tomás Guerrero 6/3/5/3 | 68,0 % | |
| Ilse Ágil 2/6/4/3 | 90,7 % (artefacto §17) | |
| Garrit Mixto 3/5/4/4 | 57,3 % | |
| Total | 68 % | §30 Mastín 53, §41 Hollin 37, §21 4, §27 2 |

Victoria por combate sobre combates terminados (sin huidas), bot: Sombra §21 97-99 %; Carroñero §27 100 %; Mastín §30 Brenna 86, Garrit 90, Tomás 94, Ilse 97; Hollin §41 Brenna 78, Garrit 83, Tomás 80, Ilse 96. El bot huye mucho de la Sombra (50-65 huidas) y del Mastín (14-34).

### 1.2 Combate aislado a vida completa (DP exacto; "PV perdidos" = media en victorias)
| Arquetipo | Sombra | Carroñero | Mastín | Hollin §33 (12 PV) | Hollin §41 (9 PV) |
|---|---|---|---|---|---|
| Equilibrado 4/4/4/3 | 94 % | 99 % | 81 % | 36 % | 59 % |
| Guerrero 6/3/5/3 hacha | 87 % | 96 % | 67 % | 41 % | 41 % |
| Guerrero con espada | 96 % | 99 % | 87 % | 67 % | 67 % |
| Ágil 2/6/4/3 = Mixto 3/5/4/4 | 96 % | 100 % | 86 % | 63 % | 63 % |
| "Débil" 1/2/3/1 (no creable: suma 7) | 63 % | 79 % | 19 % | 5 % | 15 % |
Con Capa (armadura 1): Equilibrado 99/100/94/59/79 %; Ágil 100/100/97/85/85 %.

Probabilidad por ronda para Equilibrado (golpeas / te hieren / empate): vs Mastín 34/56/11; vs Hollin 24/66/10. Ganas por umbral de daño (2-3 impactos), no por dominio de ronda.

### 1.3 Pico de dificultad y peso del jefe
- Solo hay 2 combates obligatorios (Mastín §30, Hollin). Toda la partida (19 secciones mínimo, 29-32 en ruta informada) es sin riesgo hasta el final.
- Con ruta informada (Equilibrado, melee, sin hechizos): Hollin causa 95 % de las muertes con Capa+Cecina y 82 % sin tienda; Mastín el resto.
- Hollin §41 en ruta: 90 % de victoria con Capa (89,2 % global), 5,7 PV perdidos de media, 7,8 rondas. Sin Capa ni comida extra: 60,7 % global.
- Morir cuesta ~50 pasos (bot) porque no hay punto de control: muerte en §41 tras 30 secciones sin riesgo.
- Acertijo §32: "Una brasa" -> §41 (Hollin 9 PV, +4 vida); "La luz"/"El calor" -> §33 (12 PV). Responder mal baja la victoria del Equilibrado de 91 % a 73 % (con tienda) y de 61 % a 36 % (sin tienda). Es una penalización sana y descubrible.

### 1.4 Efectos de armadura, hechizos y comida (Equilibrado 4/4/4/3 espada, 5000 partidas por celda)
| Estrategia | Victoria |
|---|---|
| Melee, sin tienda (base) | 60,6 % |
| + Capa (8 oro) | 85,2 % (+24,6) |
| + solo Cecina (todo el oro) | 70,0 % (+9,4) |
| + Capa + Cecina | 89,9 % |
| + Pociones (5 oro) | 60,1 % (~0) |
| + Aliento cálido entre lugares | 67,9 % (+7) |
| Brasa 1 vez por combate (sin tienda) | 84,9 % (+24) |
| Velo de humo (cast 1/combate) | 65,5 % (+5; neto de coste ~+1 PV) |
| Brasa 1 + Capa + Cecina | 98,0 % |
| Brasa/Llama del Faro a discreción (+Aliento) | **100 % en todos los arquetipos, incluso "Débil" y sin tienda** |

Causa estructural (verificada en el motor): lanzar un hechizo de ataque y comer NO consumen el turno; el enemigo no contraataca. Brasa = 5 daño por 2 PV; Llama del Faro = 4 daño por 1 PV. Matar a Mastín (10) cuesta 4 PV, a Hollin (12) 6 PV (3 PV con Llama), sin tirada. Aliento cálido es +4 PV netos una vez por *lugar*, así que se puede reaprovechar en decenas de lugares. Las HP totales de los enemigos obligatorios (22) son pequeñas frente a la reserva de PV (12-26) más curas.

### 1.5 Huir
- Huir de Hollin (`flee=40`) cuesta 2 PV y lleva a §40 = muerte. El botón "Huir (-2 de vida)" se muestra igualmente: trampa de interfaz.
- Huir de Mastín/Carroñero/Sombra restablece la vida del enemigo, cuesta 2 PV y deja curar; en simulación (huir de Mastín a <=25 %) 60,4 % vs 60,6 %: sin efecto neto. Sin valor táctico real.

## 2. Economía
### 2.1 Oro
| Fuente | Valor esperado |
|---|---|
| Inicio | 10 |
| Cadáver 1d6 (§3, §7, §24) | 3,33 cada uno (1/6 trampa: -1 PV, 0 oro); +floor(Suerte/4) en 5/6 de casos |
| Botín §21 "1d3" | en realidad 1d6 (el motor ignora el tamaño del dado: `lt.s` no se usa) = 3,33 |
| Botín §27 (1d6) | 3,33 |
| Cofre §26 | +12 |
| Marinero | +5 (ayudar) o +8 (robar) |
| Pesca muelle | +4 (83 % con Suerte 3) |
| Hollin (2d6) | 7, pero ya terminó el juego |
Total de una partida completista: ~44 (rango 22-58). 

Sumideros: Capa 8, Poción 5, Cecina 2. La tienda solo es alcanzable en el inicio (§3->§2->§46); no existe ningún camino de vuelta desde el interior del faro. Oro disponible al llegar a la tienda: 13,4 de media (rango 10-16). Consecuencia: **~70 % del oro de la partida (unos 30 de 44) no se puede gastar nunca**, incluidos los 12 del cofre, el marinero, la pesca y el botín de Hollin. El bot terminó con 49 de media sin usar.
Decisión real de compra: Capa (8) siempre primero; el resto en Cecina (2 oro = 4 PV). La Poción de calor (5 oro, 4 PV) está dominada por la Cecina (2 oro, 4 PV); solo sirve como objeto de misión, pero el cofre ya da una gratis.

### 2.2 Vida y comida
Fuentes de PV: Provisión inicial 4, Poción del cofre 4, Cecina 4 c/u, Pescado 4 c/u (x2), Aliento +4 neto por lugar, Ember +4 (en §41). Comer en combate es acción gratuita (sin respuesta del enemigo), por lo que el umbral de comer (25 %, 40 % o 60 %) no cambia nada (90,8 % en los tres). Sobrante medio de comida en ruta informada al ganar: 1,8 raciones; sin tienda: 0,9. La comida sobra con tienda y escasea sin ella.
Al entrar en Mastín el jugador llega con 17,7/18 PV: no hay desgaste previo. La gestión de recursos solo importa dentro de los 2 combates finales.

### 2.3 Objetos y mochila (límite 12)
| Objeto | Uso real | Veredicto |
|---|---|---|
| Linterna | Ninguna opción la exige | Sin uso |
| Medallón | Abre §20 desde §15 y alternativa a Aceite en §31 | Útil: evita el combate opcional de la Sombra |
| Llave de latón | Cofre (Poción + 12 oro) | Poco: el oro no se gasta |
| Aceite de ámbar | Gratis en §29, adyacente a §28; alternativa al Medallón en §31 | Redundante con el Medallón (misión sin dificultad) |
| Llave de Orsa | Solo final §37 | Necesaria para 1 de 4 finales |
| Llama del Faro | 4 daño/1 PV; solo útil para mago | Marginal en melee (0 pp) |
| Capa gruesa | -1 daño enemigo | Dominante: +24,6 pp |
| Poción tienda | = comida | Dominada por Cecina |
| Mapa del tesoro | El objeto no hace nada (lo hace la pista) | Sin uso |
| Caña | 2 pescados (+8 PV) | Útil sólo con viaje largo |
| Arpón (lanza, daño 4, ataque 0) | Lanza corta es (+1, 3). Con arma de otra afinidad el ataque cae 4 | Equilibrado con espada: **0 %** vs 74 % con la espada; solo es -19 pp (F4D4) o -3 pp (F2D6) con afinidad lanza. Objeto trampa |
Sin uso mecánico: pistas `botella`, `rumor_contrabandista`, `orsa_viva`, `orsa_consejo`, `orsa_pacto`, `marinero_muerto`; §9 es un señuelo sin coste; §24 sólo se alcanza huyendo.
Mochila: máximo 8-9 objetos en ruta informada; completista llega a 12 y pierde 3,5 Pescados de media (sólo comida). No hay riesgo real de perder llaves salvo comprar >=8 Cecinas. El límite 12 casi no actúa.

## 3. Progresión y agencia
### 3.1 Builds (344 distribuciones legales de 18 puntos, espada, 400 partidas c/u)
| Destreza | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Victoria media, sin tienda | 31 | 28 | 60 | 57 | 82 | 80 | 94 | 93 |
| Victoria media, Capa+Cecina | 63 | 60 | 89 | 88 | 98 | 97 | 100 | 100 |
Suerte (media): S1 87 %, S4 71 %, S8 41 % sin tienda; es una estadística "basura" (sólo +floor(S/4) oro y 2 pruebas de pesca triviales). Aguante 1->8: 71 -> 58 %. Fuerza: 4 basta (daño 5 = 2 impactos a 9-10 PV; F6 sólo importa contra Hollin de 12 PV). **Build dominante**: D7 (ataque 7 con espada), F1-4, A moderada, S1: ~99-100 %. Peor build legal: 1/1/8/8 = 32 % (con tienda), 7-10 % sin tienda. 65 % de los builds superan el 90 % con tienda; 31 % de builds <=50 % sin tienda.
### 3.2 Armas
Atributos de arma (ataque, daño): espada 0/3, arco 0/3, lanza +1/3, daga +1/2, hacha -1/4, maza -1/4. La lanza domina estrictamente a espada, arco y daga; hacha y maza son idénticas y pierden 17-35 pp. Equilibrado: espada 92 %, hacha 64 %, lanza 99 %, daga 95 % (con tienda); sin tienda 62/29/88/67. El daño extra casi no cuenta porque los PV enemigos (8-12) se agrupan en tramos de 2-3 impactos.
### 3.3 Hechizos
De los 6 visibles, sólo Brasa y Aliento cuentan; Velo es +1 PV neto (65,5 vs 60,6 %); Llama guía, Voz de las cenizas y Vista de ámbar no se referencian en ninguna opción del libro. La elección "3 de 6" es trivial.
### 3.4 Decisiones: tamaño de efecto (Equilibrado, victoria)
| Decisión | Efecto |
|---|---|
| Comprar Capa | +24,6 pp |
| Usar Brasa | +24 pp (hasta 100 % a discreción) |
| Responder bien al acertijo | +18 a +25 pp |
| Estadísticas (D1-2 vs D7) | 30 -> 94 % |
| Arma (hacha vs lanza) | 29 -> 88 % |
| Pelear contra la Sombra (§17 fallo) | -7 (con tienda) a -14 pp (sin tienda); sin recompensa |
| Misión marinero (ayudar) | -10 pp; con pesca x2 -3 pp; robar -3 pp |
| Pesca + Arpón + Aceite + Orsa (Llama) | ~0 pp |
Las misiones opcionales tienen valor neto <= 0 para quien las hace: cuestan la Poción (4 PV) y el combate del Carroñero (PV) y devuelven oro inútil y objetos nulos. Orsa sólo aporta el final §37 y una Llama innecesaria.
### 3.5 Rejugabilidad
59 secciones, 27 con >=2 destinos, 19 lineales. Ruta mínima 19 secciones; informada 32; completista 45. Cuatro finales (36 pacto, 37 liberar -requiere Llave-, 38 farero, 39 aliarse) y una muerte; los cuatro finales son victoria y se eligen sin condicionar a nada previo salvo la llave. Pocos caminos con consecuencias mecánicas; rejugar da contenido nuevo pero no un reto distinto.

## 4. Reglas
- Combate: 2d6 + (ceil(D/2)+1) + arma + afinidad(+-2) contra 2d6 + habilidad. Ataque efectivo del jugador 2-5 + arma +-2; enemigos 5-7. Empate (~10 %) no hiere.
- **Paridad desperdiciada**: D1=D2, D3=D4, D5=D6, D7=D8 en ataque; F2=F3, F4=F5, F6=F7 en daño. Un punto en cada par es dinero tirado, y no se avisa. La interfaz dice "Destreza se suma al ataque" y "+1 de daño cada 3 puntos"; en realidad es ceil(D/2)+1 y floor(F/2) (`dmgDiv=2`).
- Destreza sube a la vez ataque y defensa (en oposición, cada punto reduce los golpes recibidos): domina a Fuerza y Aguante.
- Pruebas: 2d6 + estadística completa (1-8) contra objetivo 7-8, escala distinta del combate (que usa D/2). Con objetivo 7 todo S>=5 pasa siempre; objetivo 8 desde 6. P(éxito): obj 8 con stat 1/3/5 = 58/83/97 %; obj 7 = 72/92/100 %. Sólo 3 pruebas en el libro (§17 D8, §53 S7, §57 S8), así que cuatro estadísticas casi no se prueban nunca. §9 "forzar la puerta" narra una prueba de Fuerza que no existe.
- Bug: `1dN` ignora N (todo es d6); en un dado único, sacar 1 = trampa (-1 PV, sin oro).
- Rachas/muerte súbita: no hay muerte instantánea salvo Hollin+huir. Daño máximo por ronda 3 (2 con Capa), PV mínimo 12, así que perder 4 rondas seguidas mata sólo a un build A1. El riesgo es de varianza acumulada en una única pelea decisiva (Hollin: 24 % de ganar ronda, 66 % de perderla para el Equilibrado); fallar cuesta ~50 pasos de repetición.

## 5. Propuestas priorizadas
| # | Cambio exacto | Impacto esperado (Equilibrado) | Esfuerzo |
|---|---|---|---|
| 1 | **Hollin habilidad 7 -> 8** en §33 y §41 (PV iguales) -- ya aplicado en `libro_cenizas_propuesta.txt` | Novato 60 -> 36-40 %; informado 89 -> 71-73 % (media de 344 builds: novato 66 -> 48, informado 86 -> 72) | Bajo |
| 2 | **Recortar la magia**: Brasa 5 daño/2 PV -> **4/3**; Llama del Faro 4/1 -> **3/2**; **máx. 2 hechizos de ataque por combate** (1 línea en `castSpell`) | Mago+Capa 100 -> 89,5 %; mago sin tienda 100 -> 73 % (motor real, n=400); melee informado queda en 71 %, así que la magia da ~+0-15 pp en lugar de invulnerabilidad | Bajo-medio |
| 3 | **Reconectar la tienda**: en §10 añadir "Rodea los cimientos hasta el sendero oculto, ve al 2" (y desde §2 a §46 ya existe); precio Capa 8 -> 10, Cecina 2 -> 3, quitar la Poción de tienda o ponerla a 6 y curar 6 (`heal` en el ítem) | Convierte ~30 de oro inútil en decisión; con cofre (12) el jugador puede reabastecerse (+1,5 pp por Cecina) | Bajo (texto) |
| 4 | **Armas v2** (ataque, daño): espada 0/3, arco 0/3, lanza **0/4**, daga **+1/1**, hacha **0/4**, maza **0/4** | Rango de victoria entre armas 66-71 % (DP, con Capa) en vez de 47-86 %; elimina la trampa hacha/maza | Bajo (JSON) |
| 5 | **Quitar `flee=40`** de §33 y §41 (o texto honesto) | 0 pp; suprime el botón-suicida | Bajo |
| 6 | **Rebalancear misiones**: marinero devuelve +1 Cecina equivalente (Pescado) sin pedir la Poción del cofre; cambiar el Arpón (`lanza,4`) por *Peto de lona encerada* armadura 1 acumulable o por "+1 ataque" (nuevo `atk`), y dar un uso real al Mapa | De -10 a +5 pp de valor neto | Medio |
| 7 | **Sombra opcional**: añadir recompensa (p. ej. +1 Cecina o pista) o eliminar el §17 señuelo; hoy cuesta -7 a -14 pp | +7-14 pp para quien lo elige | Bajo |
| 8 | **Corregir texto/docs**: Fuerza "daño = arma + floor(F/2)", Destreza "ataque = ceil(D/2)+1 (impares rinden igual que el par siguiente)", `1d3` = d6 o implementar `lt.s`; mostrar tramo de parada | Evita builds malos: ~45 % de los builds desperdician puntos | Bajo |
| 9 | **Suerte con función**: +3 pruebas de Suerte con objetivo 8-9 (p. ej. trampa del cadáver, §11, §9) y 1 prueba de Fuerza 8 en §9; o hacer que Suerte >= 5 gane los empates | Suerte deja de ser stat-basura (S1 87 % vs S8 41 %) | Medio |
| 10 | **Punto de control** en §31 (antes del jefe): reintentar con vida restaurada y recursos del estado, o añadir 1 combate obligatorio previo (Carroñero) para repartir el riesgo | Reduce el coste de morir de ~50 pasos a ~5 | Medio |

### Validación de las propuestas 1+2 (motor real vs. Python, estadísticas Equilibrado/Guerrero/Ágil con espada)
| Jugador | Antes (JS real) | Después (JS real) | Después (Python) |
|---|---|---|---|
| Novato (melee, sin tienda) | 59/68/66 % | 41/41/43 % | 39/46/43 % |
| Informado (Capa+Cecina) | 89,5/92,8/95,2 % | 71,0/76,5/81,8 % | 72,6/76,1/81,9 % |
| Mago+Capa | 100/100/100 % | 89,5/95,2/97,2 % | 88/91/97 % (T1) |
| Mago sin tienda | 100/100/100 % | 73,0/69,0/90,5 % | 65/71/84 % (T1, solo Brasa) |
Efecto sobre builds (344 distribuciones): victoria media 66 -> 48 % (novato) y 86 -> 72 % (informado) con la propuesta 1.

## 6. Archivos
- `analysis/libro_cenizas_propuesta.txt`: copia de `libro_cenizas.txt` cuyo **único cambio** es la habilidad de Hollin en §33 (`7 | 12 | 3` -> `8 | 12 | 3`) y §41 (`7 | 9 | 3` -> `8 | 9 | 3`). Los cambios de magia (propuesta 2) se probaron como parches en memoria sobre el motor, no están en el libro.
- `analysis/py/`: motor Python (`engine.py`), políticas (`policy.py`), DP exacto (`dp.py`), validadores (`validate_js.py`, `validate_full_js.py`) y resultados `.json`.
