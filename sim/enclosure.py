#!/usr/bin/env python3
"""G2.2 / G2.3 — validated enclosure of two trajectories of the model in
program/MODEL.md (protocol/PREREG-G2.2-G2.3-enclosure.md).

    python3 sim/enclosure.py > results/enclosure_log.txt

Exact rational arithmetic throughout. The approximate solution is a piecewise
Taylor polynomial; its defect is an exact polynomial; the error bound comes
from the logarithmic-norm lemma, used in prose and NOT proved in Lean.
Writes results/enclosure_T_lo.json and results/enclosure_T_hi.json.
Needs numpy (eigenvectors for the norm) and mpmath (controls only).
"""
from __future__ import annotations

import json
import sys
import time
from fractions import Fraction as Fr
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
W = json.loads((ROOT / "data" / "witness.json").read_text())
K = {n: Fr(v) for n, v in W["constants"].items()}
PT = {n: (Fr(p[0]), Fr(p[1])) for n, p in W["points"].items()}

T_END = Fr(1, 50)
N_STEPS = 4000
DEGREE = 14
N_OUT = 10
RADIUS = Fr(1, 10 ** 8)          # tube radius R, original coordinates
TARGET = Fr(1, 10 ** 10)         # target half-width
GRID = 2 ** 160                  # nodes rounded to multiples of 1/GRID
EGRID = 2 ** 220                 # error bound rounded up to multiples of 1/EGRID
STARTS = {"T_lo": (Fr(8, 25), Fr(9, 50), "lo"), "T_hi": (Fr(7, 25), Fr(11, 50), "hi")}


