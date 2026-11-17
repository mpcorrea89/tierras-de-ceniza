#!/usr/bin/env python3
"""MetaLibroEngine - chequeo de balance contra objetivos (formato del skill rpg).

Uso: python3 tools/balance_check.py [--ruleset ashlands] [--n 4000] [--diff Normal] [--strict]

Lee los enemigos del ruleset (no los números viejos del script), simula cada combate con el
modelo de analysis/calib.py (Pulso y Táctico) para tres arquetipos y compara con los objetivos
de metalibro-juegos:
  - combates normales: victoria ≥80 % sin ayudas
  - vida perdida al ganar: ≈20 % / 40 % / 70 % (combate fácil / medio / jefe), ±12 puntos
  - el jefe aislado se informa sin exigir porcentaje: el objetivo 80–87 % es de la partida
    completa al primer intento (con magia, objetos y pistas), y se mide con el bot del libro
Imprime una fila por combate y marca ✗ lo que se sale. Con --strict termina con código 1.
Nota: es un modelo del motor, no el motor. Si cambias fórmulas en template.html, cámbialas
también en analysis/calib.py.
"""
import argparse, json, pathlib, random, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analysis"))
import calib  # noqa: E402

ARCH = {
    "equilibrado": dict(des=5, fue=5, agu=4, sue=5, w="espada", arm=1, sh=False),
    "destreza":    dict(des=8, fue=3, agu=4, sue=5, w="daga", arm=1, sh=False),
    "fuerza":      dict(des=3, fue=8, agu=4, sue=5, w="hacha", arm=1, sh=False),
}
HAB = 4  # jugador "normal" con el dial

# objetivo de vida perdida por orden de dificultad (el último es el jefe)
HP_TARGETS = [20, 40, 70]
WIN_MIN = 80
TOL = 12


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ruleset", default="ashlands")
    ap.add_argument("--n", type=int, default=4000)
    ap.add_argument("--diff", default="Normal")
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()
    random.seed(a.seed)
    rules = json.loads((ROOT / "rulesets" / f"{a.ruleset}.json").read_text(encoding="utf-8"))
    en = {k: {kk: v[kk] for kk in ("sk", "hp", "dmg", "arm", "heavy")} for k, v in rules["enemies"].items()}
    calib.ENEM = en
    # orden por dificultad (hp*dmg*sk): el último es el jefe, el penúltimo el medio, el resto fáciles
    order = sorted(en, key=lambda n: en[n]["hp"] * en[n]["dmg"] * en[n]["sk"])
    tiers = {n: 0 for n in order}
    if len(order) >= 2:
        tiers[order[-2]] = 1
    tiers[order[-1]] = 2
    bad = 0
    print(f"Ruleset {a.ruleset} · dificultad {a.diff} · {a.n} combates por celda · jugador normal (hab {HAB})")
    print(f"{'enemigo':20s} {'arquetipo':12s} {'modo':8s} {'victoria':>9s} {'vida perdida':>13s}  objetivo")
    for name in order:
        tgt_hp = HP_TARGETS[tiers[name]]
        boss = name == order[-1]
        for an, c in ARCH.items():
            for mode in ("pulso", "tactico"):
                win, lost = calib.run(mode, c, name, HAB, a.diff, N=a.n)
                ok_w = True if boss else win >= WIN_MIN
                ok_h = abs(lost - tgt_hp) <= TOL
                mark = "✓" if ok_w and ok_h else "✗"
                bad += mark == "✗"
                goal = ("jefe: solo informa" if boss else f"≥{WIN_MIN} %") + f", ~{tgt_hp} %"
                print(f"{name:20s} {an:12s} {mode:8s} {win:8.0f}% {lost:12.0f}%  {goal} {mark}")
    print(f"\n{bad} celdas fuera de objetivo.")
    sys.exit(1 if (a.strict and bad) else 0)


if __name__ == "__main__":
    main()
