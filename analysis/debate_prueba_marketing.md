# Debate ronda 1: voz del mercado (ventas y marketing)

Rol: experto en ventas y marketing indie. Público fijado en `estrategia_lanzamiento.md`: roleros de D&D, lectores y gente de sesiones cortas con guardado.

Leyenda:
- **HACER YA** = antes del playtest cerrado.
- **ESPERA** = dentro del preludio, pero después de leer al playtest (parche 1.0.1).
- **SAGA** = capítulo 1 o posterior.
- **NO** = descartar.
- Esfuerzos y porcentajes mías: son **[E] estimaciones**, no datos. Las cifras de victoria vienen del informe RPG (bot; a un humano réstale 10 a 15 pp).

Criterio de mercado: en un nicho pequeño el boca a boca lo mueven tres cosas. (1) Que no se rompa nada en la primera hora. (2) Que el final se pueda contar o comparar ("saqué el 5 de 8"). (3) Que el combate no cansa en sesiones de 15 minutos. Un playtest con roleros se pierde por un bug de progreso, no por falta de mecánicas.

---

## 1. Veredicto por punto

### A. Errores técnicos (todos HACER YA)
| # | Veredicto | Razón y valor |
|---|---|---|
| 1 | HACER YA | 10 min. `html,body{overflow:hidden;overscroll-behavior:none}` y `#sheet:not(.open){visibility:hidden}`. Es lo primero que nota quien juega en móvil. |
| 2 | HACER YA | Ambas cosas: `inventoryLimit` 16 y aviso "No cabe: mochila llena" en vez de perder el objeto en silencio. El soft-lock afecta al 67% de la política "acaparador" (informe RPG): un playtester que lo sufre no vuelve. |
| 3 | HACER YA | Borrar `:cp` en `newGame()` y `toCheckpoint` con vida llena (`g.hp = g.maxHp`). Reintentar con 10 PV y sin comida se siente como estafa, no como dificultad. |
| 4 | HACER YA | Línea en §25 propuesta por RPG ("Si no sabes la pista m_tripulacion..."). Los finales contradictorios los detecta un lector atento. |
| 5 | HACER YA | Comida duplicada se apila (cantidad) o avisa. Perder 5 oro sin aviso es el tipo de queja que acaba en una reseña. |
| 6 | HACER YA | Ñ y tildes en opciones bloqueadas. Para lectores es una falta de calidad visible. Casi gratis. |

### B. Historia
| # | Veredicto | Razón y valor |
|---|---|---|
| 7 | HACER YA | §34 y §39 contradicen a Orsa en el clímax: es lo que se comenta. Usar el texto propuesto en el informe de historia. |
| 8 | HACER YA | Una sola línea condicional (medallón / "nudo de marinero"). Barato. |
| 9 | HACER YA, mínimo | Una frase por final para `v_hijo` (§38), `v_deudor` (§39) y §37. El vínculo es la **promesa 2** de la ficha: si no suena al final, se rompe. |
| 10 | ESPERA | Hollin y la luz: se puede reforzar con una línea tras ver si los playtesters lo echan de menos. |
| 11 | HACER YA §34 y §39; ESPERA §51 | §51 solo se toca si el playtest lo pide. Pasada de edición humana tras Gemma, no texto pegado a ciegas. |

### C. Equilibrio
| # | Veredicto | Valor |
|---|---|---|
| 12 | HACER YA un subconjunto | Hacha y Maza `atk` 0; Velo de humo coste 1; Capote de marinero en §6 (arregla el acantilado: Guerrero 55% sin él); texto de Fuerza "cada 2". **ESPERA**: Hollin +1 de habilidad, `creation.max` 5, sumidero de oro. |

Por qué esperar lo de Hollin: ya causa el 76% de las muertes del primer intento. Subirlo antes de medir con humanos es afinar a ciegas. El playtest mide cuántas muertes humanas hay en Hollin; con ese dato se decide. Con Hacha/Maza arreglados y el Capote, el rango entre builds baja sin tocar al jefe.

