#!/usr/bin/env python3
"""S3, round 1: replace the fixed 5-year lag between diagnosis and cancer death by a distribution of time to death (survival module),
and ask whether C2 with ONE multiplier on g (aspirin, calibrated on the incidence OR only) can then reach the published death ORs.

    python3 -P sim/s3_survival_aspirin.py --selftest
    python3 -P sim/s3_survival_aspirin.py > results/s3_survival_aspirin_log.txt

Plan and rule: results/s3_round1_plan.md (committed before this script was run). Deterministic, no data read.
Conventions are those of sim/gt3_aspirin_prediction.py (G-T3): the model's lag-0 malignancy rate is read as diagnosis; aspirin multiplies g by
exp(-c) from randomisation; c is calibrated on the incidence OR 0.76 from year 3 to W.
Forms (frozen in the plan):
  R0  rival: fixed lag of 5 years from diagnosis to death (G-T3 as it is).
  F1  time from diagnosis to death among fatal cases is exponential with mean m (same in both arms). m is swept, not fitted: 0 (bound), 0.5, 1, 2, 3, 5.
  F2  F1 plus a post-diagnosis factor k on the fatal fraction in the aspirin arm, k = 0.64 declared from the distant-metastasis HR (PMID 22440947,
      abstract); variant A: only cancers diagnosed after randomisation; variant B: every death in the aspirin arm after randomisation.
All aspirin numbers are SEEN (program/TARGETS-V2.md): this is a consistency read, not a held-out test. Not a statement about any person; no dose, no use.
"""
import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gt3_aspirin_prediction as G   # noqa: E402

DT = 0.05
S0 = -40.0                     # incidence before randomisation feeds early deaths; ages 50-70 minus 40 stay above 10
MS = (0.0, 0.5, 1.0, 2.0, 3.0, 5.0)
K = 0.64
PUB5, PUBALL = (0.63, 0.49, 0.82), (0.85, 0.76, 0.96)


def incidence(c, W):
    """Diagnoses per DT bin (summed over sexes and ages), from S0 to W years after randomisation, both arms. Returns bin midpoints, treated, control."""
    edges = np.arange(S0, W + 1e-9, DT)
    out = {}
    for tr in (True, False):
        cumv = np.zeros(len(edges))
        for male in (0.0, 1.0):
            for i, t in enumerate(edges):
                cumv[i] += G.cum(c, male, G.AGES, t, 0.0, tr).sum()
        out[tr] = np.diff(cumv)
    return 0.5 * (edges[1:] + edges[:-1]), out[True], out[False]


def cdf(x, m, delta=None):
    """CDF of the time from diagnosis to death among fatal cases: exponential with mean m (m = 0: immediate), or a point mass at `delta`."""
    x = np.asarray(x, float)
    if delta is not None:
        return (x >= delta).astype(float)
    if m == 0:
        return (x >= 0).astype(float)
    return np.where(x > 0, 1 - np.exp(-np.maximum(x, 0) / m), 0.0)


def deaths(s, inc, a, b, m, delta=None, k=1.0, kmode=None):
    """Deaths in [a, b] years after randomisation from the diagnoses `inc` at times `s`.
    kmode None: no factor; 'A': factor k on diagnoses at s >= 0; 'B': factor k on every death (all deaths in [a, b], a >= 0)."""
    p = cdf(b - s, m, delta) - cdf(a - s, m, delta)
    w = np.ones_like(s)
    if kmode == "A":
        w = np.where(s >= 0, k, 1.0)
    elif kmode == "B":
        w = np.full_like(s, k)
    return float((inc * p * w).sum())


def death_or(c, W, a, m, delta=None, k=1.0, kmode=None, pre=None):
    s, it, ic = pre if pre is not None else incidence(c, W)
    return deaths(s, it, a, W, m, delta, k, kmode) / deaths(s, ic, a, W, m, delta)


