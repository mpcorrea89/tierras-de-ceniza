# Ilustraciones de Tierras de Ceniza

Las ilustraciones se quitaron el 14-12 para rehacerlas cuando la historia y las secciones estén cerradas. El historial de git guarda las anteriores.

Los prompts para Gemini (guía de estilo, personajes y una indicación por imagen) están en el Claude Doc «Tierras de Ceniza: prompts de ilustraciones para Gemini».

El motor las busca por el nombre en minúsculas, sin tildes y con `_` en vez de espacios (por ejemplo «Orsa Venn» → `orsa_venn`). Si falta una, el juego sigue con su respaldo.

| Qué | Dónde va el original | Herramienta | Resultado | Tamaño |
|---|---|---|---|---|
| Retratos de personajes y enemigos | `assets/enemies_src/<nombre>.jpg` | `tools/make_enemies.py` | `assets/enemies/<nombre>.webp` | 256 px de alto, fondo transparente |
| Objetos | `assets/items_src/<nombre>.jpg` | `tools/make_items.py` | `assets/items/<nombre>.webp` | 192 px máx. |
| Casillas del mapa | `assets/tiles_src/<bioma>_<n>.png` | `tools/make_tiles.py` | `assets/tiles/<bioma>_<n>.webp` | 256 × 296, hexágono en punta |
| Fichas del jugador | `assets/tokens_src/m.jpg`, `f.jpg` | `tools/make_tokens.py` | `assets/tokens/m.webp`, `f.webp` | 256 px de alto |
| Fondo de combate | — | a mano | `assets/battle/fondo.webp` | ~900 × 672 |
| Mochila | — | a mano | `assets/battle/mochila.webp` | ~700 × 938 |
| Escenas (`@scene`) | — | a mano | `assets/scenes/<nombre>.webp` | 4:3, 800 × 600 |
| Fondos de mecánicas (`@fondos cenizas`) | — | a mano | `assets/fondos/cenizas/<mecanica>.webp` | 3:4, 1024 px de alto o más |

Después de agregar imágenes: `python3 tools/build.py cenizas`.