### D. Magia
| # | Veredicto | Valor |
|---|---|---|
| 13 | HACER YA Llama guía con 🔥; QUITAR Vista de ámbar del preludio (pasa a SAGA) | Los roleros juzgan el sistema por sus hechizos. Un hechizo que no hace nada es la crítica más probable. Llama guía: 1 PV, fuera de combate, marca con una llama las opciones hacia lugares no visitados; es un gancho de GIF. Si cuesta más de ~2 h, quitarla también. |
| 14 | SAGA | La venta al contrabandista no tiene sitio útil en un preludio sin tienda tardía. |

### E. Experiencia y retención
| # | Veredicto | Valor |
|---|---|---|
| 15 | HACER YA | Auto-tirada en combate (1 toque por ronda en vez de 3), menú visible al entrar, submenú de Magia sobre la bandeja. **Mantener el modo manual como ajuste "Dados físicos"** (introduces tu resultado): ya existe y para jugadores de D&D es un detalle de identidad y de contenido de vídeo. |
| 16 | HACER YA: números flotantes, barras animadas, toast "Punto de control guardado", resumen al morir/ganar (finales x/8, % explorado). ESPERA: destello al curar | El resumen es lo que la gente fotografía y comparte. |
| 17 | HACER YA | `min-height:44px` y toast "No hay camino de vuelta". Mochila con detalle visible. Baratos y evitan quejas. |
| 18 | HACER YA: reintento de un toque con pista, galería de finales con epitafios (0/8), mapa con "lugares x/N". ESPERA: tiradas señalizadas en palabras, ajustes de lectura (tamaño de letra: HACER YA solo el tamaño) | La galería es el motor de retención más barato (ver TOP 8). |

### F. Lanzamiento (punto 19)
Orden recomendado:
1. A2, A3, A4, A5 (nada de pérdida de progreso, nada de reintentos injustos). **Imprescindible.**
2. A1, A6, E17 (calidad de móvil). **Imprescindible.**
3. E15 (combate en 1 toque), E16 mínimo, E18 galería y reintento. **Imprescindible**: sin eso la sesión corta no se siente corta.
4. B7, B8, B9 mínimo, C12 subconjunto, D13. **Imprescindible** para que lectores y roleros no se queden en el detalle.
5. Después del playtest: B10, §51, Hollin, `creation.max`, destello, tiradas señalizadas.

Cosa útil para medir: pide a cada playtester el archivo de **Exportar partida** (ya existe). Te dice ruta, final y punto de muerte sin añadir telemetría ni romper la promesa de "sin datos". Pregúntales además dónde pararon y por qué, en una línea.

### G. Mecánicas nuevas
| # | Veredicto | Resumen |
|---|---|---|
| 20 | HACER YA, versión mínima | Interruptor "Cómo vivirla" (no es dificultad). Ver sección 3. |
| 21 | SAGA (con prueba opcional) | No entra en el preludio. Diseño concreto en la sección 4. |
| 22 | Ver sección 5 | Preludio: ventaja/desventaja e inspiración. Resto, SAGA o NO. |

---

## 2. Dónde discrepo de los otros expertos

- **Informe RPG** (cambio 6: Hollin hab 8 a 9 y 7 a 8). Discrepo en el momento, no en la idea: ya el 76% de las muertes son de Hollin y el bot es mejor que una persona. Primero medir con humanos.
- **Informe RPG** (`creation.max` 8 a 5). No antes del playtest: es una restricción que roleros pueden sentir como recorte. Primero comprobar si Destreza domina también con humanos.
- **Informe de diseño 2D** ("Fuera de alcance: no agregar mecánicas"). En lo general acierto con él (la lista del owner es corta). Discrepo en que **ventaja/desventaja e inspiración** son casi gratis y son la parte que un rolero entiende sin explicación.
- **Informe de diseño 2D** (onboarding, bandeja de dados). De acuerdo, pero lo pondría tras el playtest salvo ocultar la bandeja vieja.
- **Análisis de juegos similares** (tres dificultades, modo lectura). El owner pidió no hacer niveles de dificultad. El modo relato que propongo no es eso (sección 3). Tampoco recomiendo tres niveles.
- **Informe de historia** (reescribir con Gemma §34, §39, §51 primero). De acuerdo en §34 y §39. §51 es la mejor escena según el mismo informe: no reescribirla salvo necesidad.

