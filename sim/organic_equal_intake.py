#!/usr/bin/env python3
"""E36 — organic buying and urinary pesticide metabolites at equal intake of a fruit-and-vegetable PROXY.

Pre-registration: protocol/PREREG-E36-organic-equal-intake.md

E3 (sim/pesticides_organic.py) found that adults who bought organic food carry no less DMTP than the others at similar income.
Question (oral remark 9c of the physician co-author): do organic buyers eat more fruit and vegetables, does that intake go
with more pesticide metabolite, and at equal intake do buyers carry less? The held dietary files (DR1TOT) give nutrients, not
food groups: the intake is a PROXY built from dietary fibre, vitamin C and potassium of the day-1 recall.

The people, the organic answer, the four pesticide measures, the creatinine, the strata (cycle x sex x age band x income
class) and the sampling units are built by the code of E3 itself, imported here.

Usage:  python3 -P sim/organic_equal_intake.py --selftest
        python3 -P sim/organic_equal_intake.py POOL        (one run; POOL holds the NHANES public files)
"""
from __future__ import annotations

import sys
import warnings
from pathlib import Path

import numpy as np
from scipy.stats import binom

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "cellmodel"))
from exposure_work_income import strat_auc  # noqa: E402   (the stratified AUC of E2 and E3)

warnings.filterwarnings("ignore")
OUT = []
LOG = "organic_equal_intake_log.txt"
SEED, N_BOOT, N_NULL, B_NULL = 36, 1000, 200, 200
N_WORLDS, B_WORLD = 200, 300
NULL_RATE, GATE_POWER = 0.05, 0.80
# what E3 printed (results/pesticides_organic_log.txt): adults who answered yes or no ; yes ; no ; DMTP buyers ; non-buyers ; AUC ; medians
E3 = {"n_org": 8797, "yes": 3105, "no": 5692, "buyers": 398, "nonbuyers": 836, "auc": "0.556", "med_b": "0.0255", "med_n": "0.0171"}
# sizes and spread given to the simulated people ; the real run must not be worse (K2), so that the power applies
SIM = {"n_all": 8050, "n": 1234, "buyers": 398, "nonbuyers": 836, "sd": 1.50, "below": 0.27}
S_R = 1.76                                                  # spread of the simulated latent measure ; gives a within-strata spread of about SIM["sd"]
# the binding world of the power gates (declared, not measured): buyers eat 0.3 standard deviation more ; one standard deviation of
# true intake goes with +0.3 in the logarithm of the measure ; buyers carry 35 % less at equal true intake ; proxy-to-truth correlation 0.7
GATE = {"a": 0.3, "c": 0.3, "lower": 0.35, "rho": 0.7}
NUT = [("dietary fibre", "DR1TFIBE", "g"), ("vitamin C", "DR1TVC", "mg"), ("potassium", "DR1TPOTA", "mg")]
# (key, printed name, variable, comment-code variable, files) — the four measures of E3 ; DMTP is its main one
MEAS = [("dmtp", "DMTP, organophosphates", "URXOP3", "URDOP3LC", ["OPD_E"]),
        ("tcpy", "TCPy, chlorpyrifos", "URXTCC", "URDTCCLC", ["UPHOPM_E", "UPHOPM_F"]),
        ("pba", "3-PBA, pyrethroids", "URXOPM", "URDOPMLC", ["UPHOPM_E", "UPHOPM_F"]),
        ("d24", "2,4-D, herbicide", "URX24D", "URD24DLC", ["UPHOPM_E", "UPHOPM_F"])]
MAIN = "dmtp"
SIM_OTHER = {"tcpy": (2606, 0.86), "pba": (2538, 0.29), "d24": (2611, 0.44)}      # people and share below detection given to the simulated read-outs
PROXY = "fruit-and-vegetable proxy"
CONF, REF, UNINF = "CONFIRMED", "REFUTED", "UNINFORMATIVE"
# columns of the matrix of one measure, and the models fitted on it (all with one level per stratum)
Y_RATIO, Y_RAW, DET, BUY, PRX, LNCR = range(6)
SPECS = [(Y_RATIO, [BUY]), (Y_RATIO, [BUY, PRX]), (Y_RAW, [BUY, LNCR]), (Y_RAW, [BUY, PRX, LNCR]), (DET, [BUY, LNCR]), (DET, [BUY, PRX, LNCR])]
POS = {"b0_r": 0, "b1_r": 1, "c_r": 2, "b0_c": 3, "b1_c": 5, "c_c": 6, "bd0": 8, "bd1": 10}


def say(s=""):
    print(s, flush=True)
    OUT.append(s)


# ---------------------------------------------------------------- regression within strata, resampling of the sampling units
def codes(a):
    return np.unique(a, return_inverse=True)[1]


def demean(A, g, ng):
    """every column minus its mean within the stratum: one level per stratum (cycle x sex x age band x income class)."""
    cnt = np.bincount(g, minlength=ng).astype(float)
    cnt[cnt == 0] = 1.0
    out = np.empty_like(A, dtype=float)
    for j in range(A.shape[1]):
        out[:, j] = A[:, j] - (np.bincount(g, weights=A[:, j], minlength=ng) / cnt)[g]
    return out


def coefs(A, g, ng, specs):
    """-> the coefficients of every model of `specs` (outcome column, covariate columns), one after the other."""
    R = demean(A, g, ng)
    out = []
    for y, xs in specs:
        out.extend(np.linalg.lstsq(R[:, xs], R[:, y], rcond=None)[0])
    return np.array(out)


def resample(A, g, ng, unit, specs, rng, B):
    """sampling units (cycle x stratum x PSU, as E3) drawn with replacement, B times. -> (point estimates, B x k matrix)"""
    us = np.unique(unit)
    idx = [np.flatnonzero(unit == u) for u in us]
    point = coefs(A, g, ng, specs)
    M = np.empty((B, len(point)))
    for i in range(B):
        s = np.concatenate([idx[j] for j in rng.integers(0, len(us), len(us))])
        M[i] = coefs(A[s], g[s], ng, specs)
    return point, M


def stat(point, col):
    """-> (estimate, 2.5th percentile, 97.5th percentile, standard deviation over the resamples)"""
    return float(point), float(np.percentile(col, 2.5)), float(np.percentile(col, 97.5)), float(np.std(col))


def build_proxy(nut):
    """the registered proxy: mean of the standardised logarithms of (1 + fibre, vitamin C, potassium), then standardised."""
    Z = np.log1p(nut)
    Z = (Z - Z.mean(0)) / Z.std(0)
    m = Z.mean(1)
    return (m - m.mean()) / m.std(), Z


