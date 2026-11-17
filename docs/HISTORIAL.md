# HISTORIAL — todo el proyecto en un solo lugar

Resumen de los chats del proyecto MetaLibro / Las Tierras de Ceniza (al 16-11-2026). Léelo junto a `CONTEXTO.md` y `BITACORA.md`. Cualquier chat nuevo debe partir de estos tres archivos.

## 1. Los chats del proyecto

| Chat | Fechas | De qué trata |
|---|---|---|
| [Motor RPG para librojuegos](https://claude.ai/chat/a6e33b81-a9aa-49db-9284-166cd3f8b645) | 9 al 16-11 | Chat principal: motor, libro, versiones v1 a v5.3, Lone Wolf, expertos, repo, Gemini, arte |
| [Análisis del juego Sorcery](https://claude.ai/chat/d03fbf05-3d57-4785-a24f-7b986f3469d1) | 11 al 13-11 | Sesión con Fable: mecánicas de Sorcery!, armas, arco, caza, sigilo, v5.4, **v5.5** y **plan maestro v6** |
| [Juego de mitos chilenos](https://claude.ai/chat/9679472e-4743-479f-bacf-915bd93df663) | 11-11 | Idea de librojuegos con mitología chilena por regiones (próximos libros) |
| Este chat (skills de gamedev) | 16-11 | Skills rpg, dialogue-systems y save-systems; validador, guardado v2, balance; este historial |

## 2. Qué es

Motor de librojuegos RPG en español, móvil primero, un solo HTML sin servidor. Primer juego: **«Crónicas de las Tierras de Ceniza: El último faro»** (Libro 1). Medieval oscuro con magia, segunda persona, presente, peligro al estilo Stephen King. Inspiración: Sorcery!, Fighting Fantasy, Lone Wolf, 80 Days, Baldur's Gate 3.

**Historia.** Isla de ceniza. Orsa Venn, la farera, desapareció bajo las raíces del faro. Ember es la brasa o espíritu atado a la lente. Hollin es el guardián de hollín que cuidó a Ember cuarenta años y es el jefe final. Sorba es la raicera; también aparecen el contrabandista y el marinero herido. Eliges un vínculo con Orsa: discípulo, sangre o deudor. Hay 4 finales de victoria (§36 renovar el pacto, §37 liberar a Ember con la Llave de Orsa, §38 tomar el faro, §39 pacto con Hollin) y 4 muertes (§60 a §63).

## 3. Versiones

| Versión | Dónde | Qué trajo |
|---|---|---|
| Betas v1–v3 | Chat principal | Parser, mapa por nodos, combate, mochila ilustrada, vínculo, guardado |
| v4.x | Chat principal | Dial de 2 fases (Pulso), peligros `@hazard`, veneno, Sorba, raíces y tisana |
| v5.3 | **Repo** (`dist_ultima/`, `template.html`) | 3 modos sincronizados (Relato, Pulso, Táctico), botón Atrás con mapa tocable, vueltas §1–§8, magias con turno, bendiciones, Voz de las cenizas con usos (§73–§75) |
| v5.4 | Chat Sorcery (Fable) | Arreglos de su auditoría |
| **v5.5** | Repo (base oficial desde el 17-11; dos copias: 12-11 con motor completo y «(1)» con texto pulido) | Tutorial §110, prólogo del Libro 2 §201 («bruma»), música por emoción (`@mood`), epitafios §81 y §214, epílogo |
| v5.6 | DESCARTADA | Hecha sobre la v5.3 sin la v5.5: perdía Pulso, dados 3D, intro, música y duplicaba la barcaza |
| **v5.7** | Repo, rama `claude/validacion-skills`, `dist_ultima/MetaLibro_cenizas_v5_7.html` | **Versión actual.** v5.5 (motor 12-11 + texto pulido) con correcciones, la Rada, el misterio y la biblioteca de Antigravity, ajustados por el panel |

Los archivos de la v5.5 que faltan subir son estos: `MetaLibro_cenizas_v5_5.html`, `cenizas_v5_5_completo.txt`, `libro2_prologo_bruma_v5_5.txt`, `ashlands_v5_5.json`, `cambios_v5_5.md`, `plan_maestro_v6.md`, `libro2_biblia.md`, `cartografia_isla.md`, `diseno_niveles_isla.md`, `isla_mapa_medido.json`, `auditoria_suspenso.md`, `revision_continuidad.md` y los scripts `build54.py`, `build54b.py`, `edits55.py` y `build55.py`.

## 4. Reglas de trabajo acordadas

- **Solo agregar.** No se quita ni se reemplaza nada que funcione sin pedirlo.
- **Tres modos con la misma historia.** Toda mecánica nueva existe en Relato, Pulso y Táctico.
- **Saber premia.** Fallar abre otro camino y nunca cierra el libro.
- **Sin términos de D&D** y nada copiado de libros fuente.
- **Reparto del trabajo.** Claude hace el motor, el código, la calibración y la integración. Gemini o un modelo local escriben los borradores en `nuevas/` y hacen las imágenes. Tú decides y pruebas en el celular.
- **Panel de 4 expertos** (rol, 2D/UX, literatura, arquitectura) antes de las decisiones grandes (skill `panel-expertos-juegos`).
- **Antes de entregar,** se validan el libro y el guardado y se simulan los combates (`README.md`).
- **Arte:** grabado en tinta blanco y negro sobre papel crema, con acento de brasa ámbar. Los enemigos van como silueta sin fondo, tipo Pokémon: Gemini los hace sobre fondo blanco y Claude los recorta.

## 5. Mecánicas: lo que existe (v5.3/v5.5)

- **Atributos:** Fuerza, Destreza, Aguante y Suerte. Vida = 10 + 2×Aguante. Aliento = 3 + Aguante/3.
- **Relato:** el combate se cuenta, sin muerte por tirada.
- **Pulso:** dial de 2 fases, parada con dial, esquiva con 2d6, golpes fuertes y contraataque.
- **Táctico:** d20 contra Defensa, con crítico, pifia, ventaja al Apuntar, reacciones y tiradas de muerte.
- **Dificultad:** Fácil, Normal y Difícil.
- **Armas:** espada, hacha, lanza, arco, maza y daga. Cada una tiene su multiplicador de parada (espada .85, lanza .7, daga .55, hacha y maza .5, arco 0) y su peso. La carga es la armadura ×2 más el peso menos la Fuerza, y le resta a esquivar y a huir.
- **Magia:** Brasa, Velo, Aliento, Llama guía, Voz de las cenizas, Pulso de brasa, Piel de ceniza y Llama del Faro (oculta). Cuesta vida y gasta turno.
- **Mundo:** peligros con veneno, recetas (tisana), punto de control §31 sin vuelta atrás, misterios, marcas, diario y finales vistos.
- **Enemigos (ruleset):** Sombra 5/9/4, Carroñero 5/10/4, Mastín 6/14/5 (golpe fuerte cada 4), Hollin 7/15/6 (armadura 1, golpe fuerte cada 3).

## 6. Mecánicas acordadas que faltan (plan v6, sección 3.4, y `analysis/pendientes_v4.md`)

**Armas con tres valores de 0 a 5 y un rasgo cada una**

| Arma | Daño | Guardia | Alcance | Peso | Manos | Rasgo |
|---|---|---|---|---|---|---|
| Daga | 3 | 1 | 1 | 1 | Una | +2 a acertar, crítico más fácil; +2 por la espalda tras el sigilo |
| Espada | 4 | 4 | 2 | 2 | Una | La mejor defensa |
| Lanza | 4 | 3 | 4 | 2 | Dos | Golpea primero cuando el enemigo se acerca |
| Arco | 4 | 0 | 5 | 1 | Dos | Dispara antes de que lleguen; no para y esquiva +1 |
| Hacha | 5 | 2 | 2 | 3 | Una | Ignora 1 de armadura |
| Maza | 5 | 3 | 2 | 3 | Una | Aturde con crítico |
| Escudo | — | 5 | — | 3 | Segunda mano | Reduce a la mitad el golpe ineludible; +2 Defensa en Táctico |

- **Guardia:** el ancho de la zona de parada en Pulso y el daño que quita parar en Táctico.
- **Alcance:** a más alcance, al enemigo le cuesta más parar, y decide quién golpea primero.
- **Peso:** se suma a la carga.

**Pantalla de inicio:** mostrar las ventajas de cada arma, con barras de Ataque, Parada y Daño. También una línea sobre el dial que explique de dónde sale su ancho.

**Sigilo**
- **Fórmula:** Destreza (máximo +4) + bono del arma (daga +2, arco +1, pesadas −2) − carga (armadura ×2 + 1 por cada 4 objetos).
- **Tirada:** 2d6 + Sigilo contra la percepción del enemigo: 8 la Sombra, 9 el Carroñero y 10 el Mastín. Hollin no se deja sorprender.
- **Oscuridad y ventaja:** los pasajes oscuros se marcan con `@dark` y ahí se tira con desventaja (3d6, quedándose con los 2 peores). Si el enemigo duerme, se tira con ventaja.
- **Pantalla:** cintas «PASAS INADVERTIDO» y «¡TE HAN OÍDO!». Se tira con dados, sin dial.
- **Descartado:** los dobles del 2d6 como crítico o pifia.

**Arco**
- **Distancia por sección** en cada combate (`dist=lejos`). Uno o dos disparos sin respuesta, y desventaja si te traban.
- **Flechas contadas:** se recuperan en parte y se compran o se fabrican en un fogón. Hay flechas especiales: con brea prenden fuego y con sal negra hieren a las sombras.
- **Fuera del combate:** cortar una cuerda, accionar algo a distancia, derribar algo sobre un enemigo y disparar desde el sigilo.

**Caza (`@caza`)**
- Solo en 3 o 4 lugares (bosque, costa, turbera), una vez por lugar.
- Cuesta una flecha, aciertes o no, y pide una prueba.
- La carne cruda cura poco y puede sentar mal. Cocinada en un fogón cura como una provisión. Ocupa casilla y se echa a perder.

**Otros del plan v6**
- **Equipo:** pantalla por casillas (cabeza, cuerpo, manos, arma, segunda mano, colgante, 2 anillos y cinto), joyas pequeñas, y comercio con venta, recompra y regateo.
- **Tiradas:** 8 tiradas comunes, dificultad del 1 al 5, dado de apoyo, Temple, atención pasiva (`@atento`), hitos y descansos.
- **Magia:** de sangre y arcana, con reserva de Chispa, y especialidades u oficios.
- **Mapa:** isla general, recuadro del cabo y faro por pisos.

**Desequilibrios medidos en la v5.5**
- El arco gana solo 33–41 % contra Hollin en Pulso.
- Hacha y maza son idénticas.
- En Táctico siempre gana el arma más pesada.
- Táctico sale más fácil que Pulso (`tools/balance_check.py`, 16-11).

**Objetivos de dificultad propuestos (decisión 1, pendiente)**
- Relato sin muerte por combate.
- Táctico entre 80 y 87 % contra Hollin.
- Pulso entre 65 y 75 % con reflejos medios.
- Ningún arma por debajo de 60 % ni por encima de 90 % contra Hollin.

## 7. Plan maestro v6: fases

F0 partir el HTML en fuentes, con un solo parser y pruebas → F1 pruebas comunes → F2 tabla común de armas y equipo → F3 Táctico 2 → F4 Pulso 2 → F5 Relato, calibración, arco y caza → F6 personaje y magias → F7 mapa → F8 contenido del Libro 1 → F9 cierre del motor.

Cada fase termina con un HTML jugable. Recomendación: cerrar F0 a F3 y jugar antes de seguir.

## 8. Material de Gemini en `nuevas/` (15-11, sin integrar)

- **Rada** (§300–303): Brena, Ilmo, Tesa y El Sereno.
- **Misterio de la misma noche:** secciones NUEVO-A/B/C.
- **Barcaza:** propuestas A (1 sección), B (3) y C (5).
- **Biblioteca bajo la isla:** §320–327. Se entra tras las cadenas de Orsa (§51) y sale a §76.
- **Textos de cierre:** epitafios de los 8 finales.
- **Hechizos:** 12 nuevos, de sangre y arcanos.
- **Documentos de apoyo:** biblia, continuidad e informe de enlaces.
- **Arte:** 12 escenas, 13 avatares y la Sombra de Ceniza, en tu computador (`nuevas/arte/`). Faltan el Carroñero y el Mastín como siluetas.

Detalle completo en `nuevas/entrega_para_claude.md`.

## 9. Decisiones pendientes (tuyas)

**Para cerrar el Libro 1** (recomendaciones de Claude entre paréntesis)
1. **Barcaza:** A, B o C. (B ahora y C como puente al Libro 2.)
2. **Entrada a la biblioteca:** la del plan v6, tras las cadenas de Orsa. (Sí: `biblioteca.txt` ya la usa.)
3. **Hechizos nuevos:** Libro 1 o Libro 2. (Calibrar primero; los de Chispa al Libro 2.)
4. **Correcciones de continuidad** en §22, §42, el cabo y las monedas. (Sí.)

**Del plan v6**
1. Objetivos de dificultad.
2. Personajes de la Rada. (Quedarse con 4: Brena, Ilmo, Tesa y El Sereno.)
3. Dónde vive «media isla». (La Rada.)
4. Dónde se elige la escuela de magia. (En la biblioteca.)
5. Si se permiten dos condiciones por opción. (Dos, si el motor nuevo lo permite fácil.)
6. Si Ember es compañera obligada en el Libro 2.
7. Si el protagonista vuelve al faro al final de la saga.
8. Las reescrituras de §10, §15, §23 y §37. (Son seguras.)
9. El arte del mapa, antes o después de F7.

## 10. Próximos pasos

1. **Jugar la v5.6 en el celular** y anotar lo que falle.
2. **Subir al repo** la v5.5 y el plan v6 (sección 3) a `v5_5/` y `docs/`, para unir el tutorial, el Libro 2 y la música; también `nuevas/arte/`.
3. **Empezar F0 del plan v6** y, dentro de F2, las armas (sección 6).
