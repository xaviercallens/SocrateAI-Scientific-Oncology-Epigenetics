#!/usr/bin/env python3
"""E18 — each factor placed on a cell property (protocol/PREREG-E18-cell-model-factors.md)

    python3 sim/cell_factors_model.py --selftest
    python3 -P sim/cell_factors_model.py POOL_DIR DNAM_DIR > results/cell_factors_model_log.txt

Cell model of E17 (initiation r, net clonal growth g, conversion rho, lag 5 years, smoking on g). A factor Z,
measured once and applied to the whole life, sits on one site: r*exp(aZ), g*exp(aZ) or rho*exp(aZ).
All rates per year. Unweighted. Death from cancer, all types. A site with a higher likelihood is not a mechanism shown.
"""
from __future__ import annotations

import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import expit
from scipy.stats import chi2

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cell_level_model as c17  # noqa: E402
from autoresearch_income_diet import concordance  # noqa: E402
from mechanistic_model_v2 import RERUN, k2tag  # noqa: E402
from cell_level_model import EPS, GW, GX, LAG, piece, roots  # noqa: E402

SEED, N_BOOT = 2026, 500
SITES = ("r", "g", "rho")
NAME = {"r": "initiation", "g": "clonal growth", "rho": "conversion"}
INIT = {"r": 0.1, "g": 0.02, "rho": 0.2}
# th = [lr_f, lr_m, ln g, ln rho, logit b, ln s, e2] + one coefficient per (factor, site) of spec


def lin(th, D, spec):
    eta = np.where(D["male"] == 1, th[1], th[0])
    lg = th[2] + 0 * eta
    lrho = th[3] + 0 * eta
    for coef, (name, site) in zip(th[7:], spec):
        z = coef * D["Z_" + name]
        if site == "r":
            eta = eta + z
        elif site == "g":
            lg = lg + z
        else:
            lrho = lrho + z
    return eta, lg, lrho


def Hcum(th, T, D, spec, L=None):
    eta, lg, lrho = lin(th, D, spec) if L is None else L
    p0, q0 = roots(np.exp(lg), np.exp(lrho))
    ps, qs = roots(np.exp(lg + th[6]), np.exp(lrho))
    Tl = np.maximum(T - LAG, 0.0)
    a = np.minimum(D["s0"], Tl)
    b = np.maximum(np.minimum(D["s1"], Tl), a)
    i3, z = piece(np.zeros_like(Tl), Tl - b, p0, q0)
    i2, z = piece(z, b - a, ps, qs)
    i1, z = piece(z, a, p0, q0)
    return np.exp(eta) * (i3 + i2 + i1)


def hazard(th, T, D, spec, L=None):
    L = lin(th, D, spec) if L is None else L
    return (Hcum(th, T + EPS, D, spec, L) - Hcum(th, T - EPS, D, spec, L)) / (2 * EPS)


def cumrate(th, D, spec, t1=None, L=None):
    L = lin(th, D, spec) if L is None else L
    t0 = D["t0"]
    t1 = D["t1"] if t1 is None else t1
    b, s = expit(th[4]), np.exp(th[5])
    F = t1 - t0
    H0 = Hcum(th, t0, D, spec, L)
    dH = Hcum(th, t1, D, spec, L) - H0
    J = dH * np.exp(-F / s)
    c1, c2 = np.minimum(1.0, F), np.minimum(5.0, F)
    for lo, hi in ((0 * F, c1), (c1, c2), (c2, F)):
        half, mid = (hi - lo) / 2, (hi + lo) / 2
        for x, w in zip(GX, GW):
            tau = mid + half * x
            J += w * half * (Hcum(th, t0 + tau, D, spec, L) - H0) * np.exp(-tau / s) / s
    return dH - b * J


def contrib(th, D, spec):
    L = lin(th, D, spec)
    gt = 1 - expit(th[4]) * np.exp(-(D["t1"] - D["t0"]) / np.exp(th[5]))
    return D["e"] * np.log(np.maximum(hazard(th, D["t1"], D, spec, L) * gt, 1e-300)) - cumrate(th, D, spec, L=L)


