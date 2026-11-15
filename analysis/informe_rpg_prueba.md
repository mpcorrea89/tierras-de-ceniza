# Informe de prueba: "El último faro" (v2)

Archivo probado: `dist/MetaLibro_beta_cenizas_v2.html`, libro `books/cenizas.txt`, reglas `ashlands.json`. No se modificó ningún archivo del proyecto. Scripts y datos en `analysis/prueba_rpg/`.

Método:
- 4 partidas completas con el motor real (Playwright, 390x800). Las decisiones las tomó una política explícita mía, no clics uno a uno. Los dados usan `rollDie()` real, sin la animación.
- Una prueba aparte con clics reales de DOM (crear personaje, saquear, tirar dados, Brasa, mochila). Sin errores de página.
- Más de 100 000 partidas simuladas con la política "razonable": come en combate al 45 % de vida, abre con Brasa, usa Aliento cuando falta 4 o más, compra capa y cecina.
- Tabla principal: 12 000 partidas (3 builds x 4 rutas x 1 000).
- Auditoría de exploits con pruebas deterministas.

Aviso: mi bot juega mejor que una persona media (nunca olvida Aliento ni la capa). Resta 10-15 pp a las tasas para un jugador real.

## 1. Mis partidas

| Partida | Resultado |
|---|---|
| P1 Guerrero F6 D3 A5 S4, hacha, bosque | Victoria. Final 37 (liberar a Ember). 20/20 PV, 36 oro, 78 pasos. |
| P2 Ágil F2 D7 A5 S4, lanza, acantilado | Victoria. Final 38 (farero). 18/20 PV, 33 oro, 63 pasos. |
| P3 Equilibrado F4 D4 A5 S5, espada, bosque | Victoria. Final 39 (aliarse con Hollin). 18/20 PV, 42 oro, 52 pasos. |
| P4 Guerrero, acantilado, sin Aliento ni capa, respuesta "La luz" | Derrota. 4 intentos contra Hollin §33, todos mueren. |

**P1 (bosque, capa y cecina):**
- Oro: 10, +7 en el cadáver de §3, y -10 en la tienda.
- §7: trampa del cadáver, -1 PV.
- Carroñero: ganó en 1 ronda (19 a 16 PV). Saqueo +4 oro. Aliento 16 a 20.
- Marinero: lo ayudó con la poción (+5 oro, caña y mapa).
- Pesca: pez en las rocas; en el muelle pez y +4 oro.
- Mastín: 19 a 13 PV en 4 rondas, luego Aliento a 17.
- Acertijo: "Una brasa".
- Hollin: 2 Llamas del Faro y 4 rondas, de 20 a 12 PV.
- Gastó 4 Alientos. Ganó 36 oro y gastó 10.

**P2 (acantilado, sin tienda, sin Orsa):**
- §17 superada con 19, así que no hubo Sombra.
- Pagó 5 al marinero.
- Pesca rocas y muelle con éxito.
- Mastín: 2 Brasas y un golpe, de 20 a 14 PV.
- Hollin §41: 2 Brasas y un golpe, de 20 a 14 PV.
- Ganó 28 oro y gastó 5.

**P3 (poción y cecina, sin capa):**
- Robó al marinero (+8).
- Mastín: de 17 a 11 PV.
- Hollin: de 20 a 18 PV (2 Llamas del Faro).
- Oro final 42, de los que gastó 7.

**P4 (modo duro):**
- Llegó al Mastín con 11/20 PV, porque no tenía Aliento.
- Pasó el Mastín con 10 PV.
- Respondió mal el acertijo, así que Hollin §33 (hab 8, 12 PV).
- El punto de control lo devolvió a 10 PV y sin comida. Murió 4 de 4 veces. Ver problema 3.

## 2. Tasas de victoria (política razonable, 12 000 partidas)

Victoria = llegar a un final. "1.er intento" = sin reintentar. "Con PC" = hasta 3 reintentos desde §31.

