# Informe de prueba de juego: "El último faro" (v2)

Jugué con Playwright (390x800) sobre `dist/MetaLibro_beta_cenizas_v2.html`, leyendo el texto resuelto que ve el jugador. Sin errores de JS. No toqué ningún archivo del proyecto. Los dados fueron aleatorios con semilla o "altos" para avanzar; no evalúo balance.

## 1. Partidas jugadas

**P1. Marta, Sangre de Orsa (hijo). Compasiva.**
§1 > §3 (registra al viajero, Voz de las cenizas: §66) > §5 > §7 > §8 > grieta §10-§11 > armario y llave §14-§19 > §17 (tirada ok) > diario §22 > cofre §26 > Carroñero §27 > da la Poción al marinero §42-§43 > pesca en rocas y muelle §52-§58 > alijo §45 (arpón) > Orsa bajo las raíces §51 > aceite §29 > Mastín §30 > acertijo "Una brasa" §32 > Hollin §41 > §34 > §35 > **§37 liberar a Ember**.
Los finales §36 y §39 los leí rejugando la misma ruta. Lectura: el gancho funciona y la escena de Orsa conmueve, pero el tramo §34-§37 la contradice.

**P2. Bruno, Discípulo. Codicioso.**
§1 > acantilado §4 > §6 > §8 > grieta > armario > §17 > §20 > §23 (se salta el diario) > cofre > Carroñero > **roba al marinero §44** > aceite > Mastín > acertijo mal ("La luz") > Hollin: primera vez muere (**§63**, texto potente), segunda gana > **§39 alianza con Hollin**.
Lectura: se salta todo el misterio y Hollin aparece de la nada. La alianza final es plana y contradice lo que el jugador sabe.

**P3. Iria, Deudora. Ruta del contrabandista, farera.**
§1 > §3 > §2 > §46 > rumor §50 > restos §7 > grieta > §12 > **§51 (Orsa a mitad de partida, por el rumor)** > fallo en §17, Sombra §21 > §65 > diario §22 (leído después de conocer a Orsa) > Carroñero > deja al marinero > aceite > Mastín > acertijo mal > Hollin > **§38 nueva farera**.
Lectura: el final del farero es la mejor imagen del libro (las marcas de las cadenas de Orsa). Faltan ecos del vínculo y de Hollin.

Extra: provoqué la muerte en §21 y §63; la §60 funciona, pero ya al leer §60-§63 en el libro se ve que las cuatro dependen sobre todo del enemigo y no del camino del jugador.

## 2. Cinco fortalezas

1. **§1 engancha.** La luz "del color de una brasa" en una ventana apagada más la línea del vínculo ("la señal que Orsa Venn, tu madre, dejaba encendida para ti") dan una pregunta clara: quién la encendió y a quién llama. Funciona con los tres vínculos.
2. **Imágenes King en lo cotidiano.** "una muela rota en el horizonte", el cuenco con la marca de la cuchara (§14), la mano de hollín a la altura de un hombro (§14), "como si aplaudieran" (§61), "Solo es una bolsa." (§44).
3. **§22 y §51 son el corazón.** El diario en tres entradas ("Hollin siempre dice que no hay otra forma") y la frase de Orsa sobre Hollin ("cree que cuidar es retener") dan al antagonista una ambigüedad real sin añadir escenas.
4. **Los cuatro finales son moralmente distintos** y el bloqueo visible de opciones ("Libera a Ember... Requiere: tener llave de orsa") le dice al codicioso que se perdió algo. Eso incita a rejugar.
5. **Las variantes por vínculo y género se leen bien.** Ningún `{o|a}` roto; "asustada/preparado" bien concordados; el texto corto de "Releer" ahorra lectura al volver a un hub.

## 3. Problemas priorizados (máx. 12)

**1. §34 contradice §51 y repite una noticia que el jugador ya vive.**
Si pasaste por §51, Ember te dice "Está muerta" y que Orsa "se dio entera para que yo ardiera", cuando acabas de verla transmitirte su brasa a ti. Propuesta: sustituir el bloque por
`«Orsa me ató por amor. Con los años lo entendió y no pudo seguir.» {no:orsa_viva|«Se estaba muriendo, y se dio entera para que yo ardiera una noche más. Está muerta.»}{si:orsa_viva|«Tú ya lo sabes: te dio lo último que le quedaba.»} Hace una pausa. «La luz que viste desde el camino era yo. Llamaba a alguien. Te llamaba a ti.»`
Y cambiar la pista `orsa_pacto` para que no afirme "murió sosteniendo el pacto".