def mul(p, q, n):
    """Coefficients 0..n of the product of two coefficient lists."""
    out = [Fr(0)] * (n + 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                if i + j > n:
                    break
                out[i + j] += a * b
    return out


def rhs_series(U, M, n, k):
    """Coefficients 0..n of F1 and F2 along the polynomials U, M."""
    H = [-(U[i] if i < len(U) else 0) - (M[i] if i < len(M) else 0) for i in range(max(len(U), len(M)))]
    H[0] += 1
    UH, MH, UM = mul(U, H, n), mul(M, H, n), mul(U, M, n)
    g = lambda L, i: L[i] if i < len(L) else Fr(0)
    F1 = [k["k3"] * g(H, i) + k["c"] * UH[i] - k["k1"] * g(U, i) - k["a"] * UM[i] for i in range(n + 1)]
    F2 = [k["k2"] * g(H, i) + k["b"] * MH[i] - k["k4"] * g(M, i) - k["d"] * UM[i] for i in range(n + 1)]
    return F1, F2


def taylor(u0, m0, k):
    U, M = [u0], [m0]
    for i in range(DEGREE):
        F1, F2 = rhs_series(U, M, i, k)
        U.append(F1[i] / (i + 1))
        M.append(F2[i] / (i + 1))
    return U, M


def jac(u, m, k):
    h = 1 - u - m
    return [[k["c"] * h - (k["k3"] + k["c"] * u) - (k["k1"] + k["a"] * m), -(k["k3"] + k["c"] * u) - k["a"] * u],
            [-(k["k2"] + k["b"] * m) - k["d"] * m, k["b"] * h - (k["k2"] + k["b"] * m) - (k["k4"] + k["d"] * u)]]


def norm_matrix(dest):
    """Rational matrix close to the eigenvectors of the Jacobian at the destination, and its inverse."""
    import numpy as np
    J = [[float(x) for x in r] for r in jac(*PT[dest], K)]
    _, V = np.linalg.eig(np.array(J))
    T = [[Fr(round(float(V[i][j].real) * 1000), 1000) for j in (0, 1)] for i in (0, 1)]
    det = T[0][0] * T[1][1] - T[0][1] * T[1][0]
    Ti = [[T[1][1] / det, -T[0][1] / det], [-T[1][0] / det, T[0][0] / det]]
    return T, Ti


def mm(A, B):
    return [[sum(A[i][l] * B[l][j] for l in (0, 1)) for j in (0, 1)] for i in (0, 1)]


def lognorm_bound(box, T, Ti, k):
    """Upper bound of the max-norm logarithmic norm of Ti*J*T over a box (J is affine: corners suffice)."""
    (ul, uh), (ml, mh) = box
    Ms = [mm(Ti, mm(jac(u, m, k), T)) for u in (ul, uh) for m in (ml, mh)]
    return max(max(M[r][r] for M in Ms) + max(abs(M[r][1 - r]) for M in Ms) for r in (0, 1))


def up(x, grid=EGRID):
    return Fr(-((-x.numerator * grid) // x.denominator), grid)


def enclose(u0, m0, dest, k=K, n_steps=N_STEPS, corrupt=None, drop_defect=False):
    """Returns (valid, outputs, max_in_step_bound). outputs: list of (t, u, m, wu, wm, wh)."""
    T, Ti = norm_matrix(dest)
    h = T_END / n_steps
    hp = [h ** i for i in range(2 * DEGREE + 2)]
    row = [abs(T[r][0]) + abs(T[r][1]) for r in (0, 1)]
    rowh = abs(T[0][0] + T[1][0]) + abs(T[0][1] + T[1][1])
    u, m, e, worst = u0, m0, Fr(0), Fr(0)
    outs = [(Fr(0), u, m, Fr(0), Fr(0), Fr(0))]
    for step in range(n_steps):
        U, M = taylor(u, m, k)
        if corrupt and corrupt[0] == step:
            U[1] += corrupt[1]  # amendment 2026-11-17: linear coefficient (was the cubic one)
        F1, F2 = rhs_series(U, M, 2 * DEGREE, k)
        d1 = [((i + 1) * U[i + 1] if i + 1 <= DEGREE else 0) - F1[i] for i in range(2 * DEGREE + 1)]
        d2 = [((i + 1) * M[i + 1] if i + 1 <= DEGREE else 0) - F2[i] for i in range(2 * DEGREE + 1)]
        delta = Fr(0) if drop_defect else max(
            sum(abs(Ti[r][0] * a + Ti[r][1] * b) * hp[i] for i, (a, b) in enumerate(zip(d1, d2))) for r in (0, 1))
        ru = sum(abs(U[i]) * hp[i] for i in range(1, DEGREE + 1))
        rm = sum(abs(M[i]) * hp[i] for i in range(1, DEGREE + 1))
        box = ((u - ru - RADIUS, u + ru + RADIUS), (m - rm - RADIUS, m + rm + RADIUS))
        mu = lognorm_bound(box, T, Ti, k)
        if mu <= 0:
            g, w = 1 / (1 - mu * h), h
        else:
            if mu * h >= 1:
                return False, outs, None
            g, w = 1 / (1 - mu * h), h / (1 - mu * h)
        e_next = g * e + w * delta
        in_step = max(e, e_next, e + h * delta)
        worst = max(worst, max(row) * in_step)
        # exact end value of the polynomial, then rounding of the node
        ue = sum(U[i] * hp[i] for i in range(DEGREE + 1))
        me = sum(M[i] * hp[i] for i in range(DEGREE + 1))
        un, mn = Fr(round(ue * GRID), GRID), Fr(round(me * GRID), GRID)
        jump = max(abs(Ti[r][0] * (un - ue) + Ti[r][1] * (mn - me)) for r in (0, 1))
        e = up(e_next + jump)
        u, m = un, mn
        if (step + 1) % (n_steps // N_OUT) == 0:
            outs.append(((step + 1) * h, u, m, row[0] * e, row[1] * e, rowh * e))
    valid = worst < RADIUS
    return valid, outs, worst


def reference(u0, m0, times, k=K):
    """Independent 40-digit Taylor integration (mpmath). Returns exact rationals of the 40-digit values."""
    import mpmath as mp
    mp.mp.dps = 40
    kk = {n: mp.mpf(v.numerator) / mp.mpf(v.denominator) for n, v in k.items()}

    def F(t, y):
        u, m = y
        hh = 1 - u - m
        return [(kk["k3"] + kk["c"] * u) * hh - (kk["k1"] + kk["a"] * m) * u,
                (kk["k2"] + kk["b"] * m) * hh - (kk["k4"] + kk["d"] * u) * m]

    sol = mp.odefun(F, 0, [mp.mpf(u0.numerator) / u0.denominator, mp.mpf(m0.numerator) / m0.denominator])
    out = []
    for t in times:
        y = sol(mp.mpf(t.numerator) / t.denominator)
        out.append(tuple(Fr(mp.nstr(v, 38)) for v in y))
    return out


def inside(outs, ref):
    return all(abs(o[1] - r[0]) <= o[3] and abs(o[2] - r[1]) <= o[4] for o, r in zip(outs[1:], ref))


def main() -> int:
    t0 = time.time()
    print("G2.2 / G2.3 — VALIDATED ENCLOSURE")
    print(f"  constants {', '.join(f'{n}={v}' for n, v in K.items())}")
    print(f"  interval [0, {T_END}] ; {N_STEPS} steps ; Taylor degree {DEGREE} ; tube radius {float(RADIUS):.0e} ; "
          f"target half-width {float(TARGET):.0e}")
    print("  error bound: logarithmic-norm lemma, used in prose, not proved in Lean\n")
    ok = True

    print("CONTROLS")
    v, outs, _ = enclose(*PT["hi"], "hi", n_steps=400)
    c = v and all(abs(o[1] - PT["hi"][0]) <= o[3] and abs(o[2] - PT["hi"][1]) <= o[4] for o in outs)
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] positive 1: started at P_hi, the enclosure contains P_hi at every output time")

    results, refs = {}, {}
    for name, (u0, m0, dest) in STARTS.items():
        valid, outs, worst = enclose(u0, m0, dest)
        results[name] = (valid, outs, worst)
        refs[name] = reference(u0, m0, [o[0] for o in outs[1:]])
        c = valid and inside(outs, refs[name])
        ok &= c
        print(f"[{'PASS' if c else 'FAIL'}] positive 2, {name}: independent 40-digit integration inside the enclosure "
              f"at all {N_OUT} output times")

    u0, m0, dest = STARTS["T_hi"]
    kb = dict(K)
    kb["a"] = K["a"] * Fr(1001, 1000)
    bad = reference(u0, m0, [o[0] for o in results["T_hi"][1][1:]], kb)
    c = not inside(results["T_hi"][1], bad)
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] negative 1, broken solver (constant a wrong by 0.1 %): outside the enclosure")

    cor = (N_STEPS // 2, Fr(1))  # amendment 2026-11-17 (was 1e-3 on the cubic coefficient)
    vb, ob, wb = enclose(u0, m0, dest, corrupt=cor)
    width_b = max(max(o[3], o[4]) for o in ob) if ob else None
    c = (not vb) or width_b > TARGET
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] negative 2, broken certificate (linear Taylor coefficient corrupted by 1): "
          f"{'no valid enclosure' if not vb else f'half-width {float(width_b):.2e} above target'}")

    vd, od, _ = enclose(u0, m0, dest, corrupt=cor, drop_defect=True)
    c = not inside(od, refs["T_hi"])
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] negative 3, defect term dropped on the corrupted certificate: the resulting "
          f"box excludes the 40-digit reference")

    print("\nENCLOSURES")
    reached = True
    for name, (valid, outs, worst) in results.items():
        wmax = max(max(o[3], o[4], o[5]) for o in outs)
        reached &= valid and wmax <= TARGET
        print(f"  {name}: valid (bound stays inside the tube) {valid} ; largest in-step bound {float(worst):.3e} ; "
              f"largest half-width at outputs {float(wmax):.3e}")
        print("        t          u (centre)            m (centre)        half-width u   m   h")
        for o in outs:
            print(f"    {float(o[0]):.4f}  {float(o[1]):.15f}  {float(o[2]):.15f}   "
                  f"{float(o[3]):.2e} {float(o[4]):.2e} {float(o[5]):.2e}")
        new = json.dumps({"valid": valid, "outputs": [[str(x) for x in o] for o in outs]}, indent=0) + "\n"
        f = ROOT / "results" / f"enclosure_{name}.json"
        if f.exists():
            print(f"    identical to the enclosure file of the previous run: {f.read_text() == new}")
        f.write_text(new)
        end = PT[STARTS[name][2]]
        print(f"    distance of the last centre to P_{STARTS[name][2]}: "
              f"{float(abs(outs[-1][1] - end[0])):.2e}, {float(abs(outs[-1][2] - end[1])):.2e}")

    print(f"\n  wall time {time.time() - t0:.0f} s")
    print("\nPRE-REGISTERED VERDICT (enclosure part)")
    if not ok:
        print("  UNINFORMATIVE (a control failed)")
        return 2
    if not reached:
        print("  KILL: no valid enclosure at the target width")
        return 1
    print("  ENCLOSED: valid enclosures at the target half-width on both trajectories")
    return 0


if __name__ == "__main__":
    sys.exit(main())