def matrix(S, key, proxy):
    """-> (matrix of the people with the measure, strata, sampling units, rows) ; columns Y_RATIO ... LNCR"""
    m = S["measures"][key]
    rows = np.flatnonzero(~np.isnan(m["raw"]) & ~np.isnan(m["cr"]))
    raw, cr = m["raw"][rows], m["cr"][rows]
    A = np.column_stack([np.log(raw / cr), np.log(raw), (~m["below"][rows]).astype(float), S["buyer"][rows].astype(float), proxy[rows], np.log(cr)])
    return A, S["g"][rows], S["unit"][rows], rows


def contrast(A, g, unit, rng, B):
    """-> {name: (estimate, low, high, spread)} for one measure: organic coefficient without (b0) and with (b1) the proxy, their difference d,
    the proxy coefficient c ; `_r` the measure divided by creatinine (as E3), `_c` creatinine as a covariate ; bd: detected yes/no."""
    ng = int(g.max()) + 1
    point, M = resample(A, g, ng, unit, SPECS, rng, B)
    R = {k: stat(point[j], M[:, j]) for k, j in POS.items()}
    R["d_r"] = stat(point[POS["b1_r"]] - point[POS["b0_r"]], M[:, POS["b1_r"]] - M[:, POS["b0_r"]])
    R["d_c"] = stat(point[POS["b1_c"]] - point[POS["b0_c"]], M[:, POS["b1_c"]] - M[:, POS["b0_c"]])
    return R


def one_coef(y, X, g, unit, rng, B):
    """coefficient of the first column of X (the organic answer) with other covariates, within strata. -> stat"""
    A = np.column_stack([y, X])
    spec = [(0, list(range(1, A.shape[1])))]
    point, M = resample(A, g, int(g.max()) + 1, unit, spec, rng, B)
    return stat(point[0], M[:, 0])


# ---------------------------------------------------------------- the registered rules
def rule_a1(r):
    """buyers have a higher proxy: coefficient above 0 with the lower bound above 0."""
    return CONF if (r[0] > 0 and r[1] > 0) else REF


def two_forms(ok_r, ok_c):
    """the measure divided by creatinine (as E3) and creatinine as a covariate must agree ; otherwise no reading."""
    return CONF if (ok_r and ok_c) else (REF if (not ok_r and not ok_c) else UNINF)


def rule_a2(R):
    """the proxy goes with a higher measure: lower bound of its coefficient above 0, in both forms."""
    return two_forms(R["c_r"][1] > 0, R["c_c"][1] > 0)


def rule_a3(R):
    """at equal proxy the organic coefficient is lower than without the proxy (d < 0) and negative with an upper bound below 0, in both forms."""
    return two_forms(R["d_r"][0] < 0 and R["b1_r"][2] < 0, R["d_c"][0] < 0 and R["b1_c"][2] < 0)


def null_limit(n_loops):
    """largest count of loops compatible with a rate of 5 % (99th percentile of the binomial count)."""
    return int(binom.ppf(0.99, n_loops, NULL_RATE))


def permute_within(col, g, rng):
    """the values of `col` shuffled among the people of the same stratum (the count of buyers per stratum does not change)."""
    out = col.copy()
    for s in np.unique(g):
        j = np.flatnonzero(g == s)
        out[j] = col[rng.permutation(j)]
    return out


def null_loops(A, g, unit, rng, n_loops, B):
    """the organic answer permuted within strata ; the A3 rule replayed. -> number of loops with A3 CONFIRMED"""
    hits = 0
    for _ in range(n_loops):
        Q = A.copy()
        Q[:, BUY] = permute_within(A[:, BUY], g, rng)
        hits += rule_a3(contrast(Q, g, unit, rng, B)) == CONF
    return hits


# ---------------------------------------------------------------- safeguards
def line_k1(got, same_ratio):
    ok = all(got[k] == E3[k] for k in E3) and same_ratio
    say(f"[{'PASS' if ok else 'FAIL'}] K1 the people and the main number of E3 are found again: answered the organic question {got['n_org']} ({E3['n_org']}), "
        f"yes {got['yes']} ({E3['yes']}), no {got['no']} ({E3['no']}) ; DMTP buyers {got['buyers']} ({E3['buyers']}) against non-buyers {got['nonbuyers']} "
        f"({E3['nonbuyers']}) ; medians {got['med_b']} against {got['med_n']} ({E3['med_b']} against {E3['med_n']}) ; AUC {got['auc']} ({E3['auc']}) ; "
        f"measure over creatinine rebuilt here {'equal to' if same_ratio else 'DIFFERENT FROM'} the column of E3")
    return bool(ok)


def line_k2(recall, n, nb, nn, sd, below):
    ok = recall >= 0.95 and n >= 0.9 * SIM["n"] and nb >= 0.9 * SIM["buyers"] and nn >= 0.9 * SIM["nonbuyers"] and sd <= 1.05 * SIM["sd"] and below <= SIM["below"] + 0.05
    say(f"[{'PASS' if ok else 'FAIL'}] K2 the power of the simulated worlds applies: reliable day-1 recall for {100 * recall:.1f} % of the adults of the organic "
        f"contrast (at least 95 %) ; DMTP people {n}, buyers {nb}, non-buyers {nn} (at least 90 % of {SIM['n']}, {SIM['buyers']}, {SIM['nonbuyers']}) ; "
        f"spread of ln(DMTP over creatinine) within strata {sd:.3f} (at most {1.05 * SIM['sd']:.3f}) ; below the detection limit {100 * below:.1f} % "
        f"(at most {100 * (SIM['below'] + 0.05):.0f} %)")
    return bool(ok)


def line_k3(hits, n_loops):
    lim = null_limit(n_loops)
    ok = hits <= lim
    say(f"[{'PASS' if ok else 'FAIL'}] K3 null loops (organic answer permuted within strata, {n_loops} loops, DMTP): the rule of A3 says {CONF} in {hits} loops, "
        f"limit {lim} (a rate of 5 %)")
    return bool(ok)


def line_k4(Z):
    r = np.corrcoef(Z.T)
    low = float(min(r[0, 1], r[0, 2], r[1, 2]))
    ok = low >= 0.20
    say(f"[{'PASS' if ok else 'FAIL'}] K4 the three parts of the {PROXY} move together: correlations fibre-vitamin C {r[0, 1]:.2f}, fibre-potassium {r[0, 2]:.2f}, "
        f"vitamin C-potassium {r[1, 2]:.2f} (each at least 0.20 ; a weak check: it does not show that the proxy measures fruit and vegetables)")
    return bool(ok)


# ---------------------------------------------------------------- printed lines
def pc(b):
    return 100 * (np.exp(b) - 1)


def f3(r):
    return f"{r[0]:+.3f} [{r[1]:+.3f}, {r[2]:+.3f}]"


