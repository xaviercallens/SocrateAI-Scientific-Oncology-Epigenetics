#!/usr/bin/env python3
"""G3.4 — thresholds of the memory under scaling of the writer rates
(protocol/PREREG-G3.4-writer-threshold.md).

    python3 sim/threshold.py > results/threshold_log.txt

Exact part: sympy, rational arithmetic only (discriminant, Sturm counting,
root isolation). Independent part: floating-point count on a grid, with the
steady-state finder of sim/region_check.py, which uses no discriminant.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import sympy as sp
from sympy import Poly, Rational as Q

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "sim"))
from region_check import steady_states  # noqa: E402

TH, U = sp.symbols("theta u")
THETA_MAX = Q(10)
EPS = Q(1, 10 ** 9)


def sign_on(poly: Poly, sq: Poly, lo, hi):
    """Sign of `poly` at the root of the squarefree `sq` isolated in [lo, hi]; refines as needed."""
    for _ in range(200):
        if lo == hi:
            return int(sp.sign(poly.eval(lo))), lo, hi
        if poly.count_roots(lo, hi) == 0:
            return int(sp.sign(poly.eval(lo))), lo, hi
        lo, hi = sq.refine_root(lo, hi, eps=(hi - lo) / 1000)
    raise SystemExit("BLOCKED: sign not decided")


def model(W, a_zero_d_zero=False):
    """p_theta(u) and the auxiliary polynomials, as expressions in theta and u."""
    k1, k2, k3, k4, a, b, c, d = (Q(W[k]) for k in ("k1", "k2", "k3", "k4", "a", "b", "c", "d"))
    if a_zero_d_zero:
        a, d = Q(0), Q(0)
    k1t, k2t, at, bt = TH * k1, TH * k2, TH * a, TH * b
    N = (k3 + c * U) * (1 - U) - k1t * U
    D = k3 + c * U + at * U
    # F2 * D^2 with m = N/D, h = 1 - u - m = ((1-u) D - N)/D
    H = (1 - U) * D - N
    p = (k2t * D + bt * N) * H - (k4 + d * U) * N * D
    # Jacobian entries times D (D > 0): signs of trace*D and det*D^2
    J11 = c * H - (k3 + c * U) * D - (k1t * D + at * N)
    J12 = (-(k3 + c * U) - at * U) * D
    J21 = -(k2t * D + bt * N) - d * N
    J22 = bt * H - (k2t * D + bt * N) - (k4 + d * U) * D
    return {"p": sp.expand(p), "N": sp.expand(N), "D": sp.expand(D),
            "tr": sp.expand(J11 + J22), "det": sp.expand(J11 * J22 - J12 * J21),
            "mu": sp.expand(N - U * D)}


def states_at(M, s):
    """Exact list of steady states in the open simplex at theta = s (rational)."""
    sub = {k: Poly(v.subs(TH, s), U, domain="QQ") for k, v in M.items()}
    p = sub["p"]
    sq = Poly(sp.sqf_part(p.as_expr()), U, domain="QQ")
    out = []
    for (lo, hi), _mult in sq.intervals(eps=Q(1, 10 ** 12), inf=0, sup=1):
        if lo == hi and lo in (0, 1):
            continue
        sN, lo, hi = sign_on(sub["N"], sq, lo, hi)
        if sN <= 0:
            continue
        st, lo, hi = sign_on(sub["tr"], sq, lo, hi)
        sd, lo, hi = sign_on(sub["det"], sq, lo, hi)
        sm, lo, hi = sign_on(sub["mu"], sq, lo, hi)
        kind = "stable" if (st < 0 and sd > 0) else ("saddle" if sd < 0 else "other")
        out.append({"lo": lo, "hi": hi, "kind": kind, "m_minus_u": sm})
    return out


def piecewise(M, label):
    """Roots of the discriminant in (0, THETA_MAX], and the exact count between them."""
    p = Poly(M["p"], U)
    deg = p.degree()
    lead = Poly(p.LC(), TH, domain="QQ")
    p0 = Poly(M["p"].subs(U, 0), TH, domain="QQ")
    print(f"[{label}] degree of p in u: {deg}")
    lead_roots = Poly(sp.sqf_part(lead.as_expr()), TH, domain="QQ").count_roots(Q(1, 10 ** 12), THETA_MAX) \
        if lead.degree() > 0 else 0
    p0_roots = Poly(sp.sqf_part(p0.as_expr()), TH, domain="QQ").count_roots(Q(1, 10 ** 12), THETA_MAX) \
        if p0.degree() > 0 else 0
    print(f"[{label}] roots in (0, 10] of the leading coefficient: {lead_roots} ; of p(0): {p0_roots}")
    disc = Poly(sp.discriminant(M["p"], U), TH, domain="QQ")
    sq = Poly(sp.sqf_part(disc.as_expr()), TH, domain="QQ")
    print(f"[{label}] discriminant: degree {disc.degree()} in theta, squarefree part of degree {sq.degree()}")
    iv = [i for i, _ in sq.intervals(eps=EPS, inf=0, sup=THETA_MAX)]
    iv = [(lo, hi) for lo, hi in iv if hi > 0]
    print(f"[{label}] real roots of the discriminant in (0, 10]: {len(iv)}")
    for lo, hi in iv:
        print(f"    theta in [{float(lo):.12f}, {float(hi):.12f}]  (width {float(hi - lo):.1e})")
    edges = [Q(0)] + [x for lo, hi in iv for x in (lo, hi)] + [THETA_MAX]
    samples = [(edges[j] + edges[j + 1]) / 2 for j in range(0, len(edges), 2)]
    pieces = []
    for s in samples:
        sts = states_at(M, s)
        pieces.append(sts)
        desc = ", ".join(f"u~{float((x['lo'] + x['hi']) / 2):.6f} {x['kind']} "
                         f"{'m<u' if x['m_minus_u'] < 0 else 'm>u'}" for x in sts)
        print(f"[{label}] sample theta = {s} (~{float(s):.6f}): {len(sts)} steady state(s): {desc}")
    return iv, samples, pieces, (lead_roots, p0_roots)


def count_exact(theta, iv, pieces):
    k = sum(1 for lo, hi in iv if theta > float(hi))
    return len(pieces[k])


def agreement(W, iv, pieces, shift=1.0):
    """Floating-point grid against the exact piecewise count. Returns (compared, skipped, disagreements)."""
    ivs = [(lo * Q(shift).limit_denominator(1000), hi * Q(shift).limit_denominator(1000)) for lo, hi in iv]
    c = {k: float(Q(v)) for k, v in W.items()}
    comp = skip = 0
    bad = []
    for i in range(400):
        th = 10 ** (-2 + 3 * i / 399)
        if any(abs(th - float((lo + hi) / 2)) <= 1e-3 * float((lo + hi) / 2) for lo, hi in ivs):
            skip += 1
            continue
        n = len(steady_states(th * c["k1"], th * c["k2"], c["k3"], c["k4"],
                              th * c["a"], th * c["b"], c["c"], c["d"]))
        comp += 1
        if n != count_exact(th, ivs, pieces):
            bad.append((th, n, count_exact(th, ivs, pieces)))
    return comp, skip, bad


def main() -> int:
    W = json.loads((ROOT / "data" / "witness.json").read_text())["constants"]
    print("G3.4 — THRESHOLDS UNDER SCALING OF THE WRITER RATES (k1, k2, a, b) -> theta * (k1, k2, a, b)")
    print(f"constants W: {W}\n")
    M = model(W)
    iv, samples, pieces, (lr, p0r) = piecewise(M, "W")
    counts = [len(x) for x in pieces]
    changes = [(iv[j], counts[j], counts[j + 1]) for j in range(len(iv)) if counts[j] != counts[j + 1]]
    print("\nPIECEWISE COUNT ON (0, 10]:", " | ".join(str(c) for c in counts))
    for (lo, hi), c0, c1 in changes:
        print(f"  threshold in [{lo}, {hi}] ~ {float(lo):.10f}: {c0} -> {c1} steady states")

    print("\nCONTROLS")
    ok = True
    # positive control
    at1 = states_at(M, Q(1))
    hits = [any(x["lo"] <= t <= x["hi"] for x in at1) for t in (Q(1, 2), Q(3, 10), Q(1, 10))]
    c = len(at1) == 3 and all(hits)
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] positive: theta = 1 gives {len(at1)} steady states; "
          f"u = 1/2, 3/10, 1/10 enclosed: {hits}")
    # known answer: toy switch a m^2 (1-m) - m, positive steady states = roots of a m (1-m) - 1 in (0,1)
    A, X = sp.symbols("A X")
    q = A * X * (1 - X) - 1
    dq = Poly(sp.sqf_part(sp.discriminant(q, X)), A, domain="QQ")
    tiv = [i for i, _ in dq.intervals(eps=EPS, inf=0, sup=10) if i[1] > 0]
    below = Poly(q.subs(A, 2), X, domain="QQ").count_roots(Q(1, 10 ** 9), 1 - Q(1, 10 ** 9))
    above = Poly(q.subs(A, 7), X, domain="QQ").count_roots(Q(1, 10 ** 9), 1 - Q(1, 10 ** 9))
    c = len(tiv) == 1 and tiv[0][0] <= 4 <= tiv[0][1] and (tiv[0][1] - tiv[0][0]) <= EPS and below == 0 and above == 2
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] known answer (toy switch, A-002): thresholds {tiv}, "
          f"{below} positive steady states below, {above} above (needs a = 4, 0, 2)")
    # negative control: a = d = 0
    M0 = model(W, a_zero_d_zero=True)
    iv0, _, pieces0, _ = piecewise(M0, "a=d=0")
    c = all(len(x) == 1 for x in pieces0)
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] negative: with a = d = 0 the count is "
          f"{[len(x) for x in pieces0]} on the {len(pieces0)} interval(s) (needs all 1)")
    # hypotheses of the prose lemma
    c = lr == 0 and p0r == 0
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] lemma hypotheses: leading coefficient and p(0) have no root in (0, 10]")
    # independent grid
    comp, skip, bad = agreement(W, iv, pieces)
    agree = not bad
    print(f"[{'PASS' if agree else 'FAIL'}] floating-point grid: {comp} values of theta compared, "
          f"{skip} skipped near a discriminant root, {len(bad)} disagreement(s) {bad[:5]}")
    # sensitivity of the comparison
    comp2, skip2, bad2 = agreement(W, iv, pieces, shift=1.05)
    c = bool(bad2) if changes else True
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] sensitivity: thresholds shifted by 5 % give {len(bad2)} disagreement(s) "
          f"(needs at least 1)")

    print("\nPREDICTIONS")
    lo_changes = [x for x in changes if x[0][1] < 1]
    hi_changes = [x for x in changes if x[0][0] > 1]
    p1 = len(lo_changes) == 1 and all(n == 1 for n in counts[:changes.index(lo_changes[0]) + 1])
    print(f"P1 (one threshold below 1, one steady state below it): {'CONFIRMED' if p1 else 'REFUTED'}")
    p2 = p1 and pieces[0][0]["m_minus_u"] < 0 and pieces[0][0]["kind"] == "stable"
    print(f"P2 (the survivor below has m < u): {'CONFIRMED' if p2 else 'REFUTED'}")
    p3 = len(hi_changes) == 1 and counts[-1] == 1 and pieces[-1][0]["m_minus_u"] > 0
    print(f"P3 (one threshold in (1, 10], one steady state above with m > u): {'CONFIRMED' if p3 else 'REFUTED'}")

    print()
    if not ok:
        print("VERDICT: UNINFORMATIVE (a control or a lemma hypothesis failed)")
        return 1
    if not agree:
        print("VERDICT: REFUTED as a computation (exact and floating-point counts disagree)")
        return 1
    print("VERDICT: ESTABLISHED at tier C (piecewise count on (0, 10], thresholds enclosed)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
