# Ilustraciones de Omni Book y Tierras de Ceniza

**Decidido el 26-12-2026:** el estilo queda fijado, **figura negra sobre papel** (motor/REGLAS_OMNI_BOOK.md, «Verse»). Todas las ilustraciones que hay hoy son **provisionales**: se rehacen en ese estilo cuando cada zona del Capítulo 1 esté cerrada, para no hacerlas dos veces. Algunas salieron de Gemini.

Las del 14-12 y anteriores se quitaron; el historial de git las guarda.

## Lo que usa hoy el Capítulo 1 (motor/demos/recorrer.html)

Todo se mete dentro del archivo al armarlo con `python3 tools/build_hojas.py` (→ `dist/recorrer.html`).

| Qué | Dónde está | Notas |
|---|---|---|
| La isla vista desde arriba | `assets/mapa/isla.webp` | provisional |
| Gente de la isla (fichas de papel) | `assets/mapa/gente.webp` + `gente_il.json` | provisional |
| El viajero por capas (ropa y equipo) | `assets/mapa/viajero_il.webp` + `viajero_il.json` | provisional |
| Casas, planos y objetos | `assets/mapa/total.webp` + `total.json` | provisional |
| Piezas de mecánicas (Sculta) | `assets/mapa/mecanica.webp` + `mecanica.json` | provisional |
| Sierpe marina | `assets/mapa/sierpe/*.webp` | provisional |
| Un fondo por lugar (14 escenarios) | `assets/fondos/*.webp` | provisional; originales de Gemini en `assets/fondos/gemini` |
| Portada: libro, galaxia, mochila | `assets/omnibook/` | provisional |
| Libro en 3D | `assets/libro3d/` | provisional |
| Letra del libro | `assets/letras/` | definitiva |

## El motor MetaLibro (template.html)

El motor las busca por el nombre en minúsculas, sin tildes y con `_` en vez de espacios (por ejemplo «Orsa Venn» → `orsa_venn`). Si falta una, el juego sigue con su respaldo. Después de agregar imágenes: `python3 tools/build.py cenizas`.

| Qué | Dónde va el original | Herramienta | Resultado | Tamaño |
|---|---|---|---|---|
| Retratos de personajes y enemigos | `assets/enemies_src/<nombre>.jpg` | `tools/make_enemies.py` | `assets/enemies/<nombre>.webp` | 256 px de alto, fondo transparente |
| Objetos | `assets/items_src/<nombre>.jpg` | `tools/make_items.py` | `assets/items/<nombre>.webp` | 192 px máx. |
| Escenas (`@scene`) | — | a mano | `assets/scenes/<nombre>.webp` | 4:3, 800 × 600 |
| Fondos de mecánicas (`@fondos cenizas`) | — | a mano | `assets/fondos/cenizas/<mecanica>.webp` | 3:4, 1024 px de alto o más |

Los prompts para Gemini (guía de estilo, personajes y una indicación por imagen) están en el Claude Doc «Tierras de Ceniza: prompts de ilustraciones para Gemini». Al rehacer una imagen, pedir siempre figura negra sobre papel, sin copiar arte de otros juegos.