def valid(th, D, spec):
    _, lg, lrho = lin(th, D, spec)
    return (np.min(lg) > np.log(0.003) and np.max(lg) < np.log(0.6) and np.max(lg + th[6]) < np.log(0.8) and np.min(lrho) > -30
            and np.max(lrho) < -1 and abs(th[4]) < 12 and np.log(0.2) < th[5] < np.log(30) and np.max(np.abs(th[6:])) < 4)


def negll(th, D, spec):
    if not valid(th, D, spec):
        return 1e12
    v = -float(np.sum(contrib(th, D, spec)))
    return v if np.isfinite(v) else 1e12


def fit(D, spec, start, free=None):
    start = np.array(start, float)
    free = list(range(len(start))) if free is None else list(free)

    def f(v):
        th = start.copy()
        th[free] = v
        return negll(th, D, spec)

    r = minimize(f, start[free], method="Nelder-Mead", options={"maxfev": 300 * len(free), "xatol": 1e-5, "fatol": 1e-7})
    if len(free) > 2:
        r = minimize(f, r.x, method="BFGS", options={"gtol": 1e-4, "maxiter": 300})
        r = minimize(f, r.x, method="Nelder-Mead", options={"maxfev": 300 * len(free), "xatol": 1e-6, "fatol": 1e-8})
    th = start.copy()
    th[free] = r.x
    return th, r.fun


def sub(D, mask):
    return {k: v[mask] for k, v in D.items()}


def one_factor(th, spec, D, name):
    """Part B: model numbers held fixed; a level correction and one coefficient fitted, for each site."""
    D = dict(D)
    D["Z_one"] = np.ones_like(D["t0"])
    sp0 = spec + [("one", "r")]
    t0, n0 = fit(D, sp0, np.append(th, 0.0), free=[len(th)])
    out = {}
    for site in SITES:
        sp = sp0 + [(name, site)]
        best = None
        for a0 in (INIT[site], -INIT[site]):
            t1, n1 = fit(D, sp, np.append(t0, a0), free=[len(th), len(th) + 1])
            if best is None or n1 < best[1]:
                best = (t1, n1)
        out[site] = (best[0][-1], 2 * (n0 - best[1]))
    return out