def seer_m(R, horizon=20):
    """Rule of results/s3_round1_plan.md section 'External m': R = {year: relative survival %} for years 1..horizon of one diagnosis period.
    Excess deaths: F(t) = (1 - R(t)) / (1 - R(horizon)), R(0) = 100. m = mean time to death among excess deaths within the horizon (trapezoid);
    also the median / ln 2 (exponential reading). Returns (m_mean, m_median_exp, F as {t: F})."""
    r = {0: 100.0, **{int(k): float(v) for k, v in R.items() if int(k) <= horizon}}
    ts = sorted(r)
    if ts != list(range(horizon + 1)):
        raise ValueError(f"years missing: need 0..{horizon}, got {ts}")
    F = {t: (100 - r[t]) / (100 - r[horizon]) for t in ts}
    m_mean = sum(1 - 0.5 * (F[t] + F[t + 1]) for t in ts[:-1])
    t1 = next(t for t in ts if F[t] >= 0.5)
    med = t1 - 1 + (0.5 - F[t1 - 1]) / (F[t1] - F[t1 - 1])
    return m_mean, med / np.log(2), F


def cdf_emp(F):
    """Empirical CDF from {year: F}, linear between whole years, 1 beyond the horizon."""
    ts = np.array(sorted(F)); fs = np.array([F[t] for t in ts])
    return lambda x: np.interp(np.asarray(x, float), ts, fs, left=0.0, right=1.0)


def death_or_emp(W, a, F, pre):
    s, it, ic = pre
    G_ = cdf_emp(F)
    d = lambda inc: float((inc * (G_(W - s) - G_(a - s))).sum())
    return d(it) / d(ic)


def read_seer(path):
    """Read once: results/s3_seer_survival.json -> m, then F1 at that m and the empirical form, windows 6, 8, 10."""
    import json
    js = json.loads(Path(path).read_text())
    print("S3 EXTERNAL m — SEER Cancer Statistics Review 1975-2017, Table 2.9, all sites, relative survival (rule: results/s3_round1_plan.md)")
    out = {}
    for per in ("1990-1994", "1985-1989"):
        m, mexp, F = seer_m(js["periods"][per])
        out[per] = (m, mexp, F)
        print(f"  period {per}: mean time to death among excess deaths within 20 y = {m:.2f} y ; median/ln2 = {mexp:.2f} y")
    m, mexp, F = out["1990-1994"]
    print("\nwindow ; multiplier ; F1 exp(mean m) year5 / overall ; F1 exp(median/ln2) ; empirical SEER F (secondary)")
    verdict = {}
    for W in (6, 8, 10):
        c = G.calibrate(0.76, 5.0, W)
        pre = incidence(c, float(W))
        rows = {"exp_mean": (death_or(c, W, 5.0, m, pre=pre), death_or(c, W, 0.0, m, pre=pre)),
                "exp_median": (death_or(c, W, 5.0, mexp, pre=pre), death_or(c, W, 0.0, mexp, pre=pre)),
                "empirical": (death_or_emp(W, 5.0, F, pre), death_or_emp(W, 0.0, F, pre))}
        for k, v in rows.items():
            verdict[(W, k)] = inside(v[0], PUB5) and inside(v[1], PUBALL)
        print(f"  {W:2d} ; {np.exp(-c):.3f} ; " + " ; ".join(f"{k} {v[0]:.3f}/{v[1]:.3f} {'BOTH IN' if verdict[(W, k)] else 'out'}" for k, v in rows.items()))
    m2, mexp2, F2 = out["1985-1989"]
    c = G.calibrate(0.76, 5.0, 8); pre = incidence(c, 8.0)
    s = (death_or(c, 8, 5.0, m2, pre=pre), death_or(c, 8, 0.0, m2, pre=pre))
    print(f"\n  sensitivity, period 1985-1989, window 8, exp(mean m {m2:.2f}): {s[0]:.3f}/{s[1]:.3f} {'BOTH IN' if inside(s[0], PUB5) and inside(s[1], PUBALL) else 'out'}")
    prim = verdict[(8, "exp_mean")]
    fragile = len({verdict[(W, 'exp_mean')] for W in (6, 8, 10)} | {verdict[(8, 'exp_median')], inside(s[0], PUB5) and inside(s[1], PUBALL)}) > 1
    print(f"\nVERDICT: F1 at the external m (window 8, primary) {'CONSISTENT' if prim else 'NOT CONSISTENT'} with both published death ORs" + (" ; FRAGILE (changes across windows, m reading or period)" if fragile else " ; not fragile"))
    print("Consistency only (aspirin numbers seen). Relative survival, all ages, US registry: not the trial populations. No clinical claim.")
    return 0


