#!/usr/bin/env python3
"""S3c: a colorectal-only two-stage clonal expansion model for aspirin (plan and rule: results/s3c_model_plan.md).

    python3 -P sim/s3c_colon.py --selftest
    python3 -P sim/s3c_colon.py --fit        # base fit to SEER colorectum 2013-2017, acceptance check
    python3 -P sim/s3c_colon.py --run        # fit, calibrate each slot on WHS overall, consistency reads, sensitivity, design output

Engine: dz/ds = rho(s) - g(s) z - z^2 backward from attained age T (z(T)=0), H(T) = integral r(s) (-z(s)) ds, incidence hazard dH/dT.
Aspirin multiplies one of r (initiation), g (promotion), rho (conversion) by exp(-c) for ages a0 .. a0+ttreat (a0 = age at randomisation).
Reads: SEER colorectal rates (input) and the already-seen colorectal numbers of WHS and ASPREE-XT typed below (consistency only).
"""
import sys
import json
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares, brentq

ROOT = Path(__file__).resolve().parent.parent
DS, TMAX = 0.25, 100.0
SG = np.arange(0.0, TMAX + 1e-9, DS)          # attained-age grid
ROUND2 = "--round2" in sys.argv
VAR = "a" if "--round3a" in sys.argv else ("b" if "--round3b" in sys.argv else None)
SLOT = {"initiation": 0, "promotion": 1, "conversion": 2}
SEEN = {  # published, already seen (literature review 2026-11-27): colorectal incidence ratios aspirin / control
    "WHS_overall": dict(value=0.80, lo=0.67, hi=0.97, a=0.0, b=17.5),
    "WHS_after10": dict(value=0.58, lo=0.42, hi=0.80, a=10.0, b=17.5),
    "ASPREE_XT": dict(value=1.01, lo=0.84, hi=1.21, a=0.0, b=8.6),
}
DESIGN = {  # from results/s3_round3_extracted.json (WHS: abstract and text as extracted; ASPREE-XT: abstract)
    "WHS": dict(mean=55.0, amin=45.0, male=0.0, ttreat=9.0),
    "ASPREE": dict(mean=75.1, amin=70.0, male=0.436, ttreat=4.7),
}


def cumhaz(base, a0=None, ttreat=0.0, slot=None, c=0.0):
    """H on the grid SG for one person type; base = (r, g, rho). Aspirin on during [a0, a0+ttreat] on `slot`."""
    on = (lambda s: (s >= a0) & (s < a0 + ttreat)) if (slot is not None and ttreat > 0) else (lambda s: np.zeros_like(s, bool))
    mult = np.exp(-c)
    n = len(SG)
    z = np.zeros(n)
    H = np.zeros(n)
    f = lambda zz, g, rho: rho - g * zz - zz * zz
    for k in range(n - 1, 0, -1):               # step s_k -> s_{k-1}; entries j >= k are active
        s1, s0 = SG[k], SG[k - 1]
        r1, g1, rho1 = co_scalar(on, base, slot, mult, s1)
        r0_, g0_, rho0_ = co_scalar(on, base, slot, mult, s0)
        zj = z[k:]
        k1 = f(zj, g1, rho1)
        zp = zj - DS * k1
        k2 = f(zp, g0_, rho0_)
        znew = zj - 0.5 * DS * (k1 + k2)
        # contribution of initiations in (s0, s1) to H_j: r(s)(-z(s)) ds, trapezoid
        H[k:] += 0.5 * DS * (r1 * (-zj) + r0_ * (-znew))
        z[k:] = znew
        # entry j = k-1 starts at z = 0 (T = s0); handled because z[k-1] is already 0
    return H


def co_scalar(on, base, slot, mult, s):
    r0, g0, rho0 = base[:3]
    if len(base) > 3:
        r0 = r0 * np.exp(base[3] * (s - 50.0) / 10.0)     # variant b: age-dependent initiation
    m = bool(on(np.array(s)))
    r = r0 * (mult if (m and slot == "initiation") else 1.0)
    g = g0 * (mult if (m and slot == "promotion") else 1.0)
    rho = rho0 * (mult if (m and slot == "conversion") else 1.0)
    return r, g, rho


def haz(H):
    return np.gradient(H, DS)


def seer():
    d = json.loads((ROOT / "results/s3c_seer_colon_incidence.json").read_text())["sex"]
    out = {}
    for sx in ("male", "female"):
        rows = d[sx]["colorectum"]
        ages = np.array([(float(k[:-1]) if k.endswith("+") else float(k.split("-")[0])) + 2.5 for k in rows])
        out[sx] = (ages, np.array(list(rows.values())) / 1e5)
    return out


