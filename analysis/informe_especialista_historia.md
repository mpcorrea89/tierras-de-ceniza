# Informe de especialista en narrativa interactiva: "El último faro"

Material analizado: `libro_cenizas.txt` (59 secciones), `ruleset_ashlands.json`, 300 partidas del bot de cobertura y 5 partidas guionadas (S1 a S5). No se ha modificado nada original.

Cifras de base calculadas sobre el libro:
- Unas 2.880 palabras de narración pura (sin opciones) y unas 3.700 con opciones. Media de 49 palabras por sección.
- Sección más corta: §22 (26 palabras). Más largas: §51 (78), §33 (75), §14 (72), §34 y §42 (68).
- Resultado de las 300 partidas del bot: 204 victorias (todas en §35, y todas eligen §37) y 96 muertes. Muertes por lugar: §30 Mastín 53, §41 Hollin 37, §21 4, §27 2.
- El bot pasó por §50 (rumor) 0 veces, por §33 (respuesta errónea al acertijo) 0 veces y por §43, §45 y §52 a §59 (rama del marinero y la pesca) 0 veces. Esa parte solo la cubren las partidas guionadas.

---

## 1. Estructura y ritmo

**Arco de tres actos (aproximado)**
- Acto I, aproximación (§1 a §11, 19% del libro). Hay 8 secciones de camino y entrada al faro sin un solo encuentro hostil. La amenaza es solo sonora: el "arrastrarse" de §6. Funciona como atmósfera, pero §9 (forzar la puerta) no tiene tirada ni consecuencia. Solo dice "Te sientes agotad{o|a}" y devuelve a §6 o §10. Es relleno puro.
- Acto II, interior y recados (§12 a §30). Es el tramo más largo y está bien formado como dungeon crawl: pasillo hub (§12), diario, llave, cofre, bodega, escalera, balcón. Aquí están los tres combates previos al clímax (§21, §27, §30) y la única revelación de peso (§51).
- Acto III, clímax y decisión (§31 a §35, más finales §36 a §39 y muerte §40). Es corto y bien ritmado: acertijo (§32), combate (§33/§41), explicación (§34), elección (§35). El problema no es el ritmo sino que la revelación de §34 llega como resumen y contradice lo anterior (véase 2).

**Ritmo exploración / combate / revelación**
- Primer combate real en §27, hacia la mitad del recorrido. §21 es opcional y se activa solo si fallas la tirada de §17. Después los combates van seguidos: §27, §30, §33/§41, y el último es un jefe sin posibilidad de huir (huir lleva a §40).
- El Mastín de §30 es el mayor muro de dificultad del libro: 53 de las 96 muertes del bot. Se sitúa justo antes del clímax y sin descanso garantizado. Desde §28 puedes volver a §25, pero el libro no ofrece un punto de recuperación narrativo (el cofre §26 y la despensa §29 son opcionales).
- Las revelaciones se concentran en dos puntos (§22 diario y §51 Orsa) y en §34. Entre §22 y §51 no hay nada que sostenga el misterio. Nunca se explica quién es Hollin ni de dónde sale.

**Secciones planas o de relleno**
- §9: forzar la puerta no tiene tirada ni consecuencia.
- §16, §18, §19: tres secciones seguidas para una sola llave. §19 ("Sostienes la llave... Es pesada") solo describe el objeto que ya acabas de recibir en §18 y devuelve a §12.
- §23: el "zumbido" y "olor a ozono" de la Cámara del Mecanismo no tienen causa ni consecuencia. Las ruedas "quietas" de §25 contradicen este zumbido.
- §47, §48, §49: compras mecánicas con una frase de color cada una.
- §53 y §57: son una tirada con un párrafo de espera. No son un problema, pero deberían incluir mínimo atmosférico (las tiradas son la excusa para escribir el momento).
- 19 de las 59 secciones tienen una sola salida ([5, 18, 19, 22, 24, 26, 34, 43, 44, 45, 47, 48, 49, 50, 51, 54, 55, 58, 59]). Algunas son válidas (retorno a hub), pero §5, §18, §19, §22, §34 y §51 son "falsos puntos de decisión" donde la única opción es "continúa". Son las escenas más cargadas de revelación y las que menos opciones ofrecen.