JAGES = np.arange(60.0, 81.5, 1.0)     # JPPP: ages 60-85 at randomisation, mean 70.6 -> uniform 60-81 (mean 70.5), declared
JMALE = 0.42                           # about 58 % women


def jppp_predict(c, m, W, ages=JAGES, wmale=JMALE, dt=DT):
    """JPPP design (results/s3_round1_plan.md, section JPPP): ratios aspirin / no aspirin over [0, W] years after randomisation of
    (1) diagnoses of new cancers, (2) cancer deaths among cancers diagnosed AFTER randomisation (JPPP definition), time to death exponential mean m.
    Returns (incidence ratio, death ratio); death ratio is nan when no death is predicted (fixed lag longer than W)."""
    edges = np.arange(0.0, W + 1e-9, dt)
    mid = 0.5 * (edges[1:] + edges[:-1])
    inc = {}
    for tr in (True, False):
        cumv = np.zeros(len(edges))
        for male, wt in ((1.0, wmale), (0.0, 1 - wmale)):
            for i, t in enumerate(edges):
                cumv[i] += wt * G.cum(c, male, ages, t, 0.0, tr).sum()
        inc[tr] = np.diff(cumv)
    ir = inc[True].sum() / inc[False].sum()
    if callable(m):
        p = m(W - mid)
    else:
        p = cdf(W - mid, m) if m is not None else (W - mid >= 5.0).astype(float)
    dT, dC = (inc[True] * p).sum(), (inc[False] * p).sum()
    return ir, (dT / dC if dC > 0 else float("nan"))


def jppp_table(seer_path):
    """Predictions for JPPP, printed BEFORE the JPPP numbers are extracted (frozen in results/s3_round1_plan.md, section JPPP)."""
    import json
    js = json.loads(Path(seer_path).read_text())
    m, mexp, F = seer_m(js["periods"]["1990-1994"])
    forms = {"empirical SEER (primary)": cdf_emp(F), f"exp mean {m:.2f}": m, f"exp median/ln2 {mexp:.2f}": mexp, "fixed lag 5 (rival R0)": None}
    print("S3 JPPP PREDICTIONS (before extraction): ratios aspirin / no aspirin; incidence of new cancers; cancer deaths among cancers diagnosed after randomisation")
    for Wc in (8, 6, 10):
        c = G.calibrate(0.76, 5.0, Wc)
        for WJ in (5.0, 4.0, 6.5):
            parts = []
            for name, mm in forms.items():
                ir, dr = jppp_predict(c, mm, WJ)
                parts.append(f"{name}: inc {ir:.3f} death {dr:.3f}")
            print(f"  calibration window {Wc} (g x{np.exp(-c):.3f}) ; JPPP follow-up {WJ} y ; " + " ; ".join(parts))
    return 0


def count_ratio_ci(a, b, na, nc):
    """Ratio of counts adjusted by arm sizes, exact conditional binomial 95 % interval (Clopper-Pearson on a | a + b)."""
    from scipy.stats import beta
    n = a + b
    plo = beta.ppf(0.025, a, n - a + 1) if a > 0 else 0.0
    phi = beta.ppf(0.975, a + 1, n - a) if a < n else 1.0
    f = lambda q: q / (1 - q) * nc / na if q < 1 else float("inf")
    return (a / na) / (b / nc), f(plo), f(phi)