---

## 3. Modo relato: cómo se vende y qué reglas

**No es lo mismo que niveles de dificultad.** La dificultad cambia números en cada enfrentamiento. El modo relato cambia **qué pasa cuando fallas**: la historia sigue en vez de cerrarse. Es un interruptor distinto y cabe en un solo ajuste, sin menús de dificultad.

**Cómo se muestra (importante para el posicionamiento):**
- Nombre: **"Modo relato"**, nunca "fácil". Pregunta al empezar, en la pantalla de creación: *"¿Cómo quieres vivirla? Aventura (con riesgo) / Relato (para leer sin morir)."* Se puede cambiar en cualquier momento.
- **Ayuda al posicionamiento** si se vende como una promesa más ("también para quien solo quiere leer"), porque amplía a los arquetipos B y C. **Confunde** si lo anuncias antes que el riesgo: no lo pongas en el titular ni en la primera captura. Va en la lista de características y en la descripción larga.
- En el tráiler no se enseña. Se menciona en una línea de la ficha.

**Reglas exactas (propuesta):**
1. El daño que recibes se reduce a la mitad, redondeando hacia abajo, mínimo 1. Tu daño no cambia.
2. Vida máxima +50% al crear el personaje (20 pasa a 30).
3. Huir no cuesta PV y siempre funciona.
4. Aliento: 4 por partida, pero 2 por sección en vez de 1.
5. Punto de control automático antes de cada combate (no solo en §31).
6. Si llegas a 0 PV: no hay muerte definitiva. Sale el texto de la caída y el botón "Despiertas en el último punto de control, con la vida llena." Conserva el tono: la pérdida se cuenta, solo no se cierra.
7. Las tiradas de habilidad fuera de combate (pesca, §17) no cambian; son las que dan suspense.
8. Los **finales de muerte** y sus epitafios solo se desbloquean en modo Aventura. La galería los marca como "solo en Aventura" para no regalar los 8 sin riesgo. Los finales de victoria cuentan en ambos modos, con la etiqueta "en relato".

**Riesgo de tono:** el miedo en el texto no depende de los PV, depende de la prosa. Mientras la muerte se narre y se vea, la tensión sobrevive.

---

## 4. Barra de timing: ¿ayuda o confunde?

**Veredicto de mercado: confunde al público elegido si es obligatoria; ayuda como opción experimental.**

- El gancho de los roleros es **el dado**. Una barra de reflejos convierte el combate en habilidad de dedo y mueve el producto hacia "juego de acción móvil". Eso choca con la promesa "librojuego de rol".
- Los lectores (arquetipo B/C) no la piden y los de móvil con una mano pueden fallar por culpa del pulgar, no de la decisión.
- A favor: es un **GIF muy bueno** de 3 segundos y gusta a quien viene de juegos de móvil. Sorcery! lo hizo con arrastre y funcionó, pero su autor confiesa que el sistema de gestos del hechizo no acabó de integrarse (postmortem, citado en el análisis de juegos similares).
- En el informe de juegos similares, la repetición es la crítica clásica al combate de Lone Wolf. Una barra en cada ronda en un combate de 2 a 4 rondas es mucha barra.

**Decisión:** SAGA. Si el owner la quiere ver, hacerla como **ajuste "Experimental: Pulso"**, apagada por defecto, y preguntar en el playtest (A/B con 10 personas).

**Diseño concreto (si se hace):**
- **Cómo se combina:** modifica la tirada 2d6, no la sustituye. El dado se sigue lanzando. La barra aporta un +/− al total de ataque antes de compararlo con el del enemigo.
- **Barra:** ancho 100%, alto 56 px (cabe el pulgar). La aguja va y viene en **1,8 s** (ida y vuelta). Solo aparece en **Atacar**, no en magia ni huida.
- **Zonas (de 100 unidades):** flojo 20 (−1 al ataque), normal 32 (0), certero 22 (+1), crítico 8 (+2 al ataque y +1 de daño), guardia 18 (−1 a tu ataque y −1 al daño que recibes esa ronda). Con 1,8 s, el crítico dura unos 140 ms: justo y alcanzable.
- **Pulsar al azar** da una media de ≈ 0 (neutro). Quien afina gana ≈ +1, pero nadie obtiene más de +2: la suerte del dado sigue mandando.
- **Accesibilidad:** se desactiva sola con `prefers-reduced-motion`, en modo relato y con "Dados físicos". Opción "Aguja lenta" (2,6 s) y "tocar para fijar" en vez de "tocar al pasar".
- **Repetitividad:** zonas más estrechas con jefes (Hollin: crítico 6), y la barra desaparece en rondas de huida o hechizo.

