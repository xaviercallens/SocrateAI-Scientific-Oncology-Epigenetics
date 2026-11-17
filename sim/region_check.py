#!/usr/bin/env python3
"""G3.2 — independent numerical scan of the symmetric sub-family
(protocol/PREREG-G3.2-region.md).

    python3 sim/region_check.py > results/region_check_log.txt

Steady states are found WITHOUT the claimed condition: m is eliminated from
F1 = 0 (linear in m), the resulting quartic in u is solved in floating point,
and roots in the open simplex are counted. The count is then compared with
membership in R: k1 < b and 4*k1*k2*b < a*(b - k1)^2.
"""
from __future__ import annotations

import json
import random
import re
import sys
from pathlib import Path

import numpy as np
from numpy.polynomial import polynomial as P

ROOT = Path(__file__).resolve().parent.parent
SEED, N = 2026, 2000


def steady_states(k1, k2, k3, k4, a, b, c, d):
    """All steady states in the open simplex, by elimination of m."""
    one_minus_u = np.array([1.0, -1.0])
    k3cu = np.array([k3, c])
    Nn = P.polysub(P.polymul(k3cu, one_minus_u), np.array([0.0, k1]))      # m = Nn / Dd
    Dd = P.polyadd(k3cu, np.array([0.0, a]))
    t1 = P.polyadd(k2 * Dd, b * Nn)                                        # (k2 + b m) * Dd
    t2 = P.polysub(P.polymul(Dd, one_minus_u), Nn)                         # (1 - u - m) * Dd
    t3 = P.polymul(P.polymul(np.array([k4, d]), Nn), Dd)                   # (k4 + d u) m * Dd^2
    poly = P.polysub(P.polymul(t1, t2), t3)
    out = []
    for r in P.polyroots(P.polytrim(poly, tol=0)):
        if abs(r.imag) > 1e-9:
            continue
        u = r.real
        den = P.polyval(u, Dd)
        if abs(den) < 1e-14:
            continue
        m = P.polyval(u, Nn) / den
        if u > 1e-12 and m > 1e-12 and u + m < 1 - 1e-12:
            h = 1 - u - m
            f1 = (k3 + c * u) * h - (k1 + a * m) * u
            f2 = (k2 + b * m) * h - (k4 + d * u) * m
            scale = k1 + k2 + k3 + k4 + a + b + c + d
            if abs(f1) < 1e-7 * scale and abs(f2) < 1e-7 * scale and \
                    not any(abs(u - v[0]) < 1e-7 and abs(m - v[1]) < 1e-7 for v in out):
                out.append((u, m))
    return out


def defs(path):
    txt = (ROOT / "lean" / path).read_text()
    return re.findall(r"^def (?:F1|F2|J11|J12|J21|J22) .*$", txt, flags=re.M)


def main() -> int:
    print("G3.2 — NUMERICAL SCAN OF THE SYMMETRIC SUB-FAMILY")
    print(f"  seed {SEED} ; {N} constant sets ; k1, k2 uniform on (0.1, 5) ; a, b uniform on (0.1, 30)\n")
    print("CONTROLS")
    ok = True
    w = {k: float(v) for k, v in json.loads((ROOT / "data" / "witness.json").read_text())["constants"].items()}
    n = len(steady_states(w["k1"], w["k2"], w["k3"], w["k4"], w["a"], w["b"], w["c"], w["d"]))
    c = n == 3
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] non-symmetric witness of data/witness.json: {n} steady states (expected 3)")
    n = len(steady_states(2.0, 1.0, 3.0, 4.0, 0.0, 0.0, 0.0, 0.0))
    c = n == 1
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] no collaboration (a = b = c = d = 0): {n} steady state (expected 1)")
    d1, d2 = defs("MethylationSwitch.lean"), defs("MethylationRegion.lean")
    c = len(d1) == 6 and d1 == d2
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] the six definitions F1, F2, J11, J12, J21, J22 are textually identical "
          f"in the two Lean files")

    rng = random.Random(SEED)
    table = {("in R", 3): 0, ("in R", "other"): 0, ("outside R", 1): 0, ("outside R", "other"): 0}
    near, disagreements = 0, []
    for _ in range(N):
        k1, k2 = rng.uniform(0.1, 5), rng.uniform(0.1, 5)
        a, b = rng.uniform(0.1, 30), rng.uniform(0.1, 30)
        lhs, rhs = 4 * k1 * k2 * b, a * (b - k1) ** 2
        in_r = k1 < b and lhs < rhs
        if abs(b - k1) < 0.01 * b or abs(lhs - rhs) < 0.01 * (lhs + rhs):
            near += 1
            continue
        n = len(steady_states(k1, k2, k2, k1, a, b, b, a))
        key = ("in R", 3 if n == 3 else "other") if in_r else ("outside R", 1 if n == 1 else "other")
        table[key] += 1
        if key[1] == "other":
            disagreements.append((k1, k2, a, b, n))
    print("\nSCAN")
    print(f"  within 1 % of the boundary of R, counted apart: {near}")
    print(f"  in R:      three steady states {table[('in R', 3)]} ; another count {table[('in R', 'other')]}")
    print(f"  outside R: one steady state    {table[('outside R', 1)]} ; another count {table[('outside R', 'other')]}")
    for dd in disagreements[:10]:
        print("   disagreement: k1=%.4f k2=%.4f a=%.4f b=%.4f -> %d steady states" % dd)
    print("\nRESULT")
    if not ok:
        print("  UNINFORMATIVE (a control behaved wrongly)")
        return 2
    if disagreements:
        print("  the scan DISAGREES with R away from the boundary: claim refuted as stated")
        return 1
    print("  the scan AGREES with R on every constant set away from the boundary")
    return 0


if __name__ == "__main__":
    sys.exit(main())