def target(block, na, nc):
    if block.get("hr") is not None and block.get("lo") is not None:
        return float(block["hr"]), float(block["lo"]), float(block["hi"]), "published HR"
    if block.get("events_aspirin") is not None and block.get("events_control") is not None:
        r, lo, hi = count_ratio_ci(int(block["events_aspirin"]), int(block["events_control"]), na, nc)
        return r, lo, hi, "count ratio, exact conditional interval (declared)"
    return None


def jppp_read(extracted, seer_path):
    """One read of the JPPP held-out targets against the frozen predictions (results/s3_round1_plan.md, section JPPP)."""
    import json
    js = json.loads(Path(extracted).read_text())
    na = js["n_analysed"]["aspirin"] or js["n_randomised"]["aspirin"]
    nc = js["n_analysed"]["control"] or js["n_randomised"]["control"]
    T = {"T1 new cancers": target(js["new_cancer"], na, nc), "T2 cancer death": target(js["cancer_death"], na, nc)}
    print("S3 JPPP HELD-OUT READ (once; rule and predictions frozen in 7b6f397)")
    for k, v in T.items():
        print(f"  {k}: " + ("not reported" if v is None else f"{v[0]:.3f} ({v[1]:.3f}-{v[2]:.3f}) [{v[3]}]"))
    if any(v is None for v in T.values()):
        print("VERDICT: a target is missing: JPPP cannot test F1 (recorded, not redefined)")
        return 0
    sj = json.loads(Path(seer_path).read_text())
    m, mexp, F = seer_m(sj["periods"]["1990-1994"])
    forms = {"empirical": cdf_emp(F), "exp_mean": m, "exp_median": mexp}
    counts = {}
    for Wc in (8, 6, 10):
        c = G.calibrate(0.76, 5.0, Wc)
        for WJ in (5.0, 4.0, 6.5):
            for name, mm in forms.items():
                ir, dr = jppp_predict(c, mm, WJ)
                counts[(Wc, WJ, name)] = int(T["T1 new cancers"][1] <= ir <= T["T1 new cancers"][2]) + int(T["T2 cancer death"][1] <= dr <= T["T2 cancer death"][2])
    cen = counts[(8, 5.0, "empirical")]
    allc = sorted(set(counts.values()))
    print(f"  F1 central (empirical SEER, g x0.418, 5 y): {cen} of 2 inside ; counts over all sensitivity choices: {allc}")
    null_in = all(v[1] <= 1.0 <= v[2] for v in T.values())
    ev = js["cancer_death"].get("events_aspirin"), js["cancer_death"].get("events_control")
    print(f"  rival R0 (fixed lag 5): predicts no cancer death within 5 y; JPPP cancer deaths per arm: {ev} -> " + ("R0 FAILS T2" if ev[0] or ev[1] else "R0 not contradicted"))
    print(f"  null ratio 1.0 inside both intervals: {null_in}")
    v = "PASSES" if cen == 2 else "FAILS"
    print(f"\nVERDICT: F1 {v} JPPP" + (" ; FRAGILE" if len(allc) > 1 else " ; not fragile") + (" ; NOT SEPARATED FROM NO EFFECT" if null_in else ""))
    print("Held-out test under rule V2 (one source; V2 asks two for a survivor). No clinical claim.")
    return 0