**Mapa de ramificación**
- Cuello de botella principal: §12 (Pasillo Interior) tiene 8 entradas distintas. Casi toda la partida pasa por él. §25 y §46 tienen 5 entradas cada una.
- La columna vertebral es prácticamente lineal: §1 → §8 → §10 → §11 → §12 → §13 → §15 → (§17 o §20) → §22/§23 → §25 → §28 → §30 → §31 → §32 → §33/§41 → §34 → §35. Las "ramas" son nichos que se recorren y se vuelve: contrabandista (§46 a §50), armario (§14 a §19), bodega (§27, §42 a §44), pesca (§52 a §59), alijo (§45).
- Camino muerto: §24 (Pasillo Lateral) es un callejón sin salida al que solo se llega huyendo de §21, y su única salida es "Regresa por donde viniste, ve al 21", es decir, de vuelta al combate. Quien huye se encuentra otra vez con la Sombra, lo que convierte "huir" en un bucle.
- Regreso incoherente 1: §31 ("Si no tienes Aceite, retrocede por la escalera, ve al 28") te devuelve a §28, saltándose el balcón §30 por el que llegaste. Geográficamente, §30 es el paso hacia la linterna.
- Regreso incoherente 2: §43 y §44 ("Sigue hacia la despensa, ve al 29"). La bodega inundada (§27, sótano, alcanzada por trampilla desde §25) lleva a la despensa (§29), que §28 describe como "contigua" a la escalera alta. Es un teletransporte espacial.
- Regreso incoherente 3: §21 con victoria va a §23 (win=23), que es la Cámara del Mecanismo, aunque el jugador nunca ha pasado por §20 ni §22. Llega a una sala "Cámara del Mecanismo" cuya trampilla nunca abrió.
- Ramas inalcanzables según elección: quien roba al marinero (§44) nunca obtiene la Caña (§43) y por tanto pierde §52 a §59 y §45 (9 secciones, 15% del libro). La elección moral tiene un coste de contenido enorme y no avisado.
- Pista y objeto redundantes: ambos objetos de §31 abren el mismo camino. El Medallón (§7) lo tienen el 100% de las partidas del bot. Con el medallón se puede saltar tanto la tirada de §17 (vía §15, opción 2 hacia §20) como el Aceite de ámbar en §31. El recado del aceite (§28, §29), que el texto presenta como imprescindible ("el elemento que faltaba para despertar el espíritu"), es en realidad prescindible. Esto también hace inútil la tirada de §17 para quien pasó por §7.

---

## 2. Trama y misterio

**Cómo se revela la verdad (orden real)**
1. §14: huellas de botas "que no son tuyas", mancha de hollín en forma de mano, cuenco con marca de cuchara. Es lo mejor del libro: hay alguien más. Pero nunca se paga: las huellas y la mano de hollín no se atribuyen a Hollin en ningún lugar.
2. §22: el diario de Orsa. La pista dice: "el faro no emite luz para guiar, sino para mantener a algo encerrado en la base". Pero el diario no se muestra. El texto de §22 acaba con "Lee el diario con atención, ve al 23", y §23 empieza con el zumbido de la sala. La lectura nunca ocurre en pantalla. La revelación existe solo como mensaje del sistema ("Nueva pista..."), lo que en las trazas de las partidas se ve como una línea de log y no como texto narrativo.
3. §50: el rumor del contrabandista ("Vi a Orsa bajar bajo las raíces del faro y nunca la vi subir") es la mejor pista de todo el libro, pero no abre nada. §12 solo ofrece la trampilla hacia §51 si sabes `diario_orsa`, no `rumor_contrabandista`. El rumor es información sin consecuencias. Además es literalmente lo mismo que dice la opción de §12 ("busca la trampilla bajo las raíces"). Un jugador que escuchó el rumor en §50 y no ha encontrado el diario no puede usarlo.
4. §51: Orsa Venn encadenada, viva, dice una frase, da la llave, enseña el hechizo "Llama del Faro" y muere. Todo en un párrafo de 78 palabras. El texto resume ("te transmite una brasa interna... ella se apaga en paz") en lugar de dramatizar. La muerte de Orsa y el traspaso del poder son el corazón emocional y el libro lo despacha como inventario.
5. §32 a §34: Ember habla en acertijo y luego el pacto se explica en una lista de hechos: "Cuenta que Orsa lo ató con un pacto por amor al faro, que se cansó de verlo esclavo y por eso dejó de renovarlo. Ella está muerta." Es discurso indirecto y resumido, justo en el clímax.