| Build | 1.er intento | Con PC |
|---|---|---|
| Guerrero F6 D3 A5 S4 · hacha | 72,2 % | 91,5 % |
| Equilibrado F4 D4 A5 S5 · espada | 89,5 % | 98,3 % |
| Ágil F2 D7 A5 S4 · lanza | 100 % | 100 % |

| Ruta | 1.er intento (3 builds) |
|---|---|
| Bosque + capa + Orsa | 95,2 % |
| Bosque + capa, sin Orsa | 92,9 % |
| Acantilado + Orsa | 82,4 % |
| Acantilado, sin Orsa | 78,4 % |

Por build y ruta (1.er intento):

| Build | Bosque+capa+Orsa | Acantilado |
|---|---|---|
| Guerrero hacha | 88,0 % | 54,9 % |
| Equilibrado espada | 97,5 % | 80,5 % |
| Ágil lanza | 100 % | 99,9 % |

**Muertes del 1.er intento:** 1 530 de 12 000 (12,8 %).

| Enemigo | Muertes | Parte |
|---|---|---|
| Hollin (§41 casi todas) | 1 163 | 76 % |
| Mastín §30 | 324 | 21 % |
| Sombra §21 | 35 | 2,3 % |
| Carroñero §27 | 7 | 0,5 % |
| Trampa de cadáver | 1 | 0,1 % |

Muerte en el Mastín = fin de partida, porque no hay punto de control antes de §31.

**Combate aislado, vida llena, sin comida ni capa, abriendo con Brasa:**

| Enemigo | Guerrero | Equilibrado | Ágil |
|---|---|---|---|
| Sombra | 91 % | 97,5 % | 100 % |
| Carroñero | 98,5 % | 99,8 % | 100 % |
| Mastín | 79,5 % | 91 % | 99,7 % |
| Hollin §41 | 61 % | 80 % | 99 % |
| Hollin §33 | 41 % | 60 % | 97 % |

Con capa y 1 ración, Hollin §33 sube a 64 % (Guerrero), 82 % (Equilibrado) y 99,7 % (Ágil).

Sin hechizos de ataque, Hollin §41 cae a 41 % (Guerrero) y 45 % (Equilibrado). La magia es casi obligatoria para los builds de melé.

Los combates duran 2-4 rondas, así que son muy binarios.

## 3. Exploits: resultados

**Sin exploit:**
- **Curación infinita:** no. Aliento tiene máx. 4 por partida y 1 por sección, y no se puede lanzar en combate. Comida máx. ~6 raciones. Techo teórico ~40 PV extra.
- **Oro infinito:** no.
  - Cadáveres, botín de combate, cofre, pesca y marinero se pagan una sola vez.
  - La tienda es de un solo uso: comprar de nuevo cobra el oro y no entrega nada (capa x3 = 24 oro por 1 capa; poción x2 = 5 oro perdidos).
  - No hay oro negativo.
- **Repetir pesca:** bloqueada por pistas. §52 y §56 se cierran con éxito o fallo.
- **Hechizos sin coste:** ninguno.
  - Brasa cuesta 3 PV y Llama del Faro 1 PV, y exigen PV > coste.
  - Máx. 2 ataques mágicos por combate, compartidos entre ambos.
  - Llama del Faro no afecta al Mastín.
  - Voz cuesta 1 PV al elegir la opción.
  - Llama guía y Vista de ámbar no hacen nada.
- **Huir:** cuesta 2 PV y reinicia al enemigo con sus PV llenos, sin ventaja.

**Exploits y bugs reales:**
1. **Marinero, doble recompensa.**
   - Robar (§44, +8) y volver a §42 vía §27 permite ayudar (§43) o pagar (§64).
   - Total: +13 oro, mapa y caña, y se gasta la poción.
   - Quedan activas a la vez r_codicia y r_compasion, y q_marinero_ok y q_marinero_fail. Los finales §36 y §37 muestran frases contradictorias.
   - Ayudar y luego robar sí está bloqueado.
