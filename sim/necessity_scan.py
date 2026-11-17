#!/usr/bin/env python3
"""EXPLORATORY scan (not pre-registered): which collaborative constants can be
set to zero without losing all bistability, in the full eight-constant model
of program/MODEL.md? For each pattern of zeros, random constant sets are drawn
and the steady states in the open simplex are counted with the eliminator of
sim/region_check.py.

    python3 sim/necessity_scan.py > results/necessity_scan_log.txt
"""
from __future__ import annotations

import itertools
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from region_check import steady_states  # noqa: E402

SEED, N = 2026, 20000
COLLAB = ["a", "b", "c", "d"]


def draw(rng, zero):
    k = {n: 10 ** rng.uniform(-1, 1) for n in ("k1", "k2", "k3", "k4")}
    for n in COLLAB:
        k[n] = 0.0 if n in zero else 10 ** rng.uniform(-1, 2.5)
    return k


def main() -> int:
    print("EXPLORATORY — NECESSITY OF THE COLLABORATIVE CONSTANTS (full model, no symmetry)")
    print(f"  seed {SEED} ; {N} draws per pattern ; standard rates log-uniform on (0.1, 10) ; "
          f"non-zero collaborative constants log-uniform on (0.1, 316)\n")
    print("zeroed constants   sets with 3 or more steady states   largest count seen")
    rng = random.Random(SEED)
    for r in (0, 1, 2, 3):
        for zero in itertools.combinations(COLLAB, r):
            multi, best = 0, 0
            for _ in range(N):
                k = draw(rng, zero)
                n = len(steady_states(k["k1"], k["k2"], k["k3"], k["k4"], k["a"], k["b"], k["c"], k["d"]))
                best = max(best, n)
                multi += n >= 3
            print(f"{','.join(zero) or 'none':16s}   {multi:6d} of {N}                         {best}")
    print("\n  A zero count is not a proof of impossibility: it is a reason to try to prove it.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