---

## 5. Otras mecánicas (máximo 5, por impacto/esfuerzo)

| Orden | Mecánica | Para | Esfuerzo [E] | Por qué |
|---|---|---|---|---|
| 1 | **Ventaja y desventaja** en pruebas de habilidad | **Preludio** | Bajo | Tirar 3d6 y quedarse con los dos mejores (o peores). La capa, Orsa o el vínculo dan ventaja; la herida grave, desventaja. Cualquier jugador de D&D lo entiende al instante y cabe en el texto del libro ("Tienes ventaja"). |
| 2 | **Inspiración (Brasa)**: 1 punto por partida que gastas para repetir una tirada | **Preludio** | Bajo | Da por fin un uso a **Suerte**, que el informe RPG marca como casi inerte. Se gana en un hito de historia (p. ej. §51). Sensación de héroe en el momento clave. |
| 3 | **Objetivos de combate distintos a matar** (apagar la luz, sacar al compañero, huir con el objeto) | SAGA | Medio | Muy atractivo, pero exige contenido nuevo en cada combate. Para el capítulo 1. |
| 4 | **Contraataque / guardia** como acción de combate | SAGA | Medio | Es lo que la barra de timing busca, pero con decisión en vez de reflejos. |
| 5 | **Compañeros** (Ember) | SAGA | Alto | Fuerte a nivel emocional, pesado de equilibrar. |

**Rechazo (sobrecarga):** estados como sangrado o miedo (más reglas que contar en un preludio de 65 secciones); descanso corto con coste (el Aliento ya cumple ese papel); venta de objetos.

---

## 6. TOP 8 final (retención y boca a boca)

1. **Cero pérdida de progreso:** A2, A3, A4, A5 (mochila 16 y aviso, punto de control limpio y con vida llena, marinero, comida). Un fallo aquí mata el primer playtest.
2. **Combate de un toque por ronda** con menú visible, 44 px y feedback (E15, E16, E17). Es lo que hace creíble la sesión de 15 minutos.
3. **Galería de finales y epitafios (0/8) con pista** y botón "Copiar mi final" (texto corto con el epitafio). Es el motor de retención más barato y el contenido que la gente comparte.
4. **Reintento de un toque tras morir, con pista** del final que acabas de ver, más toast del punto de control y resumen en muerte/victoria.
5. **El clímax coherente:** §34, §39, §37 y ecos del vínculo (B7, B9). Es lo que el lector comenta y lo que decide la reseña.
6. **Ventaja/desventaja e inspiración con Suerte.** La identidad D&D que se explica en una frase y se enseña en un GIF.
7. **Modo relato** (versión mínima, sección 3): amplía el público a lectores sin cambiar la dificultad.
8. **Equilibrio y magia mínimos:** Hacha/Maza 0, Velo 1, Capote en §6, texto de Fuerza, Llama guía con 🔥 y quitar Vista de ámbar.

Lo que **no** entra en el top 8: barra de timing (SAGA, opcional), Hollin +1 (esperar datos), `creation.max`, venta de objetos, onboarding largo.

---

## 7. Una duda que solo el dueño puede resolver

**¿Quieres presentar el preludio como "un juego de dados de rol" o como "un relato interactivo con combate"?**

Esa respuesta decide casi todo lo que está en discusión. Si es "de dados", la identidad es D&D (dados físicos, ventaja, inspiración) y la barra de timing sobra. Si es "relato", el modo relato pasa al titular y el combate se aligera. Yo, por tu público (roleros primero), recomiendo lo primero con el modo relato como segunda puerta, pero es una decisión tuya sobre qué saga quieres construir.