2. **Punto de control "fantasma".**
   - El cp se guarda en `localStorage` y `newGame()` no lo borra.
   - Probado: Veterano llega a §31, empieza Novato, "Continuar", muere, y "Volver al punto de control" lo teletransporta como Veterano a §31.
3. **Mochila llena = soft-lock.** Ver problema 1.
4. **Objetos duplicados se pierden en silencio.**
   - Con una Poción de calor comprada, la poción del cofre §26 desaparece. Costó 5 oro, se pierden 4 PV, y sale "Ganas 6 monedas" sin aviso.
   - El segundo Pescado fresco también se pierde.

Otros avisos menores: guardar y recargar antes de una tirada permite repetir dados (inherente al autoguardado). Aliento con la vida casi llena gasta carga por 1 PV de ganancia.

## 4. Fortalezas (5)

1. Reglas legibles y ágiles: 2d6 opuesto y combates de 2-4 rondas. La UI en 390x800 es clara (tarjetas de combate, bandeja de dados, mochila).
2. La magia cuesta vida (Brasa 3 PV por 4 de daño, Aliento +4 netos) con topes que funcionan. Aliento 4 por partida y 1 por sección, y 2 golpes mágicos por combate: ninguno se pudo romper.
3. Decisiones con consecuencias medibles:
   - La capa vale +11-15 pp.
   - La cecina vale +4-6 pp.
   - Visitar a Orsa da Llama del Faro (1 PV por 4 de daño).
   - El acertijo cambia a Hollin entre hab 8/12 PV y hab 7/11 PV (+4 PV).
4. Higiene anti-exploit buena: efectos, botines y pesca de un solo uso, sin curación ni oro infinitos, costes de hechizo correctos.
5. Estructura limpia: 2 combates obligatorios y 2 opcionales, punto de control en el umbral del jefe, 4 finales y banderas que reaccionan al vínculo y a la moral.

## 5. Problemas priorizados (10)

1. **CRÍTICO. Soft-lock por mochila llena.**
   - Causa: límite 12. Los efectos de sección se aplican una sola vez. Si la mochila está llena en §29, el Aceite de ámbar se pierde para siempre y §31 no avanza.
   - Cifra: política "acaparador" (capa, poción y cecina, pagar al marinero, pescar): 200/300 partidas imposibles (67 %). Con arpón, 298/300.
   - Con compras normales: 0/300.
   - También se pierden la Llave de Orsa y el pescado.
   - Inventario máximo posible: 16 objetos.
2. **ALTO. Punto de control de partidas anteriores.**
   - Causa: la clave `:cp` de `localStorage` no se borra al empezar partida.
   - Cifra: reproducido al 100 %.
3. **ALTO. El punto de control te manda a una trampa.**
   - Causa: `toCheckpoint` restaura PV = max(PV, mitad) y el estado de §31 sin comida. Con el aceite, la única salida de §31 es Hollin.
   - Cifra: Hollin §33 con 10 PV y sin comida: 5-13 % (melé). Hollin §41: 29-43 %.
   - Con PV llenos serían 41-60 % (§33) y 61-80 % (§41).
   - P4 murió 4 de 4 veces.
4. **MEDIO. Marinero con doble recompensa.** Ver sección 3. Cifra: +13 oro en vez de +5, y finales contradictorios.
5. **MEDIO. Objetos duplicados que desaparecen sin aviso.** Causa: `item` se descarta si ya hay uno con el mismo nombre. Cifra: -4 PV y -5 oro con comprar poción y abrir el cofre. Ocurre el 100 % de las veces.
6. **MEDIO. La ruta del acantilado es una trampa.**
   - Causa: sin tienda, sin cadáver §3 y sin medallón, así que hay que pasar la prueba §17.
   - Cifra (bosque con Orsa contra acantilado sin Orsa): Guerrero 88,0 % contra 54,9 %. Equilibrado 97,5 % contra 80,5 %. La capa sola vale +15 pp. Sombra mata 14 y 19 veces en 1 000 en las variantes Guerrero/A.
