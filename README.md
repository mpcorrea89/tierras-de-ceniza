# Tierras de Ceniza (MetaLibroEngine)

Librojuego RPG móvil en un solo HTML. Saga "Las Tierras de Ceniza", prelude "El último faro".

- `books/cenizas.txt` — el libro (formato `§ N`, directivas `@...`)
- `rulesets/ashlands.json` — reglas del mundo
- `template.html` — motor (un solo HTML)
- `tools/` — build (`python3 tools/build.py cenizas`), parser, generadores de assets
- Validar antes de entregar: `python3 tools/validate_book.py --all`, `python3 tools/build.py cenizas && python3 tools/test_engine.py`, `python3 tools/balance_check.py`, `python3 tools/bot_partidas.py`
- `analysis/` — informes, debates de expertos y scripts de calibración
- `dist_ultima/` — última versión jugable (v5.3) y dossiers para análisis
- `gemma_tandas/`, `prompts_gemma.*`, `pack_gemma_preludio.md` — prompts de arte

Nota: la v5.5 y el plan maestro v6 viven en los archivos de la última sesión de Fable; súbelos a `v5_5/` cuando quieras.