def fit_sex(ages, rates, starts=None):
    best = None
    rng = np.random.default_rng(2026)
    four = VAR == "b" and starts is None
    starts = starts or [np.array([np.log(10 ** a), np.log(g), np.log(10 ** b)] + ([k] if four else [])) for a in (-4, -3) for g in (0.05, 0.2) for b in (-7, -5) for k in ((0.0, 0.7) if four else (None,))]
    lo, hi = ([-12, -6, -16, -1.0], [2, 1.5, 0, 3.0]) if (four or (starts and len(starts[0]) == 4)) else ([-12, -6, -16], [2, 1.5, 0])
    tr = lambda x: (np.exp(x[0]), np.exp(x[1]), np.exp(x[2])) + ((x[3],) if len(x) > 3 else ())
    for x0 in starts:
        fun = lambda x: np.log(np.interp(ages, SG, haz(cumhaz(tr(x)))) + 1e-30) - np.log(rates)
        try:
            res = least_squares(fun, x0, bounds=(lo, hi), xtol=1e-10, ftol=1e-10)
        except Exception:
            continue
        if best is None or res.cost < best.cost:
            best = res
    return tr(best.x), float(np.max(np.abs(best.fun))), best


def cohort_ratio(base_by_sex, des, slot, c, a, b, ttreat=None, amin=None):
    """Incidence ratio aspirin / control for events in [a, b] years after randomisation; cohort of uniform entry ages."""
    tt = des["ttreat"] if ttreat is None else ttreat
    lo = des["amin"] if amin is None else amin
    ages = np.linspace(lo, 2 * des["mean"] - lo, 6)
    num = den = 0.0
    for sx, w in (("male", des["male"]), ("female", 1 - des["male"])):
        if w <= 0:
            continue
        Hc = cumhaz(base_by_sex[sx])
        for a0 in ages:
            Ht = cumhaz(base_by_sex[sx], a0=a0, ttreat=tt, slot=slot, c=c)
            I = lambda H, t: np.interp(t, SG, H)
            num += w * (I(Ht, a0 + b) - I(Ht, a0 + a))
            den += w * (I(Hc, a0 + b) - I(Hc, a0 + a))
    return num / den