7. **MEDIO. Builds: Destreza domina y Fuerza y Suerte son casi inertes.**
   - Causa: el ataque suma ceil(D/2)+1 y el daño floor(F/2). Con Brasa y Llama del Faro quitando ~8 de 11-12 PV, el daño de arma y Fuerza dejan de importar.
   - Cifra: con D5, F2 contra F6 da 99,4 % contra 99,5 %. Con D>=5 se gana ~99 % con cualquier otra distribución.
   - Puntos desperdiciados: D4 es igual a D3, D6 a D5, D8 a D7. F3 es igual a F2.
   - Armas: lanza y daga ganan 99 %, espada y arco 95 %, hacha y maza 80-84 % (atk -1 = -15 pp).
   - Arco duplica a Espada y Maza duplica a Hacha. Lanza supera estrictamente a Daga, a Espada y a Arco.
   - Texto de reglas erróneo: la descripción de Fuerza dice "cada 3" y el motor usa 2. La de Destreza no avisa de que se divide a la mitad.
8. **BAJO. 3 de 6 hechizos son elecciones muertas o trampa.**
   - Llama guía y Vista de ámbar no hacen nada. Voz solo da una pista (§66). Velo cuesta 2 PV para evitar un golpe de 3 (2 con capa): valor esperado <= 0.
   - Cifra (Equilibrado): Brasa+Aliento+Velo 95,3 %; sin ataque 81,3 %; sin curación 89,0 %; ninguno útil 78,3 %. Guerrero: 79 % contra 54 %.
9. **BAJO. Oro sin sumidero.**
   - Causa: la tienda cierra al entrar al faro.
   - Cifra: gana ~35 (bosque) o ~31 (acantilado), pero solo ~14 son gastables (10 inicial + ~4 de §3). Del 60 % al 100 % del oro no se gasta (media final 35-41).
   - Oferta: capa 8 + cecina 2 = 10 = oro inicial exacto, sin tensión.
   - Poción (5) la domina la cecina (2) y el cofre ya da una. Rumor (3) es redundante: el diario §22 da la misma pista.
10. **BAJO. Riesgo concentrado en Hollin.**
    - Cifra: 76 % de las primeras muertes. Responder mal el acertijo baja la victoria 20 pp (Guerrero 61 % a 41 %).
    - Las primeras ~28 secciones son casi sin riesgo.

## 6. Cambios de equilibrio propuestos (valores exactos)

**Datos (`ashlands.json` / `cenizas.txt`):**
1. `inventoryLimit`: 12 a **16**.
2. Hacha `atk`: -1 a **0**. Maza `atk`: -1 a **0**.
3. Velo de humo `cost`: 2 a **1**.
4. §25: "Baja a la bodega por la trampilla, ve al 27." pasa a **"Si no sabes la pista m_tripulacion, baja a la bodega por la trampilla, ve al 27."** Cierra el exploit del marinero con una línea (m_tripulacion se activa al entrar a §42).
5. §6: añadir `@item armor Capote de marinero | 1`, más una frase ("una capa de marinero colgada de un mástil roto"). No se apila con la capa de la tienda. Compensa la ruta A.
6. §33 Hollin: hab 8 a **9**. §41 Hollin: hab 7 a **8**. Solo junto con el cambio 2, para conservar la tensión.
7. Texto de Fuerza: "+1 de daño cada 2 puntos". Texto de Destreza: "+1 de ataque cada 2 puntos".

**Motor (`template.html`), líneas pequeñas:**
- `toCheckpoint`: `g.hp = Math.max(g.hp, Math.ceil(g.maxHp/2))` pasa a `g.hp = g.maxHp`.
- `newGame`: añadir `localStorage.removeItem(bkey()+':cp')`.
- `applyEffect` de tipo `item`: no descartar los de tipo `food` con el mismo nombre. Con el cambio 1 hay hueco para 16.

**Efecto simulado (1 000 por build y ruta, antes y después del cambio 6; PC completos):**

