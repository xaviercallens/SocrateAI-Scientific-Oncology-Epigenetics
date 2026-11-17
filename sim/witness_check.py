#!/usr/bin/env python3
"""Independent exact checker for data/witness.json
(protocol/PREREG-G2.1-G3.1-witness.md). Python `fractions` only: no computer
algebra, no code shared with sim/witness_search.py.

    python3 sim/witness_check.py > results/witness_check_log.txt
"""
from __future__ import annotations

import copy
import json
import sys
from fractions import Fraction as Fr
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def rhs(k, u, m):
    h = 1 - u - m
    du = (k["k3"] + k["c"] * u) * h - (k["k1"] + k["a"] * m) * u
    dm = (k["k2"] + k["b"] * m) * h - (k["k4"] + k["d"] * u) * m
    return du, dm


def jacobian(k, u, m):
    """Partial derivatives written out by hand, then confirmed by exact finite differences
    (exact for a quadratic: the central difference of a degree-two polynomial is its derivative)."""
    h = 1 - u - m
    J = [[k["c"] * h - (k["k3"] + k["c"] * u) - (k["k1"] + k["a"] * m), -(k["k3"] + k["c"] * u) - k["a"] * u],
         [-(k["k2"] + k["b"] * m) - k["d"] * m, k["b"] * h - (k["k2"] + k["b"] * m) - (k["k4"] + k["d"] * u)]]
    e = Fr(1, 1000)
    fd = [[(rhs(k, u + e, m)[i] - rhs(k, u - e, m)[i]) / (2 * e), (rhs(k, u, m + e)[i] - rhs(k, u, m - e)[i]) / (2 * e)]
          for i in (0, 1)]
    return J, J == fd


def check(w) -> list[str]:
    """Empty list = witness accepted."""
    faults = []
    k = {n: Fr(v) for n, v in w["constants"].items()}
    if any(v <= 0 for v in k.values()):
        faults.append("a constant is not strictly positive")
    P = {n: (Fr(p[0]), Fr(p[1])) for n, p in w["points"].items()}
    want = {"lo": "stable", "mid": "saddle", "hi": "stable"}
    for n, (u, m) in P.items():
        if not (u > 0 and m > 0 and u + m < 1):
            faults.append(f"P_{n} outside the open simplex")
        if rhs(k, u, m) != (0, 0):
            faults.append(f"P_{n} is not a steady state: F = {rhs(k, u, m)}")
        J, fd_ok = jacobian(k, u, m)
        if not fd_ok:
            faults.append(f"P_{n}: Jacobian disagrees with exact finite differences")
        tr, det = J[0][0] + J[1][1], J[0][0] * J[1][1] - J[0][1] * J[1][0]
        kind = "stable" if tr < 0 and det > 0 else "saddle" if det < 0 else "other"
        if kind != want[n]:
            faults.append(f"P_{n} is {kind}, expected {want[n]} (trace {tr}, det {det})")
    if not P["lo"][0] > P["lo"][1]:
        faults.append("P_lo is not hypomethylated (u > m)")
    if not P["hi"][1] > P["hi"][0]:
        faults.append("P_hi is not hypermethylated (m > u)")
    return faults


def toy_control() -> bool:
    """Positive control with a known answer: the toy switch 16 m^2 (1-m) - 3 m."""
    f = lambda m: 16 * m * m * (1 - m) - 3 * m
    df = lambda m: 32 * m - 48 * m * m - 3
    return (all(f(Fr(x)) == 0 for x in ("0", "1/4", "3/4"))
            and df(Fr(0)) < 0 and df(Fr(1, 4)) > 0 and df(Fr(3, 4)) < 0)


def integrate(k, u, m, t_end=0.02, steps=20000):
    """Floating-point RK4 cross-check; not part of the verdict."""
    kf = {n: float(v) for n, v in k.items()}
    dt = t_end / steps
    for _ in range(steps):
        a = rhs(kf, u, m)
        b = rhs(kf, u + dt / 2 * a[0], m + dt / 2 * a[1])
        c = rhs(kf, u + dt / 2 * b[0], m + dt / 2 * b[1])
        d = rhs(kf, u + dt * c[0], m + dt * c[1])
        u += dt / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0])
        m += dt / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1])
    return u, m


def main() -> int:
    w = json.loads((ROOT / "data" / "witness.json").read_text())
    print("EXACT WITNESS CHECK — data/witness.json")
    print("  constants: " + ", ".join(f"{n} = {v}" for n, v in w["constants"].items()))
    print("  points: " + ", ".join(f"P_{n} = ({p[0]}, {p[1]})" for n, p in w["points"].items()))

    print("\nCONTROLS")
    ok = True
    c = toy_control()
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] positive control: toy switch zeros and signs accepted")
    neg = {}
    x = copy.deepcopy(w); x["constants"]["a"] = str(Fr(w["constants"]["a"]) * Fr(101, 100)); neg["one constant changed by 1 %"] = x
    x = copy.deepcopy(w); x["points"]["lo"], x["points"]["mid"] = w["points"]["mid"], w["points"]["lo"]; neg["stable point and saddle swapped"] = x
    x = copy.deepcopy(w); x["constants"]["k2"] = "-360"; neg["one negative constant"] = x
    x = copy.deepcopy(w); x["points"]["hi"] = ["3/5", "1/2"]; neg["a point outside the simplex"] = x
    for name, bad in neg.items():
        rejected = bool(check(bad))
        ok &= rejected
        print(f"[{'PASS' if rejected else 'FAIL'}] negative control rejected: {name}")

    print("\nWITNESS")
    faults = check(w)
    for f in faults:
        print("   -", f)
    k = {n: Fr(v) for n, v in w["constants"].items()}
    for n, p in w["points"].items():
        u, m = Fr(p[0]), Fr(p[1])
        J, _ = jacobian(k, u, m)
        tr, det = J[0][0] + J[1][1], J[0][0] * J[1][1] - J[0][1] * J[1][0]
        print(f"  P_{n}: F = {rhs(k, u, m)} ; trace {tr} ; det {det} ; trace^2 - 4 det = {tr * tr - 4 * det}")
    print(f"  exact check: {'ACCEPTED' if not faults else 'REJECTED'}")

    print("\nCROSS-CHECK (floating point, RK4, not part of the verdict)")
    um, mm = float(Fr(w["points"]["mid"][0])), float(Fr(w["points"]["mid"][1]))
    for label, (du, dm) in {"towards unmethylated": (0.02, -0.02), "towards methylated": (-0.02, 0.02)}.items():
        u, m = integrate(k, um + du, mm + dm)
        print(f"  start P_mid {label}: ends at ({u:.6f}, {m:.6f})")

    print("\nRESULT")
    if not ok:
        print("  UNINFORMATIVE (a control behaved wrongly)")
        return 2
    print("  " + ("exact checker ACCEPTS the witness" if not faults else "exact checker REJECTS the witness"))
    return 0 if not faults else 1


if __name__ == "__main__":
    sys.exit(main())
