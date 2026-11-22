#!/usr/bin/env python3
"""E23 Part A — body size and energy in the cell model (death from cancer, NHANES 1999-2014).

Pre-registration: protocol/PREREG-E23-size-energy-topology.md

The cell model of E17 (corrected run of E21) is held fixed. A level, country of birth and
ethnic group as recorded are fitted with and without each lead; the lead is one coefficient
on the rate of first alterations.

Usage:  ELENCHUS_ZERO_FIX=1 python3 -P sim/cell_size_energy.py --selftest
        ELENCHUS_ZERO_FIX=1 python3 -P sim/cell_size_energy.py POOL        (one run)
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
import cell_leads_model as cl  # noqa: E402
import cell_weight_prostate as cw  # noqa: E402
from cell_weight_prostate import BASE_A, sub  # noqa: E402
from mechanistic_model_v2 import RERUN  # noqa: E402

warnings.filterwarnings("ignore")
OUT = []
COVS = ["abroad"] + [f"e{c}" for c, _ in cl.GROUPS]
BAR = float(chi2.isf(0.05 / 4, 1))


def say(s=""):
    print(s, flush=True)
    OUT.append(s)


# ---------------------------------------------------------------- likelihood with a delayed entry
def negll_delay(th, D, spec, delay):
    """As cw.negll, for people still followed `delay` years after the examination (deaths before are left out)."""
    if not cw.valid(th, D, spec):
        return 1e12
    L = cw.lin(th, D, spec)
    h = np.maximum(cw.hazard(th, D["t1"], D, spec, L), 1e-300)
    gt = 1 - expit(th[4]) * np.exp(-(D["t1"] - D["t0"]) / np.exp(th[5]))
    c1 = cw.cumrate(th, D, spec, L=L)
    c0 = cw.cumrate(th, D, spec, t1=D["t0"] + delay, L=L) if delay > 0 else 0.0
    v = -float(np.sum(D["e"] * np.log(h * gt) - (c1 - c0)))
    return v if np.isfinite(v) else 1e12


def fit_free(D, spec, start, free, delay=0.0):
    start = np.array(start, float)

    def f(v):
        th = start.copy()
        th[free] = v
        return negll_delay(th, D, spec, delay)

    r = minimize(f, start[free], method="BFGS", options={"gtol": 1e-4, "maxiter": 200})
    r = minimize(f, r.x, method="Nelder-Mead", options={"maxfev": 150 * len(free), "xatol": 1e-5, "fatol": 1e-7})
    th = start.copy()
    th[free] = r.x
    return th, r.fun


def lead_adj(th, D, covs, name, delay=0.0, start_cov=None):
    """-> (coefficient of the lead, likelihood ratio, coefficients of level and covariates without the lead)."""
    D = dict(D)
    D["Z_one"] = np.ones_like(D["t1"])
    if delay > 0:
        D = sub(D, D["t1"] > D["t0"] + delay)
    k = len(th)
    sp0 = BASE_A + [("Z", "one", "r")] + [("Z", c, "r") for c in covs]
    s0 = np.concatenate([th, np.zeros(1 + len(covs)) if start_cov is None else start_cov])
    t0, n0 = fit_free(D, sp0, s0, list(range(k, k + 1 + len(covs))), delay)
    sp1 = sp0 + [("Z", name, "r")]
    t1, n1 = fit_free(D, sp1, np.append(t0, 0.0), list(range(k, k + 2 + len(covs))), delay)
    return float(t1[-1]), float(2 * (n0 - n1)), t0[k:]


def interval(a, lr):
    if lr < 1:
        return None
    se = abs(a) / np.sqrt(lr)
    return a - 1.96 * se, a + 1.96 * se


def line_lead(label, n, deaths, a, lr, power=False):
    iv = interval(a, lr)
    txt = "interval not given (likelihood ratio under 1)" if iv is None else f"[{iv[0]:+.3f}, {iv[1]:+.3f}]"
    extra = f" ; hazard ratio per 10 cm at 170 cm x {(180 / 170) ** a:.3f}" if power else f" (rate x {np.exp(a):.2f} per standard deviation)"
    say(f"    {label.ljust(64)} {n:>6} adults, {deaths:>4} cancer deaths : a = {a:+.3f} {txt}{extra} ; likelihood ratio {lr:.2f} : "
        f"{'passes' if lr > BAR else 'does not pass'}")
    return lr > BAR, a, iv


def verdict(tag, text, state):
    say(f"{tag} ({text}): {state}")


def judge(res):
    """res: {lead: (passes, a, interval)} -> the five registered verdict lines."""
    p, a, iv = res["height"]
    verdict("A1", "height passes the bar with a > 0", "CONFIRMED" if p and a > 0 else "REFUTED")
    verdict("A2", "the interval of the power overlaps 1 to 3", "UNINFORMATIVE" if iv is None else ("CONFIRMED" if iv[0] <= 3 and iv[1] >= 1 else "REFUTED"))
    p, a, _ = res["ldh"]
    verdict("A3", "lactate dehydrogenase passes with a > 0", "CONFIRMED" if p and a > 0 else "REFUTED")
    p, a, _ = res["pulse"]
    verdict("A4", "resting pulse passes with a > 0", "CONFIRMED" if p and a > 0 else "REFUTED")
    p, a, _ = res["kcal"]
    verdict("A5", "energy intake of one day does not pass", "CONFIRMED" if not p else "REFUTED")


def run_leads(th, D, L, labels):
    """the registered table: four leads, then the read-outs; returns the verdict material."""
    res = {}
    start_cov = None
    for key in ("height", "pulse", "ldh", "kcal"):
        k = ~np.isnan(L[key]) & ~np.isnan(np.column_stack([D[f"Z_{c}"] for c in COVS])).any(axis=1)
        Dk = sub(D, k)
        Dk["Z_f"] = L[key][k]
        a, lr, start_cov = lead_adj(th, Dk, COVS, "f", start_cov=start_cov)
        res[key] = line_lead(labels[key], int(k.sum()), int(Dk["e"].sum()), a, lr, power=(key == "height"))
    judge(res)
    say("  read-outs, no verdict:")
    for sex, lab in ((1.0, "men"), (0.0, "women")):
        k = ~np.isnan(L["height"]) & (D["male"] == sex) & ~np.isnan(np.column_stack([D[f"Z_{c}"] for c in COVS])).any(axis=1)
        Dk = sub(D, k)
        Dk["Z_f"] = L["height"][k]
        a, lr, _ = lead_adj(th, Dk, COVS, "f", start_cov=start_cov)
        line_lead(f"  height, {lab} only", int(k.sum()), int(Dk["e"].sum()), a, lr, power=True)
    for key in ("pulse", "ldh"):
        k = ~np.isnan(L[key]) & ~np.isnan(np.column_stack([D[f"Z_{c}"] for c in COVS])).any(axis=1)
        Dk = sub(D, k)
        Dk["Z_f"] = L[key][k]
        late = Dk["t1"] > Dk["t0"] + 5.0
        a, lr, _ = lead_adj(th, Dk, COVS, "f", delay=5.0, start_cov=start_cov)
        line_lead(f"  {labels[key]}, first five years left out", int(late.sum()), int(Dk["e"][late].sum()), a, lr)
    return res


# ---------------------------------------------------------------- data
def zs(v, by=None):
    v = np.asarray(v, float)
    out = np.full_like(v, np.nan)
    groups = [np.ones(len(v), bool)] if by is None else [by == g for g in np.unique(by)]
    for g in groups:
        out[g] = (v[g] - np.nanmean(v[g])) / np.nanstd(v[g])
    return out


def new_leads(d, index, male):
    from pooled_risk_factors import WAVES
    ht, pl, ld, kc = [], [], [], []
    for label, suf, _, _, bio, *_ in WAVES:
        ht.append(cw.rd(d, f"BMX{suf}", ["BMXHT"])["BMXHT"])
        pl.append(cw.rd(d, f"BPX{suf}", ["BPXPLS"])["BPXPLS"])
        b = pd.read_sas(d / f"{bio}.xpt", format="xport").set_index("SEQN")
        ld.append(next(b[c] for c in ("LBXSLDSI", "LBDSLDSI") if c in b.columns))
        if suf in ("", "_B"):
            kc.append(cw.rd(d, f"DRXTOT{suf}", ["DRXTKCAL"])["DRXTKCAL"])
        else:
            kc.append(cw.rd(d, f"DR1TOT{suf}", ["DR1TKCAL"])["DR1TKCAL"])

    def cat(xs, lo, hi):
        x = pd.concat(xs)
        x = x[~x.index.duplicated()].reindex(index).to_numpy(float)
        return np.where((x > lo) & (x < hi), x, np.nan)          # also removes the stored zero (about 5e-79)

    h = cat(ht, 120, 220)
    med = {s: float(np.nanmedian(h[male == s])) for s in (0.0, 1.0)}
    height = np.log(h / np.where(male == 1, med[1.0], med[0.0]))
    return {"height": height, "pulse": zs(cat(pl, 30, 200)), "ldh": zs(np.log(cat(ld, 20, 2000))), "kcal": zs(np.log(cat(kc, 200, 12000)), by=male)}, med


def base(d):
    """The E14-E18 sample and the fixed cell model, as in E20 Part B."""
    from mechanistic_model_v2 import years_smoked
    from mediators_and_ml import build
    from pooled_risk_factors import WAVES
    df = build(d)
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
    need = ["dose", "infl", "former", "cur", "lcot", "age", "male", "t", "dur", "met"]
    df = df[~df[need].isna().any(axis=1).to_numpy()].copy()
    early = df["wave"].isin(waves[:3]).to_numpy()
    male, age = df["male"].to_numpy(float), df["age"].to_numpy(float)
    smoker = (df["dur"] > 0).to_numpy()
    start = df["start"].to_numpy(float)
    known = smoker & ~np.isnan(start)
    ongoing = known & (df["cur"].to_numpy(float) == 1)
    D = {"male": male, "Z_dose": df["dose"].to_numpy(float), "Z_infl": df["infl"].to_numpy(float), "smk_on": np.where(known, start, np.inf),
         "smk_off": np.where(known & ~ongoing, start + 10 * df["dur"].to_numpy(float), np.inf),
         "t0": age, "t1": age + df["t"].to_numpy(float) / 12, "e": df["cancer"].to_numpy(float)}
    De, Dl = sub(D, early), sub(D, ~early)
    D17 = {"male": De["male"], "dose": De["Z_dose"], "infl": De["Z_infl"], "s0": De["smk_on"], "s1": De["smk_off"], "t0": De["t0"], "t1": De["t1"], "e": De["e"]}
    th0, _ = c17.fit(D17, [], c17.starts_for(c17.START, []))
    t17, _ = c17.fit(D17, [9], c17.starts_for(th0, [9]))
    th = np.array([t17[0], t17[1], t17[2], t17[3], t17[6], t17[7], t17[9], t17[4], t17[5]])
    oe = Dl["e"].sum() / cw.cumrate(th, Dl, BASE_A).sum()
    return df, D, th, oe


# ---------------------------------------------------------------- self-test
def selftest() -> int:
    rng = np.random.default_rng(23)
    n = 14000
    smk = rng.random(n) < 0.45
    t0 = rng.uniform(30, 80, n)
    s0 = np.where(smk, np.minimum(rng.uniform(14, 25, n), t0 - 1), np.inf)
    male = (rng.random(n) < 0.5).astype(float)
    hcm = np.where(male == 1, 176, 162) + rng.normal(0, 7, n)
    height = np.log(hcm / np.where(male == 1, np.median(hcm[male == 1]), np.median(hcm[male == 0])))
    D = {"male": male, "Z_dose": np.abs(rng.normal(0.7, 0.4, n)), "Z_infl": rng.normal(0, 1, n), "smk_on": s0, "smk_off": np.full(n, np.inf), "t0": t0}
    grp = rng.integers(0, 5, n)
    D["Z_abroad"] = (rng.random(n) < 0.25).astype(float)
    for j, (c, _) in enumerate(cl.GROUPS):
        D[f"Z_e{c}"] = (grp == j + 1).astype(float)
    D["Z_h"] = height
    th = np.array([0.4, 0.9, np.log(0.12), np.log(1e-6), 0.0, np.log(3.0), 0.35, 0.5, 0.3])
    spec = BASE_A + [("Z", "abroad", "r")] + [("Z", f"e{c}", "r") for c, _ in cl.GROUPS] + [("Z", "h", "r")]
    tt = np.concatenate([th, [-0.3, 0.2, -0.1, 0.3, 0.0], [2.0]])           # planted power of height: 2
    tc = t0 + rng.choice([16.0, 18.0, 20.0], n)
    u = -np.log(rng.random(n))
    t1, e, prev, cum, alive = tc.copy(), np.zeros(n), t0.copy(), np.zeros(n), np.ones(n, bool)
    for k in range(1, 121):
        nxt = t0 + (tc - t0) * k / 120
        new = cw.cumrate(tt, D, spec, nxt)
        hit = alive & (new >= u)
        t1[hit] = prev[hit] + (nxt[hit] - prev[hit]) * (u[hit] - cum[hit]) / (new[hit] - cum[hit])
        e[hit] = 1
        alive &= ~hit
        cum, prev = new, nxt
    D["t1"], D["e"] = t1, e
    del D["Z_h"]
    # the delayed likelihood with no delay is the engine's likelihood
    D1 = dict(D)
    D1["Z_one"] = np.ones(n)
    sp0 = BASE_A + [("Z", "one", "r")]
    same = abs(negll_delay(np.append(th, 0.1), D1, sp0, 0.0) - cw.negll(np.append(th, 0.1), D1, sp0)) < 1e-6
    L = {"height": height, "pulse": zs(rng.normal(70, 10, n)), "ldh": zs(rng.normal(5, 0.2, n)), "kcal": zs(rng.normal(7.6, 0.4, n), by=male)}
    labels = {"height": "height, power on the rate (ln of height over the sex median)", "pulse": "null factor one", "ldh": "null factor two", "kcal": "null factor three"}
    say("SELFTEST (simulated; planted power of height 2; three null factors)")
    res = run_leads(th, D, L, labels)
    ok = [same, res["height"][0], abs(res["height"][1] - 2.0) < 0.9, res["height"][2][0] <= 2.0 <= res["height"][2][1]]
    ok += [not res[k][0] for k in ("pulse", "ldh", "kcal")]
    ok += [interval(1.0, 0.5) is None, abs(interval(2.0, 4.0)[0] - 0.04) < 1e-9, abs(zs(np.array([1.0, 2.0, 3.0])).std() - 1) < 1e-9]
    print("SELFTEST", "PASS" if all(ok) else "FAIL", ok)
    return 0 if all(ok) else 1


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    if not RERUN:
        print("run with ELENCHUS_ZERO_FIX=1 (the corrected sample of E21 is the reference)")
        return 2
    d = Path(sys.argv[1])
    say("E23 PART A — BODY SIZE AND ENERGY IN THE CELL MODEL (death from cancer; NHANES 1999-2014; unweighted; corrected sample of E21)")
    df, D, th, oe = base(d)
    k2 = f"{np.exp(th[2]):.3f}" == "0.088" and f"{oe:.3f}" == "0.937"
    say(f"  {len(df)} adults, {int(D['e'].sum())} cancer deaths")
    say(f"[{'PASS' if k2 else 'FAIL'}] K2 the base model reproduces the corrected run of E21: g {np.exp(th[2]):.3f} (0.088), observed/expected on 2005-2014 {oe:.3f} (0.937)")
    if not k2:
        say("PART A: UNINFORMATIVE")
    else:
        old = cl.leads(d, df.index, D["t0"], D["male"])
        D["Z_abroad"] = old["abroad"]
        for c, _ in cl.GROUPS:
            D[f"Z_e{c}"] = np.where(np.isnan(old["eth"]), np.nan, (old["eth"] == c).astype(float))
        L, med = new_leads(d, df.index, D["male"])
        say(f"  median height: men {med[1.0]:.1f} cm, women {med[0.0]:.1f} cm ; bar for four leads: likelihood ratio {BAR:.2f}")
        say("  a level, country of birth and ethnic group as recorded are in both models ; the lead is one coefficient on the rate of first alterations")
        labels = {"height": "height, power on the rate (ln of height over the sex median)", "pulse": "resting pulse (per standard deviation)",
                  "ldh": "lactate dehydrogenase (log, per standard deviation)", "kcal": "energy intake of the recalled day (log, per SD within sex)"}
        run_leads(th, D, L, labels)
    (Path(__file__).resolve().parent.parent / "results" / "cell_size_energy_log.txt").write_text("\n".join(OUT) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