| Build | Ruta | Antes | Después |
|---|---|---|---|
| Guerrero hacha | bosque / acantilado | 83 / 55 % | 84 / 83 % |
| Equilibrado espada | bosque / acantilado | 95 / 80 % | 87 / 78 % |
| Ágil lanza | bosque / acantilado | 100 / 100 % | 100 / 99 % |

- Con PC: 99-100 % en todos.
- Daga (4/3/7): 98 / 96 %. Maza A8: 94 / 92 %.
- Sin el cambio 6 (solo 1-5): el bosque queda en 96-100 %, demasiado fácil.

Observaciones:
- Estos números son para el bot. Para jugadores medios, restar 10-15 pp.
- Lanza y Daga siguen en la cima y Ágil (D>=5) sigue en ~100 %. Si se quiere frenar a Ágil, bajar `creation.max` de 8 a 5 (a probar).
- No se propone contenido nuevo.

## 7. Economía y builds

**Economía:**
- Oro ganado: ~35 (bosque) / ~31 (acantilado). Gastable: ≤14, y solo en la tienda antes de entrar al faro.
- Tienda: capa (8) y cecina (2) valen la pena. Poción (5) y rumor (3) están dominadas o son redundantes.
- Con el límite de 12 y las compras, el diseño no ofrece tensión real. Aceptable en un preludio corto. Si molesta, hay que añadir un sumidero tardío (contenido nuevo) o reducir los botines. No recomiendo ninguno de los dos ahora.

**Builds, opciones inútiles:**
- Suerte es casi inútil: pesca 7/8 y floor(S/4) de oro. Un build Suerte 8 (F3 D3 A4 S8) saca 96 %: la Suerte no compensa lo que quita a Destreza.
- Fuerza casi no importa mientras haya Brasa o Faro.
- Armas duplicadas: Espada = Arco y Hacha = Maza.
- Hechizos muertos: Llama guía, Vista de ámbar, Voz (solo texto) y Velo.
- Vínculo: solo cosmético.
- Hay 3 builds viables (Ágil, Equilibrado, tanque A8). Guerrero F6 D3 con hacha es la opción trampa hoy.

## 8. ¿Dificultad adecuada para un preludio corto?

- **Nivel global: sí, adecuado.**
  - Bot competente: 87 % al primer intento (100 % Ágil, 90 % Equilibrado, 72 % Guerrero) y 96,6 % con punto de control.
  - Un jugador medio rondará 65-85 %.
- **Lo malo no es el nivel sino la desigualdad:** 28 pp entre builds y 17 pp entre rutas. Más la trampa del punto de control y el soft-lock.
- **No hacen falta niveles de dificultad.** Con los 7 cambios de datos más los 3 de motor, el rango pasa a 78-100 % al primer intento y ≥99 % con punto de control. Sin tocar contenido (salvo una frase en §6).

## Resumen en 5 líneas

1. Probé 4 partidas completas (3 victorias, 1 derrota en modo duro) y 12 000 simuladas con política razonable: 87 % de victoria al primer intento (Ágil 100 %, Equilibrado 90 %, Guerrero 72 %) y 96,6 % con punto de control.
2. Mueren Hollin (76 %), Mastín (21 %) y Sombra (2 %); el acantilado cuesta 10-30 pp frente al bosque.
3. No hay curación ni oro infinitos, ni pesca repetible, ni hechizos gratis. Sí hay 5 fallos reales: soft-lock de mochila llena (Aceite de ámbar), punto de control que se hereda entre partidas y te deja en Hollin con 10 PV, doble recompensa del marinero, objetos duplicados que se pierden y ruta A penalizada.
4. Destreza domina, Fuerza y Suerte casi no importan, y hay armas y hechizos duplicados o inútiles (3 de 6 hechizos).
5. Correcciones concretas: mochila a 16, hacha y maza a atk 0, Velo a 1 PV, línea condicional en §25, Capote en §6, Hollin +1 hab, y 3 líneas de motor (PC a vida llena, borrar cp en newGame, no deduplicar comida). Sin niveles de dificultad ni contenido nuevo.
