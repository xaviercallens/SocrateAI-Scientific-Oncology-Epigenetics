#!/usr/bin/env python3
"""G3.5 — model H: the methylation model with a histone mark as input
(protocol/PREREG-G3.5-G4i-histone-input.md, program/MODEL-H.md).

    python3 sim/histone_input.py > results/histone_input_log.txt

k1 -> k1 + sigma at the constants of the witness. Exact part: sympy,
rational arithmetic (discriminant in sigma, Sturm counting, root isolation),
with the helpers of sim/threshold.py. Independent part: floating-point
count on a grid. M4: a fast stiff solver, no validated enclosure.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from sympy import Poly, Rational as Q

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "sim"))
from region_check import steady_states  # noqa: E402
from threshold import TH as SG, U, states_at  # noqa: E402  (the symbol of threshold.py is read here as sigma)

SMAX = Q(100000)
EPS = Q(1, 10 ** 9)


def model(W, variant=False, a_zero_d_zero=False):
    k1, k2, k3, k4, a, b, c, d = (Q(W[k]) for k in ("k1", "k2", "k3", "k4", "a", "b", "c", "d"))
    if a_zero_d_zero:
        a, d = Q(0), Q(0)
    k1s = k1 + SG
    k2s = k2 * (1 + SG / k1) if variant else k2
    N = (k3 + c * U) * (1 - U) - k1s * U
    D = k3 + c * U + a * U
    H = (1 - U) * D - N
    p = (k2s * D + b * N) * H - (k4 + d * U) * N * D
    J11 = c * H - (k3 + c * U) * D - (k1s * D + a * N)
    J12 = (-(k3 + c * U) - a * U) * D
    J21 = -(k2s * D + b * N) - d * N
    J22 = b * H - (k2s * D + b * N) - (k4 + d * U) * D
    return {"p": sp.expand(p), "N": sp.expand(N), "D": sp.expand(D),
            "tr": sp.expand(J11 + J22), "det": sp.expand(J11 * J22 - J12 * J21),
            "mu": sp.expand(N - U * D)}


def piecewise(M, label):
    p = Poly(M["p"], U)
    lead = Poly(p.LC(), SG, domain="QQ")
    p0 = Poly(M["p"].subs(U, 0), SG, domain="QQ")
    nr = lambda q: Poly(sp.sqf_part(q.as_expr()), SG, domain="QQ").count_roots(0, SMAX) if q.degree() > 0 else 0  # noqa: E731
    lr, p0r = nr(lead), nr(p0)
    print(f"[{label}] degree of p in u: {p.degree()} ; roots in [0, {SMAX}] of the leading coefficient: {lr} ; of p(0): {p0r}")
    disc = Poly(sp.discriminant(M["p"], U), SG, domain="QQ")
    sq = Poly(sp.sqf_part(disc.as_expr()), SG, domain="QQ")
    iv = [i for i, _ in sq.intervals(eps=EPS, inf=0, sup=SMAX)]
    iv = [(lo, hi) for lo, hi in iv if hi > 0]
    print(f"[{label}] discriminant: degree {disc.degree()} in sigma ; real roots in (0, {SMAX}]: {len(iv)}")
    for lo, hi in iv:
        print(f"    sigma in [{float(lo):.9f}, {float(hi):.9f}]  (width {float(hi - lo):.1e})")
    edges = [Q(0)] + [x for lo, hi in iv for x in (lo, hi)] + [SMAX]
    samples = [(edges[j] + edges[j + 1]) / 2 for j in range(0, len(edges), 2)]
    pieces = []
    for s in samples:
        sts = states_at(M, s)
        pieces.append(sts)
        desc = ", ".join(f"u~{float((x['lo'] + x['hi']) / 2):.6f} {x['kind']} {'m<u' if x['m_minus_u'] < 0 else 'm>u'}" for x in sts)
        print(f"[{label}] sample sigma ~ {float(s):.4f}: {len(sts)} steady state(s): {desc}")
    return iv, pieces, (lr, p0r)


def count_exact(s, iv, pieces):
    return len(pieces[sum(1 for lo, hi in iv if s > float(hi))])


def agreement(c, iv, pieces, shift=1.0):
    ivs = [(lo * Q(shift).limit_denominator(1000), hi * Q(shift).limit_denominator(1000)) for lo, hi in iv]
    comp = skip = 0
    bad = []
    for s in [0.0] + [10 ** (5 * i / 399) for i in range(400)]:
        if any(abs(s - float((lo + hi) / 2)) <= 1e-3 * float((lo + hi) / 2) for lo, hi in ivs):
            skip += 1
            continue
        n = len(steady_states(c["k1"] + s, c["k2"], c["k3"], c["k4"], c["a"], c["b"], c["c"], c["d"]))
        comp += 1
        if n != count_exact(s, ivs, pieces):
            bad.append((round(s, 3), n, count_exact(s, ivs, pieces)))
    return comp, skip, bad


def passage_slope(c, sstar, rtol, atol):
    """Slope of log T against log(sigma - sigma*), T = first time m reaches half its steady value from (u, m) = (1, 0)."""
    xs, ts = [], []
    for rel in np.logspace(-4, -2, 10):
        s = sstar * (1 + rel)
        ss = steady_states(c["k1"] + s, c["k2"], c["k3"], c["k4"], c["a"], c["b"], c["c"], c["d"])
        if len(ss) != 1:
            raise SystemExit(f"BLOCKED: {len(ss)} steady states at sigma = {s}")
        half = ss[0][1] / 2

        def rhs(t, y, s=s):
            u, m = y
            h = 1 - u - m
            return [(c["k3"] + c["c"] * u) * h - (c["k1"] + s + c["a"] * m) * u,
                    (c["k2"] + c["b"] * m) * h - (c["k4"] + c["d"] * u) * m]

        ev = lambda t, y: y[1] - half  # noqa: E731
        ev.terminal, ev.direction = True, 1
        sol = solve_ivp(rhs, (0, 1e4), [1.0, 0.0], method="Radau", rtol=rtol, atol=atol, events=ev)
        if not len(sol.t_events[0]):
            raise SystemExit(f"BLOCKED: half level not reached at sigma = {s}")
        xs.append(np.log(s - sstar)); ts.append(sol.t_events[0][0])
    slope = np.polyfit(xs, np.log(ts), 1)[0]
    return slope, ts


def main() -> int:
    W = json.loads((ROOT / "data" / "witness.json").read_text())["constants"]
    c = {k: float(Q(v)) for k, v in W.items()}
    print("G3.5 — MODEL H: k1 -> k1 + sigma (H3K36me3 as an input to the de novo rate), constants of the witness")
    print(f"constants W: {W}\n")
    M = model(W)
    iv, pieces, (lr, p0r) = piecewise(M, "H")
    counts = [len(x) for x in pieces]
    print(f"\nPIECEWISE COUNT ON [0, {SMAX}]:", " | ".join(str(n) for n in counts))
    print("\neliminated polynomial p(u), coefficients in sigma (highest degree first):")
    for co in Poly(M["p"], U).all_coeffs():
        print("   ", sp.factor(co))

    print("\nCONTROLS")
    ok = True
    at0 = states_at(M, Q(0))
    hits = [any(x["lo"] <= t <= x["hi"] for x in at0) for t in (Q(1, 2), Q(3, 10), Q(1, 10))]
    k = len(at0) == 3 and all(hits)
    ok &= k
    print(f"[{'PASS' if k else 'FAIL'}] positive: sigma = 0 gives {len(at0)} steady states; u = 1/2, 3/10, 1/10 enclosed: {hits}")
    iv0, pieces0, _ = piecewise(model(W, a_zero_d_zero=True), "a=d=0")
    k = all(len(x) == 1 for x in pieces0)
    ok &= k
    print(f"[{'PASS' if k else 'FAIL'}] negative: with a = d = 0 the count is {[len(x) for x in pieces0]} (needs all 1)")
    k = lr == 0 and p0r == 0
    ok &= k
    print(f"[{'PASS' if k else 'FAIL'}] lemma hypotheses: leading coefficient and p(0) have no root in [0, {SMAX}]")
    comp, skip, bad = agreement(c, iv, pieces)
    agree = not bad
    print(f"[{'PASS' if agree else 'FAIL'}] floating-point grid: {comp} values compared, {skip} skipped near a root, {len(bad)} disagreement(s) {bad[:5]}")
    _, _, bad2 = agreement(c, iv, pieces, shift=1.05)
    k = bool(bad2)
    ok &= k
    print(f"[{'PASS' if k else 'FAIL'}] sensitivity: threshold shifted by 5 % gives {len(bad2)} disagreement(s) (needs at least 1)")

    print("\nPREDICTIONS")
    # Run 1 took the last root of the discriminant for the threshold. The registration speaks of the sigma at which
    # the NUMBER of steady states changes; a root of the discriminant where the count does not change is not one.
    # Corrected after run 1 (protocol/AMENDMENTS.md); the log of run 1 is kept.
    changes = [j for j in range(len(iv)) if counts[j] != counts[j + 1]]
    for j in range(len(iv)):
        print(f"  discriminant root ~ {float(iv[j][0]):.6f}: count {counts[j]} -> {counts[j + 1]}"
              f"{'' if j in changes else '  (no change in the open simplex: not a threshold)'}")
    m1 = len(changes) == 1 and counts[:changes[0] + 1] == [3] * (changes[0] + 1) and all(n == 1 for n in counts[changes[0] + 1:])
    print(f"M1 (the count changes at exactly one sigma*; three steady states below, one above): {'CONFIRMED' if m1 else 'REFUTED'}")
    m2 = counts[-1] == 1 and all(x[0]["m_minus_u"] > 0 and x[0]["kind"] == "stable" for x in pieces[changes[-1] + 1:]) if changes else False
    print(f"M2 (the state above sigma* is stable with m > u): {'CONFIRMED' if m2 else 'REFUTED'}")
    sstar = float((iv[changes[0]][0] + iv[changes[0]][1]) / 2) if changes else float("nan")
    m3 = bool(changes) and iv[changes[0]][1] < Q(2, 10) * Q(W["k1"])
    print(f"M3 (sigma* < 0.2 k1 = {0.2 * c['k1']:.1f}): sigma* ~ {sstar:.6f} = {100 * sstar / c['k1']:.2f} % of k1 : {'CONFIRMED' if m3 else 'REFUTED'}")
    if changes:
        s1, ts = passage_slope(c, sstar, 1e-10, 1e-12)
        s2, _ = passage_slope(c, sstar, 5e-11, 5e-13)
        stable = abs(s1 - s2) < 0.01
        m4 = stable and -0.6 <= s1 <= -0.4
        print(f"  passage times from (u, m) = (1, 0), (sigma - sigma*)/sigma* from 1e-4 to 1e-2: T from {ts[0]:.4g} down to {ts[-1]:.4g} (model time units)")
        print(f"  slope {s1:.4f} ; with halved tolerances {s2:.4f} ; {'stable' if stable else 'NOT STABLE'} under the tolerance change")
        print(f"M4 (slope between -0.6 and -0.4; postdiction of 'no plateau, still rising'): {'CONFIRMED' if m4 else ('UNINFORMATIVE' if not stable else 'REFUTED')}")
    ivv, piecesv, _ = piecewise(model(W, variant=True), "variant, mark also on h->m")
    cv = [len(x) for x in piecesv]
    chv = [j for j in range(len(ivv)) if cv[j] != cv[j + 1]]
    m5 = len(chv) == 1 and cv[:chv[0] + 1] == [3] * (chv[0] + 1) and all(n == 1 for n in cv[chv[0] + 1:]) \
        and all(x[0]["m_minus_u"] > 0 for x in piecesv[chv[0] + 1:]) and bool(changes) and ivv[chv[0]][1] <= iv[changes[0]][1]
    print(f"M5 (variant: same picture, threshold not larger): counts {cv}, threshold ~ {float(ivv[chv[0]][0]) if chv else float('nan'):.6f} : {'CONFIRMED' if m5 else 'REFUTED'}")

    print()
    if not ok:
        print("VERDICT: UNINFORMATIVE (a control or a lemma hypothesis failed)")
        return 1
    if not agree:
        print("VERDICT: REFUTED as a computation (exact and floating-point counts disagree)")
        return 1
    print(f"VERDICT: ESTABLISHED at tier C (piecewise count on [0, {SMAX}], threshold enclosed)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