def lines_counts(S):
    n = len(S["buyer"])
    say(f"  adults aged 20 or more with a yes/no answer on organic buying, a known income and a reliable day-1 dietary recall: {n} "
        f"(buyers {int(S['buyer'].sum())}, non-buyers {int((~S['buyer']).sum())}) ; strata {len(np.unique(S['g']))} ; sampling units {len(np.unique(S['unit']))}")
    for key, name, *_ in MEAS:
        if key not in S["measures"]:
            continue
        m = S["measures"][key]
        k = ~np.isnan(m["raw"]) & ~np.isnan(m["cr"])
        say(f"    {name}: {int(k.sum())} people with the measure and creatinine (buyers {int((k & S['buyer']).sum())}, non-buyers {int((k & ~S['buyer']).sum())}) ; "
            f"below the detection limit {int((k & m['below']).sum())} ({100 * (k & m['below']).sum() / max(k.sum(), 1):.1f} %) ; sampling units {len(np.unique(S['unit'][k]))}")


def lines_a1(S, proxy, r):
    say(f"  A1 — do organic buyers have a higher {PROXY}? (all the adults above ; within strata of cycle, sex, age band and income class)")
    b = S["buyer"]
    for j, (name, _, u) in enumerate(NUT):
        say(f"    {name}, day-1 recall: median {np.median(S['nut'][b, j]):.4g} {u} per day in buyers against {np.median(S['nut'][~b, j]):.4g} {u} per day in non-buyers "
            f"(not adjusted)")
    say(f"    {PROXY}, buyers minus non-buyers at similar income: {f3(r)} standard deviation of the proxy")


def lines_measure(name, R, show_a2, show_a3):
    """the lines of one measure ; a step whose power gate failed is not printed."""
    if show_a2:
        say(f"    {name} — the {PROXY} and the measure (per standard deviation of the proxy, organic answer in the model):")
        say(f"      measure over creatinine (as E3): {f3(R['c_r'])} in logarithm, that is {pc(R['c_r'][0]):+.0f} % ; creatinine as a covariate: {f3(R['c_c'])}, "
            f"that is {pc(R['c_c'][0]):+.0f} %")
    if show_a3:
        say(f"    {name} — organic buyers against non-buyers (logarithm of the measure ; negative = buyers lower):")
        for tag, lab in (("r", "measure over creatinine (as E3)"), ("c", "creatinine as a covariate      ")):
            say(f"      {lab}: without the proxy {f3(R['b0_' + tag])} ({pc(R['b0_' + tag][0]):+.0f} %) ; at equal proxy {f3(R['b1_' + tag])} "
                f"({pc(R['b1_' + tag][0]):+.0f} %) ; change {f3(R['d_' + tag])}")
        say(f"      detected yes/no (creatinine as a covariate), in points of percentage: without the proxy {100 * R['bd0'][0]:+.1f} "
            f"[{100 * R['bd0'][1]:+.1f}, {100 * R['bd0'][2]:+.1f}] ; at equal proxy {100 * R['bd1'][0]:+.1f} [{100 * R['bd1'][1]:+.1f}, {100 * R['bd1'][2]:+.1f}]")


def lines_sensitivity(S, proxy, Z, rng, B):
    """read-outs without verdict on DMTP over creatinine: other ways of holding the intake equal."""
    A, g, unit, rows = matrix(S, MAIN, proxy)
    y, buy = A[:, Y_RATIO], A[:, BUY]
    out = {}
    q = np.digitize(proxy[rows], np.quantile(proxy[rows], [0.2, 0.4, 0.6, 0.8]))
    sets = [("the three parts entered one by one", Z[rows]), ("the proxy and the logarithm of energy (kcal)", np.column_stack([proxy[rows], np.log(S["kcal"][rows])])),
            ("five classes of the proxy", np.column_stack([(q == k).astype(float) for k in range(1, 5)]))]
    say(f"  read-outs, no verdict — DMTP over creatinine, organic coefficient with other ways of holding the {PROXY} equal:")
    for name, X in sets:
        out[name] = one_coef(y, np.column_stack([buy, X]), g, unit, rng, B)
        say(f"    {name}: {f3(out[name])} ({pc(out[name][0]):+.0f} %)")
    t = (proxy[rows] > np.median(proxy[rows])).astype(int)
    st = g * 2 + t
    b = buy > 0.5
    x = strat_auc(np.exp(y), b, ~b, st)
    kept = sum(int(((st == s) & b).sum() + ((st == s) & ~b).sum()) for s in np.unique(st) if ((st == s) & b).sum() >= 10 and ((st == s) & ~b).sum() >= 10)
    say(f"    the form of E3 (stratified AUC ; 0.5 = no difference) within strata and halves of the proxy: AUC {x:.3f} ; {kept} of {len(y)} people are in strata "
        f"with at least 10 buyers and 10 non-buyers")
    out["auc"] = x
    return out


def verdicts(v):
    """the three registered verdict lines ; v: {step: CONFIRMED / REFUTED / UNINFORMATIVE}, a failed power gate gives UNINFORMATIVE."""
    text = {"A1": f"organic buyers have a higher {PROXY} at similar income",
            "A2": f"a higher {PROXY} goes with more DMTP in urine",
            "A3": f"at equal {PROXY} the organic coefficient on DMTP moves lower and is negative with an interval excluding zero"}
    for k in ("A1", "A2", "A3"):
        say(f"{k} ({text[k]}): {v[k][0]}" + (f" ({v[k][1]})" if v[k][1] else ""))
    a = {k: v[k][0] for k in v}
    if a["A3"] == CONF:
        r = f"at equal {PROXY}, organic buyers carry less DMTP: remark 9c is supported in this sample, with a proxy"
    elif a["A3"] == UNINF:
        r = f"no reading of the organic coefficient at equal {PROXY}"
    elif a["A1"] == CONF and a["A2"] == CONF:
        r = f"buyers have a higher {PROXY} and the proxy goes with more DMTP, but holding the proxy equal does not bring out lower DMTP in buyers"
    else:
        r = f"holding the {PROXY} equal does not bring out lower DMTP in buyers ; the chain of remark 9c is not seen (A1 {a['A1']}, A2 {a['A2']})"
    say(f"READING: {r}")
    return a


