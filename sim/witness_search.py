#!/usr/bin/env python3
"""G2.1 — search for an exact rational bistability witness of the model in
program/MODEL.md (protocol/PREREG-G2.1-G3.1-witness.md).

    python3 sim/witness_search.py > results/witness_log.txt

For three rational points the steady-state equations are linear in the eight
constants. We solve them exactly (sympy rationals), look for a strictly
positive solution in the two-dimensional solution space, and check the
Jacobian signs exactly. Writes data/witness.json.
"""
from __future__ import annotations

import itertools
import json
import random
import sys
from fractions import Fraction as Fr
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parent.parent
SEED = 2026
NAMES = ["k1", "k2", "k3", "k4", "a", "b", "c", "d"]


def F(par, u, m):
    k1, k2, k3, k4, a, b, c, d = par
    h = 1 - u - m
    return (k3 + c * u) * h - (k1 + a * m) * u, (k2 + b * m) * h - (k4 + d * u) * m


def jac(par, u, m):
    k1, k2, k3, k4, a, b, c, d = par
    h = 1 - u - m
    j11 = c * h - (k3 + c * u) - (k1 + a * m)
    j12 = -(k3 + c * u) - a * u
    j21 = -(k2 + b * m) - d * m
    j22 = b * h - (k2 + b * m) - (k4 + d * u)
    return j11, j12, j21, j22


def solve(points):
    """Positive rational constants vanishing F at the three points, or None."""
    syms = sp.symbols(" ".join(NAMES))
    eqs = []
    for (u, m) in points:
        f1, f2 = F(syms, sp.Rational(u.numerator, u.denominator), sp.Rational(m.numerator, m.denominator))
        eqs += [f1, f2]
    A, _ = sp.linear_eq_to_matrix(eqs, syms)
    null = A.nullspace()
    if len(null) < 1:
        return None
    # look for a strictly positive combination with small integer weights
    for w in itertools.product(range(-6, 7), repeat=len(null)):
        if not any(w):
            continue
        v = sum((wi * n for wi, n in zip(w, null)), sp.zeros(8, 1))
        if all(x > 0 for x in v):
            den = sp.ilcm(*[sp.Rational(x).q for x in v])
            v = v * den
            g = sp.igcd(*[int(x) for x in v])
            return [Fr(int(x), int(g)) for x in v]
    return None


def classify(par, u, m):
    j11, j12, j21, j22 = jac(par, u, m)
    tr, det = j11 + j22, j11 * j22 - j12 * j21
    return tr, det, ("stable" if tr < 0 and det > 0 else "saddle" if det < 0 else "other")


def main() -> int:
    rng = random.Random(SEED)
    grid = [Fr(i, 20) for i in range(1, 20)]
    print("G2.1 — EXACT RATIONAL WITNESS SEARCH")
    print(f"  seed {SEED} ; points on the grid of twentieths in the open simplex")
    tried = 0
    while tried < 20000:
        tried += 1
        # hypomethylated point, middle point, hypermethylated point
        lo = (rng.choice(grid[9:]), rng.choice(grid[:4]))
        hi = (rng.choice(grid[:4]), rng.choice(grid[9:]))
        mid = (rng.choice(grid[3:10]), rng.choice(grid[3:10]))
        pts = [lo, mid, hi]
        if any(u + m >= 1 for u, m in pts) or len(set(pts)) < 3:
            continue
        par = solve(pts)
        if par is None:
            continue
        kinds = [classify(par, u, m)[2] for u, m in pts]
        if kinds == ["stable", "saddle", "stable"]:
            print(f"  witness found after {tried} draws")
            out = {"constants": {n: str(p) for n, p in zip(NAMES, par)},
                   "points": {k: [str(u), str(m)] for k, (u, m) in zip(["lo", "mid", "hi"], pts)}}
            for k, (u, m) in zip(["lo", "mid", "hi"], pts):
                tr, det, kind = classify(par, u, m)
                f1, f2 = F(par, u, m)
                print(f"  P_{k} = ({u}, {m})  F = ({f1}, {f2})  trace {tr}  det {det}  -> {kind}")
            print("  constants: " + ", ".join(f"{n} = {p}" for n, p in zip(NAMES, par)))
            (ROOT / "data" / "witness.json").write_text(json.dumps(out, indent=1) + "\n")
            print("  written to data/witness.json")
            return 0
    print(f"  NOT FOUND after {tried} draws (says nothing about non-existence)")
    return 1


if __name__ == "__main__":
    sys.exit(main())
