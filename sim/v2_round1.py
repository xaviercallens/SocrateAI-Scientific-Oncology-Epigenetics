#!/usr/bin/env python3
"""V2 round 1 (plan: results/v2_round1_plan.md, commit f36f7d2): fit weibull, lagexp and the constant-rate rival on every SEEN smoking source,
freeze, then read the held-out source H3 (CHANCES) once (rule: program/TARGETS-V2.md section 7).

    python3 -P sim/v2_round1.py --selftest > results/v2_round1_selftest.txt
    python3 -P sim/v2_round1.py fit > results/v2_round1_fit_log.txt            # calibration only, writes results/v2_round1_frozen.json
    python3 -P sim/v2_round1.py read results/targets_v2_h3.json > results/v2_round1_h3_log.txt

Model-only; no individual data. Share remaining w(t) depends only on the time since stopping t in all three forms. No clinical claim; not advice.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parent.parent
FROZEN = ROOT / "results" / "v2_round1_frozen.json"

# (label, t, published %, lo, hi) ; every row already SEEN
CAL = [
    ("Reitsma 1 y", 1.0, 81.4, 64.1, 98.2), ("Reitsma 5 y", 5.0, 57.2, 45.7, 67.3), ("Reitsma 10 y", 10.0, 36.9, 28.3, 47.9),
    ("Reitsma 15 y", 15.0, 26.7, 20.2, 34.3), ("Reitsma 20 y", 20.0, 19.7, 13.3, 26.4),
    ("Pirie stop 29 (t 34)", 34.0, 100 * 0.84 / 23, 100 * 0.45 / 26.1, 100 * 1.34 / 20.3),
    ("Pirie stop 39 (t 24)", 24.0, 100 * 2.34 / 23, 100 * 1.76 / 26.1, 100 * 3.03 / 20.3),
    ("Pirie stop 49 (t 14)", 14.0, 100 * 4.91 / 23, 100 * 4.01 / 26.1, 100 * 5.97 / 20.3),
    ("Park < 10 y (t 5)", 5.0, 100 * 0.82 / 0.84, 100 * 0.75 / 0.84, 100 * 0.90 / 0.84),
    ("Park 10-15 y (t 12.5)", 12.5, 100 * 0.37 / 0.84, 100 * 0.32 / 0.84, 100 * 0.42 / 0.84),
    ("Park >= 15 y (t 15.5)", 15.5, 100 * 0.07 / 0.84, 100 * 0.03 / 0.84, 100 * 0.11 / 0.84),
]
HALF = (9.93, 9.31, 10.60)       # Fry 2013 overall half-life (years): w(H) = 0.5
BAR = 3.84


def w(form, t, p):
    t = np.asarray(t, float)
    if form == "weibull":
        tau, k = p
        return np.exp(-(t / tau) ** k)
    if form == "lagexp":
        L, d = p
        return np.where(t < L, 1.0, np.exp(-d * np.maximum(t - L, 0.0)))
    (d,) = p
    return np.exp(-d * t)


def halflife(form, p):
    if form == "weibull":
        return p[0] * np.log(2) ** (1 / p[1])
    if form == "lagexp":
        return p[0] + np.log(2) / p[1]
    return np.log(2) / p[0]


def loss(form, p, parts=False):
    terms = [((100 * float(w(form, t, p)) - v) / ((hi - lo) / 3.92)) ** 2 for _, t, v, lo, hi in CAL]
    terms.append(((halflife(form, p) - HALF[0]) / ((HALF[2] - HALF[1]) / 3.92)) ** 2)
    return terms if parts else float(sum(terms))


BOUNDS = {"weibull": [(1.0, 80.0), (0.3, 8.0)], "lagexp": [(0.0, 20.0), (0.005, 2.0)], "const": [(0.005, 2.0)]}
STARTS = {"weibull": [(10, 1), (12, 2), (15, 3), (8, 0.7), (20, 1.5)], "lagexp": [(0, 0.1), (3, 0.1), (6, 0.2), (8, 0.3), (1, 0.05)],
          "const": [(0.05,), (0.1,), (0.2,)]}


def fit(form):
    best = None
    for s in STARTS[form]:
        r = minimize(lambda p: loss(form, p), np.array(s, float), method="L-BFGS-B", bounds=BOUNDS[form])
        r2 = minimize(lambda p: loss(form, np.clip(p, [b[0] for b in BOUNDS[form]], [b[1] for b in BOUNDS[form]])), r.x, method="Nelder-Mead",
                      options={"xatol": 1e-6, "fatol": 1e-8, "maxiter": 4000})
        x = np.clip(r2.x, [b[0] for b in BOUNDS[form]], [b[1] for b in BOUNDS[form]])
        cand = (loss(form, x), x)
        if best is None or cand[0] < best[0]:
            best = cand
    return best


def profile(form, x, i, n=15):
    lo, hi = BOUNDS[form][i]
    grid = np.linspace(lo, hi, n)
    out = []
    for g in grid:
        if len(x) == 1:
            out.append(loss(form, [g]))
            continue
        j = 1 - i
        def f(v):
            p = list(x); p[i] = g; p[j] = float(np.clip(v[0], *BOUNDS[form][j])); return loss(form, p)
        out.append(min(minimize(f, [x[j]], method="Nelder-Mead").fun, f([x[j]])))
    return grid, np.array(out)


def do_fit(out=sys.stdout):
    print("V2 ROUND 1, CALIBRATION ONLY (plan results/v2_round1_plan.md, commit f36f7d2) ; every calibration row is a seen source", file=out)
    res = {}
    for form in ("weibull", "lagexp", "const"):
        L, x = fit(form)
        res[form] = {"params": [float(v) for v in x], "loss": L, "halflife": float(halflife(form, x))}
        at_bound = any(abs(v - b) < 1e-3 * max(1, abs(b)) for v, bb in zip(x, BOUNDS[form]) for b in bb)
        print(f"\n{form}: params {np.round(x, 4).tolist()} ; loss {L:.3f} ; half-life {halflife(form, x):.2f} y ; at a bound: {at_bound}", file=out)
        for (lab, t, v, lo, hi), term in zip(CAL, loss(form, x, parts=True)):
            m = 100 * float(w(form, t, x))
            print(f"    {lab:24s} published {v:6.2f} ({lo:6.2f}-{hi:6.2f}) model {m:6.2f} {'in ' if lo <= m <= hi else 'OUT'} ; term {term:7.2f}", file=out)
        print(f"    {'Fry half-life':24s} published {HALF[0]:6.2f} ({HALF[1]:6.2f}-{HALF[2]:6.2f}) model {halflife(form, x):6.2f} "
              f"{'in ' if HALF[1] <= halflife(form, x) <= HALF[2] else 'OUT'}", file=out)
        for i in range(len(x)):
            g, pr = profile(form, x, i)
            flat = (pr.max() - L) < BAR
            res[form][f"profile_flat_{i}"] = bool(flat)
            print(f"    profile in parameter {i}: rise above the minimum over its range {pr.max() - L:.2f} (flat if < {BAR}): {flat}", file=out)
    for form in ("weibull", "lagexp"):
        diff = res["const"]["loss"] - res[form]["loss"]
        res[form]["beats_rival"] = bool(diff > BAR)
        print(f"RIVAL: const loss {res['const']['loss']:.3f} ; {form} loss {res[form]['loss']:.3f} ; difference {diff:.3f} (bar {BAR}) ; {form} beats the rival: {diff > BAR}", file=out)
    n_cal = len(CAL) + 1
    print(f"\nFROZEN (written to {FROZEN.name} before any held-out number is read). Rows: {n_cal}; a loss near {n_cal} would mean an adequate fit; far above means the seen sources disagree with the form.", file=out)
    return res


def h3_rows(h3, t_first=5.0, t_mid=15.0, t_last=25.0):
    rows = []
    for outc in ("incidence", "mortality"):
        b = h3.get(outc)
        if not b or not b.get("current_vs_never"):
            continue
        hc = b["current_vs_never"]["hr"]
        for r, t in zip(b["since_cessation_vs_current"], (t_first, t_mid, t_last)):
            f = lambda x: 100 * (x * hc - 1) / (hc - 1)
            rows.append((f"{outc} {r['bin']} (t {t})", t, f(r["hr"]), min(f(r["lo"]), f(r["hi"])), max(f(r["lo"]), f(r["hi"]))))
    return rows


def do_read(h3, frozen, out=sys.stdout):
    print("V2 ROUND 1, ONE READ OF THE FROZEN FORMS ON H3 (CHANCES, PMID 27044418 ; rule program/TARGETS-V2.md section 7)", file=out)
    print("  frozen: " + " ; ".join(f"{f} {np.round(v['params'], 4).tolist()}" for f, v in frozen.items()), file=out)
    counts = {}
    for name, ts in (("central", (5.0, 15.0, 25.0)), ("sensitivity A", (3.0, 15.0, 22.0)), ("sensitivity B", (7.0, 15.0, 30.0))):
        rows = h3_rows(h3, *ts)
        print(f"\n  {name}: t = {ts}", file=out)
        counts[name] = {}
        for f, v in frozen.items():
            counts[name][f] = 0
        for lab, t, pub, lo, hi in rows:
            cells = []
            for f, v in frozen.items():
                m = 100 * float(w(f, t, v["params"]))
                inn = lo <= m <= hi
                counts[name][f] += inn
                cells.append(f"{f} {m:6.2f} {'in ' if inn else 'OUT'}")
            print(f"    {lab:34s} published {pub:6.2f} ({lo:6.2f}-{hi:6.2f}) ; " + " ; ".join(cells), file=out)
        print(f"    inside, of {len(rows)}: " + " ; ".join(f"{f} {c}" for f, c in counts[name].items()), file=out)
    verdict = {f: counts["central"][f] >= 4 and counts["sensitivity A"][f] >= 3 and counts["sensitivity B"][f] >= 3 for f in frozen}
    print("\n" + "=" * 78, file=out)
    print("H3 verdict (>= 4 of 6 central, >= 3 of 6 at each sensitivity): " + " ; ".join(f"{f} {'PASS' if v else 'fail'}" for f, v in verdict.items()), file=out)
    pref = [f for f in ("weibull", "lagexp") if f in verdict and verdict[f] and not verdict["const"] and frozen[f].get("beats_rival")]
    print(f"2-number form preferred over the rival (passes where the rival fails, and beat it on calibration): {pref or 'none'}. No clinical claim.", file=out)
    return counts, verdict


def selftest():
    global CAL, HALF
    import io
    ok = []
    ok.append(abs(float(w("weibull", 10, (10, 1))) - np.exp(-1)) < 1e-12 and abs(float(w("weibull", 7, (7, 1))) - float(w("const", 7, (1 / 7,)))) < 1e-12)
    print(f"selftest (a) weibull with k = 1 is the constant rate: {ok[-1]}")
    ok.append(float(w("lagexp", 3, (5, 0.2))) == 1.0 and abs(float(w("lagexp", 10, (5, 0.2))) - np.exp(-1)) < 1e-12 and abs(float(w("lagexp", 4, (0, 0.1))) - float(w("const", 4, (0.1,)))) < 1e-12)
    print(f"selftest (b) lagexp: full share before L, constant rate after, L = 0 is the rival: {ok[-1]}")
    for f, p in (("weibull", (12, 2.5)), ("lagexp", (4, 0.15)), ("const", (0.08,))):
        ok.append(abs(float(w(f, halflife(f, p), p)) - 0.5) < 1e-9)
    print(f"selftest (c) closed-form half-lives give w = 0.5: {all(ok[-3:])}")
    ok.append(abs(CAL[7][2] - 21.348) < 1e-3 and abs(CAL[8][2] - 97.619) < 1e-3)
    print(f"selftest (d) calibration rows equal results/pirie_agestop_log.txt and results/v2_holdout_log.txt: {ok[-1]}")
    keep = CAL
    p0 = (14.0, 2.0)
    CAL = [(f"fake {t}", t, 100 * float(w("weibull", t, p0)), 100 * float(w("weibull", t, p0)) - 3, 100 * float(w("weibull", t, p0)) + 3) for t in (2, 5, 10, 15, 20, 30)]
    HALF = (float(halflife("weibull", p0)), float(halflife("weibull", p0)) - 0.6, float(halflife("weibull", p0)) + 0.6)
    L, x = fit("weibull")
    ok.append(L < 1e-6 and np.allclose(x, p0, atol=1e-3))
    Lc, _ = fit("const")
    ok.append(Lc - L > BAR)
    print(f"selftest (e) made-up weibull data: recovered {np.round(x, 4).tolist()} (14, 2), loss {L:.2e}; the rival is beaten ({Lc:.1f}): {all(ok[-2:])}")
    CAL, HALF = keep, (9.93, 9.31, 10.60)
    fake = {"incidence": {"current_vs_never": {"hr": 11.0}, "since_cessation_vs_current": [
        {"bin": b, "hr": (1 + 10 * float(w("const", t, (0.1,)))) / 11, "lo": (1 + 10 * float(w("const", t, (0.1,)))) / 11 * 0.6,
         "hi": (1 + 10 * float(w("const", t, (0.1,)))) / 11 * 1.4} for b, t in (("<=9", 5), ("10-19", 15), (">=20", 25))]}}
    fake["mortality"] = fake["incidence"]
    counts, verdict = do_read(fake, {"const": {"params": [0.1]}, "weibull": {"params": [3.0, 4.0], "beats_rival": True}}, out=io.StringIO())
    ok.append(counts["central"]["const"] == 6 and verdict["const"] and not verdict["weibull"])
    print(f"selftest (f) made-up H3 equal to a constant rate 0.1: const inside 6 of 6 and passes; a wrong weibull fails: {ok[-1]}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    if sys.argv[1] == "fit":
        r = do_fit()
        FROZEN.write_text(json.dumps(r, indent=1))
    elif sys.argv[1] == "read":
        do_read(json.loads(Path(sys.argv[2]).read_text()), json.loads(FROZEN.read_text()))