# ---------------------------------------------------------------- simulated people (self-test, and the power gates of the real run)
def world(rng, a, c, eff, rho, cr_shift=0.0, expo=1.0, coherent=True, main_only=False, s_r=None):
    """simulated adults of the real sizes. a: buyers' extra true intake (sd) ; c: ln measure per sd of true intake ; eff: organic coefficient on the
    ln measure at equal true intake ; rho: correlation proxy-truth ; cr_shift: buyers' extra ln creatinine ; expo: how the raw measure follows creatinine."""
    n = SIM["n_all"]
    cyc = (np.arange(n) >= n // 2).astype(int)
    sex, band = rng.integers(0, 2, n), rng.integers(0, 4, n)
    inc = rng.choice(3, n, p=[0.31, 0.38, 0.31])
    g = codes(cyc * 24 + sex * 12 + band * 3 + inc)
    unit = cyc * 32 + rng.integers(0, 32, n)
    u = rng.normal(0, 1, (3, 64))
    buyer = rng.random(n) < np.clip(np.array([0.25, 0.34, 0.48])[inc] + 0.05 * u[0][unit], 0.02, 0.98)
    f = a * buyer + 0.15 * (inc - 1) + 0.15 * u[1][unit] + rng.normal(0, 1, n)
    f = (f - f.mean()) / f.std()
    if not coherent:
        X = rng.normal(0, 1, (n, 3))
    elif rho >= 0.999:
        X = np.column_stack([f + 0.01 * rng.normal(0, 1, n) for _ in range(3)])
    else:
        rh = rho / np.sqrt(0.75)                               # the mean of three parts sharing half their variance correlates sqrt(0.75) with the shared part
        h = rh * f + np.sqrt(1 - rh ** 2) * rng.normal(0, 1, n)
        X = np.sqrt(0.5) * h[:, None] + np.sqrt(0.5) * rng.normal(0, 1, (n, 3))
    nut = np.expm1(np.maximum(np.array([2.7, 4.0, 7.8]) + np.array([0.58, 1.21, 0.51]) * X, 0.05))
    kcal = np.exp(7.5 + 0.25 * X.mean(1) + 0.35 * rng.normal(0, 1, n))
    lncr = 4.6 + 0.3 * sex - 0.08 * band + cr_shift * buyer + rng.normal(0, 0.7, n)
    S = {"g": g, "unit": unit, "buyer": buyer, "nut": nut, "kcal": kcal, "measures": {}, "truth": f}
    plan = [(MAIN, SIM["n"], SIM["below"], c, eff, np.flatnonzero(cyc == 0))]
    if not main_only:
        plan += [(k, SIM_OTHER[k][0], SIM_OTHER[k][1], c / 2, 0.0, np.arange(n)) for k in SIM_OTHER]
    for key, m, below, cc, ee, pool in plan:
        L = 0.2 * sex + 0.1 * band + 0.1 * inc + cc * f + ee * buyer + 0.15 * u[2][unit] + rng.normal(0, S_R if s_r is None else s_r, n)
        who = rng.choice(pool, m, replace=False)
        raw = np.exp(L + expo * (lncr - 4.6))
        lod = np.quantile(raw[who], below)
        obs = np.full(n, np.nan)
        obs[who] = np.where(raw[who] < lod, lod / np.sqrt(2), raw[who])
        cr = np.full(n, np.nan)
        cr[who] = np.exp(lncr[who])
        S["measures"][key] = {"raw": obs, "cr": cr, "below": np.nan_to_num(raw < lod).astype(bool) & ~np.isnan(obs)}
    return S


def gate_world(rng, lower=None, rho=None, B=B_WORLD, a1=True):
    """one simulated world of the gate family -> (A1, A2, A3) labels and the within-strata spread."""
    lower = GATE["lower"] if lower is None else lower
    rho = GATE["rho"] if rho is None else rho
    S = world(rng, GATE["a"], GATE["c"], float(np.log(1 - lower)), rho, main_only=True)
    proxy, _ = build_proxy(S["nut"])
    v1 = rule_a1(one_coef(proxy, S["buyer"].astype(float)[:, None], S["g"], S["unit"], rng, B)) if a1 else None
    A, g, unit, _ = matrix(S, MAIN, proxy)
    R = contrast(A, g, unit, rng, B)
    sd = float(demean(A[:, [Y_RATIO]], g, int(g.max()) + 1).std())
    return v1, rule_a2(R), rule_a3(R), sd, R["b1_r"][0]


def gates(rng, n_worlds=N_WORLDS):
    """the three power gates, on simulated people only. Printed in the self-test and again, with the same seed, at the head of the real run."""
    res = [gate_world(rng) for _ in range(n_worlds)]
    share = {"A1": float(np.mean([r[0] == CONF for r in res])), "A2": float(np.mean([r[1] == CONF for r in res])), "A3": float(np.mean([r[2] == CONF for r in res]))}
    say(f"  power gates, {n_worlds} simulated worlds of the real sizes ({SIM['n_all']} adults ; DMTP {SIM['n']} people, {100 * SIM['below']:.0f} % below detection, "
        f"32 sampling units) ; declared world: buyers eat {GATE['a']} standard deviation more, one standard deviation of true intake goes with "
        f"{GATE['c']:+.1f} in the logarithm of DMTP, buyers carry {100 * GATE['lower']:.0f} % less at equal true intake, the proxy correlates {GATE['rho']} with true intake ; "
        f"mean organic coefficient at equal proxy {np.mean([r[4] for r in res]):+.3f} ; within-strata spread {np.mean([r[3] for r in res]):.3f}")
    return gate_lines(share), share, float(np.mean([r[3] for r in res]))


def gate_lines(share):
    """the three gate lines ; a share under 0.80 fails its gate. -> {step: passed}"""
    ok = {}
    for k, what in (("A1", "buyers' higher proxy"), ("A2", "the proxy going with more DMTP"), ("A3", "the lower organic coefficient at equal proxy")):
        ok[k] = bool(share[k] >= GATE_POWER)
        say(f"[{'PASS' if ok[k] else 'FAIL'}] G{k[1]} power gate of {k} ({what}): {CONF} in {share[k]:.2f} of the simulated worlds (at least {GATE_POWER:.2f} needed)")
    return ok


# ---------------------------------------------------------------- the whole analysis (real data and self-test)
def analyse(S, rng, B, n_null, b_null, gate_ok, k1=True, recall=1.0):
    """everything after the people are loaded. -> dict (verdicts under "v", None if a safeguard failed)."""
    lines_counts(S)
    res = {"v": None, "k": {"K1": k1}}
    if not k1:
        say("E36: UNINFORMATIVE (K1 failed)")
        return res
    proxy, Z = build_proxy(S["nut"])
    A, g, unit, rows = matrix(S, MAIN, proxy)
    sd = float(demean(A[:, [Y_RATIO]], g, int(g.max()) + 1).std())
    res["sd"] = sd
    res["k"]["K2"] = line_k2(recall, len(rows), int(A[:, BUY].sum()), int((1 - A[:, BUY]).sum()), sd, float(1 - A[:, DET].mean()))
    res["k"]["K4"] = line_k4(Z)
    if not (res["k"]["K2"] and res["k"]["K4"]):
        say(f"E36: UNINFORMATIVE ({', '.join(k for k, ok in res['k'].items() if not ok)} failed)")
        return res
    res["k"]["K3"] = line_k3(null_loops(A, g, unit, rng, n_null, b_null), n_null)
    if not res["k"]["K3"]:
        say("E36: UNINFORMATIVE (K3 failed)")
        return res
    v = {}
    gate_note = "power gate failed ; the real result is not read"
    say("")
    say(f"PREDICTIONS ({B} resamples of the sampling units ; 2.5th and 97.5th percentiles)")
    if gate_ok["A1"]:
        r1 = res["a1"] = one_coef(proxy, S["buyer"].astype(float)[:, None], S["g"], S["unit"], rng, B)
        lines_a1(S, proxy, r1)
        v["A1"] = (rule_a1(r1), "")
    else:
        v["A1"] = (UNINF, gate_note)
    say(f"  A2 and A3 — DMTP, the main measure of E3 ({len(rows)} people)")
    if gate_ok["A2"] or gate_ok["A3"]:
        R = res["R"] = contrast(A, g, unit, rng, B)
        lines_measure("DMTP", R, gate_ok["A2"], gate_ok["A3"])
    v["A2"] = (rule_a2(R), "" if rule_a2(R) != UNINF else "the two ways of handling creatinine disagree") if gate_ok["A2"] else (UNINF, gate_note)
    v["A3"] = (rule_a3(R), "" if rule_a3(R) != UNINF else "the two ways of handling creatinine disagree") if gate_ok["A3"] else (UNINF, gate_note)
    if all(gate_ok.values()):
        res["sens"] = lines_sensitivity(S, proxy, Z, rng, B)
        say("  read-outs, no verdict — the three other pesticide measures of E3:")
        res["other"] = {}
        for key, name, *_ in MEAS[1:]:
            if key in S["measures"]:
                Ao, go, uo, _ = matrix(S, key, proxy)
                res["other"][key] = contrast(Ao, go, uo, rng, B)
                lines_measure(name, res["other"][key], True, True)
    say("")
    res["v"] = verdicts(v)
    return res


# ---------------------------------------------------------------- real data: the code of E3 builds the people
def load(d):
    """-> (S, what K1 needs, share of the adults of the organic contrast with a reliable day-1 recall)"""
    import pandas as pd
    from exposure_work_income import load as load_e2
    from pesticides_organic import add as add_e3

    def rd(name):
        return pd.read_sas(d / name, format="xport").set_index("SEQN")

    df = add_e3(load_e2(d), d)
    df = df[df["RIDAGEYR"] >= 20].copy()                       # from here to `non`, the lines of sim/pesticides_organic.py
    age = df["RIDAGEYR"].to_numpy()
    band = np.digitize(age, [35, 50, 65])
    pir = df["INDFMPIR"].to_numpy()
    inc = np.where(np.isnan(pir), -1, np.digitize(pir, [1.3, 3.5]))
    strata = np.array([f"{c}{int(s)}{b}" for c, s, b in zip(df["cycle"], df["RIAGENDR"], band)])
    strata_inc = np.array([f"{s}i{i}" for s, i in zip(strata, inc)])
    unit = np.array([f"{c}-{int(a)}-{int(b)}" for c, a, b in zip(df["cycle"], df["SDMVSTRA"], df["SDMVPSU"])])
    org = df["organic"].to_numpy()
    buy, non = (org == 1) & (inc >= 0), (org == 2) & (inc >= 0)
    v = df[MAIN].to_numpy(float)
    k = ~np.isnan(v)
    got = {"n_org": int(np.isin(org, [1, 2]).sum()), "yes": int((org == 1).sum()), "no": int((org == 2).sum()), "buyers": int((buy & k).sum()),
           "nonbuyers": int((non & k).sum()), "auc": f"{strat_auc(v[k], buy[k], non[k], strata_inc[k]):.3f}",
           "med_b": f"{np.median(v[buy & k]):.3g}", "med_n": f"{np.median(v[non & k]):.3g}"}
    cr = pd.concat([rd(f"ALB_CR_{c}.xpt")["URXUCR"] for c in "EF"])
    cr = cr[~cr.index.duplicated()].reindex(df.index).to_numpy(float)
    diet = pd.concat([rd(f"DR1TOT_{c}.xpt")[["DR1DRSTZ", "DR1TKCAL"] + [n[1] for n in NUT]] for c in "EF"]).reindex(df.index)
    nut = diet[[n[1] for n in NUT]].to_numpy(float)
    good = (diet["DR1DRSTZ"].to_numpy() == 1) & ~np.isnan(nut).any(1) & ~np.isnan(diet["DR1TKCAL"].to_numpy(float)) & (diet["DR1TKCAL"].to_numpy(float) > 0)
    base = buy | non
    keep = base & good
    S = {"g": codes(strata_inc[keep]), "unit": codes(unit[keep]), "buyer": buy[keep], "nut": nut[keep], "kcal": diet["DR1TKCAL"].to_numpy(float)[keep], "measures": {}}
    same = True
    for key, _, var, lc, files in MEAS:
        t = pd.concat([rd(f + ".xpt")[[var, lc]] for f in files])
        t = t[~t.index.duplicated()].reindex(df.index)
        raw = t[var].to_numpy(float)
        col = df[key].to_numpy(float)
        both = keep & ~np.isnan(raw) & ~np.isnan(cr)
        if key == MAIN:
            same = bool(np.array_equal(np.isnan(col[base & (df["cycle"].to_numpy() == "E")]), np.isnan((raw / cr)[base & (df["cycle"].to_numpy() == "E")]))
                        and np.allclose(col[both], (raw / cr)[both], rtol=1e-9, atol=0))
        S["measures"][key] = {"raw": raw[keep], "cr": cr[keep], "below": (t[lc].to_numpy(float) == 1)[keep]}
    return S, got, same, float(keep.sum() / max(base.sum(), 1))


# ---------------------------------------------------------------- self-test (simulated people only)
def selftest() -> int:
    global null_limit
    rng = np.random.default_rng(SEED)
    ok = {}
    say("SELFTEST (simulated people only ; nothing is written to results/)")
    # the rules, by hand
    def fake(b0, b1, hi, c_lo, b0c=None, b1c=None, hic=None, c_loc=None):
        b0c, b1c, hic, c_loc = (b0 if b0c is None else b0c), (b1 if b1c is None else b1c), (hi if hic is None else hic), (c_lo if c_loc is None else c_loc)
        return {"b0_r": (b0, 0, 0, 0), "b1_r": (b1, b1 - 0.2, hi, 0.1), "d_r": (b1 - b0, 0, 0, 0), "c_r": (0.2, c_lo, 0.4, 0.1),
                "b0_c": (b0c, 0, 0, 0), "b1_c": (b1c, b1c - 0.2, hic, 0.1), "d_c": (b1c - b0c, 0, 0, 0), "c_c": (0.2, c_loc, 0.4, 0.1)}
    ok["rules"] = (rule_a3(fake(0.3, -0.3, -0.05, 0.1)) == CONF and rule_a3(fake(0.3, -0.3, 0.02, 0.1)) == REF and rule_a3(fake(-0.4, -0.3, -0.05, 0.1)) == REF
                   and rule_a3(fake(0.3, -0.3, -0.05, 0.1, hic=0.03)) == UNINF and rule_a3(fake(0.3, 0.2, 0.4, 0.1, b1c=-0.3, hic=-0.1)) == UNINF
                   and rule_a2(fake(0, 0, 0, 0.05)) == CONF and rule_a2(fake(0, 0, 0, -0.05)) == REF and rule_a2(fake(0, 0, 0, 0.05, c_loc=-0.01)) == UNINF
                   and rule_a1((0.2, 0.1, 0.3, 0.05)) == CONF and rule_a1((0.2, -0.01, 0.4, 0.1)) == REF and rule_a1((-0.2, -0.3, -0.1, 0.05)) == REF
                   and null_limit(200) == 18)
    # the regression within strata against a hand case and against plain dummies
    gh = np.array([0, 0, 0, 0, 1, 1, 1, 1])
    xh = np.array([0.0, 1, 0, 1, 0, 1, 0, 1])
    yh = np.array([1.0, 3, 1, 3, 10, 12, 10, 12])
    hand = coefs(np.column_stack([yh, xh]), gh, 2, [(0, [1])])[0]
    n0 = 600
    g0, x0 = rng.integers(0, 7, n0), rng.normal(0, 1, (n0, 2))
    y0 = 0.5 * x0[:, 0] - 0.2 * x0[:, 1] + g0 + rng.normal(0, 1, n0)
    D = np.column_stack([x0] + [(g0 == j).astype(float) for j in range(7)])
    ref = np.linalg.lstsq(D, y0, rcond=None)[0][:2]
    mine = coefs(np.column_stack([y0, x0]), g0, 7, [(0, [1, 2])])
    ok["regression"] = abs(hand - 2.0) < 1e-12 and float(np.max(np.abs(mine - ref))) < 1e-9
    say(f"  regression within strata: hand case {hand:.3f} (expected 2.000) ; against plain dummies, largest difference {np.max(np.abs(mine - ref)):.1e}")
    pz, Zz = build_proxy(np.expm1(np.abs(rng.normal(3, 1, (500, 3)))))
    ok["proxy"] = abs(pz.mean()) < 1e-9 and abs(pz.std() - 1) < 1e-9 and np.allclose(Zz.std(0), 1)

    all_ok = {"A1": True, "A2": True, "A3": True}
    say("  WORLD A — planted: buyers eat 0.4 sd more ; intake +0.4 per sd on ln DMTP ; buyers 40 % lower at equal true intake ; proxy-truth correlation 0.7")
    SA = world(rng, 0.4, 0.4, float(np.log(0.6)), 0.7)
    k1 = line_k1(dict(E3), True)
    Aw = analyse(SA, rng, 300, 40, 100, all_ok, k1=k1)
    pa, _ = build_proxy(SA["nut"])
    rho_a = float(np.corrcoef(pa, SA["truth"])[0, 1])
    say(f"  world A: realised correlation of the proxy with the true intake {rho_a:.2f} ; within-strata spread of ln(DMTP over creatinine) {Aw['sd']:.3f}")
    ok["A verdicts"] = Aw["v"] == {"A1": CONF, "A2": CONF, "A3": CONF}
    # expected at equal proxy: planted effect, weakened by the values below detection, plus the part of the intake the proxy misses
    ok["A recovered"] = abs(rho_a - 0.7) < 0.03 and -0.62 < Aw["R"]["b1_r"][0] < -0.22 and Aw["R"]["d_r"][0] < 0 and 0.10 < Aw["a1"][0] < 0.45 \
        and 0.12 < Aw["R"]["c_r"][0] < 0.42 and abs(Aw["sd"] / SIM["sd"] - 1) < 0.06 and Aw["R"]["bd1"][0] < 0
    ok["A others quiet"] = all(abs(Aw["other"][k]["b1_r"][0]) < 0.25 for k in SIM_OTHER) and 0.3 < Aw["sens"]["auc"] < 0.6

    say("  WORLD A' — the same with a perfect proxy: the planted 40 % lower (-0.511 in logarithm on the latent measure) is found again, weakened only by detection")
    SP = world(rng, 0.4, 0.4, float(np.log(0.6)), 1.0, main_only=True)
    Pw = analyse(SP, rng, 300, 10, 50, all_ok)
    ok["A' recovered"] = Pw["v"]["A3"] == CONF and -0.66 < Pw["R"]["b1_r"][0] < -0.25 and -0.25 < Pw["R"]["d_r"][0] < -0.03

    say("  WORLD B — null world: buyers eat more (0.3 sd) but neither the intake nor the organic answer does anything to DMTP")
    Bw = analyse(world(rng, 0.3, 0.0, 0.0, 0.7), rng, 300, 40, 100, all_ok)
    ok["B not flagged"] = Bw["v"] is not None and Bw["v"]["A1"] == CONF and Bw["v"]["A2"] != CONF and Bw["v"]["A3"] != CONF and Bw["k"]["K3"]

    say("  WORLD C — the world E3 seemed to show: buyers carry MORE (+0.3 in logarithm) for a reason other than the intake ; intake +0.15 per sd")
    Cw = analyse(world(rng, 0.3, 0.15, 0.3, 0.7, main_only=True), rng, 300, 10, 50, all_ok)
    ok["C refuted"] = Cw["v"]["A3"] == REF and Cw["R"]["b1_r"][0] > 0

    say("  WORLD D — creatinine artefact (exaggerated): the organic answer does nothing, intake +0.3 per sd, but buyers have more concentrated urine "
        "(+0.8 in ln creatinine) and the raw measure follows creatinine only in part: the two forms disagree, A3 must be UNINFORMATIVE, never CONFIRMED")
    Dw = analyse(world(rng, 0.4, 0.3, 0.0, 0.7, cr_shift=0.8, expo=0.5, main_only=True, s_r=1.6), rng, 300, 10, 50, all_ok)
    ok["D not confirmed"] = Dw["v"]["A3"] == UNINF and Dw["R"]["b1_r"][2] < 0 and Dw["R"]["b1_c"][0] > 0

    say("  the safeguards bite (the [FAIL] lines below are wanted: each is a hand-made bad case):")
    bad = dict(E3)
    bad["auc"] = "0.557"
    ok["K1 bites"] = not line_k1(bad, True) and not line_k1(dict(E3), False) and not line_k1({**E3, "buyers": 397}, True)
    ok["K2 bites"] = not line_k2(0.90, 1234, 398, 836, 1.45, 0.27) and not line_k2(1.0, 1000, 398, 836, 1.45, 0.27) and not line_k2(1.0, 1234, 398, 836, 1.60, 0.27) \
        and not line_k2(1.0, 1234, 398, 836, 1.45, 0.40) and line_k2(1.0, 1234, 398, 836, 1.505, 0.272)
    ok["K3 bites"] = not line_k3(19, 200) and line_k3(18, 200)
    say("  K1 failed (flag passed by hand): nothing may be fitted and no verdict may be printed")
    mark = len(OUT)
    K1w = analyse(SP, rng, 50, 2, 20, all_ok, k1=False)
    ok["K1 stops"] = K1w["v"] is None and OUT[-1] == "E36: UNINFORMATIVE (K1 failed)" and not any(s.startswith(("[", "A1 ", "A2 ", "A3 ", "READING")) for s in OUT[mark:])
    say("  K2 failed (recall share 0.50 passed by hand, [FAIL] wanted): no verdict")
    mark = len(OUT)
    K2w = analyse(SP, rng, 50, 2, 20, all_ok, recall=0.5)
    ok["K2 stops"] = K2w["v"] is None and OUT[-1] == "E36: UNINFORMATIVE (K2 failed)" and not any(s.startswith(("A1 ", "A2 ", "A3 ", "READING", "PREDICTIONS")) for s in OUT[mark:])
    say("  K4 failed (a world whose three nutrients are unrelated, [FAIL] wanted): no verdict")
    mark = len(OUT)
    K4w = analyse(world(rng, 0.3, 0.3, -0.3, 0.7, coherent=False, main_only=True), rng, 50, 2, 20, all_ok)
    ok["K4 stops"] = K4w["v"] is None and OUT[-1] == "E36: UNINFORMATIVE (K4 failed)" and not any(s.startswith(("A1 ", "A2 ", "A3 ", "READING", "PREDICTIONS")) for s in OUT[mark:])
    say("  K3 failed (the limit is set below zero by hand, [FAIL] wanted): no verdict")
    kept = null_limit
    null_limit = lambda n_loops: -1                              # noqa: E731
    mark = len(OUT)
    try:
        K3w = analyse(SP, rng, 50, 2, 20, all_ok)
    finally:
        null_limit = kept
    ok["K3 stops"] = K3w["v"] is None and OUT[-1] == "E36: UNINFORMATIVE (K3 failed)" and null_limit(200) == 18 \
        and not any(s.startswith(("A1 ", "A2 ", "A3 ", "READING", "PREDICTIONS")) for s in OUT[mark:])
    say("  a failed power gate (flags passed by hand): the step is UNINFORMATIVE and its estimates are not printed")
    mark = len(OUT)
    Gw = analyse(SA, rng, 50, 2, 20, {"A1": True, "A2": True, "A3": False})
    new = OUT[mark:]
    ok["gate A3 stops"] = Gw["v"]["A3"] == UNINF and Gw["v"]["A1"] == CONF and not any("organic buyers against non-buyers" in s or "read-outs" in s for s in new) \
        and any(s.startswith("A3 ") and "power gate failed" in s for s in new) and any(s.startswith("READING: no reading") for s in new)
    mark = len(OUT)
    Gw2 = analyse(SA, rng, 50, 2, 20, {"A1": False, "A2": False, "A3": False})
    new = OUT[mark:]
    ok["all gates stop"] = set(Gw2["v"].values()) == {UNINF} and "R" not in Gw2 and "a1" not in Gw2 and not any("[" in s and "+" in s and not s.startswith("[") for s in new)
    say("  the verdict lines on hand-made labels (not results):")
    r1 = verdicts({"A1": (CONF, ""), "A2": (CONF, ""), "A3": (REF, "")})
    r2 = verdicts({"A1": (CONF, ""), "A2": (REF, ""), "A3": (REF, "")})
    r3 = verdicts({"A1": (CONF, ""), "A2": (CONF, ""), "A3": (UNINF, "the two ways of handling creatinine disagree")})
    ok["verdict lines"] = r1["A3"] == REF and r2["A2"] == REF and r3["A3"] == UNINF and "but holding the proxy equal" in OUT[-9] and "is not seen" in OUT[-5] \
        and OUT[-1].startswith("READING: no reading") and all("proxy" in s for s in OUT[-12:])

    say("  POWER (simulated worlds of the real sizes)")
    g_ok, share, sd_sim = gates(np.random.default_rng(SEED + 1))
    ok["gates"] = all(g_ok.values()) and abs(sd_sim / SIM["sd"] - 1) < 0.04
    say(f"  share of worlds with A3 {CONF}, by the planted reduction at equal true intake and the proxy-truth correlation (100 worlds each, {B_WORLD} resamples):")
    grid = {}
    for rho in (1.0, 0.7, 0.5):
        row = []
        for lower in (0.0, 0.2, 0.3, 0.35, 0.4, 0.5):
            grid[(rho, lower)] = float(np.mean([gate_world(rng, lower, rho, a1=False)[2] == CONF for _ in range(100)]))
            row.append(f"{100 * lower:.0f} % lower: {grid[(rho, lower)]:.2f}")
        say(f"    proxy-truth correlation {rho:.1f} — " + " ; ".join(row))
    ok["grid"] = all(grid[(r, 0.0)] <= 0.10 for r in (1.0, 0.7)) and grid[(1.0, 0.5)] >= grid[(1.0, 0.3)] >= grid[(1.0, 0.2)] and grid[(0.7, 0.5)] >= 0.95 and grid[(0.5, 0.0)] <= 0.10
    say("  a strong confounding by intake with a weak proxy can leave the organic coefficient positive: buyers eat 0.6 sd more, intake +0.6 per sd, "
        "buyers 35 % lower at equal true intake")
    weak = {}
    for rho in (1.0, 0.7, 0.5):
        labs = []
        for _ in range(40):
            Sx = world(rng, 0.6, 0.6, float(np.log(0.65)), rho, main_only=True)
            px, _ = build_proxy(Sx["nut"])
            Ax, gx, ux, _ = matrix(Sx, MAIN, px)
            labs.append(rule_a3(contrast(Ax, gx, ux, rng, 200)))
        weak[rho] = float(np.mean([x == CONF for x in labs]))
    say("    share of worlds with A3 " + CONF + ": " + " ; ".join(f"correlation {r:.1f}: {weak[r]:.2f}" for r in weak))
    ok["weak proxy shown"] = weak[1.0] >= weak[0.5]

    say("  CHECKS ADDED BY THE AUDIT (their own random stream ; the numbers above do not depend on them)")
    r2 = np.random.default_rng(SEED + 2)
    # the two creatinine forms are both recovered in world A, and both are quiet in the null world B
    RA, RB = Aw["R"], Bw["R"]
    ok["form C recovered"] = -0.62 < RA["b1_c"][0] < -0.22 and RA["d_c"][0] < 0 and 0.12 < RA["c_c"][0] < 0.42 and abs(RA["c_c"][0] - RA["c_r"][0]) < 0.05 \
        and abs(RA["b1_c"][0] - RA["b1_r"][0]) < 0.05 and RA["b0_c"][0] > RA["b1_c"][0] and RA["b0_r"][0] > RA["b1_r"][0]
    ok["B both forms quiet"] = Bw["v"]["A2"] == REF and Bw["v"]["A3"] == REF and abs(RB["c_c"][0]) < 0.1 and abs(RB["c_r"][0]) < 0.1 and abs(RB["b1_c"][0]) < 0.2
    # the proxy against its formula written out a second way
    nz = np.expm1(np.abs(r2.normal(3, 1, (400, 3)))) * np.array([1.0, 5.0, 50.0])
    pz2, Zz2 = build_proxy(nz)
    zz = np.column_stack([(np.log(1 + nz[:, j]) - np.log(1 + nz[:, j]).mean()) / np.log(1 + nz[:, j]).std() for j in range(3)])
    mm = (zz[:, 0] + zz[:, 1] + zz[:, 2]) / 3
    ok["proxy formula"] = bool(np.allclose(Zz2, zz) and np.allclose(pz2, (mm - mm.mean()) / mm.std())) and float(np.corrcoef(pz2, zz[:, 2])[0, 1]) < 0.999
    # the permutation keeps the number of buyers of every stratum and moves the answers
    gp = r2.integers(0, 6, 600)
    bp = (r2.random(600) < 0.1 + 0.15 * gp).astype(float)
    qp = permute_within(bp, gp, r2)
    ok["permutation within strata"] = all(qp[gp == s].sum() == bp[gp == s].sum() for s in range(6)) and 50 < int((qp != bp).sum()) and bp.sum() == qp.sum()
    # whole sampling units are drawn: with a factor that is the same for everyone of a unit, the spread over the resamples must be that of 30 units, not of 1,200 people
    uu = np.repeat(np.arange(30), 40)
    xu = np.repeat(r2.normal(0, 1, 30), 40)
    yu = np.repeat(r2.normal(0, 1, 30), 40) + 0.3 * r2.normal(0, 1, 1200)
    _, Mu = resample(np.column_stack([yu, xu]), np.zeros(1200, int), 1, uu, [(0, [1])], r2, 300)
    sd_units = float(Mu[:, 0].std())
    ok["units resampled"] = 0.09 < sd_units < 0.40
    say(f"  resampling of whole sampling units: spread of a unit-level coefficient over the resamples {sd_units:.3f} (about 0.18 for 30 units ; about 0.03 if people were drawn one by one)")
    # the percentiles of the interval are the 2.5th and the 97.5th
    st_ = stat(0.0, np.arange(1001.0))
    ok["percentiles"] = abs(st_[1] - 25.0) < 1e-9 and abs(st_[2] - 975.0) < 1e-9
    # K2: every one of its bars bites alone ; the gates: a share under 0.80 fails, 0.80 passes
    say("  K2 and the gates, bar by bar (the [FAIL] lines below are wanted):")
    ok["K2 every bar"] = not line_k2(1.0, 1234, 350, 836, 1.45, 0.27) and not line_k2(1.0, 1234, 398, 700, 1.45, 0.27) and not line_k2(0.949, 1234, 398, 836, 1.45, 0.27) \
        and not line_k2(1.0, 1234, 398, 836, 1.58, 0.27) and not line_k2(1.0, 1234, 398, 836, 1.45, 0.33) and line_k2(0.95, 1111, 359, 753, 1.575, 0.32)
    gl = gate_lines({"A1": 1.0, "A2": 0.80, "A3": 0.79})
    ok["gate bar"] = gl == {"A1": True, "A2": True, "A3": False} and OUT[-1].startswith("[FAIL] G3") and OUT[-2].startswith("[PASS] G2")
    # the real-run function, with simulated people in place of the files: an error stops it with a line and no verdict ; a failed gate goes through to UNINFORMATIVE
    say("  the real-run function on simulated people (nothing is written): first a loader that fails, then a failed gate, then a failed K1")
    def boom(d):
        raise FileNotFoundError("no such file (wanted, hand-made)")
    hand = lambda: gate_lines({"A1": 1.0, "A2": 0.95, "A3": 0.60})          # noqa: E731
    mark = len(OUT)
    c1 = run(None, loader=boom, gates_fn=hand)
    new = OUT[mark:]
    ok["run stops on error"] = c1 == 1 and "THE RUN STOPPED ON AN ERROR" in new[-1] and not any(s.startswith(("A1 ", "A2 ", "A3 ", "READING", "E36:")) for s in new)
    mark = len(OUT)
    c2 = run(None, loader=lambda d: (SP, dict(E3), True, 1.0), gates_fn=hand, B=50, n_null=2, b_null=20)
    new = OUT[mark:]
    ok["run with a failed gate"] = c2 == 0 and new[0].startswith("E36 — ") and any(s.startswith("A3 ") and s.endswith("(power gate failed ; the real result is not read)") for s in new) \
        and any(s.startswith("A1 ") and s.endswith(CONF) for s in new) and not any("organic buyers against non-buyers" in s for s in new) and new[-1].startswith("READING: no reading")
    mark = len(OUT)
    c3 = run(None, loader=lambda d: (SP, {**E3, "auc": "0.540"}, True, 1.0), gates_fn=hand, B=50, n_null=2, b_null=20)
    new = OUT[mark:]
    ok["run with a failed K1"] = c3 == 0 and new[-1] == "E36: UNINFORMATIVE (K1 failed)" and not any(s.startswith(("A1 ", "A2 ", "A3 ", "READING", "PREDICTIONS")) for s in new)
    print("SELFTEST", "PASS" if all(ok.values()) else "FAIL", ok)
    return 0 if all(ok.values()) else 1


def run(d, loader=load, gates_fn=None, B=N_BOOT, n_null=N_NULL, b_null=B_NULL) -> int:
    """the whole real run except the writing of the log. In the self-test `loader` gives simulated people and `gates_fn` hand-made gates."""
    say("E36 — ORGANIC BUYING AND URINARY PESTICIDE METABOLITES AT EQUAL INTAKE OF A FRUIT-AND-VEGETABLE PROXY "
        "(NHANES 2007-2010 public files; unweighted; the intake is a PROXY: fibre, vitamin C and potassium of one day; no health statement)")
    code = 0
    try:
        say("POWER GATES (simulated people only, before any real number is read)")
        gate_ok = gates(np.random.default_rng(SEED + 1))[0] if gates_fn is None else gates_fn()
        say("")
        say("SAFEGUARDS")
        S, got, same, recall = loader(d)
        k1 = line_k1(got, same)
        analyse(S, np.random.default_rng(SEED), B, n_null, b_null, gate_ok, k1=k1, recall=recall)
    except Exception as err:                                   # the lines printed so far are kept in the log ; no verdict line follows
        say(f"  THE RUN STOPPED ON AN ERROR BEFORE ITS END ({type(err).__name__}: {err}) ; no further line, no verdict")
        code = 1
    return code


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    if len(sys.argv) != 2:
        print("usage: python3 -P sim/organic_equal_intake.py POOL   (or --selftest)")
        return 2
    code = run(Path(sys.argv[1]))
    (HERE.parent / "results" / LOG).write_text("\n".join(OUT) + "\n")
    return code


if __name__ == "__main__":
    sys.exit(main())