**2. §39 (y §36) afirman lo contrario de lo que sabe el jugador.**
"Orsa murió en la oscuridad creyendo que su pacto era la única salida", pero el diario y Orsa dicen que lo entendió como una cadena. Propuesta para §39: cerrar con `Orsa lo llamó cadena antes de morir; tú acabas de llamarlo alianza.` (neutro, vale con o sin diario). Quitar la frase actual.

**3. §39 motivación y eco flojos.** El jugador acaba de vencer a Hollin, que está sentado contra la pared, y le da la mano sin razón. El eco `r_codicia` ("cuánto cuesta tu palabra") es críptico: no menciona el robo. Propuesta: `{si:r_codicia|Hollin mira la bolsa del marinero en tu cinto y entiende que eres de los suyos.}` y añadir al inicio `Hollin no se levanta. Te ofrece lo único que sabe dar: otra noche más de lo mismo.`

**4. §27 referencia algo que la ruta del acantilado nunca vio.**
"el marinero ahogado de la costa" y "el mismo nudo": en P2 el jugador saltó §7 y no hay ahogado. Propuesta: `{si:medallon|el mismo nudo que llevaba el marinero ahogado de la costa}{no:medallon|un nudo de marinero, igual que los cabos que viste enredados entre los cascos}` (o usar cualquier pista que se fije en §7; el medallón se obtiene allí).

**5. Ecos de vínculo desiguales en los finales.**
`v_hijo` solo suena en §36, `v_discipulo` solo en §37 y `v_deudor` en ninguno. En §38 y §39 ningún vínculo. Propuesta mínima (una frase por final, sin escenas nuevas): §38 `{si:v_hijo|Tienes sus manos; ahora también sus cadenas.}`; §39 `{si:v_deudor|Le debías una respuesta a Orsa, y esta no es.}`; §37 `{si:v_hijo|Sueltas la llave como ella no pudo soltar la tuya.}` (ajustar al sentido).

**6. §37 es el final "bueno" y el más seco.** Sin Hollin, sin el marinero concreto, sin emoción. "Sientes el consuelo de haber ayudado a alguien" es genérico. Propuesta: `{si:r_compasion|En la cala, el marinero de la bodega ve apagarse la luz y, por primera vez en tres noches, no tiene miedo.}` y una línea final de Hollin: `Hollin no se mueve. Mira el hueco de la lente como se mira una tumba.`

**7. §35 y §36 editorializan.** "Renueva el pacto de esclavitud" es la opción que el jugador ya ha decidido que es mala. Propuesta: `Renueva el pacto de Orsa.` El peso moral debe llegar con §36, no estar en el botón. §37, §38, §39 pueden llevar etiquetas igual de neutras ("Suelta a Ember", "Toma el faro", "Pacta con Hollin").

**8. Hollin entra sin aviso (§33/§41).** Solo hay una mano de hollín en §14 y menciones en un diario opcional. Quien va por el acantilado ve a Hollin por primera vez en el jefe final. Propuesta mínima: una línea en §12 (hub, lo ve el 100%): `Al fondo del pasillo, la ceniza del suelo está barrida en una línea recta, de pared a pared. Alguien camina por aquí cada noche.`

**9. El gancho de §1 no se recuerda hasta §34.** Entre §1 y §34 la luz desaparece. Propuesta: en §13 (la escalera, la vive todo el mundo) añadir `Por las rendijas de la torre se cuela un resplandor rojizo que sube y baja, con el ritmo de un pulso.` El jugador recuerda por qué sube.

**10. §43/§64: la gratitud del marinero es poco creíble.** Un hombre con la pierna destrozada regala "una caña de madera" y un mapa. Propuesta: `«Era de mi compañero. Si sale vivo de esto, que pesque en paz.» Te pone en la mano una caña con el sedal enrollado, un mapa...` Une la caña con el Carroñero (§27, §42) y da un segundo peso emocional.