**Contradicciones de trama**
- La pista de §34 dice "Orsa se sacrificó para mantener a Ember", pero el texto de §34 dice que Orsa "se cansó de verlo esclavo y por eso dejó de renovarlo". Son dos historias opuestas: ¿lo mantuvo o dejó de mantenerlo? §36 ("El sacrificio de Orsa no fue en vano") sigue la primera; §39 ("Orsa murió en la oscuridad sin saber que su lucha había sido en vano") sigue una tercera lectura.
- El diario dice que el faro mantiene "algo encerrado en la base". Pero Ember está en la lente, arriba del todo (§31, §35). Lo que hay en la base es Orsa (§51, encadenada bajo las raíces) y el Carroñero (§27). Nada identifica qué está "encerrado en la base". El misterio central (qué es lo que el faro contiene) se contesta con otra cosa distinta (Ember arriba) sin avisar.
- Orsa en §51 "estaba viva... antes de morir", encadenada. ¿Quién la encadenó? ¿Ember? ¿Hollin? ¿Ella misma? Las "cadenas de brasa" de Ember (§37) y las cadenas de Orsa (§51) son la misma imagen sin explicación. §37 dice que la llave de Orsa suelta las cadenas de Ember, pero en §51 las cadenas de Orsa se deshacen solas sin llave.
- §34 dice "Ella está muerta" como noticia, pero quien pasó por §51 ya la vio morir, y quien no pasó por §51 jamás ha visto un cadáver ni tiene motivo para llorarla. La frase funciona solo si el jugador no conoció a Orsa y entonces no tiene peso emocional.
- Hollin en §34 "cae de rodillas... se arrastra hacia la escalera, herido pero respirando", y en §39 le tiendes la mano "y él la toma". Hollin se ha ido arrastrándose en la sección anterior y reaparece sin transición. Además no hay diálogo ni negociación: la "alianza" es una línea de resumen.
- Dos diarios: §14 tiene "un diario abierto cuyas páginas están pegadas" y §22 un "cuaderno de cuero". Ambos se describen como diarios, solo uno es útil, y el de §14 no se puede leer. Es un cabo suelto o un duplicado.

**Pistas que no pagan**
- `rumor_contrabandista` (§50): no abre nada.
- `botella` (§58): "Una botella con un mensaje de la antigua guarnición". Nunca se lee. Es la mejor promesa del libro (una guarnición que no se menciona en ningún otro sitio) y se queda en el inventario de pistas sin consecuencia.
- `marinero_muerto` y `q_marinero_fail` (§44): no tienen ningún eco en finales ni en ninguna otra sección.
- `Mapa del tesoro` (§43): es un objeto decorativo; lo que abre §45 es la pista `tesoro`, no el mapa.
- Huellas y mano de hollín (§14): no se asocian con Hollin ni con nadie.
- Las inscripciones de §24 ("No mires hacia abajo cuando el faro parpadee") son otro gancho excelente que nunca se usa: el faro no parpadea en ninguna sección y no hay mecánica ligada.
- La llave de latón tiene "grabados de oleadas" (§18). Nada en el libro vuelve sobre las olas.
- Los hechizos de elección del jugador (Llama guía, Voz de las cenizas, Vista de ámbar) no se invocan jamás en el texto. La Linterna inicial ("ilumina los lugares oscuros") tampoco. Solo "Llama del Faro" (§51) tiene continuidad. Hay mucho espacio para usar "Voz de las cenizas" en los cadáveres (§3, §7, §24).

**Giros previsibles**
- Que Ember (el "monstruo") sea en realidad una víctima ("no es el monstruo, es la llama encadenada", §51) se anticipa desde el mismo título del acertijo y desde que §29 lo llama "espíritu". No hay giro, es confirmación.
- Que el "pacto" sea esclavitud disfrazada se dice en §35 antes de que lo hayas sentido ("Renueva el pacto de esclavitud").

**Coherencia entre rutas (qué sabe el jugador según el orden)**
- Ruta con diario + §51 (S1, S3, la mayoría del bot): sabe de Orsa, de la llama encadenada y del pacto. La explicación de Ember en §34 es redundante.
- Ruta directa sin diario (S4 Brenna, S5 Tomás: §1 → §4 → §6 → §8 → §10; en S5 la pista del diario aparece igualmente porque eligen §20 por la tirada ganada): la partida S4/S5 llega a §33/§41 conociendo a Orsa solo por el diario, nunca por §51, y la frase "Ember no es un monstruo" en §51 es la única fuente del tema. Sin ella, §35 presenta cuatro opciones morales sin haber establecido por qué importan.
- Garrit (S2) roba, se alía con Hollin y nunca vio a Orsa ni a su llave: §39 dice "Orsa murió en la oscuridad..." sobre un personaje del que el jugador solo conoce un nombre grabado en una palanca (§20).
- Si el jugador falla la tirada de §17 y gana el combate de §21, llega a §23 sin haber obtenido el diario (§22). Puede reintentar desde §12, pero el texto no avisa de que se ha saltado algo.
- Ember aparece nombrado por primera vez en la descripción de objeto del Aceite de ámbar (§29: "Alimenta la llama de Ember"), antes de que el jugador sepa que existe. Hollin aparece en §33 sin ninguna introducción.

---

## 3. Personajes y tema

