#!/usr/bin/env python3
"""G3.3 — exact rational witnesses with one recruitment pair switched off
(protocol/PREREG-G3.3-necessity.md).

    python3 sim/witness_search2.py > results/witness2_log.txt

Two rational points of the open simplex are prescribed as steady states; the
four equations are linear in the six remaining constants and are solved
exactly. A strictly positive solution with negative trace and positive
determinant at both points is kept. Writes data/witness2.json.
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
NAMES = ["k1", "k2", "k3", "k4", "a", "b", "c", "d"]


def F(k, u, m):
    h = 1 - u - m
    return ((k["k3"] + k["c"] * u) * h - (k["k1"] + k["a"] * m) * u,
            (k["k2"] + k["b"] * m) * h - (k["k4"] + k["d"] * u) * m)


def trdet(k, u, m):
    h = 1 - u - m
    j11 = k["c"] * h - (k["k3"] + k["c"] * u) - (k["k1"] + k["a"] * m)
    j12 = -(k["k3"] + k["c"] * u) - k["a"] * u
    j21 = -(k["k2"] + k["b"] * m) - k["d"] * m
    j22 = k["b"] * h - (k["k2"] + k["b"] * m) - (k["k4"] + k["d"] * u)
    return j11 + j22, j11 * j22 - j12 * j21


def check(k, pts, zero):
    """Exact re-check; empty list = accepted."""
    faults = []
    for n in NAMES:
        if n in zero and k[n] != 0:
            faults.append(f"{n} should be zero")
        if n not in zero and k[n] <= 0:
            faults.append(f"{n} not strictly positive")
    if pts[0] == pts[1]:
        faults.append("points not distinct")
    for (u, m) in pts:
        if not (u > 0 and m > 0 and u + m < 1):
            faults.append("point outside the open simplex")
        if F(k, u, m) != (0, 0):
            faults.append(f"({u}, {m}) is not a steady state")
        tr, det = trdet(k, u, m)
        if not (tr < 0 and det > 0):
            faults.append(f"({u}, {m}): trace {tr}, det {det}")
    return faults


def search(zero, rng):
    free = [n for n in NAMES if n not in zero]
    syms = sp.symbols(" ".join(free))
    grid = [Fr(i, 20) for i in range(1, 20)]
    for tried in range(1, 40001):
        p1 = (rng.choice(grid[8:]), rng.choice(grid[:5]))
        p2 = (rng.choice(grid[:5]), rng.choice(grid[8:]))
        if p1[0] + p1[1] >= 1 or p2[0] + p2[1] >= 1:
            continue
        ks = {n: (0 if n in zero else s) for n, s in zip(NAMES, [None] * 8)}
        for n, s in zip(free, syms):
            ks[n] = s
        eqs = []
        for (u, m) in (p1, p2):
            eqs += list(F(ks, sp.Rational(u.numerator, u.denominator), sp.Rational(m.numerator, m.denominator)))
        A, _ = sp.linear_eq_to_matrix(eqs, syms)
        null = A.nullspace()
        for w in itertools.product(range(-4, 5), repeat=len(null)):
            if not any(w):
                continue
            v = sum((wi * nv for wi, nv in zip(w, null)), sp.zeros(len(free), 1))
            if all(x > 0 for x in v):
                den = sp.ilcm(*[sp.Rational(x).q for x in v])
                ints = [int(x * den) for x in v]
                g = sp.igcd(*ints)
                k = {n: Fr(0) for n in NAMES}
                for n, x in zip(free, ints):
                    k[n] = Fr(x, int(g))
                if not check(k, [p1, p2], zero):
                    return tried, k, [p1, p2]
    return None


def main() -> int:
    print("G3.3 — EXACT WITNESSES WITH ONE RECRUITMENT PAIR SWITCHED OFF")
    rng = random.Random(2026)
    out, ok = {}, True
    for label, zero in (("cd_zero", ("c", "d")), ("ab_zero", ("a", "b"))):
        res = search(zero, rng)
        if res is None:
            print(f"  {label}: NOT FOUND (says nothing about non-existence)")
            ok = False
            continue
        tried, k, pts = res
        print(f"  {label}: found after {tried} draws")
        print("    constants: " + ", ".join(f"{n} = {k[n]}" for n in NAMES))
        for (u, m) in pts:
            tr, det = trdet(k, u, m)
            print(f"    point ({u}, {m}): F = {tuple(str(x) for x in F(k, u, m))} ; trace {tr} ; det {det}")
        bad = dict(k)
        bad["k1"] = k["k1"] * Fr(101, 100)
        rej = bool(check(bad, pts, zero))
        ok &= rej
        print(f"    [{'PASS' if rej else 'FAIL'}] negative control: k1 changed by 1 % is rejected")
        out[label] = {"constants": {n: str(k[n]) for n in NAMES}, "points": [[str(u), str(m)] for u, m in pts]}
    (ROOT / "data" / "witness2.json").write_text(json.dumps(out, indent=1) + "\n")
    print("  written to data/witness2.json" if ok else "  INCOMPLETE")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
