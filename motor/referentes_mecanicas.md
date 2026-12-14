# Referentes de cada mecánica

Cada mecánica de MetaLibro se compara con su "gemela" en el juego que mejor la resolvió, como se hizo con la ganzúa de Skyrim. La regla: copiar la **sensación** y lo que los jugadores valoran (el gesto se parece a la acción, el fallo enseña algo, saber premia), nunca el arte, los nombres ni los textos del juego.

| Mecánica | Gemela | Qué valoran los jugadores | Qué tomamos | Qué queda |
|---|---|---|---|---|
| Ganzúa (`@lock`) | Skyrim | Girar y sentir el punto; la ganzúa se rompe; punto al azar | Punto al azar, ganzúa que entra en la ranura y se gasta | Probar en el teléfono |
| Candado de rueda (`@lock`) | Resident Evil, The Room | El número está escrito en el mundo | Rueda que se gira y combinación sacada de pistas | — |
| Combinar (`@combine`) | Resident Evil | Juntar dos cosas del bolso y entender por qué | Recetas por tipo, resultado visible, recetario | — |
| Examinar (`@spot`) | Layton, Sherlock Holmes | Tocar la escena y que algo responda | Lupa sobre la ilustración, la vela se apaga | Monedas de pista escondidas (ya posibles con `objeto=objeto Moneda de pista`) |
| Palancas (`@levers`) | Zelda, Tomb Raider | Oír cuántas están bien y razonar | Mango que se arrastra, palancas duras según la Fuerza | — |
| Secuencia (`@sequence`) | Ocarina of Time (canciones) | La melodía se aprende de un muro y se toca tú mismo | Progreso en notas ♪, la pista te enseña el orden y lo hace sonar, pero lo repites tú (Relato la resuelve) | — |
| Descifrar (`@cipher tipo=glifos`) | Chants of Sennaar | Adivinar el sentido de cada signo y que el juego confirme cuando la palabra entera está bien | Glifos fijos por letra, sin intentos que se gastan, la palabra se fija al estar bien, `letras=` da algunas | La versión César y espejo siguen para libros simples |
| Mapa (`@treasure`) | Red Dead Redemption 2 | El mapa es un dibujo de señales; hay que reconocer el lugar | `mapa=c_id` abre un boceto con señales y la ✕; niebla: solo ves lo cercano (Relato ve todo) | — |
| Contrarreloj (`@countdown`) | Majora's Mask | El reloj siempre a la vista y el aviso de las últimas horas | Barra por turnos siempre arriba, aviso a la mitad (`mitad=`) y en el último turno (`final=`), rojo al final | — |
| Pistas (`@hint`) | Profesor Layton | Monedas de pista que se encuentran mirando la escena; la súper pista | Se pagan con «Moneda de pista» antes que con oro; la tercera es la súper pista | — |
| Juicio (`@trial`) | Ace Attorney | Recorrer el testimonio, insistir, presentar la prueba en la frase exacta | ◀ ▶ por las frases, «Insistir» (`mas=`, `revela=`), solo las frases con `prueba=` mienten; presentar donde no miente cuesta | — |
| Deducción (`@deduce`) | The Case of the Golden Idol, Obra Dinn | Las palabras se ganan investigando; «casi» cuando falta poco | Palabras `Nombre:c_id` que aparecen al saber la pista; aviso de cuántas faltan; «Casi» con una pieza mal | Regla de tres de Obra Dinn (confirmar en bloques) |
| Trampa (`@disarm`) | Baldur's Gate 3 | Hace falta la herramienta; verla antes salva | `herramienta=` obligatoria (no en Relato), `gasta=si` la consume al lograrlo, `aviso=` la esquiva | Detectarla con una tirada al entrar |
| Forja (`@craft tipo=forja`) | Kingdom Come: Deliverance II | El hierro se enfría; golpear donde hace falta; el fuelle | Calor que baja, golpes en marcas distintas, fuelle para recalentar, grietas en frío; pocas calentadas = obra maestra | — |
| Pesca (`@craft tipo=pesca`) | Stardew Valley | Mantener al pez dentro de la barra | Mantener apretado para subir la barra; el medidor sube dentro y baja fuera; perfecto si nunca se escapa | — |
| Dados (`@dice`) | Kingdom Come (Farkle) | Arriesgar o anotar; perderlo todo con una mala tirada | Seis dados, apartar los que puntúan, anotar o seguir, meta 1500, tirada de la suerte; `juego=suma` deja el juego anterior | Dados trucados como objetos |

Todos siguen las reglas de oro: el módulo está apagado por defecto, los tres modos están sincronizados y fallar abre otro camino.
