
## Correcciones próxima modificación (17-nov)
1. Personaje principal muy pequeño en batalla: agrandar.
2. Primer enemigo (Muñeco de práctica): rehacer, se ve mal en pantalla.
3. Volumen muy bajo: subir música y efectos.

## Correcciones (17-nov, 2)
4. Héroe aliado aún muy pequeño (confirmado con captura del Arquero).
5. Avatares SIN piso/base bajo los pies (muñeco, Hollin, todos).
6. Rehacer imagen Sombra de Ceniza.
7. Rehacer imagen Hollin.
8. Dial: al tocar no se siente exacto (revisar latencia/registro del toque). Pulso de ataque: una sola vez (no repetir).
9. Botón ESPERAR (fase de apertura): aclarar o quitar; hoy solo deja pasar el turno de apertura.
10. Pendiente aclarar: "el enemigo tiene una ..." (frase incompleta del usuario).
11. Al escoger personaje: botón "Cambiar equipo" (arma, escudo, armadura, accesorios, mochila). Parte con lo recomendado de la clase; botón volver a lo recomendado.
12. Explicar cómo cambiar equipo: antes de partida y durante (cuesta turno en combate).
13. Revisar críticos: ¿demasiados o muy fuertes? Medir frecuencia y daño por modo antes de tocar.

## Aplicado (17-nov, v2 prueba)
1,3,4,8,9,11,12 + expertos (dados rápidos, dial ≥120 ms, ATACAR 1 toque abajo, barras legibles, equipo ✕/Listo, mochila con motivo, bienvenida corta).
Balance: MODE_ADJ por modo. Promedios en objetivo; diferencias entre clases grandes (ver informe).
Falta: imágenes nuevas (muñeco, sombra, hollin, carroñero, mastín sin piso); medir críticos.

## Pendientes (18-nov)
14. Elección de equipo y armas la hace el JUGADOR: la clase solo sugiere atributos base. Nada de equipo automático (arma, escudo, armadura, accesorios, mochila los elige el jugador).
15. Muñeco de práctica: vida infinita, daño visible por golpe con explicación, botón "Seguir con los monstruos ▶", jugador no muere, muñeco ataca suave cada 2 turnos, contador. Arreglar "1 rondas".
16. Bárbaro pálido y cortado a la izquierda; mancha del Asesino junto a la rodilla.
17. Sombra duplicada en captura del usuario (revisar).
18. Balance de clases (Bárbaro débil vs Hollin, Guerrero fuerte, Arquero en Pulso).
19. Al elegir equipo: mostrar cualidades de cada arma y equipo (daño, peso, parry, crítico, sigilo, efectos).
20. Pulso: enseñar en el dial que SOLO el escudo puede parar proyectiles (flechas, hachas, brasa).
21. Parry de proyectiles con escudo: MUY difícil (zona mucho más chica). Parry de escudo contra cuerpo a cuerpo: fácil. Revisar balance tras el cambio.
22. Alcance (opción A): atacar con arma larga es más difícil de parar. Zona de parry del defensor: alcance 1 = 0 %, 2 = −10 %, 3 = −20 %, 4 = −30 %. Aplica en ambos sentidos (jugador y enemigos). Mostrar alcance y su ventaja en las cualidades de cada arma. Considerar un combate en lugar cerrado en la ruta. Revisar balance.
23. Pantalla elegir héroe: 1–2 líneas de historia + "Aprendes:" mecánica principal (Bárbaro: lanzar hacha/mochila/fuerza; Guerrero: parry escudo/Estamina/peso; Arquero: distancia/alcance/cambiar arma; Asesino: sigilo/emboscada/críticos/esquiva).
24. Tiradores (Ballestero) te ven primero: Alerta alta (~9). Si tu sigilo no la supera, él dispara primero mientras te acercas (apertura del enemigo, parable solo con escudo). Solo sigilo alto (Asesino con capucha/botas) evita esto y permite emboscarlo.
25. Disparo por sorpresa (el tirador te vio primero): sigue la opción de parar con escudo, pero el dial es casi imposible (zona mínima, aguja más rápida). Escala: cuerpo a cuerpo con escudo = fácil; proyectil normal con escudo = difícil; proyectil por sorpresa = casi imposible.
26. Encuesta SOLO al final (no entre combates). Al final: diversión, claridad, dificultad, ¿qué combate fue el más difícil / más divertido / más aburrido? (elegir de la lista), comentarios. Los datos de cada combate (resultado, rondas, segundos, precisión) se siguen guardando automáticos.
27. Bugs del tester: zonas mínimas por tipo (120/70/45 ms, sin acelerar aguja), sorpresa sin crítico y tope 40 % vida, EQUIPO antes de pelear también provoca la sorpresa, Táctico sorpresa dt+6, esquivar en Pulso gasta Estamina, Ballestero Alerta 10, textos (1 rondas, intento repetido), reiniciar equipo al cambiar héroe, Táctico +3 hab comunes vs Hollin (revisar).
28. Enemigos: Mastín −25 % vida e ineludible cada 5; Brujo +40 % vida y brasa más fuerte.

## Estado al 18-nov (v5 publicada)
Hechos: 14–28 (salvo medir críticos). Pendiente: curar vida entre combates (decidir), medir críticos, game tester de nuevo, pasar al juego completo v5.8.