def selftest() -> int:
    rng = np.random.default_rng(59)
    n = 20000
    smk = rng.random(n) < 0.45
    t0 = rng.uniform(30, 80, n)
    s0 = np.where(smk, np.minimum(rng.uniform(14, 25, n), t0 - 1), np.inf)
    s1 = np.where(smk & (rng.random(n) < 0.5), np.where(smk, s0, 0) + rng.uniform(0, 1, n) * (t0 - np.where(smk, s0, 0)), np.inf)
    D = {"male": (rng.random(n) < 0.5).astype(float), "Z_dose": np.abs(rng.normal(0.7, 0.4, n)), "Z_infl": rng.normal(0, 1, n),
         "Z_w": rng.normal(0, 1, n), "Z_v": rng.normal(0, 1, n), "s0": s0, "s1": s1, "t0": t0}
    spec = [("dose", "r"), ("infl", "r"), ("w", "g"), ("v", "r")]
    true = np.array([0.4, 0.9, np.log(0.12), np.log(1e-6), 0.0, np.log(3.0), 0.35, 0.5, 0.3, 0.06, 0.3])
    tc = t0 + rng.choice([16.0, 18.0, 20.0], n)
    u = -np.log(rng.random(n))
    t1, e, prev, cum, alive = tc.copy(), np.zeros(n), t0.copy(), np.zeros(n), np.ones(n, bool)
    for k in range(1, 121):
        nxt = t0 + (tc - t0) * k / 120
        new = cumrate(true, D, spec, nxt)
        hit = alive & (new >= u)
        t1[hit] = prev[hit] + (nxt[hit] - prev[hit]) * (u[hit] - cum[hit]) / (new[hit] - cum[hit])
        e[hit] = 1
        alive &= ~hit
        cum, prev = new, nxt
    D["t1"], D["e"] = t1, e
    # (a) agreement with the E17 code when no factor sits on g or rho
    D17 = {"male": D["male"], "dose": D["Z_dose"], "infl": D["Z_infl"], "s0": s0, "s1": s1, "t0": t0, "t1": t1, "e": e}
    th17 = c17.START.copy()
    th17[[0, 1, 9]] = [0.4, 0.9, 0.35]
    conv = np.array([0.4, 0.9, th17[2], th17[3], th17[6], th17[7], 0.35, th17[4], th17[5]])
    same = abs(np.sum(contrib(conv, D, spec[:2])) - np.sum(c17.contrib(th17, D17))) < 1e-6
    res = {}
    for site in SITES:
        sp = [("dose", "r"), ("infl", "r"), ("v", "r"), ("w", site)]
        st = np.array([0.4, 0.9, np.log(0.12), np.log(1e-6), 0.0, np.log(3.0), 0.3, 0.5, 0.3, 0.3, INIT[site]])
        res[site] = fit(D, sp, st)
    a = res["g"][0][-1]
    b = one_factor(true[:10], spec[:3], D, "v")
    ok = [same, abs(a - 0.06) < 0.03, res["g"][1] < res["r"][1], res["g"][1] < res["rho"][1], abs(b["r"][0] - 0.3) < 0.1]
    print(f"selftest ({int(e.sum())} events): same likelihood as the E17 code {same} ; factor on g {a:.3f} (planted 0.060) ; "
          f"log-likelihood g minus r {res['r'][1] - res['g'][1]:+.1f}, g minus rho {res['rho'][1] - res['g'][1]:+.1f} ; "
          f"two-number fit on r {b['r'][0]:.3f} (planted 0.300), likelihood ratio {b['r'][1]:.0f}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return 0 if all(ok) else 1


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    warnings.filterwarnings("ignore")
    from disruptors_epigenome_models import CHEM
    from exposure_work_income import load
    from mechanistic_model_v2 import years_smoked
    from mediators_and_ml import build
    from pesticides_organic import add
    from pooled_risk_factors import WAVES
    d, dnam = Path(sys.argv[1]), Path(sys.argv[2])
    df = build(d)
    rng = np.random.default_rng(SEED)
    waves = [w[0] for w in WAVES]
    df["former"], df["cur"] = df["former_"].astype(float), df["current"].astype(float)
    df.loc[~df["smk_known"], ["former", "cur"]] = np.nan
    early = df["wave"].isin(waves[:3]).to_numpy()
    cd = np.exp(df["lcd"])
    cd0 = float(np.nanmedian(cd[early & df["never"].to_numpy(bool)]))
    df["dose"] = np.log1p(cd / cd0)

    def zmean(cols):
        z = []
        for col, sign in cols:
            v = df[col].to_numpy(float)
            z.append(sign * (v - np.nanmean(v[early])) / np.nanstd(v[early]))
        return np.mean(z, 0)

    df["infl"] = zmean((("lwbc", 1), ("rdw", 1), ("alb", -1)))
    df["met"] = zmean((("waist", 1), ("lggt", 1), ("a1c", 1)))
    df["dur"] = years_smoked(d, WAVES).reindex(df.index) / 10
    df["start"] = c17.age_started(d, WAVES).reindex(df.index)
    need = ["dose", "infl", "former", "cur", "lcot", "age", "male", "t", "dur", "met"]      # the E14-E17 sample
    df = df[~df[need].isna().any(axis=1).to_numpy()].copy()
    early = df["wave"].isin(waves[:3]).to_numpy()
    male = df["male"].to_numpy(float)
    waist = df["waist"].to_numpy(float)
    zw = np.zeros(len(df))
    for s in (0, 1):
        k = male == s
        zw[k] = (waist[k] - waist[k & early].mean()) / waist[k & early].std()
    smoker = (df["dur"] > 0).to_numpy()
    start = df["start"].to_numpy(float)
    known = smoker & ~np.isnan(start)
    ongoing = known & (df["cur"].to_numpy(float) == 1)
    age = df["age"].to_numpy(float)
    D = {"male": male, "Z_dose": df["dose"].to_numpy(float), "Z_infl": df["infl"].to_numpy(float), "Z_waist": zw,
         "s0": np.where(known, start, np.inf), "s1": np.where(known & ~ongoing, start + 10 * df["dur"].to_numpy(float), np.inf),
         "t0": age, "t1": age + df["t"].to_numpy(float) / 12, "e": df["cancer"].to_numpy(float), "t": df["t"].to_numpy(float)}
    De, Dl = sub(D, early), sub(D, ~early)
    el, tl = Dl["e"].astype(bool), Dl["t"]
    print("E18 — EACH FACTOR PLACED ON A CELL PROPERTY (NHANES 1999-2014, deaths to 2019; unweighted; rates per year)")
    print("  cell model of E17: initiation r, net clonal growth g, conversion rho, lag 5 years, smoking on g ; a factor measured once is applied to the whole life")
    print(f"  fitting waves 1999-2004: {int(early.sum())} adults, {int(De['e'].sum())} cancer deaths ; back-test waves 2005-2014: "
          f"{int((~early).sum())} adults, {int(Dl['e'].sum())} cancer deaths")

    def read(th, spec):
        E = cumrate(th, Dl, spec)
        bs = []
        for _ in range(N_BOOT):
            i = rng.integers(0, len(E), len(E))
            bs.append(Dl["e"][i].sum() / E[i].sum())
        sc = np.log(hazard(th, Dl["t0"], Dl, spec))
        return dict(oe=Dl["e"].sum() / E.sum(), lo=np.percentile(bs, 2.5), hi=np.percentile(bs, 97.5), ll=contrib(th, Dl, spec),
                    c=concordance(sc, tl, el), score=sc)

    print("\nCONTROLS")
    D17e = {"male": De["male"], "dose": De["Z_dose"], "infl": De["Z_infl"], "s0": De["s0"], "s1": De["s1"], "t0": De["t0"], "t1": De["t1"], "e": De["e"]}
    th0, _ = c17.fit(D17e, [], c17.starts_for(c17.START, []))
    t17, n17 = c17.fit(D17e, [9], c17.starts_for(th0, [9]))
    base_spec = [("dose", "r"), ("infl", "r")]
    thB = np.array([t17[0], t17[1], t17[2], t17[3], t17[6], t17[7], t17[9], t17[4], t17[5]])
    nB = negll(thB, De, base_spec)
    rB = read(thB, base_spec)
    k2 = f"{np.exp(thB[2]):.3f}" == "0.087" and f"{rB['oe']:.3f}" == "0.946" and abs(nB - n17) < 1e-6
    print(f"[{k2tag(k2)}] K2 the base model reproduces E17: g {np.exp(thB[2]):.3f} (0.087), observed/expected {rB['oe']:.3f} (0.946), "
          f"log-likelihood {-nB:.2f} (E17 code {-n17:.2f})")
    if not (k2 or RERUN):
        print("\nVERDICT: UNINFORMATIVE")
        return 1

    print("\nPART A — THE THREE FACTORS MEASURED IN EVERYONE (fitted on 1999-2004)")
    spec, changes, fits = list(base_spec), [], {}
    for name, label, idx in (("infl", "inflammation index", 8), ("dose", "cadmium", 7)):
        print(f"  {label}: on initiation (as now) a = {thB[idx]:+.3f}, log-likelihood {-nB:.2f}")
        lead = {}
        for site in ("g", "rho"):
            sp = [(n_, site if n_ == name else s_) for n_, s_ in base_spec]
            st = thB.copy()
            st[idx] = INIT[site]
            th, nl = fit(De, sp, st)
            fits[(name, site)] = (th, nl, sp)
            lead[site] = nB - nl
            print(f"    on {NAME[site].ljust(13)} a = {th[idx]:+.3f}, log-likelihood {-nl:.2f} ({lead[site]:+.2f} against initiation)")
        best = max(lead, key=lead.get)
        moved = lead[best] >= 2
        if name == "infl":
            print(f"F1 (inflammation fits better on clonal growth than on initiation): {'CONFIRMED' if lead['g'] > 0 else 'REFUTED'} "
                  f"({'decisive, moved' if lead['g'] >= 2 and best == 'g' else 'not decisive' if lead['g'] > 0 else 'no'})")
        else:
            print(f"F2 (cadmium stays on initiation): {'REFUTED' if moved else 'CONFIRMED'}")
        if moved:
            changes.append((name, best))
            spec = [(n_, best if n_ == name else s_) for n_, s_ in spec]
            print(f"    rule: {label} is moved to {NAME[best]}")
    lr = {}
    for site in SITES:
        sp = base_spec + [("waist", site)]
        th, nl = fit(De, sp, np.append(thB, INIT[site]))
        fits[("waist", site)] = (th, nl, sp)
        lr[site] = (2 * (nB - nl), th[-1])
        print(f"  waist on {NAME[site].ljust(13)} a = {th[-1]:+.3f}, likelihood ratio {lr[site][0]:.2f}")
    bw = max(lr, key=lambda s: lr[s][0])
    f3 = lr[bw][0] > 3.84 and lr[bw][1] > 0
    print(f"F3 (waist kept by the rule: likelihood ratio above 3.84 on its best site, a > 0): {'CONFIRMED' if f3 else 'REFUTED'}")
    if f3:
        changes.append(("waist", bw))
        spec = spec + [("waist", bw)]

    thK, specK = thB, base_spec
    if not changes:
        print("\n  the rule changes nothing: the cell model stays as in E17. F4, F5: not applicable.")
    else:
        st = np.append(thB, 0.0)[:7 + len(spec)].copy()
        for i, (n_, s_) in enumerate(spec):
            src = fits.get((n_, s_))
            if src is not None:
                st[7 + i] = src[0][7 + [x[0] for x in src[2]].index(n_)]
        thK, nK = fit(De, spec, st)
        specK = spec
        rK = read(thK, specK)
        print(f"\nTHE EVOLVED CELL MODEL: {', '.join(f'{n_} on {NAME[s_]}' for n_, s_ in specK)}")
        print(f"  g = {np.exp(thK[2]):.3f} per year ; smoking x {np.exp(thK[6]):.2f} on g ; coefficients " + ", ".join(f"{n_} {v:+.3f}" for (n_, _), v in zip(specK, thK[7:]))
              + f" ; log-likelihood {-nK:.2f} (base {-nB:.2f})")
        print(f"  observed/expected on 2005-2014: {rK['oe']:.3f} [{rK['lo']:.3f}, {rK['hi']:.3f}] ; base {rB['oe']:.3f}")
        print(f"F4 (ratio between 0.90 and 1.10, interval contains 1): {'CONFIRMED' if 0.90 <= rK['oe'] <= 1.10 and rK['lo'] <= 1 <= rK['hi'] else 'REFUTED'}")
        dlt = rK["ll"] - rB["ll"]
        bs = [dlt[rng.integers(0, len(dlt), len(dlt))].sum() for _ in range(N_BOOT)]
        lo, hi = np.percentile(bs, [2.5, 97.5])
        print(f"  log-likelihood on 2005-2014, evolved minus base: {dlt.sum():+.2f} [{lo:+.2f}, {hi:+.2f}] ; concordance {rK['c']:.4f} against {rB['c']:.4f}")
        print(f"F5 (the evolved model predicts later waves better): {'CONFIRMED' if lo > 0 else 'REFUTED'}")

    print("\nPART B — FACTORS MEASURED IN A PART OF THE PEOPLE (model numbers held fixed; a level and one coefficient fitted; all waves; not a back-test)")
    bar = float(chi2.isf(0.05 / 39, 1))
    print(f"  likelihood ratio of the coefficient on each site ; bar for 39 tests {bar:.1f} (uncorrected 3.84)")
    chem = add(load(d), d)
    fac = {}
    for label, key in CHEM:
        v = chem[key].reindex(df.index)
        fac[label] = np.log(v.where(v > 0)).to_numpy(float)
    ep = pd.read_sas(dnam / "dnmepi.sas7bdat").set_index("SEQN").reindex(df.index)
    for label, col, resid in (("Horvath age, residual on age", "HorvathAge", True), ("GrimAge2, residual on age", "GrimAge2Mort", True),
                              ("DunedinPoAm pace", "DunedinPoAm", False)):
        v = ep[col].to_numpy(float).copy()
        k = ~np.isnan(v)
        if resid and k.sum() > 10:
            v[k] = v[k] - np.polyval(np.polyfit(age[k], v[k], 1), age[k])
        fac[label] = v
    fh = pd.concat([pd.read_sas(d / f"MCQ{suf}.xpt", format="xport").set_index("SEQN")["MCQ265"] for suf in ("_C", "_D", "_E")]).reindex(df.index).to_numpy(float)
    G = np.where(np.isin(fh, [1, 2]) & (male == 1) & (age >= 40), (fh == 1).astype(float), np.nan)
    fac["prostate cancer in a male relative (men 40+)"] = G
    groups = {"F6": [lb for lb, k in CHEM if k != "lead"], "F7": ["Horvath age, residual on age", "GrimAge2, residual on age", "DunedinPoAm pace"],
              "F8": ["prostate cancer in a male relative (men 40+)"]}
    passed = {k: [] for k in groups}
    informative = {k: 0 for k in groups}
    for label, v in fac.items():
        k = ~np.isnan(v)
        deaths = int(D["e"][k].sum())
        binary = label.startswith("prostate")
        grp = next((g_ for g_, m_ in groups.items() if label in m_), None)
        if (binary and int((D["e"][k] * v[k]).sum()) < 10) or (not binary and deaths < 80):
            extra = f", {int((D['e'][k] * v[k]).sum())} with a family history" if binary else ""
            print(f"    {label.ljust(46)} {int(k.sum()):>6} adults, {deaths:>4} cancer deaths{extra} : UNINFORMATIVE")
            continue
        Dk = sub(D, k)
        Dk["Z_f"] = v[k] if binary else (v[k] - v[k].mean()) / v[k].std()
        out = one_factor(thK, specK, Dk, "f")
        hit = [s for s in SITES if out[s][1] > bar]
        if grp:
            informative[grp] += 1
            if (grp == "F8" and "r" in hit and out["r"][0] > 0) or (grp != "F8" and hit):
                passed[grp].append(label)
        print(f"    {label.ljust(46)} {int(k.sum()):>6} adults, {deaths:>4} cancer deaths : " + " ; ".join(
            f"{NAME[s]} a = {out[s][0]:+.3f}, {out[s][1]:.2f}" for s in SITES) + ("" if grp else "  (comparison, outside the 39)"))
    for key, text in (("F6", "at least one disruptor passes on some site"), ("F7", "at least one epigenetic measure passes on some site"),
                      ("F8", "heredity passes on initiation")):
        v = "UNINFORMATIVE" if informative[key] == 0 else "CONFIRMED" if passed[key] else "REFUTED"
        print(f"{key} ({text}): {v} {passed[key] if passed[key] else ''}")

    print("\n" + "=" * 78)
    cand = [x for v in passed.values() for x in v]
    if not changes and not cand:
        print("VERDICT: the cell model stays as in E17; the data do not say where these factors act")
    else:
        bits = []
        if changes:
            bits.append("the rule changes the cell model (" + ", ".join(f"{n_} on {NAME[s_]}" for n_, s_ in changes) + "); F4 and F5 say what it is worth")
        if cand:
            bits.append("candidates to replicate, not effects: " + ", ".join(cand))
        print("VERDICT: " + " ; ".join(bits))
    return 0


if __name__ == "__main__":
    sys.exit(main())
