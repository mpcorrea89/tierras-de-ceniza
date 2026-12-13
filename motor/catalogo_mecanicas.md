# Catálogo de mecánicas de MetaLibro

Meta: el motor tiene todas las mecánicas como módulos opcionales. Al convertir un libro, se eligen las que su historia pide.
Cada mecánica nueva se construye apagada por defecto, para que los libros que ya existen no cambien.

Estado: **Juego** = ya en el motor · **Arena** = probada en la Arena, falta llevarla al motor · **Acordada** = diseñada (plan v6 o `analysis/pendientes_v4.md`) · **Idea** = propuesta nueva.
Esfuerzo: **S** = una sesión · **M** = 2 a 4 sesiones · **L** = 5 o más.

## Base (siempre activas)
| Mecánica | Estado | Directiva |
|---|---|---|
| Secciones, opciones y finales | Juego | `§`, `ve al N`, `@end` |
| Mapa por lugares y terreno | Juego | `@place`, `@terrain` |
| Nombre y género del protagonista | Juego | `{nombre}`, `{o\|a}` |
| Pistas, misiones, memoria, vínculos | Juego | `@clue` (`q_ m_ r_ v_`), `Si sabes...`, `{si:id\|...}` |
| Mochila y objetos (arma, armadura, llave, comida) | Juego | `@item`, `@take`, `@eat` |
| Vida | Juego | `@hp` |
| Tres modos: Relato, Pulso, Táctico | Juego | — |
| Diario, finales vistos, epitafios | Juego | — |

## Módulos opcionales
| Mecánica | Estado | Úsala cuando la historia tiene... | Esfuerzo |
|---|---|---|---|
| Oro y pagos | Juego | dinero, sobornos, tiendas | — |
| Combate | Juego | peleas o criaturas hostiles | — |
| Pruebas de atributo | Juego | saltos, trepar, resistir, convencer | — |
| Peligros y veneno | Juego | trampas, terreno dañino, enfermedad | — |
| Descanso en lugar seguro | Juego (`@safe`) | refugios, posadas, campamentos | — |
| Recetas en una estación | Juego (`@station`) | fogones, alquimia, oficios | — |
| Cadáveres saqueables | Juego (`@corpse`) | campos de batalla, naufragios | — |
| Magia de hechizos | Juego (`@learn`) | magos, rituales, poderes | — |
| Retratos de personajes | Juego (`@npc`) | personajes recurrentes | — |
| Música por emoción | Juego (`@mood`) | siempre que haya cambios de tono | — |
| Punto sin retorno | Juego (`noReturn`) | un viaje que no admite volver | — |
| Daño por dado del arma + bonus | Arena | combate con armas variadas | M |
| Estamina, esquiva y parry | Arena | duelos donde importa el cansancio | M |
| Escudo contra proyectiles y alcance | Arena | arqueros, lanzas, batallas | S |
| Estados: aturdir, sangrar, cegar, veneno | Arena | monstruos con ataques especiales | M |
| Habilidades de jefe | Arena | un villano final o enemigos únicos | S |
| Equipo por casillas | Arena (combate) / Acordada | botín, armaduras, joyas, tesoros | L |
| Sigilo y emboscada | Arena / Acordada | infiltrarse, espiar, cazar, ladrones | M |
| Oscuridad | Acordada (`@dark`) | cuevas, noche, minas | S |
| Arco con flechas contadas | Acordada | cazadores, arqueros, escasez | M |
| Caza | Acordada (`@caza`) | supervivencia en la naturaleza | S |
| Cerraduras y ganzúa | **Juego (módulo `cerraduras`, 13-12)** · `@lock` | cofres, prisiones, robos | — |
| Comercio con venta y regateo | Acordada | mercados, mercaderes, viajes | M |
| Tiradas comunes, Temple y atención pasiva | Acordada | historias con muchas pruebas distintas | M |
| Magia de sangre y arcana (Chispa) | Acordada | magia con costo, pactos | L |
| Oficios y especialidades | Acordada | gremios, profesiones del héroe | M |
| Dos condiciones por opción | Acordada | decisiones con varios requisitos | S |
| Mapa por zonas y pisos | Acordada | islas, torres, mazmorras, ciudades | L |
| Compañeros | Idea | aliados que viajan contigo (Ember) | L |
| Reputación con facciones | Idea | bandos, clanes, pueblos rivales | M |
| Tiempo y reloj (días, plazos) | Idea | una amenaza con fecha, viajes largos | M |
| Miedo o cordura | Idea | terror, lo sobrenatural | M |
| Hambre y raciones | Idea | travesías, asedios, naufragios | S |
| Diálogo con actitud | Idea | negociaciones, interrogatorios | M |
| Palabras clave entre libros | Idea | sagas de varios libros | S |
| Acertijos | Idea | esfinges, puertas mágicas, misterios | S |

## Cómo se enciende un módulo
En el ruleset: `"modules": ["cerraduras"]`. Sin esa línea el motor ignora la directiva y el validador avisa.

### Cerraduras (`@lock`)
`@lock Nombre | key=Llave | pick=8 | force=10 | trap=3 | win=N | lose=M` (opcional `tool=Ganzúa`)
- Llave: abre siempre. Ganzúa (objeto `@item key Ganzúa`): 2d6 + Destreza ≥ pick. Forzar: 2d6 + Fuerza ≥ force; si falla, daño de 1 a trap, nunca mata.
- Relato abre solo. Fallar lleva a `lose`. La sección debe tener otra opción para irse.
- Pendiente: dial en Pulso (hoy usa dados como Táctico). Ejemplo en `books/laboratorio.txt` §17–§20.

## Cómo se eligen al convertir un libro
1. La biblia del libro marca las señales (¿hay dinero?, ¿hay magia?, ¿hay viaje largo?).
2. Cada señal enciende los módulos de la columna "Úsala cuando...".
3. El libro declara sus módulos en su ruleset; los demás quedan apagados.
