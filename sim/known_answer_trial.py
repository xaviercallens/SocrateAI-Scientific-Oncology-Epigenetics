#!/usr/bin/env python3
"""E32 — what the loop finds on a trial whose answer is published (I-SPY2, GEO GSE194040).

Pre-registration: protocol/PREREG-E32-known-answer-trial.md

A harness exercise. Nothing enters the dual model. Outcome: pathological complete response (pCR).
Metric: out-of-fold log-loss. One change per step, each against the model kept so far:
  H0   logistic: arm + HR + HER2 + MammaPrint class + array type
  H0'  the same variables, complementary log-log link
  H1   adds ONE proliferation score (mean of 11 genes fixed beforehand)
  H2   adds arm x score for the three largest experimental arms
  KA   the published answer: the score added to arm + HR + HER2 (the article's adjustment)
The power of each step is computed on the design before the outcome is opened; under 0.8 the step is
UNINFORMATIVE and its real result is not computed.

Usage:  python3 -P sim/known_answer_trial.py --selftest          (simulated data only, writes no log)
        python3 -P sim/known_answer_trial.py DATA_DIR             (one run)
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"

import gzip
import hashlib
import io
import sys
import tempfile
import time
from pathlib import Path

import numpy as np
from scipy.stats import chi2

HERE = Path(__file__).resolve().parent
LOG = HERE.parent / "results" / "known_answer_trial_log.txt"
OUT = []

SEED = 32
N_FOLD, N_REP = 5, 4
N_NULL = 300            # null replays per step, real run
N_THR, N_SIM = 300, 200  # power: no-effect worlds for the bar, worlds with the effect
GATE = 0.8
RIDGE = 0.1             # on arm, HR, HER2, MammaPrint class and array type; never on a tested term
ALPHA_LOOP = 0.05 / 3   # three steps in the loop
BAR1, BAR3, BAR_KA = float(chi2.isf(ALPHA_LOOP, 1)), float(chi2.isf(ALPHA_LOOP, 3)), float(chi2.isf(0.05, 1))
K3_MAX = 0.07

FILES = {
    "GSE194040-GPL20078_series_matrix.txt.gz": "8a7e5d56cb7523812a44b58daa7236b4f09a726cc028d0ab0b4384a759702a98",
    "GSE194040-GPL30493_series_matrix.txt.gz": "20aa7bd22d2352a4d96dfbd381b7100443be10dedfbab56223a786b96b80cb19",
    "GSE194040_ISPY2ResID_AgilentGeneExp_990_FrshFrzn_meanCol_geneLevel_n988.txt.gz": "9d8d1d35dc7f9ccee367cf37ae3403335eca3d7665a498e3037f4a4614b972c4",
}
EXPR = "GSE194040_ISPY2ResID_AgilentGeneExp_990_FrshFrzn_meanCol_geneLevel_n988.txt.gz"
# PAM50 proliferation index, 11 genes (Nielsen 2010, doi 10.1158/1078-0432.CCR-10-1282; names as listed in
# Stover 2016, doi 10.1158/1078-0432.CCR-16-0471, with NDC80 for KNTC2 and UBE2C for the misprint "UBEC2").
GENES = ["BIRC5", "CCNB1", "CDC20", "NUF2", "CEP55", "NDC80", "MKI67", "PTTG1", "RRM2", "TYMS", "UBE2C"]
CONTROL = "control"
ARM_OF = {
    "Paclitaxel": CONTROL, "Paclitaxel + Trastuzumab": CONTROL,
    "Paclitaxel + ABT 888 + Carboplatin": "veliparib-carboplatin",
    "Paclitaxel + Neratinib": "neratinib",
    "Paclitaxel + MK-2206": "MK-2206", "Paclitaxel + MK-2206 + Trastuzumab": "MK-2206",
    "Paclitaxel + Ganitumab": "ganitumab", "Paclitaxel + Ganetespib": "ganetespib",
    "Paclitaxel + AMG 386": "trebananib", "Paclitaxel + AMG-386": "trebananib", "Paclitaxel + AMG 386 + Trastuzumab": "trebananib",
    "T-DM1 + Pertuzumab": "T-DM1-pertuzumab", "Paclitaxel + Pertuzumab + Trastuzumab": "pertuzumab",
    "Paclitaxel + Pembrolizumab": "pembrolizumab",
}
# registered counts (Wolf 2022 and the GEO record; MK-2206 is 93 in the article and 94 in the deposit)
REG = {
    "n": 987,
    "arms": {CONTROL: (210,), "veliparib-carboplatin": (71,), "neratinib": (114,), "MK-2206": (93, 94), "ganitumab": (106,),
             "ganetespib": (93,), "trebananib": (134,), "T-DM1-pertuzumab": (52,), "pertuzumab": (44,), "pembrolizumab": (69,)},
    "shares": {"HR+HER2-": 38, "HR-HER2-": 37, "HR-HER2+": 9, "HR+HER2+": 16, "MP2": 49},   # per cent, rounded, Wolf 2022
    "pcr": (30.1, 33.1),          # overall, per cent: 31.6 implied by 19 % of 210 and 35 % of 777, +/- 1.5
    "k2": (19.0, 35.0, 2.0),      # control, nine experimental arms together, tolerance in points
    "platform": "GPL20078",       # coded 1; also the sample kept when a patient has two
}
RATE = 0.32                        # overall pCR share seen on the deposit (319 of 988 samples), for the power worlds
WORLD = {"hr": -1.0, "her2": 0.5, "mp": 0.5, "exp": 0.8}   # rough design values for the power worlds, not estimates
EFFECT = {"score": float(np.log(1.5)), "inter": float(np.log(2.0)), "link": 1.0}
NAMES = {"KA": "the published answer is recovered: the proliferation score adds to arm, HR and HER2, higher score, more pCR",
         "H0'": "another link, complementary log-log, is kept in place of the logistic link",
         "H1": "what was asked: one proliferation score is kept on top of arm, HR, HER2 and MammaPrint class",
         "H2": "arm x proliferation score, three largest experimental arms, is kept"}


def say(s=""):
    print(s, flush=True)
    OUT.append(s)


def safeguard(tag, ok, text):
    say(f"[{'PASS' if ok else 'FAIL'}] {tag} {text}")
    return bool(ok)


def stop(why):
    say(f"  stopped, no verdict: {why}")
    say("E32: UNINFORMATIVE")
    return None


def header():
    say("E32 - what the loop finds on a trial whose answer is published (I-SPY2, GEO GSE194040)")
    say("  harness exercise: nothing enters the dual model ; outcome pCR, a surrogate ; no statement about any treatment or person")
    say(f"  metric: out-of-fold log-loss, {N_REP} x {N_FOLD} folds, seed {SEED} ; bars: likelihood ratio {BAR1:.2f} (1 df) and {BAR3:.2f} (3 df), "
        f"0.05 over three steps ; KA {BAR_KA:.2f}")


# ---------------------------------------------------------------- reading
def digest(handle):
    h = hashlib.sha256()
    for block in iter(lambda: handle.read(1 << 20), b""):
        h.update(block)
    return h.hexdigest()


def k0(found, registered):
    bad = [k for k, v in registered.items() if found.get(k) != v]
    return safeguard("K0", not bad, f"checksums of the {len(registered)} downloaded files equal the registered ones" + (f" ; differs: {', '.join(bad)}" if bad else ""))


def read_matrix(lines, outcome=False):
    """Sample annotation of one series-matrix file. The pCR row is skipped unless outcome=True."""
    rows = {}
    for line in lines:
        if not line.startswith("!Sample_"):
            continue
        p = [v.strip().strip('"') for v in line.rstrip("\n").split("\t")]
        if p[0] in ("!Sample_title", "!Sample_platform_id"):
            rows[p[0][8:]] = p[1:]
        elif p[0] == "!Sample_characteristics_ch1" and ": " in p[1]:
            key = p[1].split(": ", 1)[0]
            if key == "pcr" and not outcome:
                continue
            if key in ("patient id", "hr", "her2", "mp", "arm", "pcr"):
                rows[key] = [v.split(": ", 1)[1] if ": " in v else "" for v in p[1:]]
    keys = list(rows)
    return [dict(zip(keys, t)) for t in zip(*[rows[k] for k in keys])]


def one_per_patient(samples, platform):
    """A patient with several samples keeps the one on the registered array type."""
    seen = {}
    for s in samples:
        seen.setdefault(s["patient id"], []).append(s)
    kept, dup = [], 0
    for pid in sorted(seen):
        g = seen[pid]
        dup += len(g) > 1
        g = [s for s in g if s["platform_id"] == platform] or g
        kept.append(g[0])
    return kept, dup


def read_expr(lines, genes):
    head = next(lines).rstrip("\n").split("\t")
    got = {}
    for line in lines:
        k = line[:line.index("\t")] if "\t" in line else ""
        if k in genes:
            v = line.rstrip("\n").split("\t")[1:]
            got[k] = np.array([float(x) if x not in ("", "NA", "NaN") else np.nan for x in v])
    head = [h.strip().strip('"') for h in head]
    width = len(next(iter(got.values()))) if got else len(head)
    return head[len(head) - width:], got


def build(samples, cols, got, genes=GENES):
    """Design without the outcome. Returns None with a reason when something registered is missing."""
    miss = [g for g in genes if g not in got]
    if miss:
        return None, f"genes absent from the matrix: {', '.join(miss)}"
    unknown = sorted({s["arm"] for s in samples if s["arm"] not in ARM_OF})
    if unknown:
        return None, f"arm label not registered: {unknown[0]}"
    pos = {c: i for i, c in enumerate(cols)}
    ids = [s["title"].replace("ISPY2_", "") for s in samples]
    if any(i not in pos for i in ids):
        return None, "a sample has no expression column"
    ix = np.array([pos[i] for i in ids])
    raw = np.nanmean(np.vstack([got[g][ix] for g in genes]), axis=0)
    d = {"arm": np.array([ARM_OF[s["arm"]] for s in samples]),
         "hr": np.array([float(s["hr"]) for s in samples]), "her2": np.array([float(s["her2"]) for s in samples]),
         "mp": np.array([float(s["mp"]) for s in samples]),
         "plat": np.array([float(s["platform_id"] == REG["platform"]) for s in samples]),
         "raw": raw, "ids": [s["patient id"] for s in samples]}
    return finish(d), ""


def finish(d):
    d["z"] = (d["raw"] - d["raw"].mean()) / d["raw"].std()
    d["n"] = len(d["z"])
    sizes = {a: int((d["arm"] == a).sum()) for a in sorted(set(d["arm"]))}
    d["arms"] = [CONTROL] + sorted((a for a in sizes if a != CONTROL), key=lambda a: (-sizes[a], a))
    d["sizes"] = sizes
    d["top3"] = d["arms"][1:4]
    d["stratum"] = (d["hr"] * 4 + d["her2"] * 2 + d["mp"]).astype(int)
    d["cell"] = d["stratum"] * 2 + d["plat"].astype(int)            # randomisation subtype x array type
    d["cell_ka"] = (d["hr"] * 4 + d["her2"] * 2 + d["plat"]).astype(int)
    return d


def outcome_of(samples):
    return np.array([float(s["pcr"]) for s in samples])


def k1(d, reg):
    sh = {"HR+HER2-": np.mean((d["hr"] == 1) & (d["her2"] == 0)), "HR-HER2-": np.mean((d["hr"] == 0) & (d["her2"] == 0)),
          "HR-HER2+": np.mean((d["hr"] == 0) & (d["her2"] == 1)), "HR+HER2+": np.mean((d["hr"] == 1) & (d["her2"] == 1)), "MP2": np.mean(d["mp"] == 1)}
    ok_n = d["n"] == reg["n"] and len(set(d["ids"])) == d["n"]
    ok_arm = set(d["sizes"]) == set(reg["arms"]) and all(d["sizes"][a] in reg["arms"][a] for a in d["sizes"])
    ok_sh = all(round(100 * sh[k]) == v for k, v in reg["shares"].items())
    say("  patients " + str(d["n"]) + " ; arms: " + " ; ".join(f"{a} {d['sizes'][a]}" for a in d["arms"]))
    say("  shares: " + " ; ".join(f"{k} {100 * v:.1f} %" for k, v in sh.items()) + f" ; array type {REG['platform']}: {int(d['plat'].sum())}")
    return safeguard("K1", ok_n and ok_arm and ok_sh, f"counts reproduce the published numbers: {reg['n']} patients, the ten arms, receptor and MammaPrint shares "
                     f"(patients {'ok' if ok_n else 'differ'}, arms {'ok' if ok_arm else 'differ'}, shares {'ok' if ok_sh else 'differ'}) ; the outcome has not been opened")


def k1_outcome(y, reg):
    r = 100 * y.mean()
    return safeguard("K1", reg["pcr"][0] <= r <= reg["pcr"][1], f"overall pCR, opened now: {int(y.sum())} of {len(y)} ({r:.1f} %), registered range {reg['pcr'][0]:.1f} to {reg['pcr'][1]:.1f} %")


def score_line(d):
    c = lambda a, b: float(np.corrcoef(a, b)[0, 1])
    say(f"  proliferation score: mean of {len(GENES)} genes, then standardised ; raw mean {d['raw'].mean():.3f}, SD {d['raw'].std():.3f} ; correlation with MammaPrint class "
        f"{c(d['z'], d['mp']):+.2f}, HR {c(d['z'], d['hr']):+.2f}, HER2 {c(d['z'], d['her2']):+.2f}, array type {c(d['z'], d['plat']):+.2f} ; three largest experimental arms: {', '.join(d['top3'])}")


# ---------------------------------------------------------------- models
def inv(link, eta):
    if link == "logit":
        mu = 1.0 / (1.0 + np.exp(-np.clip(eta, -30, 30)))
        return mu, mu * (1 - mu)
    e = np.exp(np.clip(eta, -30, 3.5))
    mu = np.clip(1.0 - np.exp(-e), 1e-12, 1 - 1e-12)
    return mu, e * (1 - mu)


def loglik(y, mu):
    mu = np.clip(mu, 1e-9, 1 - 1e-9)
    return float(np.sum(y * np.log(mu) + (1 - y) * np.log(1 - mu)))


def fit(X, y, link, pen, start=None):
    """Penalised maximum likelihood by Fisher scoring. Returns coefficients and the unpenalised log-likelihood."""
    b = np.zeros(X.shape[1]) if start is None else start.copy()
    if start is None:
        m = min(max(y.mean(), 1e-4), 1 - 1e-4)
        b[0] = np.log(m / (1 - m)) if link == "logit" else np.log(-np.log(1 - m))
    mu, dmu = inv(link, X @ b)
    obj = loglik(y, mu) - 0.5 * float(pen @ (b * b))
    for _ in range(60):
        v = np.clip(mu * (1 - mu), 1e-12, None)
        g = X.T @ ((y - mu) * dmu / v) - pen * b
        H = (X.T * (dmu * dmu / v)) @ X + np.diag(pen + 1e-9)
        step = np.linalg.solve(H, g)
        t = 1.0
        while True:
            b2 = b + t * step
            mu2, dmu2 = inv(link, X @ b2)
            obj2 = loglik(y, mu2) - 0.5 * float(pen @ (b2 * b2))
            if obj2 >= obj - 1e-10 or t < 1e-4:
                break
            t *= 0.5
        done = abs(obj2 - obj) < 1e-9
        b, mu, dmu, obj = b2, mu2, dmu2, obj2
        if done:
            break
    return b, loglik(y, mu)


def folds(arm, y, seed=SEED, n_rep=N_REP, n_fold=N_FOLD):
    """Folds fixed by the seed, balanced within arm x outcome."""
    key = np.unique(arm, return_inverse=True)[1] * 2 + y.astype(int)
    F = np.empty((n_rep, len(y)), dtype=int)
    for r in range(n_rep):
        rng = np.random.default_rng([seed, r])
        k = 0
        for g in np.unique(key):
            idx = rng.permutation(np.flatnonzero(key == g))
            F[r, idx] = (k + np.arange(len(idx))) % n_fold
            k += len(idx)
    return F


def oof(X, y, link, pen, F):
    """Mean out-of-fold log-loss per patient, and the in-sample fit."""
    b, ll = fit(X, y, link, pen)
    tot = 0.0
    for r in range(F.shape[0]):
        for k in range(F.max() + 1):
            te = F[r] == k
            bk, _ = fit(X[~te], y[~te], link, pen, start=b)
            tot -= loglik(y[te], inv(link, X[te] @ bk)[0])
    return tot / (F.shape[0] * len(y)), b, ll


def design(d, arm=None, mp=True, z=None, inter=False, arms=True):
    """Columns and ridge weights. Tested terms (score, arm x score) come last and carry no ridge."""
    arm = d["arm"] if arm is None else arm
    cols = [np.ones(d["n"])]
    if arms:
        cols += [(arm == a).astype(float) for a in d["arms"][1:]]
    cols += [d["hr"], d["her2"]] + ([d["mp"]] if mp else [])
    if arms:
        cols.append(d["plat"])
    k = len(cols)
    if z is not None:
        cols.append(z)
        if inter:
            cols += [z * (arm == a) for a in d["top3"]]
    pen = np.zeros(len(cols))
    pen[1:k] = RIDGE
    return np.column_stack(cols), pen


def compare(Xa, pa, la, Xb, pb, lb, y, F, base=None):
    """Candidate b against incumbent a. delta > 0 means the candidate predicts better out of fold."""
    a = base if base is not None else oof(Xa, y, la, pa, F)
    b = oof(Xb, y, lb, pb, F)
    return {"delta": a[0] - b[0], "loss_a": a[0], "loss_b": b[0], "lr": 2 * (b[2] - a[2]), "coef": b[1], "base": a}


def step(name, d, y, F, link, arm=None, z=None, base=None):
    z = d["z"] if z is None else z
    if name == "H0'":
        X, p = design(d, arm)
        return compare(X, p, "logit", X, p, "cloglog", y, F, base)
    if name == "KA":
        Xa, pa = design(d, arm, mp=False)
        Xb, pb = design(d, arm, mp=False, z=z)
        return compare(Xa, pa, "logit", Xb, pb, "logit", y, F, base)
    if name == "H1":
        Xa, pa = design(d, arm)
        Xb, pb = design(d, arm, z=z)
        return compare(Xa, pa, link, Xb, pb, link, y, F, base)
    Xa, pa = design(d, arm, z=z)
    Xb, pb = design(d, arm, z=z, inter=True)
    return compare(Xa, pa, link, Xb, pb, link, y, F, base)


def competitor(d, y, F):
    X, p = design(d, arms=False)
    return oof(X, y, "logit", p, F)[0]


def bar_of(name):
    return {"KA": BAR_KA, "H1": BAR1, "H2": BAR3}.get(name)


def q_of(name):
    return 0.95 if name == "KA" else 1 - ALPHA_LOOP


def passes(name, r, comp):
    """The bars that do not need the null loops: better out of fold, beats the simple competitor, likelihood ratio, sign."""
    ok = r["delta"] > 0
    if name != "KA":
        ok = ok and r["loss_b"] < comp
    if bar_of(name) is not None:
        ok = ok and r["lr"] >= bar_of(name)
    if name in ("KA", "H1"):
        ok = ok and r["coef"][-1] > 0
    return bool(ok)


def kept(name, r, comp, q):
    return passes(name, r, comp) and r["delta"] > q


def shuffle_within(rng, x, cells):
    out = x.copy()
    for c in np.unique(cells):
        idx = np.flatnonzero(cells == c)
        out[idx] = x[rng.permutation(idx)]
    return out


def null_draw(name, rng, d):
    """One null draw. KA: the score shuffled inside HR x HER2 x array type. H1: the score shuffled inside randomisation
    subtype x array type. H2: arm labels permuted inside randomisation subtype x array type."""
    if name == "KA":
        return shuffle_within(rng, d["z"], d["cell_ka"])
    if name == "H1":
        return shuffle_within(rng, d["z"], d["cell"])
    return shuffle_within(rng, d["arm"], d["cell"])


# ---------------------------------------------------------------- power worlds (simulated outcomes on a design)
def lin0(d, mp=True):
    exp = (d["arm"] != CONTROL).astype(float)
    return WORLD["hr"] * d["hr"] + WORLD["her2"] * d["her2"] + (WORLD["mp"] * d["mp"] if mp else 0.0) + WORLD["exp"] * exp


def prob(lin, rate, link="logit"):
    """Shift the intercept so that the mean probability is the registered overall share."""
    lo, hi = -15.0, 15.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if inv(link, lin + mid)[0].mean() < rate:
            lo = mid
        else:
            hi = mid
    return inv(link, lin + (lo + hi) / 2)[0]


def worlds(name, d, eff, rate):
    """Probabilities of the no-effect world and of the world with the registered effect, for one step."""
    z, big = d["z"], (d["arm"] == d["top3"][0]).astype(float)
    if name == "H0'":
        return prob(lin0(d), rate), prob(eff["link"] * lin0(d), rate, "cloglog")
    if name == "KA":
        return prob(lin0(d, mp=False), rate), prob(lin0(d) + eff["score"] * z, rate)
    if name == "H1":
        return prob(lin0(d), rate), prob(lin0(d) + eff["score"] * z, rate)
    return prob(lin0(d) + eff["score"] * z, rate), prob(lin0(d) + eff["score"] * z + eff["inter"] * z * big, rate)


def power(name, d, eff, rate, n_thr=N_THR, n_sim=N_SIM, seed=SEED):
    """Share of worlds with the registered effect in which the step is kept. The bar on delta is the registered
    quantile of the no-effect worlds on the same design."""
    rng = np.random.default_rng([seed, 1000 + list(NAMES).index(name)])
    p0, p1 = worlds(name, d, eff, rate)

    def one(p):
        y = (rng.random(d["n"]) < p).astype(float)
        F = folds(d["arm"], y)
        return step(name, d, y, F, "logit"), competitor(d, y, F) if name != "KA" else 0.0

    null = [one(p0) for _ in range(n_thr)]
    q = float(np.quantile([r["delta"] for r, _ in null], q_of(name)))
    hit = np.mean([kept(name, *one(p1), q) for _ in range(n_sim)])
    return float(hit), q


def power_line(name, pw, q, eff, gate=GATE):
    what = {"H0'": f"true link complementary log-log, linear terms x {eff['link']:.1f}", "KA": f"odds x {np.exp(eff['score']):.2f} per SD of the score",
            "H1": f"odds x {np.exp(eff['score']):.2f} per SD of the score",
            "H2": f"odds ratio per SD of the score x {np.exp(eff['inter']):.2f} in the largest experimental arm"}[name]
    say(f"  power {name}: {pw:.2f} ({what} ; bar on the out-of-fold gain from no-effect worlds {1000 * q:+.2f} per 1000) ; gate {gate}")


# ---------------------------------------------------------------- null loops on the data
def null_loops(d, y, link, todo, n, seed=SEED, tag=2000):
    """Replays with nothing to find. H0': outcome redrawn from the fitted logistic H0. KA and H1: score shuffled
    inside its cells. H2: arm labels permuted inside randomisation subtype x array type."""
    rng = np.random.default_rng([seed, tag])
    F = folds(d["arm"], y)
    comp = competitor(d, y, F)
    X0, p0 = design(d)
    b0, _ = fit(X0, y, "logit", p0)
    ph = inv("logit", X0 @ b0)[0]
    base = {}
    if "KA" in todo:
        Xk, pk = design(d, mp=False)
        base["KA"] = oof(Xk, y, "logit", pk, F)
    if "H1" in todo:
        base["H1"] = oof(X0, y, link, p0, F)
    res = {k: [] for k in todo}
    for _ in range(n):
        if "H0'" in todo:
            ys = (rng.random(d["n"]) < ph).astype(float)
            Fs = folds(d["arm"], ys)
            res["H0'"].append((step("H0'", d, ys, Fs, "logit"), competitor(d, ys, Fs)))
        if "KA" in todo:
            res["KA"].append((step("KA", d, y, F, "logit", z=null_draw("KA", rng, d), base=base["KA"]), comp))
        if "H1" in todo:
            res["H1"].append((step("H1", d, y, F, link, z=null_draw("H1", rng, d), base=base["H1"]), comp))
        if "H2" in todo:
            arm = null_draw("H2", rng, d)
            res["H2"].append((step("H2", d, y, folds(arm, y), link, arm=arm), comp))
    return res


def null_report(res, n):
    """Thresholds, and what the loop makes from nothing."""
    q = {k: float(np.quantile([r["delta"] for r, _ in v], q_of(k))) for k, v in res.items()}
    loop = [k for k in ("H0'", "H1", "H2") if k in res]
    naive = np.zeros(n, bool)
    barred = np.zeros(n, bool)
    for k in loop:
        naive |= np.array([r["delta"] > 0 for r, _ in res[k]])
        if k != "H0'":
            barred |= np.array([passes(k, r, c) for r, c in res[k]])
    for k in res:
        dl = np.array([r["delta"] for r, _ in res[k]])
        say(f"  null {k}: {n} replays ; out-of-fold gain per 1000: median {1000 * np.median(dl):+.2f}, registered quantile {1000 * q[k]:+.2f} ; replays with a gain above zero {100 * np.mean(dl > 0):.1f} %"
            + (f" ; passing the likelihood-ratio bar and the other fixed bars {100 * np.mean([passes(k, r, c) for r, c in res[k]]):.1f} %" if k != "H0'" else ""))
    if loop:
        say(f"  what the loop makes from nothing ({', '.join(loop)}): null loops where 'keep if better out of fold' alone would keep something {100 * naive.mean():.1f} % ; "
            f"with the fixed bars of H1 and H2 {100 * barred.mean():.1f} %")
    return q, float(barred.mean()), [k for k in loop if k != "H0'"]


# ---------------------------------------------------------------- the run
def k2(d, y, reg):
    X, p = design(d)
    b, _ = fit(X, y, "logit", p)
    mu = inv("logit", X @ b)[0]
    c = d["arm"] == CONTROL
    fc, fe, rc, re = 100 * mu[c].mean(), 100 * mu[~c].mean(), 100 * y[c].mean(), 100 * y[~c].mean()
    ok = abs(fc - reg["k2"][0]) <= reg["k2"][2] and abs(fe - reg["k2"][1]) <= reg["k2"][2]
    say("  pCR by arm (published kind of fact, no score): " + " ; ".join(f"{a} {int(y[d['arm'] == a].sum())}/{d['sizes'][a]}" for a in d["arms"]))
    return safeguard("K2", ok, f"H0 reproduces the published pCR shares: control {fc:.1f} % fitted ({rc:.1f} % observed) for {reg['k2'][0]:.0f} published ; "
                     f"nine experimental arms together {fe:.1f} % fitted ({re:.1f} % observed) for {reg['k2'][1]:.0f} published ; tolerance {reg['k2'][2]:.0f} points")


def result_line(name, r, comp, q):
    extra = ""
    if name in ("KA", "H1"):
        extra = f" ; coefficient {r['coef'][-1]:+.3f} per SD (odds x {np.exp(r['coef'][-1]):.2f})"
    if name == "H2":
        extra = " ; coefficients " + ", ".join(f"{c:+.2f}" for c in r["coef"][-3:])
    lr = f"likelihood ratio {r['lr']:.2f} (bar {bar_of(name):.2f})" if bar_of(name) is not None else "no likelihood ratio (not nested)"
    say(f"    {name}: out-of-fold log-loss {r['loss_a']:.4f} -> {r['loss_b']:.4f}, gain per 1000 {1000 * r['delta']:+.2f} (null bar {1000 * q:+.2f}) ; {lr}{extra}"
        + (f" ; simple competitor {comp:.4f}" if name != "KA" else ""))


def verdict(name, state, detail=""):
    say(f"{name} ({NAMES[name]}{detail}): {state}")


def run(d, open_outcome, reg, eff=EFFECT, rate=RATE, n_null=N_NULL, n_thr=N_THR, n_sim=N_SIM, gate=GATE, k3_max=K3_MAX):
    """d: design without the outcome. open_outcome(): returns the outcome, called once, after the power gate."""
    t0 = time.process_time()
    if not k1(d, reg):
        return stop("K1: the counts are not the published ones ; the outcome is not read")
    score_line(d)
    pw = {}
    for k in NAMES:
        pw[k], q = power(k, d, eff, rate, n_thr, n_sim)
        power_line(k, pw[k], q, eff, gate)
    todo = [k for k in NAMES if pw[k] >= gate]
    say(f"  steps read: {', '.join(todo) if todo else 'none'} ; not read (power under {gate}): {', '.join(k for k in NAMES if k not in todo) or 'none'}")
    y = open_outcome()
    if y is None or len(y) != d["n"] or not set(np.unique(y)) <= {0.0, 1.0}:
        return stop("the outcome could not be read as registered")
    if not k1_outcome(y, reg):
        return stop("K1: overall pCR outside the registered range")
    if not k2(d, y, reg):
        return stop("K2: H0 does not reproduce the published shares")
    F = folds(d["arm"], y)
    comp = competitor(d, y, F)
    link, res = "logit", {}
    if "H0'" in todo:
        res["H0'"] = step("H0'", d, y, F, "logit")
    # the null loops need the link in force ; the link is decided by H0' first
    nl = null_loops(d, y, "logit", [k for k in todo if k == "H0'"], n_null) if "H0'" in todo else {}
    qs, share, checked = ({}, 0.0, [])
    if nl:
        qs = {"H0'": float(np.quantile([r["delta"] for r, _ in nl["H0'"]], q_of("H0'")))}
        if kept("H0'", res["H0'"], comp, qs["H0'"]):
            link = "cloglog"
    for k in ("KA", "H1", "H2"):
        if k in todo:
            res[k] = step(k, d, y, F, link)
    nl.update(null_loops(d, y, link, [k for k in todo if k != "H0'"], n_null, tag=2001))
    if nl:
        qs, share, checked = null_report(nl, n_null)
        if checked and not safeguard("K3", share <= k3_max, f"null loops passing the fixed bars of {' or '.join(checked)}: {100 * share:.1f} % (at most {100 * k3_max:.0f} %)"):
            return stop("K3: the bars keep too much from nothing")
    X0, p0 = design(d)
    say(f"  H0 (arm + HR + HER2 + MammaPrint class + array type, logistic): out-of-fold log-loss {oof(X0, y, 'logit', p0, F)[0]:.4f}"
        f" ; simple competitor (HR, HER2, MammaPrint class as given) {comp:.4f} ; link in force after H0': {link}")
    state = {}
    for k in NAMES:
        if k not in todo:
            state[k] = "UNINFORMATIVE"
            continue
        result_line(k, res[k], comp, qs[k])
        state[k] = "CONFIRMED" if kept(k, res[k], comp, qs[k]) else "REFUTED"
    for k in NAMES:
        verdict(k, state[k], f" ; power {pw[k]:.2f}" + ("" if k in todo else ", under the gate, real result not computed"))
    keptl = [k for k in ("H0'", "H1", "H2") if state[k] == "CONFIRMED"]
    say(f"  kept by the loop: {', '.join(keptl) if keptl else 'nothing'} ; steps without answer: {', '.join(k for k in NAMES if state[k] == 'UNINFORMATIVE') or 'none'}")
    say("  a kept term is one line in the register at the level of this test ; nothing enters the dual model ; an association with a surrogate endpoint in one trial, "
        "arms open at different times, controls pooled over years ; no statement about any treatment or person")
    say(f"  CPU time of this run: {time.process_time() - t0:.0f} s")
    return {"state": state, "res": res, "power": pw, "link": link, "share": share}


def load(data, files=FILES):
    """Checksums, then annotation without the outcome, then the eleven genes."""
    found = {}
    for name in files:
        with open(data / name, "rb") as h:
            found[name] = digest(h)
    if not k0(found, files):
        return None
    samples = []
    for name in files:
        if "series_matrix" in name:
            with gzip.open(data / name, "rt", encoding="utf-8", errors="replace") as h:
                samples += read_matrix(h)
    samples, dup = one_per_patient(samples, REG["platform"])
    with gzip.open(data / EXPR, "rt", encoding="utf-8", errors="replace") as h:
        cols, got = read_expr(h, set(GENES))
    say(f"  samples kept: {len(samples)} ; patients with two samples: {dup} (the {REG['platform']} sample is kept) ; expression columns {len(cols)} ; genes found {len(got)} of {len(GENES)}")
    return samples, cols, got


def real_outcome(data, ids, files=FILES):
    samples = []
    for name in files:
        if "series_matrix" in name:
            with gzip.open(data / name, "rt", encoding="utf-8", errors="replace") as h:
                samples += read_matrix(h, outcome=True)
    samples, _ = one_per_patient(samples, REG["platform"])
    if [s["patient id"] for s in samples] != ids:
        return None
    return outcome_of(samples)


def real_run(data, files=FILES, reg=REG, **kw):
    """From the files to the verdicts. main() calls it with the registered values ; the self-test calls it on simulated files."""
    got = load(data, files)
    if got is None:
        return stop("K0: a downloaded file is not the registered one")
    d, why = build(*got)
    if d is None:
        safeguard("K1", False, why)
        return stop("K1: the files are not as registered")
    return run(d, lambda: real_outcome(data, d["ids"], files), reg, **kw)


def main() -> int:
    header()
    try:
        real_run(Path([a for a in sys.argv[1:] if not a.startswith("--")][0]))
    finally:
        LOG.parent.mkdir(exist_ok=True)
        LOG.write_text("\n".join(OUT) + "\n")
    return 0


def calibrate(d, rate, n_thr, n_eval, seed=SEED):
    """Self-test only: the three steps of the loop on worlds with nothing to find ; share of worlds where something is kept."""
    rng = np.random.default_rng([seed, 3000])
    p0 = prob(lin0(d), rate)
    loop = ("H0'", "H1", "H2")

    def one():
        y = (rng.random(d["n"]) < p0).astype(float)
        F = folds(d["arm"], y)
        return {k: step(k, d, y, F, "logit") for k in loop}, competitor(d, y, F)

    null = [one() for _ in range(n_thr)]
    q = {k: float(np.quantile([r[k]["delta"] for r, _ in null], q_of(k))) for k in loop}
    hits = np.array([[kept(k, r[k], c, q[k]) for k in loop] for r, c in (one() for _ in range(n_eval))])
    return float(hits.any(axis=1).mean()), dict(zip(loop, hits.mean(axis=0)))


def check_units(d):
    """Self-test only: the registered constants, the keep-if-better bars on made-up numbers, the cells of the three null draws."""
    ok = []
    ok.append(SEED == 32 and (N_FOLD, N_REP) == (5, 4) and N_NULL == 300 and (N_THR, N_SIM) == (300, 200) and GATE == 0.8 and RIDGE == 0.1 and K3_MAX == 0.07)
    ok.append(round(BAR1, 2) == 5.73 and round(BAR3, 2) == 10.24 and round(BAR_KA, 2) == 3.84 and abs(q_of("H1") - (1 - 0.05 / 3)) < 1e-12
              and q_of("H0'") == q_of("H1") == q_of("H2") and q_of("KA") == 0.95)
    ok.append(bar_of("H1") == BAR1 and bar_of("H2") == BAR3 and bar_of("KA") == BAR_KA and bar_of("H0'") is None)
    r = lambda delta, loss, lr, c: {"delta": delta, "loss_b": loss, "lr": lr, "coef": np.array([0.0, c])}
    comp = 0.60
    ok.append(passes("H1", r(0.001, 0.59, BAR1, 0.2), comp) and not passes("H1", r(0.0, 0.59, BAR1 + 1, 0.2), comp) and not passes("H1", r(-0.001, 0.59, BAR1 + 1, 0.2), comp)
              and not passes("H1", r(0.001, 0.60, BAR1 + 1, 0.2), comp) and not passes("H1", r(0.001, 0.59, BAR1 - 0.01, 0.2), comp) and not passes("H1", r(0.001, 0.59, BAR1 + 1, -0.2), comp))
    ok.append(passes("H2", r(0.001, 0.59, BAR3, -0.2), comp) and not passes("H2", r(0.001, 0.59, BAR3 - 0.01, 0.2), comp) and not passes("H2", r(0.001, 0.60, BAR3 + 1, 0.2), comp)
              and not passes("H2", r(0.0, 0.59, BAR3 + 1, 0.2), comp))
    ok.append(passes("H0'", r(0.001, 0.59, -5.0, -0.2), comp) and not passes("H0'", r(0.001, 0.60, 50.0, 0.2), comp) and not passes("H0'", r(0.0, 0.59, 50.0, 0.2), comp))
    ok.append(passes("KA", r(0.001, 0.70, BAR_KA, 0.2), comp) and not passes("KA", r(0.001, 0.59, BAR_KA - 0.01, 0.2), comp) and not passes("KA", r(0.001, 0.59, BAR_KA + 1, -0.2), comp)
              and not passes("KA", r(0.0, 0.59, BAR_KA + 1, 0.2), comp))
    ok.append(kept("H1", r(0.001, 0.59, BAR1, 0.2), comp, 0.0009) and not kept("H1", r(0.001, 0.59, BAR1, 0.2), comp, 0.001) and not kept("H1", r(0.001, 0.60, BAR1, 0.2), comp, 0.0))
    say(f"  registered constants and the keep-if-better bars on made-up numbers (gain, competitor with a tie, likelihood ratio, sign, null bar): {all(ok)}")
    rng = np.random.default_rng([SEED, 4000])
    same = lambda a, b, cells: all(sorted(a[cells == c]) == sorted(b[cells == c]) for c in np.unique(cells))
    one = lambda cells, keys: len(set(zip(*[d[k] for k in keys]))) == len(set(cells)) == len(set(zip(cells, *[d[k] for k in keys])))
    zk, z1, a2 = null_draw("KA", rng, d), null_draw("H1", rng, d), null_draw("H2", rng, d)
    c = [one(d["cell"], ("hr", "her2", "mp", "plat")), one(d["cell_ka"], ("hr", "her2", "plat")),
         same(a2, d["arm"], d["cell"]) and int((a2 != d["arm"]).sum()) > 100,
         same(z1, d["z"], d["cell"]) and int((z1 != d["z"]).sum()) > 100,
         same(zk, d["z"], d["cell_ka"]) and not same(zk, d["z"], d["cell"])]
    say(f"  null draws: cells are subtype x array type {c[0]} and HR x HER2 x array type {c[1]} ; H2 arm labels stay inside their cell {c[2]} ; "
        f"H1 score stays inside its cell {c[3]} ; KA score stays inside HR x HER2 x array type and crosses MammaPrint class {c[4]}")
    return ok + c


# ---------------------------------------------------------------- self-test, simulated data only
SIM_ARMS = [(CONTROL, 210, None, 0.6), ("veliparib-carboplatin", 71, 0, 0.0), ("neratinib", 114, None, 0.0), ("MK-2206", 94, None, 0.75),
            ("ganitumab", 106, 0, 0.9), ("ganetespib", 93, 0, 1.0), ("trebananib", 134, None, 0.7), ("T-DM1-pertuzumab", 52, 1, 1.0),
            ("pertuzumab", 44, 1, 1.0), ("pembrolizumab", 69, 0, 1.0)]
SIM_LABEL = {CONTROL: ("Paclitaxel", "Paclitaxel + Trastuzumab"), "veliparib-carboplatin": ("Paclitaxel + ABT 888 + Carboplatin",) * 2,
             "neratinib": ("Paclitaxel + Neratinib",) * 2, "MK-2206": ("Paclitaxel + MK-2206", "Paclitaxel + MK-2206 + Trastuzumab"),
             "ganitumab": ("Paclitaxel + Ganitumab",) * 2, "ganetespib": ("Paclitaxel + Ganetespib",) * 2,
             "trebananib": ("Paclitaxel + AMG 386", "Paclitaxel + AMG 386 + Trastuzumab"), "T-DM1-pertuzumab": ("T-DM1 + Pertuzumab",) * 2,
             "pertuzumab": ("Paclitaxel + Pertuzumab + Trastuzumab",) * 2, "pembrolizumab": ("Paclitaxel + Pembrolizumab",) * 2}


def sim_design(rng, mult=1):
    """Simulated patients: published arm sizes, arms closed to some HER2 classes, two array types, a score tied to MammaPrint class."""
    sub = [((1, 0), 0.38, 0.28), ((0, 0), 0.37, 0.84), ((0, 1), 0.09, 0.55), ((1, 1), 0.16, 0.15)]
    arm, hr, her2, mp, plat = [], [], [], [], []
    for name, n, only, p_plat in SIM_ARMS:
        ok = [s for s in sub if only is None or s[0][1] == only]
        w = np.array([s[1] for s in ok]) / sum(s[1] for s in ok)
        for i in rng.choice(len(ok), size=n * mult, p=w):
            arm.append(name)
            hr.append(ok[i][0][0])
            her2.append(ok[i][0][1])
            mp.append(float(rng.random() < ok[i][2]))
            plat.append(float(rng.random() < p_plat))
    d = {"arm": np.array(arm), "hr": np.array(hr, float), "her2": np.array(her2, float), "mp": np.array(mp), "plat": np.array(plat)}
    d["raw"] = 9.0 + 0.6 * (0.9 * d["mp"] - 0.5 * d["hr"] + 0.2 * d["plat"] + rng.normal(size=len(arm)))
    d["ids"] = [str(100000 + i) for i in range(len(arm))]
    return finish(d)


def sim_reg(d, y):
    """The 'published numbers' of a simulated world are its own."""
    sh = {"HR+HER2-": np.mean((d["hr"] == 1) & (d["her2"] == 0)), "HR-HER2-": np.mean((d["hr"] == 0) & (d["her2"] == 0)),
          "HR-HER2+": np.mean((d["hr"] == 0) & (d["her2"] == 1)), "HR+HER2+": np.mean((d["hr"] == 1) & (d["her2"] == 1)), "MP2": np.mean(d["mp"] == 1)}
    c = d["arm"] == CONTROL
    return {"n": d["n"], "arms": {a: (n,) for a, n in d["sizes"].items()}, "shares": {k: round(100 * v) for k, v in sh.items()},
            "pcr": (100 * y.mean() - 1.5, 100 * y.mean() + 1.5), "k2": (round(100 * y[c].mean()), round(100 * y[~c].mean()), 2.0), "platform": REG["platform"]}


def sim_files(d, y, rng):
    """The simulated world written as the lines of two series-matrix files and one expression file, one patient on both array types."""
    lab = [SIM_LABEL[a][int(h)] for a, h in zip(d["arm"], d["her2"])]
    plat = ["GPL20078" if p else "GPL30493" for p in d["plat"]]
    title = [f"ISPY2_{i}" for i in d["ids"]]
    rows = list(zip(title, d["ids"], d["hr"], d["her2"], d["mp"], y, lab, plat))
    j = int(np.flatnonzero(d["plat"] == 1)[5])
    dup = rows[j]
    rows[j] = (dup[0] + "-" + dup[7],) + dup[1:]
    other = "GPL30493" if dup[7] == "GPL20078" else "GPL20078"
    rows.append((dup[0] + "-" + other,) + dup[1:7] + (other,))
    mats = {}
    for pl in ("GPL20078", "GPL30493"):
        r = [x for x in rows if x[7] == pl]
        q = lambda v: "\t".join(f'"{s}"' for s in v)
        mats[pl] = ["!Series_title\t\"simulated\"\n", "!Sample_title\t" + q(x[0] for x in r) + "\n", "!Sample_platform_id\t" + q(pl for _ in r) + "\n"] + [
            "!Sample_characteristics_ch1\t" + q(f"{k}: {x[j] if isinstance(x[j], str) else int(x[j])}" for x in r) + "\n"
            for k, j in (("patient id", 1), ("tissue", 7), ("hr", 2), ("her2", 3), ("mp", 4), ("pcr", 5), ("arm", 6))]
    ids = [x[0].replace("ISPY2_", "") for x in rows]
    raw = np.append(d["raw"], d["raw"][j] + 0.3)
    order = rng.permutation(len(ids))
    expr = ["\t".join(ids[i] for i in order) + "\n", "OTHER1\t" + "\t".join("7.1" for _ in order) + "\n"]
    for g in GENES:
        expr.append(g + "\t" + "\t".join(f"{raw[i] + rng.normal(scale=1e-4):.6f}" for i in order) + "\n")
    return mats, expr


def selftest() -> int:
    t0 = time.process_time()
    existed = LOG.exists() and LOG.stat().st_mtime_ns
    ok, rng = [], np.random.default_rng(SEED)
    header()
    say("SELF-TEST on simulated data only ; no real file is opened ; no log is written")

    say("CHECK A (fitting, folds, shuffles, checksums)")
    x = (rng.random(4000) < 0.4).astype(float)
    y = (rng.random(4000) < np.where(x == 1, 0.5, 0.2)).astype(float)
    X = np.column_stack([np.ones(4000), x])
    b, ll = fit(X, y, "logit", np.zeros(2))
    lor = np.log(y[x == 1].mean() / (1 - y[x == 1].mean())) - np.log(y[x == 0].mean() / (1 - y[x == 0].mean()))
    bc, llc = fit(X, y, "cloglog", np.zeros(2))
    say(f"  logistic fit against the closed form of a 2 x 2 table: {b[1]:.6f} for {lor:.6f} ; the two links give the same likelihood on a saturated table: {ll:.4f}, {llc:.4f}")
    ok.append(abs(b[1] - lor) < 1e-5 and abs(ll - llc) < 1e-4)
    n = 40000
    u = rng.normal(size=n)
    Xu = np.column_stack([np.ones(n), u])
    yc = (rng.random(n) < inv("cloglog", -1.0 + 0.8 * u)[0]).astype(float)
    Fu = folds(np.zeros(n, int), yc, n_rep=1)
    bc, _ = fit(Xu, yc, "cloglog", np.zeros(2))
    rc = compare(Xu, np.zeros(2), "logit", Xu, np.zeros(2), "cloglog", yc, Fu)
    yl = (rng.random(n) < inv("logit", -1.0 + 0.8 * u)[0]).astype(float)
    rl = compare(Xu, np.zeros(2), "logit", Xu, np.zeros(2), "cloglog", yl, folds(np.zeros(n, int), yl, n_rep=1))
    say(f"  complementary log-log planted (-1.0, 0.8) on {n} simulated people: recovered ({bc[0]:.3f}, {bc[1]:.3f}) ; out-of-fold gain of that link per 1000: "
        f"{1000 * rc['delta']:+.2f} when it is true, {1000 * rl['delta']:+.2f} when the logistic link is true")
    ok.append(abs(bc[0] + 1.0) < 0.05 and abs(bc[1] - 0.8) < 0.05 and rc["delta"] > 0 > rl["delta"])
    d = sim_design(rng)
    y = (rng.random(d["n"]) < prob(lin0(d), RATE)).astype(float)
    F = folds(d["arm"], y)
    arm2 = shuffle_within(rng, d["arm"], d["cell"])
    same = all(sorted(arm2[d["cell"] == c]) == sorted(d["arm"][d["cell"] == c]) for c in np.unique(d["cell"]))
    say(f"  folds: every patient once per repeat {all(np.bincount(F[r], minlength=N_FOLD).sum() == d['n'] for r in range(N_REP))}, same folds from the same seed {np.array_equal(F, folds(d['arm'], y))}, "
        f"largest minus smallest fold {np.ptp(np.bincount(F[0]))} ; arm labels permuted inside subtype x array type keep every cell's arm counts {same}, labels moved {int((arm2 != d['arm']).sum())}")
    ok.append(np.array_equal(F, folds(d["arm"], y)) and same and (arm2 != d["arm"]).sum() > 100 and np.ptp(np.bincount(F[0])) <= 2)
    dg = digest(io.BytesIO(b"abc"))
    ok.append(dg == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad" and k0({"f": dg}, {"f": dg}))
    ok.append(not k0({"f": dg}, {"f": "0" * 64}) and stop("K0: a downloaded file is not the registered one") is None and OUT[-1] == "E32: UNINFORMATIVE")
    ok += check_units(d)

    say("CHECK B (reading: a simulated world written in the format of the files, one patient on both array types)")
    mats, expr = sim_files(d, y, rng)
    samples = read_matrix(iter(mats["GPL20078"])) + read_matrix(iter(mats["GPL30493"]))
    blind = all("pcr" not in s for s in samples)
    samples, dup = one_per_patient(samples, REG["platform"])
    cols, got = read_expr(iter(expr), set(GENES))
    d2, why = build(samples, cols, got)
    so = one_per_patient(read_matrix(iter(mats["GPL20078"]), True) + read_matrix(iter(mats["GPL30493"]), True), REG["platform"])[0]
    y2 = outcome_of(so)
    o = np.argsort(d["ids"])
    say(f"  {len(samples)} patients from {len(samples) + dup} samples, {dup} patient with two ; outcome absent from the blind reading {blind} ; arms, classes and outcome read back equal "
        f"{bool(np.array_equal(d2['arm'], d['arm'][o]) and np.array_equal(d2['mp'], d['mp'][o]) and np.array_equal(y2, y[o]))} ; score read back, largest gap {np.abs(d2['z'] - d['z'][o]).max():.4f}")
    ok.append(blind and dup == 1 and d2["n"] == d["n"] and np.array_equal(d2["arm"], d["arm"][o]) and np.array_equal(y2, y[o]) and np.abs(d2["z"] - d["z"][o]).max() < 0.01)
    cov = all(np.array_equal(d2[v], d[v][o]) for v in ("hr", "her2", "mp", "plat"))
    say(f"  HR, HER2, MammaPrint class and array type read back equal {cov}")
    ok.append(cov)
    bad, why = build(samples, cols, {k: v for k, v in got.items() if k != "MKI67"})
    ok.append(bad is None and "MKI67" in why and not safeguard("K1", False, why))

    say("CHECK C (the path of the real run, from files to verdicts, on the simulated files of check B written to a temporary folder ; 30 power worlds and 20 null replays only, K3 not applied: not a result)")
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        for name, lines in zip(FILES, (mats["GPL20078"], mats["GPL30493"], expr)):
            with gzip.open(tmp / name, "wt", encoding="utf-8") as h:
                h.writelines(lines)
        sums = {}
        for name in FILES:
            with open(tmp / name, "rb") as h:
                sums[name] = digest(h)
        yr = real_outcome(tmp, d2["ids"], sums)
        ok.append(yr is not None and np.array_equal(yr, y[o]) and real_outcome(tmp, d2["ids"][::-1], sums) is None)
        rc = real_run(tmp, sums, sim_reg(d, y), n_null=20, n_thr=20, n_sim=10, k3_max=1.0)
        ok.append(rc is not None and set(rc["state"]) == set(NAMES) and OUT[-1].startswith("  CPU time"))
        say("  then a file that is not the registered one, and a matrix without one of the eleven genes: no verdict")
        ok.append(real_run(tmp, dict(sums, **{EXPR: "0" * 64}), sim_reg(d, y)) is None and "K0" in OUT[-2] and OUT[-3].startswith("[FAIL] K0"))
        with gzip.open(tmp / EXPR, "wt", encoding="utf-8") as h:
            h.writelines(l for l in expr if not l.startswith("MKI67\t"))
        with open(tmp / EXPR, "rb") as h:
            sums = dict(sums, **{EXPR: digest(h)})
        ok.append(real_run(tmp, sums, sim_reg(d, y)) is None and "K1" in OUT[-2] and "MKI67" in OUT[-3])

    eff_st = {"score": EFFECT["score"], "inter": float(np.log(4.0)), "link": 1.0}
    say("WORLD 1 (planted: odds x 1.5 per SD of the score ; odds ratio x 4 in the largest experimental arm, a self-test size ; logistic link true)")
    z, big = d["z"], (d["arm"] == d["top3"][0]).astype(float)
    y1 = (np.random.default_rng([SEED, 1]).random(d["n"]) < prob(lin0(d) + eff_st["score"] * z + eff_st["inter"] * z * big, RATE)).astype(float)
    r1 = run(d, lambda: y1, sim_reg(d, y1), eff=eff_st)
    ok.append(r1 is not None and r1["state"]["KA"] == "CONFIRMED" and r1["state"]["H1"] == "CONFIRMED" and r1["state"]["H2"] == "CONFIRMED")
    ok.append(r1 is not None and 0.15 < r1["res"]["H1"]["coef"][-1] < 0.75 and r1["res"]["H2"]["coef"][-3] > 0.6)

    say("WORLD 2 (nothing planted on the score: MammaPrint class acts, the score adds nothing to it ; logistic link true)")
    y2w = (np.random.default_rng([SEED, 2]).random(d["n"]) < prob(lin0(d), RATE)).astype(float)
    r2 = run(d, lambda: y2w, sim_reg(d, y2w), eff=eff_st)
    ok.append(r2 is not None and r2["state"]["H1"] == "REFUTED" and r2["state"]["H2"] == "REFUTED" and r2["state"]["H0'"] != "CONFIRMED")

    say("WORLD 3 (world 1 read with the registered sizes: the power gate decides which steps are read)")
    called = []
    r3 = run(d, lambda: (called.append(1), y1)[1], sim_reg(d, y1))
    for k in NAMES:
        ok.append(r3 is not None and (r3["power"][k] >= GATE) == (k in r3["res"]) and (r3["state"][k] == "UNINFORMATIVE") == (r3["power"][k] < GATE))
    ok.append(len(called) == 1)

    say("WORLD 4 (an arm count that is not the published one: K1 must stop the run before the outcome is opened)")
    reg4 = sim_reg(d, y1)
    reg4["arms"] = dict(reg4["arms"], neratinib=(113,))
    called = []
    r4 = run(d, lambda: (called.append(1), y1)[1], reg4)
    ok.append(r4 is None and not called and OUT[-1] == "E32: UNINFORMATIVE" and "K1" in OUT[-2])

    say("WORLD 5 (published shares H0 cannot reproduce: K2 must stop the run, no verdict ; then an unreadable outcome ; power from 30 worlds only, not a result)")
    reg5 = sim_reg(d, y1)
    reg5["k2"] = (reg5["k2"][0] + 9, reg5["k2"][1], 2.0)
    r5 = run(d, lambda: y1, reg5, n_thr=20, n_sim=10)
    ok.append(r5 is None and OUT[-1] == "E32: UNINFORMATIVE" and "K2" in OUT[-2] and not any(l.startswith(("H1 (", "H2 (", "KA (")) for l in OUT[-8:]))
    r6 = run(d, lambda: None, sim_reg(d, y1), n_thr=20, n_sim=10)
    ok.append(r6 is None and OUT[-1] == "E32: UNINFORMATIVE")

    say("WORLD 6 (stops and branches not met above ; 30 power worlds and 20 null replays only, not a result). Overall pCR outside the registered range: K1 must stop the run")
    reg6 = sim_reg(d, y1)
    reg6["pcr"] = (reg6["pcr"][0] + 5, reg6["pcr"][1] + 5)
    r7 = run(d, lambda: y1, reg6, n_thr=20, n_sim=10)
    ok.append(r7 is None and OUT[-1] == "E32: UNINFORMATIVE" and "K1" in OUT[-2] and OUT[-3].startswith("[FAIL] K1 overall pCR"))
    say("  then a K3 limit that no loop can meet: K3 must stop the run, no verdict")
    r8 = run(d, lambda: y1, sim_reg(d, y1), n_null=20, n_thr=20, n_sim=10, k3_max=-1.0)
    ok.append(r8 is None and OUT[-1] == "E32: UNINFORMATIVE" and "K3" in OUT[-2] and OUT[-3].startswith("[FAIL] K3") and not any(l.startswith(("H1 (", "H2 (", "KA (", "H0' (")) for l in OUT[-8:]))
    say("  then the gate set to zero and K3 not applied, so that all four steps are read, the link step and its null loops included")
    r9 = run(d, lambda: y1, sim_reg(d, y1), n_null=20, n_thr=20, n_sim=10, gate=0.0, k3_max=1.0)
    ok.append(r9 is not None and set(r9["res"]) == set(NAMES) and all(s in ("CONFIRMED", "REFUTED") for s in r9["state"].values()) and r9["link"] in ("logit", "cloglog"))
    say("  then a gate that no step can pass: four lines UNINFORMATIVE, no result computed")
    r10 = run(d, lambda: y1, sim_reg(d, y1), n_null=20, n_thr=20, n_sim=10, gate=2.0)
    ok.append(r10 is not None and not r10["res"] and all(s == "UNINFORMATIVE" for s in r10["state"].values()))

    say("CALIBRATION (400 simulated worlds with nothing to find, the whole loop on each: logistic link true, no effect of the score, no arm x score)")
    n_keep, per = calibrate(d, RATE, N_THR, 400)
    say("  worlds in which a step is kept: " + " ; ".join(f"{k} {100 * v:.2f} %" for k, v in per.items()) + f" ; worlds in which the loop keeps something: {100 * n_keep:.2f} % (at most 5 %)")
    ok.append(n_keep <= 0.05)
    say("  power at the registered sizes on the simulated design (world 3): " + " ; ".join(f"{k} {r3['power'][k]:.2f}" for k in NAMES))
    ok.append(r3["power"]["H1"] >= GATE)
    ok.append((LOG.exists() and LOG.stat().st_mtime_ns) == existed)
    say(f"  CPU time of the self-test: {time.process_time() - t0:.0f} s")
    say(f"SELFTEST {'PASS' if all(ok) else 'FAIL'} {ok}")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    sys.exit(selftest() if "--selftest" in sys.argv else main())