**Orsa Venn.** Es el único personaje con potencial trágico real (la farera encadenada que se sacrifica o se rinde). Aparece nombrada en §20 (palanca), §22 (diario), §28 (marca en el marco), §50 (rumor) y §51 (en persona). La construcción es buena: se la conoce por rastros durante todo el libro y luego se la encuentra. El fallo es la escena de encuentro: no dice nada memorable, no cuenta su historia y no tiene un gesto. "Te transmite una brasa interna" es una instrucción de diseño, no una escena.

**Ember.** Tiene la mejor frase del libro: "Frío es lo que fui, tibio lo que me dieron, ardiente lo que seré. ¿Qué soy?" (§32). Después, en §34, "habla por primera vez sin enigma" pero lo hace en discurso indirecto, que quita la voz precisamente cuando debería abrirse. El acertijo tiene dos problemas: la respuesta correcta ("Una brasa") es siempre la primera opción, y "La luz" y "El calor" llevan al mismo §33, así que de tres botones solo hay dos efectos.

**Hollin.** Es un antagonista sin identidad. Se le conoce solo por lo que dice ("Esa brasa no es tuya") y por la cabecera del combate. No sabemos si es un guardián, un carcelero, un rival de Orsa o un hermano. La mano de hollín y las huellas de §14 sugieren que ha estado en el faro, pero ningún texto lo dice. Con eso, el final de la alianza (§39) carece de peso: te alías con alguien de quien no sabes nada, a quien acabas de dejar medio muerto.

**El marinero herido (§42).** Es la escena moral más sólida del libro en micro: "Te pide algo caliente, una chispa de vida para calmar el fuego en sus venas", y el robo (§44) tiene una buena frase seca: "Solo es una bolsa." Es un dilema real porque el robo da +8 monedas y la compasión cuesta una poción valiosa. El fallo es la ausencia de peso: la compasión da caña, mapa, 5 monedas y acceso a 9 secciones; el robo da 8 monedas y nada más. No es un dilema, es una recompensa por ser bueno, y la maldad no tiene consecuencia narrativa (ninguna sección ni final lo recuerda). Además el texto lo califica ("Es un hombre roto", §43) en lugar de mostrarlo.

**El contrabandista (§46 a §50).** Funciona como pequeño hub, con voz propia ("Aguanta golpes", §48) y la mejor información del libro (§50). Pero está al inicio, cuando el jugador tiene 10 monedas, y la ruta de vuelta desde el faro es larga, así que el comercio apenas se usa. Su rumor debería ser la pista que abre §51.

**El protagonista ({nombre}).** No tiene motivación: §1 no dice por qué viene al faro, qué busca ni qué ha perdido. Es un avatar sin deseo. Los estados emocionales que se le atribuyen son genéricos ("Te sientes asustad{o|a} por el silencio", §11; "Te sientes vigilad{o|a}", §16; "Te sientes agotad{o|a}", §9). Solo la decisión final le da carácter, y llega sin carga previa. El hecho de que el protagonista termine "convirtiéndose" en farero (§38) funciona solo si hay algo que perder.

**Dilemas morales y los cuatro finales**
- Fuerza emocional, de mayor a menor:
  1. §38 (ser el farero): es el final con más potencial porque cierra el círculo con Orsa (también acabas atado al faro, y ya has visto lo que le pasó). Pero el texto lo trata como una apoteosis ("una luz que nace de tu propia carne") y no como una trampa. Le falta la ironía que el propio libro ha construido.
  2. §37 (liberar a Ember): "La luz del faro se apaga para siempre... mientras la ceniza avanza sobre la tierra herida". Es el final moralmente más complejo, porque liberar al esclavo cuesta el mundo. El texto lo etiqueta "win" y no desarrolla el coste. Tiene la mejor imagen: "La llave de hierro cae al suelo, perdiendo su brillo".
  3. §39 (aliarse con Hollin): "el sabor de la victoria es amargo como la ceniza". Es una frase sin contenido (el símil "amargo como la ceniza" es el cierre típico del modelo) y la última línea ("Orsa murió en la oscuridad sin saber que su lucha había sido en vano") es la única que da dolor, pero contradice lo que el jugador pudo ver en §51.
  4. §36 (renovar el pacto): "La costa se salva por ahora, pero el precio ha sido pagado en sangre y ceniza". Es el final más plano. Es una frase hecha y no recupera ningún elemento de la partida.
- Los cuatro finales están marcados `@end win`, y las muertes comparten un único §40 ("Solo queda el silencio") tanto si caes ante la Sombra de §21, el Carroñero de §27, el Mastín de §30 o Hollin. No hay ni un guiño al tipo de muerte.
- Ninguno de los finales recoge las decisiones del jugador (marinero, riñas, el Mapa, la botella). Ni siquiera la identidad ({nombre}, género) aparece en los finales salvo en §38.

---

## 4. Prosa y voz

