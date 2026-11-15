# ¿Mapa como navegación principal? Opinión de narrativa

Leí `analisis_juegos_similares.md` (Sorcery!, Fabled Lands) y `books/cenizas.txt`. No modifiqué nada del proyecto.

## Veredicto: HÍBRIDO. Para el preludio, NO como navegación principal. Para la saga, SÍ.

**Por qué el preludio no lo pide.** "El último faro" ya es un pasillo con cuatro hubs (§12 pasillo, §25 sala de engranajes, §46 refugio, §4/§6/§8 costa) y una columna casi lineal: §1, §8, §12, §25, §30, §31 a §35. Tiene unos 25 lugares y 8 secciones que son escenas (§22, §32, §34, §35, §42, §51, y los finales). El mapa hexagonal que ya existe, con niebla y viaje rápido, cubre lo que un mapa aporta aquí. Sorcery! lo usó como columna vertebral porque su mundo es grande; Fabled Lands, igual, con decenas de horas. Aquí el lugar es pequeño.

## Qué se gana

- **Agencia y sensación de lugar.** El jugador elige a dónde ir. Es lo que mejor funciona de Fabled Lands y Sorcery!.
- **Los misterios se ordenan solos.** El jugador que ve un hexágono sin explorar siente una pregunta. El mapa como medidor de progreso (ya propuesto en el análisis de referentes) cumple eso sin cambiar el texto.
- **Menos "ve al N".** Menos lectura mecánica en cada paso.

## Qué se pierde (lo que más me importa)

1. **Control del ritmo.** Hoy el libro decide cuándo llega cada golpe. Con mapa libre, el jugador puede ir al jefe antes de leer el diario o entrar a §51 antes de entender a Orsa.
2. **Secuencia de revelaciones.** §22 (diario), §66 (viajero), §14 (mano de hollín) y §51 (Orsa) están pensadas para sumar. En un mapa se pisan unas a otras. Hay que reordenarlas con puertas.
3. **Escenas con diálogo.** §42, §51 y §32 funcionan porque nada las interrumpe. En un hexágono libre el jugador puede salir de mitad de escena.
4. **El gancho.** §1 (luz encendida, bifurcación: acantilado o bosque) es una escena de apertura con una decisión que cierra puertas. En un mapa abierto la decisión se diluye. Se arregla con aristas de una sola dirección ("el acantilado se desmorona tras de ti"), como ya hace el libro con la caña.
5. **Irreversibles.** Robar al marinero, conocer a Orsa, verter el aceite. En un mapa los lugares permiten volver; el estado del mundo debe cambiar el lugar (ver abajo).

## Cómo se escriben los lugares (y cómo no ser un catálogo)

Cada lugar tiene **cuatro piezas, no más**:
- **Llegada** (la primera vez, 40 a 70 palabras: lo que ya son hoy las secciones).
- **Al volver** (una o dos líneas que cambian con el estado: `{si:...}`). Ya existe "Releer"; se promovería a texto escrito, no truncado.
- **Eventos**: puntos tocables dentro del lugar. **Únicos** (cadáver, cofre, NPC: se gastan) o **repetibles** (descansar, pescar, comerciar), máximo 2 por lugar.
- **Puertas**: salidas bloqueadas con razón en el mundo, no en el menú ("la trampilla está bajo las raíces: alguien debe saber que existe").

**Reglas contra el catálogo:** (a) cada lugar debe tener una pregunta o una tensión, no solo descripción; (b) ningún lugar sin un evento o un cambio de estado; (c) los lugares que no cumplan, se funden con el vecino (§5 y §7, §18 y §19); (d) las escenas de diálogo siguen siendo secciones cerradas, que se activan al tocar un punto (el NPC), y se juegan enteras.

## Ejemplo: cinco lugares del libro actual en formato mapa

| Lugar | Llegada | Al volver | Eventos | Puertas |
|---|---|---|---|---|
| **Pasillo Interior** (§12, hub) | Azulejos como dientes, raíces que reventaron el suelo. {Línea de Hollin: ceniza barrida, "alguien camina por aquí cada noche".} | "El pasillo huele igual. La línea de ceniza barrida ha cambiado de sitio." | Único: raíces (abre trampilla si sabes algo). | Sótano, escalera, habitaciones. Trampilla: requiere diario o rumor. |
| **Bodega Inundada** (§27, §42) | Combate al entrar; luego el marinero herido. | `{si:q_marinero_ok|Alguien ha cubierto con una lona al Carroñero.}` `{si:marinero_muerto|El hombre ya no respira.}` | Únicos: Carroñero (combate), marinero (escena: dar, pagar, robar, dejar). | Solo trampilla a la sala de engranajes. |
| **Refugio del Contrabandista** (§46) | Tienda al entrar. | "Te mira como a un cliente, no como a un amigo." | Repetible: comprar. Único: rumor. | Solo sendero. Cierra al entrar al faro. |
| **Bajo las Raíces** (§51) | Escena de Orsa con vínculo. | Cámara vacía, cadenas en ceniza. | Única: la escena. | Requiere diario_orsa o rumor. Una vez usada, no se repite. |
| **Linterna** (§31 a §35) | Ember dormido. | — | Escena de acertijo, Hollin, decisión. Sin vuelta atrás. | Requiere haber vencido al Mastín. Una sola vez. |

Los finales (§36 a §39) y las muertes siguen siendo secciones: son el cierre, no un lugar.

## Esfuerzo y riesgos

**Esfuerzo:** **medio-alto en el motor, bajo-medio en el texto.**
- Motor: cada sección pasa a ser "lugar + eventos + puertas", el mapa se vuelve interfaz principal, el viaje se limita a aristas existentes. Es rehacer la navegación: lo más caro.
- Texto: casi todo se reaprovecha. Las secciones actuales son las "llegadas". Hay que escribir unas 25 líneas de "al volver" y unas 8 de puertas. Unas 2 a 3 jornadas de redacción, no más.

**Riesgos:**
1. **Ritmo.** Un jugador que corre a la Linterna sin preparar. Mitigación: puertas (el balcón exige haber pasado el pasillo).
2. **Pantalla de 390 px.** Un mini-mapa de 150 px con 25 hexágonos no se pulsa bien (el informe 2D ya lo señala). Necesitaría mapa a pantalla completa para moverse.
3. **Pérdida del gancho** si §1 deja de ser una decisión. Mantenerlo como pantalla de apertura.
4. **Regresión de tests:** todo el bot de cobertura y el guionado dependen de "ve al N".
5. **Sobrediseño** del preludio, que el dueño pidió acotar.

## Propuesta concreta

- **Preludio:** mantener secciones con opciones. Añadir al mapa lo que ya se había sugerido: aviso "no hay camino" y porcentaje explorado. Y una mejora narrativa pequeña: que el texto de "al volver" (las líneas `{si:...}`) cambie con el estado del mundo, como en el ejemplo de la bodega.
- **Saga (territorio grande):** mapa como navegación principal con el modelo de arriba (lugar, 4 piezas, puertas). Escenas clave (inicio, encuentro con un aliado, final de capítulo) siguen siendo secciones lineales dentro del mapa. Es el modelo de Fabled Lands, con escenas de Sorcery!.

## Una duda para el dueño

¿Quieres que el jugador pueda *perderse* y encontrar la historia por su cuenta (mundo abierto, con riesgo de saltarse cosas), o que la historia le *llegue* en orden aunque se mueva libre (mundo con puertas)? De eso depende todo el diseño de la saga.