def selftest():
    ok = []
    c = G.calibrate(0.76, 5.0, 8)
    pre = incidence(c, 8.0)
    # (a) a point mass at 5 years must give back the fixed-lag model of G-T3 (same engine, different route)
    a5, b5 = death_or(c, 8.0, 5.0, None, delta=5.0, pre=pre), G.ratio(c, 5.0, 5.0, 8.0)
    ok.append(abs(a5 - b5) < 3e-3)
    print(f"selftest (a) point mass at 5 y = fixed lag 5 of G-T3: {a5:.4f} vs {b5:.4f}: {ok[-1]}")
    # (b) m = 0 must give back the lag-0 ratio on the same window
    a0, b0 = death_or(c, 8.0, 5.0, 0.0, pre=pre), G.ratio(c, 0.0, 5.0, 8.0)
    ok.append(abs(a0 - b0) < 3e-3)
    print(f"selftest (b) m = 0 equals the incidence ratio on years 5-8: {a0:.4f} vs {b0:.4f}: {ok[-1]}")
    # (c) planted faults: no effect gives 1; k = 1 gives F1; variant B equals k x F1 exactly; a longer m moves the ratio toward 1
    p1 = incidence(1e-9, 8.0)
    ok.append(abs(death_or(1e-9, 8.0, 5.0, 2.0, pre=p1) - 1) < 1e-6)
    f1 = death_or(c, 8.0, 5.0, 2.0, pre=pre)
    ok.append(abs(death_or(c, 8.0, 5.0, 2.0, k=1.0, kmode="A", pre=pre) - f1) < 1e-12)
    ok.append(abs(death_or(c, 8.0, 5.0, 2.0, k=K, kmode="B", pre=pre) - K * f1) < 1e-9)
    ok.append(death_or(c, 8.0, 5.0, 5.0, pre=pre) > f1 > a0)
    print(f"selftest (c) no effect -> 1; k = 1 -> F1; variant B = k x F1; ordering m 0 < 2 < 5: {all(ok[-4:])}")
    # (d) the check must fail if the delta is moved (planted fault on the lag)
    ok.append(abs(death_or(c, 8.0, 5.0, None, delta=3.0, pre=pre) - b5) > 3e-3)
    print(f"selftest (d) a point mass at 3 y does NOT reproduce lag 5: {ok[-1]}")
    # (e) external-m rule on fake survival: R(t) = 50 + 50 exp(-t/2) must give m near 2 by both readings, and the empirical form near the exponential one
    fake = {t: 50 + 50 * np.exp(-t / 2) for t in range(1, 31)}
    mm, me, F = seer_m(fake)
    ok.append(abs(mm - 2) < 0.1 and abs(me - 2) < 0.15)
    ok.append(abs(death_or_emp(8.0, 5.0, F, pre) - death_or(c, 8.0, 5.0, 2.0, pre=pre)) < 0.01)
    try:
        seer_m({t: v for t, v in fake.items() if t != 7}); ok.append(False)       # a missing year must be refused
    except ValueError:
        ok.append(True)
    print(f"selftest (e) external-m rule: m {mm:.3f}, median/ln2 {me:.3f} (both near 2); empirical = exponential; missing year refused: {all(ok[-3:])}")
    # (f) JPPP engine: no effect -> 1, 1; fixed lag 5 over 5 years -> no death (nan); with the G-T3 ages and equal sexes the incidence ratio equals G-T3's
    i0, d0 = jppp_predict(1e-9, 2.0, 5.0)
    ok.append(abs(i0 - 1) < 1e-6 and abs(d0 - 1) < 1e-6)
    ok.append(np.isnan(jppp_predict(c, None, 5.0)[1]))
    ok.append(abs(jppp_predict(c, 2.0, 8.0, ages=G.AGES, wmale=0.5)[0] - G.ratio(c, 0.0, 0.0, 8.0)) < 1e-6)
    r, lo, hi = count_ratio_ci(50, 50, 1000, 1000)
    ok.append(abs(r - 1) < 1e-12 and lo < 1 < hi and abs(lo * hi - 1) < 0.02)
    ok.append(target({"hr": 0.9, "lo": 0.8, "hi": 1.1}, 1, 1)[3] == "published HR" and target({"hr": None, "events_aspirin": None, "events_control": 3}, 1, 1) is None)
    print(f"selftest (f) JPPP engine: no effect -> 1; fixed lag over 5 y -> no death; matches G-T3 incidence on G-T3 design: {all(ok[-3:])}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


def inside(v, pub):
    return pub[1] <= v <= pub[2]


def main():
    if "--selftest" in sys.argv:
        return 0 if selftest() else 1
    if "--jppp-read" in sys.argv:
        i = sys.argv.index("--jppp-read")
        return jppp_read(sys.argv[i + 1], sys.argv[i + 2])
    if "--jppp-predict" in sys.argv:
        return jppp_table(sys.argv[sys.argv.index("--jppp-predict") + 1])
    if "--seer" in sys.argv:
        return read_seer(sys.argv[sys.argv.index("--seer") + 1])
    print("S3 ROUND 1 — SURVIVAL MODULE IN PLACE OF THE FIXED LAG, ASPIRIN AS ONE MULTIPLIER ON g (deterministic; consistency read: all numbers seen)")
    print(f"  published (PMID 22440946): death OR from year 5 {PUB5}; overall {PUBALL}. k = {K} declared (PMID 22440947 abstract).")
    res = {}
    for W in (6, 8, 10):
        c = G.calibrate(0.76, 5.0, W)
        if np.isnan(c):
            print(f"\nwindow {W}: incidence OR 0.76 not reachable (floor of the model)")
            continue
        pre = incidence(c, float(W))
        r0 = (death_or(c, W, 5.0, None, delta=5.0, pre=pre), death_or(c, W, 0.0, None, delta=5.0, pre=pre))
        print(f"\nwindow {W} y ; multiplier on g {np.exp(-c):.3f}")
        print(f"  R0 fixed lag 5    : from year 5 {r0[0]:.3f} {'IN ' if inside(r0[0], PUB5) else 'out'} ; overall {r0[1]:.3f} {'IN ' if inside(r0[1], PUBALL) else 'out'}")
        for m in MS:
            row = {}
            for tag, kw in (("F1", {}), ("F2A", {"k": K, "kmode": "A"}), ("F2B", {"k": K, "kmode": "B"})):
                d5, dall = death_or(c, W, 5.0, m, pre=pre, **kw), death_or(c, W, 0.0, m, pre=pre, **kw)
                row[tag] = (d5, dall)
            res[(W, m)] = row
            print(f"  m {m:3.1f} y : " + " ; ".join(f"{t} year5 {v[0]:.3f} {'IN ' if inside(v[0], PUB5) else 'out'} overall {v[1]:.3f} {'IN ' if inside(v[1], PUBALL) else 'out'}" for t, v in row.items()))
    # Verdicts as frozen in results/s3_round1_plan.md
    print("\nVERDICTS (rule of results/s3_round1_plan.md)")
    if (8, 0.0) in res:
        bound = res[(8, 0.0)]["F1"][0]
        reach = [m for m in MS if res[(8, m)]["F1"][0] <= PUB5[2]]
        print(f"  F1 bound (m = 0, window 8): death OR from year 5 {bound:.3f} -> " + ("F1 EXCLUDED: survival timing alone cannot reach the published interval" if bound > PUB5[2]
              else f"F1 can reach the interval for m in {reach} (largest m that reaches: {max(reach):.1f} y); an external survival source must say whether such m is realistic"))
        for tag in ("F2A", "F2B"):
            ins = [m for m in MS if inside(res[(8, m)][tag][0], PUB5) and inside(res[(8, m)][tag][1], PUBALL)]
            print(f"  {tag} (window 8): both death ORs inside for m in {ins}")
        fr = {tag: [W for W in (6, 8, 10) if (W, 2.0) in res and inside(res[(W, 2.0)][tag][0], PUB5)] for tag in ("F1", "F2A", "F2B")}
        print(f"  window sensitivity at m 2 (year-5 OR inside for windows): {fr} ; a form whose verdict changes across windows 6-10 is FRAGILE")
    print("\nNo held-out claim (all aspirin numbers are seen); no clinical claim.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