**11. §44 no tiene consecuencia narrativa antes del final.** Solo `r_codicia` en dos finales (con eco vago, ver 3). Propuesta: en §25 (la sala, 100% pasa) `{si:r_codicia|Cuando bajas la mirada, la bolsa del marinero te pesa más que antes.}` Un pellizco, no una escena.

**12. Texto de requisitos con ñ y tildes perdidas: "tener cana improvisada del marinero", "pocion de calor", "llave de orsa".**
Se ve en las opciones bloqueadas de §7, §8, §42, §35 y §31. "cana" significa "pelo gris". Es un fallo de la plantilla (normalización de texto en el aviso "Requiere"), no del libro: conviene mostrar el nombre real del objeto. Además, en §31 el aviso "Requiere: no tener aceite de ambar" es confuso; mejor ocultar esa opción o llamarla "Sin aceite no hay nada que hacer aquí".

Otros menores (no incluidos en los 12): comillas inglesas `"..."` en §32, §33, §41, §46-§50 frente a `«...»` en el resto; "la nieve gris / nieve de ceniza" (§2, §7); el tic "parece/como si": 20 "parece" + 5 "parecen" + 8 "como si" en 31.969 caracteres, peores en §1, §15, §33, §39, §50, §56.

## 4. Qué faltaría para ser más adictivo (sin inflar el libro)

- **Una pregunta nueva cada pocas secciones.** Hoy hay 10 secciones de pasillo (§2-§11) sin pregunta. Lo más barato: el recordatorio de la luz (problema 9) y la línea de Hollin en §12 (problema 8).
- **Recompensa de misterio visible.** El diario ya muestra "Misterio descubierto: ...". Faltan dos pistas finales sueltas que cierren con lo de §34: por ejemplo que `m_pacto` y `m_orsa` se mencionen en §35 con `{si:...}` en una sola frase ("Sabes lo que costó cada noche de luz").
- **Un gancho al morir.** Las cuatro muertes son atmosféricas pero cierran la historia en seco. Añadir en cada una una línea que invite a reintentar con otra decisión (§63 ya lo hace con "ya no hay nadie que pueda decirle que se equivoca"; §60-§62 podrían copiar ese gesto).
- **Un cierre de lo prometido en §1.** Los finales no cierran la frase "la luz... llamaba a alguien". §37 y §38 deberían responder si la luz seguirá llamando.

## 5. Las 3 secciones que más urgen reescribir con Gemma

1. **§34** (revelación de Ember): hoy es resumen, repite lo que el jugador ya vivió en §51 y se contradice con él. Pedir a Gemma un monólogo breve de Ember (60-80 palabras) con dos variantes `{si:orsa_viva}` / `{no:orsa_viva}` y los tres ecos de vínculo.
2. **§39** (alianza con Hollin): la peor motivada y la que más contradice. Pedir una escena corta donde Hollin ofrece algo concreto (no volver a estar solo) y el jugador cede por una razón legible; cerrar con el eco codicia/compasión.
3. **§51** (Orsa bajo las raíces): es el mejor momento del libro y dura un párrafo. Pedir que Gemma estire a ~110 palabras el momento de la brasa y la muerte, con una imagen física concreta (la llave caliente, las cadenas en ceniza) sin añadir diálogo extra.

## 6. Resumen en 5 líneas

1. El gancho de §1 y la pareja diario (§22) + Orsa (§51) sostienen la historia y los vínculos se notan desde el primer párrafo.
2. El mayor fallo de trama es §34 y §39: dicen que Orsa murió sin ver lo que el jugador vio, y contradicen diario y §51.
3. Los ecos existen pero son desiguales (hijo solo en §36, deudor en ninguno), y el final liberador (§37) es el más seco.
4. Hollin y la luz de §1 aparecen y desaparecen sin recordatorio; bastan dos líneas en §12 y §13 para arreglarlo sin añadir escenas.
5. Hay un fallo de interfaz que estropea una frase del libro ("tener cana improvisada", sin ñ) y una referencia al "marinero ahogado" que la ruta del acantilado nunca vio (§27).