**Comparación con el tono Stephen King pedido.** King escribe lo siniestro con lo cotidiano y con voz coloquial: marcas, olores concretos, frases cortas que cortan el aire, interioridad de un personaje con historia. Este texto escribe lo siniestro con adjetivos de ambientación ("gélido", "pesado", "denso") y símiles de catálogo. Los mejores momentos son los que se acercan a King por detalle concreto y doméstico: el cuenco de §14 con "la marca de cuchara", "huellas de botas que no son tuyas", el "Solo es una bolsa" de §44, "Hay una mancha de hollín con forma de mano". Lo peor es lo abstracto ("el vacío del muelle te devuelve solo el sonido de tus propios pensamientos", §59).

**Tics repetidos del modelo (recuento aproximado sobre el libro)**
- "parece/parecen": 19 veces en unas 3.700 palabras, casi una por cada sección. Es el tic principal: todo "parece" algo en lugar de ser. Ejemplos: "parece absorber la poca luz" (§2), "parecen moverse" (§3), "parece latir" (§15), "parecen dientes desdentados" (§12).
- "como si" y "como un/una": unas 15 veces. Símiles de catálogo: "como una muela rota" (§1), "como si estuvieras pisando huesos secos" (§1), "como cuencas oculares" (§5), "como la caja torácica de un animal muerto" (§13), "como sangre coagulada" (§10), "como un corazón que se niega a detenerse" (§4), "como dos canicas de vidrio" (§42). Hay un exceso de metáforas anatómicas (muela, huesos, cuencas, caja torácica, dientes, sangre, corazón, piel, dermis), que se repiten hasta perder fuerza.
- Frío abstracto: "un frío pegajoso que no debería estar ahí" (§2), "un frío que no proviene del clima sino de la responsabilidad" (§35), "El frío en los dedos de {nombre} es tan agudo que parece un pinchazo" (§6), "el frío de la piedra te cala los huesos" (§10), "el frío que emana de su cuerpo es absoluto" (§21), "El frío de la cueva se siente más profundo ahora" (§47). Trece menciones de "frío" y el cierre "El frío es absoluto" de §40. La fórmula "un frío que no viene del clima" es el tic más reconocible y aparece como moraleja en el momento de la decisión final (§35).
- Frases explicativas y moralejas: "Es una victoria pequeña, pero real en este páramo de ceniza" (§54), "Es un hombre roto" (§43), "es comida, y en este lugar eso basta" (§49), "Un trato sin palabras: monedas por supervivencia" (§47), "Es el elemento que faltaba para despertar el espíritu" (§29). El modelo explica la emoción o la función en lugar de dejarla en el objeto.
- Estados emocionales a pelo con marcador de género: "Te sientes asustad{o|a}" (§11), "agotad{o|a}" (§9), "vigilad{o|a}" (§16), "preparad{o|a}" (§26). Son los cuatro usos del marcador de género y los cuatro son "Te sientes + adjetivo". Los marcadores se usan solo para eso (más "{el|la} nuev{o|a} farer{o|a}" en §38), lo que da la sensación de que están ahí para cumplir una regla y no porque el protagonista tenga voz.
- Adjetivos genéricos de ambientación: "pesado/a" (7 veces), "podrido/a" (7), "húmedo" (varias), "oxidado/óxido" (6), "gélido". Cada espacio es húmedo, oxidado y pesado, así que ninguno se distingue.
- Olores: 17 construcciones "huele/aroma/olor/sabor a". Casi cada sección abre con un olor (azufre, grasa, moho, ozono, resina, salitre, sal...). Algunos son excelentes (grasa vieja y carne podrida, §9); el recurso se agota por sistematicidad.
- "Cada vez más": estructura "se vuelve más X con cada metro" (§13) y "el silencio es tan denso que..." (§12): fórmulas "tan X que Y" (§6, §12, §8, §2).

**Segunda persona vs tercera**
- El libro pide segunda persona pero mezcla. {nombre} aparece 6 veces en tercera persona dentro de párrafos en segunda: "La ceniza cruje bajo las botas de {nombre}, como si estuvieras pisando huesos secos" (§1, mezcla en una sola frase), "La humedad se siente en la nuca de {nombre}" (§2), §4, §6, §25 ("{nombre} oye un goteo lejano"), §26 ("{nombre} encuentra un frasco"). En §25 el párrafo cambia de "esperar bajo la luz de tu linterna" a "{nombre} oye" en la frase siguiente.
- El resto es segunda persona en presente de forma consistente. Mejor opción: eliminar {nombre} de la narración y reservarlo para diálogos ajenos ("Ember te llama {nombre}") o la escena de Orsa.