def selftest():
    ok = []
    # (a) analytic: g = 0, small rho -> H = r rho T^2 / 2
    H = cumhaz((1e-3, 0.0, 1e-6))
    T = 60.0
    ok.append(abs(np.interp(T, SG, H) / (1e-3 * 1e-6 * T * T / 2) - 1) < 0.02)
    print("selftest (a) constant coefficients vs r rho T^2/2:", ok[-1])
    base = {"male": (1e-3, 0.15, 1e-6), "female": (8e-4, 0.15, 1e-6)}
    des = dict(mean=55.0, amin=45.0, male=0.5, ttreat=9.0)
    # (b) no effect -> 1 on all slots; (c) 0 years of treatment -> 1; (d) a stronger effect gives a lower ratio
    r = [cohort_ratio(base, des, s, 0.0, 0, 15) for s in SLOT]
    ok.append(all(abs(x - 1) < 1e-9 for x in r))
    ok.append(abs(cohort_ratio(base, des, "promotion", 1.0, 0, 15, ttreat=0.0) - 1) < 1e-9)
    ok.append(cohort_ratio(base, des, "promotion", 1.0, 0, 15) < cohort_ratio(base, des, "promotion", 0.3, 0, 15) < 1)
    print("selftest (b,c,d) no effect -> 1; zero treatment years -> 1; monotone in c:", all(ok[-3:]))
    # (e) timing: initiation acts later than conversion at equal strength
    ok.append(cohort_ratio(base, des, "initiation", 1.0, 0, 5) > cohort_ratio(base, des, "conversion", 1.0, 0, 5))
    print("selftest (e) initiation later than conversion:", ok[-1])
    # (f) planted parameters recovered from noise-free synthetic rates
    true = (8e-4, 0.12, 4e-7)
    ages = np.arange(32.5, 90, 5.0)
    rates = np.interp(ages, SG, haz(cumhaz(true)))
    got, err, _ = fit_sex(ages, rates, starts=[np.log(np.array([3e-4, 0.3, 1e-6]))])
    ok.append(err < 1e-3)
    print(f"selftest (f) planted fit: max log error {err:.2e} (params {np.round(got, 8).tolist()}): {ok[-1]}")
    # (g) variant b: k = 0 equals the 3-parameter engine; a planted 4-parameter set is recovered
    ok.append(np.allclose(cumhaz((8e-4, 0.12, 4e-7, 0.0)), cumhaz((8e-4, 0.12, 4e-7))))
    true4 = (5e-4, 0.12, 4e-7, 0.6)
    rates4 = np.interp(ages, SG, haz(cumhaz(true4)))
    global VAR
    old, VAR = VAR, "b"
    got4, err4, _ = fit_sex(ages, rates4, starts=[np.array([np.log(3e-4), np.log(0.3), np.log(1e-6), 0.3])])
    VAR = old
    ok.append(err4 < 1e-3)
    print(f"selftest (g) k=0 equals 3-parameter engine; planted 4-parameter fit: max log error {err4:.2e} (k {got4[3]:.3f}): {all(ok[-2:])}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


def run(full=True):
    S = seer()
    base = {}
    print("BASE FIT to SEER colorectum 2013-2017 (rule 1: max |log error| < 0.15)")
    stop = False
    for sx in ("male", "female"):
        ages, rates = S[sx]
        keep = np.ones(len(ages), bool)
        if ROUND2 or VAR == "b":
            keep = ~((ages > 50) & (ages < 55))            # 50-54: screening-onset jump, left out of the fit (round 2, variant b)
        if VAR == "a":
            keep = ages >= 55                              # variant a: only ages 55 and above
        p, err, res = fit_sex(ages[keep], rates[keep])
        base[sx] = p
        resid_all = np.log(np.interp(ages, SG, haz(cumhaz(p)))) - np.log(rates)
        print(f"  {sx}: r {p[0]:.3e}, g {p[1]:.4f}, rho {p[2]:.3e}; max |log error| {err:.3f} on {keep.sum()} groups {'OK' if err < 0.15 else 'FAIL'}; left out: {dict(zip(ages[~keep].astype(int).tolist(), resid_all[~keep].round(2).tolist()))}; params {len(p)}")
        stop |= err >= 0.15
    if stop:
        print("BASE FIT NOT ACCEPTED: stop (recorded)."); return 1
    if not full:
        return 0
    W, A = DESIGN["WHS"], DESIGN["ASPREE"]
    print("\nCALIBRATION on WHS overall (point 0.80) and CONSISTENCY READS (all seen numbers; not a test)")
    verdict = {}
    for slot in SLOT:
        def go(tgt, Wd=W):
            f = lambda c: cohort_ratio(base, Wd, slot, c, 0, 17.5) - tgt
            return brentq(f, 1e-4, 8.0) if f(8.0) < 0 else float("nan")
        c = go(SEEN["WHS_overall"]["value"])
        if c != c:
            print(f"  {slot}: 0.80 not reachable"); verdict[slot] = None; continue
        w10 = cohort_ratio(base, W, slot, c, 10, 17.5)
        ax = cohort_ratio(base, A, slot, c, 0, 8.6)
        early = cohort_ratio(base, W, slot, c, 0, 10)
        ins = lambda v, k: SEEN[k]["lo"] <= v <= SEEN[k]["hi"]
        ok1, ok2 = ins(w10, "WHS_after10"), ins(ax, "ASPREE_XT")
        verdict[slot] = ok1 and ok2
        print(f"  {slot}: multiplier {np.exp(-c):.3f}; WHS years 0-10 {early:.3f}; WHS after 10 y {w10:.3f} (published 0.58, 0.42-0.80) inside {ok1}; ASPREE-XT {ax:.3f} (1.01, 0.84-1.21) inside {ax and ok2}")
        # sensitivity
        sens = []
        for lab, tgt, Wd in (("cal 0.67", 0.67, W), ("cal 0.97", 0.97, W), ("10 y aspirin", 0.80, {**W, "ttreat": 10.0}), ("min age 40", 0.80, {**W, "amin": 40.0, "mean": 55.0}), ("min age 50", 0.80, {**W, "amin": 50.0})):
            cs = go(tgt, Wd)
            if cs != cs:
                sens.append(f"{lab}: n/a"); continue
            w = cohort_ratio(base, Wd, slot, cs, 10, 17.5); x = cohort_ratio(base, A, slot, cs, 0, 8.6)
            sens.append(f"{lab}: WHS>10 {w:.3f} ({'in' if ins(w, 'WHS_after10') else 'out'}), ASPREE {x:.3f} ({'in' if ins(x, 'ASPREE_XT') else 'out'})")
        print("     sensitivity: " + "; ".join(sens))
    print("  rival constant effect: late = 0.80 (inside WHS>10 CI at its upper end only); no effect 1.0 (outside).")
    print("\nVERDICT per rule: slots passing both reads:", [s for s, v in verdict.items() if v] or "none")
    print("\nDESIGN OUTPUT (no target): women from 55, scaled to overall (0-17.5 y) ratio 0.80; incidence ratio by 5-year period 0-5, 5-10, 10-15, 15-20 and control events for 80 % power")
    for tt in (5.0, 10.0):
        for slot in SLOT:
            d = dict(mean=60.0, amin=50.0, male=0.5, ttreat=tt)
            f = lambda c: cohort_ratio(base, d, slot, c, 0, 20) - 0.80
            if f(8.0) >= 0:
                print(f"  {tt:.0f} y {slot}: 0.80 over 0-20 not reachable"); continue
            c = brentq(f, 1e-4, 8.0)
            row = [cohort_ratio(base, d, slot, c, a, a + 5) for a in (0, 5, 10, 15)]
            print(f"  {tt:.0f} y {slot}: " + ", ".join(f"{v:.3f}" for v in row))
    return 0


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    sys.exit(run(full="--fit" not in sys.argv))