**Diálogos.** Hay muy pocos y son todos de una línea: Ember (acertijo), Hollin ("Esa brasa no es tuya"), contrabandista ("Aguanta golpes", "Vi a la farera"), Orsa ("Ember no es el monstruo, es la llama encadenada"). Salvo el acertijo, ninguno tiene cadencia propia. Hollin habla con "voz que suena como piedras chocando en un pozo" y el contrabandista con "voz que suena a grava arrastrada": dos voces con el mismo símil de textura de piedra. El marinero no habla.

**Cinco fragmentos débiles con reescritura de ejemplo (cada una de 60 palabras o menos)**

1. §35, el momento de la decisión (original: "El peso de la decisión se siente en tus hombros, un frío que no proviene del clima sino de la responsabilidad. La ceniza cae silenciosa sobre tu rostro, acumulándose en tus pestañas como una nieve gris de olvido.")

   Reescritura (47 palabras): "Cuatro caminos, y ninguno limpio. Tienes la llave de Orsa en una mano y en la otra el sudor. Detrás, Hollin respira sobre las tablas. Delante, la lente te devuelve tu cara torcida. Una pestaña se te llena de ceniza. No la apartas. Piensas en la bolsa del marinero."

2. §1, la apertura (original: "El olor a madera carbonizada se te pega en la garganta con cada bocanada. La ceniza cruje bajo las botas de {nombre}, como si estuvieras pisando huesos secos, y el faro se proyecta en la bruma como una muela rota en el horizonte.")

   Reescritura (46 palabras): "Hace tres días que no ves un árbol vivo. La ceniza te sube hasta los tobillos y cruje como cuando de niño pisabas escarcha. Al final del camino, el faro. Dijeron que lo apagaron hace diez años. Esta noche, en la ventana más alta, alguien ha encendido una luz."

3. §51, Orsa (original: "Te entrega una llave de hierro fría y, con un suspiro final, te transmite una brasa interna. Sus cadenas se deshacen en ceniza y ella se apaga en paz.")

   Reescritura (60 palabras): "Orsa tiene las muñecas en carne viva. Te mira la lámpara, luego la cara. 'Tarde', dice, y se ríe sin aire. 'Siempre tarde.' Te aprieta la mano con la llave dentro; está caliente. 'No lo mates. Yo lo ataba y le cantaba para que no pareciera una cadena.' Cierra los ojos. El hierro de sus muñecas se desmigaja como pan viejo."

4. §43, el marinero (original: "Su mirada es de una gratitud silenciosa, casi desesperada. Es un hombre roto.")

   Reescritura (35 palabras): "Se bebe la poción como quien traga un secreto. Luego te busca la manga con los dedos y no la suelta hasta que le pones la caña en la mano. 'Para mi hija', murmura, y no explica más."

5. §59, la pesca fallida (original: "El vacío del muelle te devuelve solo el sonido de tus propios pensamientos.")

   Reescritura (38 palabras): "El sedal no se mueve. Esperas tanto que oyes tu propio pulso en el corcho. Entonces algo grande, abajo, roza el anzuelo sin morderlo, como quien comprueba que sigues ahí. Recoges la línea despacio. Está seca, y no debería."

---

## 5. Continuidad y errores

Lista de contradicciones, cabos sueltos y elementos inexistentes:

1. **Pacto**: la pista de §34 ("se sacrificó para mantener a Ember") contradice el texto de §34 ("dejó de renovarlo"). Ver sección 2.
2. **Diario no mostrado**: §22 dice "Lee el diario con atención" y §23 no contiene su contenido. La revelación central existe solo como pista del sistema.
3. **Hollin desaparece y vuelve**: §34 (se arrastra hacia la escalera) vs §39 (le tiendes la mano).
4. **§21 win=23**: entras en la Cámara del Mecanismo sin haber abierto la trampilla (§20) ni leído el diario (§22). El texto de §23 ("El mecanismo ahora emite un zumbido constante") presupone que has activado algo.
5. **§43/§44 hacia §29**: de la bodega a la despensa, que está junto a la escalera alta (§28). Salto espacial.
6. **§31 retroceso a §28**: pasa por alto §30 (balcón).
7. **Medallón/aceite redundantes**: el aceite se presenta como imprescindible (§29) y el medallón lo salta (§31). Lo mismo con la tirada de §17 y la opción 2 de §15.
8. **Dos diarios (§14 y §22)**, el primero ilegible y sin uso.
9. **Mano de hollín y huellas (§14)**: pistas de presencia ajena sin atribución.
10. **"Raíces del faro"**: §12 ofrece la "trampilla bajo las raíces" dentro de un pasillo de azulejos. Las únicas raíces que aparecen están fuera (§2). §50 y §51 usan "raíces" como lugar sin que se explique cómo se llega.
11. **Nombres antes de presentación**: Ember aparece como destinatario del aceite en §29 sin presentación. Hollin entra sin presentación en §33.
12. **Sala de Engranajes (§25)**: "Las ruedas dentadas están quietas" tras el "zumbido constante" y el temblor de §23, que está a un paso.
13. **Mapa del tesoro**: objeto sin función (la apertura de §45 depende de la pista `tesoro`).
14. **Botella (§58)**: "mensaje de la antigua guarnición": ninguna guarnición se menciona en otro lugar, y el mensaje nunca se lee.
15. **Inscripción de §24** ("No mires hacia abajo cuando el faro parpadee"): el faro no parpadea en ninguna sección.
16. **Faro apagado o encendido**: el título de §31 es "Linterna Apagada" y §36/§37 hablan de volver a encender o apagar el faro, pero §15 describe un pedestal con "brillo tenue y parpadeante" y el diario dice que el faro emite luz. No queda claro en qué estado está el faro al llegar.
17. **Los dos marineros**: en §7 hay un "marinero ahogado" (cuerpo, @corpse) y en §42 un "marinero herido" vivo. El segundo escondió un alijo en los cimientos (§43) pero está en la bodega interior, y la Caña que da se llama "del marinero" y sirve para pescar en una costa que no puede haber pisado herido. Nada indica cómo el herido pudo esconder el alijo.
18. **Carroñero**: §27 lo vincula con el sonido de §6 (buen guiño), pero el Carroñero está en la bodega, no en la costa. El sonido de §6 entre los cascos del exterior "arrastrándose por la piedra" no se atribuye a nada que se vea fuera.
19. **Hechizos**: el jugador elige tres de seis, pero el libro no usa ninguno salvo Llama del Faro. Para el jugador, la elección de magia no importa en la historia.
20. **Mastín**: §30 tiene flee=28. Si se huye y se vuelve a subir por §28 a §30, el libro no dice nada sobre el estado del mastín. (No he podido verificarlo en el motor; conviene comprobarlo.)

---

## 6. Propuestas priorizadas (máximo 10)

| # | Propuesta | Secciones | Esfuerzo |
|---|-----------|-----------|----------|
| 1 | Mostrar el diario de Orsa como texto real y unificar la historia del pacto | §22, §23, §34, §36, §39 | Medio |
| 2 | Reescribir el encuentro con Orsa como escena con diálogo, y abrirlo también con el rumor del contrabandista | §51, §12, §50 | Medio |
| 3 | Reescribir los finales con ecos de las decisiones (marinero, Orsa, Hollin) y muertes diferenciadas | §36 a §40, §44 | Medio |
| 4 | Dar identidad a Hollin y colocar su rastro desde el Acto I | §14, §33, §34, §39 | Medio |
| 5 | Reparar los saltos incoherentes de ruta (21→23, 43/44→29, 31→28, 24→21) | §21, §23, §24, §31, §43, §44 | Bajo |
| 6 | Hacer que el robo al marinero tenga consecuencia narrativa y que la compasión no sea solo recompensa material | §42 a §44, finales | Bajo/Medio |
| 7 | Dar propósito a la botella y al Mapa o recortarlos | §43, §58 | Bajo |
| 8 | Pasada de estilo para eliminar tics, quitar {nombre} en tercera persona y reescribir 8 a 10 secciones débiles | §1, §2, §4, §6, §9, §35, §47, §54, §59 | Medio/Alto |
| 9 | Resolver la redundancia medallón / aceite / tirada de §17 | §15, §17, §29, §31 | Bajo |
| 10 | Dar un gancho al protagonista en §1 y usar los hechizos elegidos como llaves de pista | §1, §3, §7, §24 | Medio |

Notas por propuesta:

1. **Diario y pacto.** Elegir una sola versión de la historia. Recomendación: Orsa ató a Ember por amor, pero con los años comprendió que lo esclavizaba; no dejó de renovar el pacto por cansancio sino porque estaba muriendo y no podía seguir. Así "se sacrificó" y "dejó de renovarlo" son verdad a la vez. El diario debe responder a la pregunta "qué hay encerrado en la base": la propia Orsa, encadenada por su elección al mecanismo.
2. **Orsa.** Dos puertas de entrada (diario o rumor) a §12, y una escena con voz propia, con el único diálogo largo del libro. Debe adelantar la decisión de §35 sin imponerla.
3. **Finales.** Cada uno debe nombrar al menos una decisión del jugador (con `@clue` condicional si el motor lo soporta, o con variantes de sección). §38 debe cerrar con la imagen de las muñecas de Orsa. §37 debe pagar el coste del mundo. §40 debe tener al menos tres variantes (Sombra, bestia, Hollin).
4. **Hollin.** Una frase en §14 ("El hollín es de alguien que se apoya en las paredes para caminar") y una en §33 que lo ate al faro (era el ayudante de Orsa, o su carcelero). Sin identidad, §39 no funciona.
5. **Rutas.** Cambiar `win=23` de §21 por una sección puente corta, o llevar a §20. Añadir una línea de transición en §43/§44 ("Subes por la trampilla...") y que §31 devuelva a §30. §24 debe tener un camino diferente a volver al combate.
6. **Marinero.** Que el marinero muera tras el robo, que el contrabandista lo mencione si se le vuelve a ver y que el Carroñero de §27 sea su compañero de tripulación. Ese eco se puede reutilizar en el final.
7. **Botella y Mapa.** Añadir una sección "Leer la botella" de 60 palabras que ancle la guarnición y que el mensaje diga algo sobre Hollin u Orsa. O eliminar el clue.
8. **Estilo.** Pasada global con una lista de prohibiciones: "parece", "como si", "un frío que", "se siente", más de un olor por sección, un símil por sección como máximo.
9. **Redundancias.** El Aceite debería ser necesario (quitar la opción del medallón en §31) o la opción de medallón debería llevar a otra versión de §32 (Ember reconoce el medallón y el acertijo cambia). El medallón de la llama extinguida podría ser el símbolo de la guarnición de la botella, enlazando las dos pistas.
10. **Protagonista.** En §1, una sola frase de motivación (alguien enciende la luz de un faro apagado desde hace años). Usar los hechizos elegidos como opciones condicionales: "Si conoces Voz de las cenizas, escucha al muerto" en §3, §7, §24.

### Prompts listos para Gemma (las tres propuestas principales)

**Prompt 1: el diario de Orsa (§22/§23 y coherencia del pacto)**

```
Eres un escritor de terror gótico en español, estilo Stephen King: frases concretas, olores y objetos cotidianos, nada de "parece", "como si" ni "un frío que". Segunda persona, presente. No uses el nombre del protagonista. Escribe la sección 22 de un librojuego: el jugador abre el diario de cuero de Orsa Venn, la farera, en la cámara del mecanismo. Muestra TRES entradas cortas del diario, con fecha y letra cada vez más frenética (60 a 110 palabras en total). Hechos que debe contener y no contradecir: Orsa ató a la llama Ember al faro con un pacto por amor al faro; con los años entendió que lo esclavizaba; no dejó de renovar el pacto por cansancio sino porque se estaba muriendo, y decidió quedarse encadenada bajo las raíces para que alguien pudiera elegir después. Termina con una última línea que sugiera que alguien más ha estado leyendo el diario. Cierra con la opción: "Cierra el cuaderno, ve al 23." Devuelve solo el texto de la sección, sin comentarios.
```

**Prompt 2: Orsa en §51**

```
Escribe en español la escena donde el jugador encuentra a Orsa Venn, farera moribunda, encadenada bajo las raíces del faro. Tono Stephen King: íntimo, concreto, sin adjetivos genéricos. Segunda persona, presente. Entre 150 y 200 palabras. Debe haber diálogo directo de Orsa con voz propia (cansada, irónica, afecto por Ember). Incluye UN detalle físico concreto (las muñecas, el olor, un objeto de su vida) y un gesto al entregarte una llave de hierro. Ella dice, con sus propias palabras, que Ember no es un monstruo sino una llama encadenada, y que ella lo ató por amor y se arrepintió. Al morir, sus cadenas se deshacen en ceniza. No expliques emociones ("sientes tristeza"): muéstralas con acciones. No uses "parece", "como si" ni "frío". Termina con la única opción: "Regresa al pasillo, ve al 12." Devuelve solo el texto.
```

**Prompt 3: finales con eco de decisiones**

```
Reescribe los cuatro finales de un librojuego de terror oscuro, en español, segunda persona, presente, estilo Stephen King. Cada final tiene entre 90 y 130 palabras, un cierre de una sola frase corta y contundente, y UNA imagen concreta (no un símil). Final A (renovar el pacto): la costa se salva y Ember sigue atado; el jugador oye a Ember cantar la canción de Orsa. Final B (liberar a Ember con la llave de hierro): el faro se apaga para siempre, la ceniza avanza, pero Ember se va riendo; la llave pierde su brillo en el suelo. Final C (ser el nuevo farero): el jugador acaba atado igual que Orsa; haz que la ironía sea explícita en una imagen (las muñecas). Final D (aliarse con Hollin): una alianza fría; Hollin sonríe con dientes de ceniza; Orsa murió sin saber que esto ocurriría. Cada final termina con una línea condicional que el motor pueda activar: "Si sabes la pista marinero_muerto: [una frase que recuerde la bolsa robada]". Prohibido: "parece", "como si", "un frío que no viene del clima", "amargo como la ceniza". Devuelve los cuatro textos separados con "§36", "§37", "§38", "§39".
```
