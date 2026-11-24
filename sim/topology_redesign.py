#!/usr/bin/env python3
"""E50 -- does the arrangement of T cells (largest H1 persistence, 10-60 um) go with death from breast cancer beyond
simple cell densities?  Redesign of E39 chosen by rule P0 (protocol/POWER-PREFLIGHT.md).  Written by a language model;
not reviewed independently.  Associations only: nothing here is for a person, a diagnosis or a treatment.

Pre-registration: protocol/PREREG-E50-topology-redesign.md
Needs sim/tissue_topology.py (E39: loaders, alpha-complex H1, Cox).  Data: METABRIC IMC (Zenodo 7324285) + cBioPortal brca_metabric,
Basel IMC (Zenodo 4607374).  Downloads nothing.

Usage:  python3 -P sim/topology_redesign.py --selftest
        python3 -P sim/topology_redesign.py --preflight METABRIC_DIR BASEL_DIR      (P0 study only: simulated outcomes, real design)
        python3 -P sim/topology_redesign.py METABRIC_DIR BASEL_DIR                  (one run; log results/topology_redesign_log.txt)
"""
from __future__ import annotations

import os
import sys
import time
import tempfile
from multiprocessing import Pool
from pathlib import Path

sys.dont_write_bytecode = True
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from scipy.stats import chi2, norm  # noqa: E402
import tissue_topology as TT  # noqa: E402   (E39 tool: loaders, h1_alpha, window_stats, block_perm, ripley, mixing, cox, simulate, controls)

OUT = []
LOG = "topology_redesign_log.txt"
SEED = 50
QUICK = "--quick" in sys.argv
# ---------------------------------------------------------------- fixed choices (pre-registration, sections 2-5)
NMIN = 10                         # T cells needed for an image to be scored (E39: 20)
B_NULL = 99
CRIT = float(chi2.ppf(0.95, 1))   # likelihood-ratio bar, 1 df
TOPO_LOGHR = float(np.log(1.25))  # smallest topology effect worth knowing, per SD of the score, beyond the baseline (see section 3)
MIN_B = float(np.log(1.15))       # "adds" also needs an estimated |log-HR| per SD of at least this
DENS_POS = -0.35                  # density positive control: 2 x ln(0.84), sTILs HR 0.84 per 10 points, SD about 20 points (Loi 2019, 10.1200/JCO.18.01010)
DENS_NUIS = -0.25                 # density effect in the other simulated worlds (inside the range 0.93-0.84 per 10 points of the pooled TIL studies)
POWER_MIN, ALPHA_MAX, POS_MIN = 0.80, 0.08, 0.80
RING_CELLS = 48                   # planted ring of the known-answer control (E39: 36; section 4 says why)
HORIZON = TT.HORIZON
EXPECT = {"met_images": 794, "met_patients": 718, "met_cells": 1123466, "met_cc": 581, "met_events": 179,
          "bas_cores": 289, "bas_patients": 281, "bas_cc": 266, "bas_events": 55}
ASSUMED = {k: v for k, v in TT.ASSUMED.items() if k not in ("dens_t", "dens_cd8", "immune", "ki67")}   # nuisance effects, assumed (as E39), shape the worlds only
REAL_CALLS = []                   # every call that sets a feature against a REAL outcome is logged here (the self-test checks the order)


def say(s=""):
    print(s, flush=True)
    OUT.append(s)


# ================================================================ image scores (no outcome)
IM = None


def _score_image(a):
    i, shuf, nn = a
    im = IM[i]
    rng = np.random.default_rng(np.random.SeedSequence([SEED, i, int(shuf)]))
    pos = im["pos"]
    out = {"pid": im["pid"], "N": len(pos), "imm": int(im["imm"].sum()), "tum": int(im["tum"].sum()), "ki": int(im["ki"].sum()), "n_t": int(im["t"].sum())}
    if shuf:
        pos = rng.uniform(pos.min(0), pos.max(0), pos.shape)        # coordinates replaced by uniform ones: counts kept, arrangement destroyed
    else:
        out["ti"], out["ii"] = TT.mixing_pairs(pos, im["tum"], im["imm"])
    if out["n_t"] >= NMIN:
        out["z"] = TT.image_scores(rng, pos, im["t"], nn)[0]
        if not shuf:
            out["rip"] = TT.ripley_logratio(pos, im["t"])
    return out


def image_pass(imgs, shuf=False, nn=B_NULL, procs=1):
    global IM
    IM = imgs
    jobs = [(i, shuf, nn) for i in range(len(imgs))]
    if procs > 1:
        with Pool(procs) as p:
            return p.map(_score_image, jobs, chunksize=4)
    return [_score_image(j) for j in jobs]


def patient_table(recs):
    """one row per patient; the ring score is the mean of the image scores weighted by sqrt(T cells of the image) over all images
    with at least NMIN T cells (patient pooling); Ripley uses the same images; unscored patients get 0 and the indicator low_t."""
    rows = {}
    for r in recs:
        d = rows.setdefault(r["pid"], dict(N=0, imm=0, tum=0, ki=0, ti=0.0, ii=0.0, n=0, z=[], w=[], rip=[]))
        for k in ("N", "imm", "tum", "ki"):
            d[k] += r[k]
        d["ti"] += r.get("ti", 0.0)
        d["ii"] += r.get("ii", 0.0)
        d["n"] += r["n_t"]
        if "z" in r:
            d["z"].append(r["z"])
            d["w"].append(np.sqrt(r["n_t"]))
            if "rip" in r:
                d["rip"].append(r["rip"])
    out = []
    for pid, d in rows.items():
        o = {"pid": pid, "immune": np.log((d["imm"] + .5) / (d["N"] - d["imm"] + .5)), "ki67": np.log((d["ki"] + .5) / (d["tum"] - d["ki"] + .5)),
             "mixing": np.log((d["ti"] + 1) / (d["ii"] + 1)), "dens_t": np.log((d["n"] + .5) / (d["N"] + 1)), "low_t": float(len(d["z"]) == 0),
             "ring_t": float(np.average(d["z"], weights=d["w"])) if d["z"] else 0.0}
        rip = np.mean(d["rip"], 0) if d["rip"] else np.zeros(3)
        for kk, v in zip(TT.RIPLEY_R, rip):
            o[f"rip{int(kk)}_t"] = float(v)
        out.append(o)
    return pd.DataFrame(out)


def base_cols():
    return TT.CC + TT.SPEC_T + ["immune", "dens_t", "ki67", "mixing"] + [f"rip{int(k)}_t" for k in TT.RIPLEY_R] + ["low_t"]


# ================================================================ stratified Cox (one stratum per cohort)
def cox_strat(X, t, e, s, iters=50):
    X = np.asarray(X, float).reshape(len(t), -1)
    p = X.shape[1]
    parts = []
    for g in np.unique(s):
        m = s == g
        o = np.argsort(-t[m], kind="stable")
        tt, ee, XX = t[m][o], e[m][o].astype(bool), X[m][o]
        parts.append((XX, ee, np.searchsorted(-tt, -tt, side="right") - 1))

    def st(b):
        ll, g, H = 0.0, np.zeros(p), np.zeros((p, p))
        for XX, ee, last in parts:
            lp = XX @ b
            m = lp.max()
            w = np.exp(lp - m)
            S0 = np.cumsum(w)[last]
            ll += float((lp[ee] - m - np.log(S0[ee])).sum())
            if p:
                S1 = np.cumsum(w[:, None] * XX, 0)[last]
                S2 = np.cumsum(w[:, None, None] * XX[:, :, None] * XX[:, None, :], 0)[last]
                mu = S1[ee] / S0[ee][:, None]
                g += (XX[ee] - mu).sum(0)
                H -= (S2[ee] / S0[ee][:, None, None] - mu[:, :, None] * mu[:, None, :]).sum(0)
        return ll, g, H
    b = np.zeros(p)
    ll, g, H = st(b)
    ok = True
    for _ in range(iters):
        if not p:
            break
        try:
            step = np.linalg.solve(H, -g)
        except np.linalg.LinAlgError:
            ok = False
            break
        sc = 1.0
        while sc > 1e-4:
            nb = b + sc * step
            nll, ng, nH = st(nb)
            if nll >= ll - 1e-10:
                break
            sc /= 2
        if sc <= 1e-4:
            break
        conv = abs(nll - ll) < 1e-9
        b, ll, g, H = nb, nll, ng, nH
        if conv:
            break
    try:
        cov = np.linalg.inv(-H) if p else np.zeros((0, 0))
    except np.linalg.LinAlgError:
        cov, ok = np.full((p, p), np.nan), False
    if p and (not np.all(np.isfinite(b)) or np.abs(b).max() > 15):
        ok = False
    return {"b": b, "cov": cov, "ll": ll, "ok": ok}


def pooled_test(Dm, Db, base, extra):
    """stratified Cox (cohort = stratum) on both cohorts: likelihood ratio of base+extra against base, 1 df.
    holds = LR above the 0.95 chi-square quantile ; adds = holds and the per-SD |log-HR| of the extra column is at least MIN_B."""
    cols = [c for c in base if Dm[c].std() > 0 and Db[c].std() > 0]
    X = np.vstack([Dm[cols + extra].to_numpy(float), Db[cols + extra].to_numpy(float)])
    t = np.r_[Dm.time.to_numpy(float), Db.time.to_numpy(float)]
    e = np.r_[Dm.event.to_numpy(float), Db.event.to_numpy(float)]
    s = np.r_[np.zeros(len(Dm)), np.ones(len(Db))]
    f0, f1 = cox_strat(X[:, :len(cols)], t, e, s), cox_strat(X, t, e, s)
    L = 2 * (f1["ll"] - f0["ll"])
    b, se = float(f1["b"][-1]), float(np.sqrt(f1["cov"][-1, -1]))
    ok = bool(f0["ok"] and f1["ok"])
    return {"lr": float(L), "b": b, "se": se, "ok": ok, "p": len(cols) + len(extra), "holds": bool(ok and L > CRIT), "adds": bool(ok and L > CRIT and abs(b) >= MIN_B)}


def cohort_fit(D, base, col):
    """one cohort alone (read-out): coefficient per SD with a Wald interval"""
    cols = TT.usable(D, base)
    f = TT.fit(D, cols + [col])
    b, se = float(f["b"][-1]), float(np.sqrt(f["cov"][-1, -1]))
    return {"b": b, "se": se, "lo": b - 1.96 * se, "hi": b + 1.96 * se, "ok": f["ok"]}


def k2_ok(agree):
    """K2: the two sources of the METABRIC outcome agree on at least 99 % of the shared patients (event and time within half a year)."""
    return bool(agree["shared"] > 0 and agree["same_event"] >= 0.99 * agree["shared"] and agree["time_within_half_year"] >= 0.99 * agree["shared"])


def same_sign(a, b):
    return bool(np.sign(a) == np.sign(b) and a != 0)


def verdict(gates_ok, safeguards_ok, test):
    if not (gates_ok and safeguards_ok):
        return "UNINFORMATIVE"
    return "CONFIRMED" if test["adds"] else "REFUTED"


# ================================================================ simulated worlds on the real design (no real outcome)
def world_effects(ring_b, dens_b):
    eff = dict(ASSUMED)
    eff["ki67"], eff["immune"], eff["dens_t"] = 0.20, -0.10, dens_b
    if ring_b:
        eff["ring_t"] = ring_b
    return eff


def sim_pair(rng, Dm, Db, eff, pools):
    em, eb, pm, pb = pools
    Sm = TT.simulate(rng, Dm, eff, em, pm)
    Sb = TT.simulate(rng, Db, {k: v for k, v in eff.items() if not k.startswith(("pam_", "ic_"))}, eb, pb)
    return Sm, Sb


def power_study(rng, Dm, Db, n_worlds, topo=TOPO_LOGHR, dens_pos=DENS_POS, dens_nuis=DENS_NUIS):
    """-> dict of rates.  d2: topology effect `topo` planted on the real ring score, density effect dens_nuis, 'adds' rate.
    d2_lr: the likelihood-ratio rate alone.  alpha_dens: density effect only (topology column real, no topology effect).
    alpha_shuf: same outcome, the TESTED column is the shuffled-coordinates score.  alpha_null: no effect at all.
    dens: positive control, the density feature at dens_pos tested beyond the other baseline columns."""
    pools = (int(Dm.event.sum()), int(Db.event.sum()), TT.censor_pool(Dm), TT.censor_pool(Db))
    base = base_cols()
    acc = {k: [] for k in ("d2", "d2_lr", "alpha_dens", "alpha_shuf", "alpha_null", "dens")}
    for _ in range(n_worlds):
        Sm, Sb = sim_pair(rng, Dm, Db, world_effects(topo, dens_nuis), pools)
        r = pooled_test(Sm, Sb, base, ["ring_t"])
        acc["d2"].append(r["adds"]); acc["d2_lr"].append(r["holds"])
        Sm, Sb = sim_pair(rng, Dm, Db, world_effects(0.0, dens_nuis), pools)
        acc["alpha_dens"].append(pooled_test(Sm, Sb, base, ["ring_t"])["adds"])
        for D in (Sm, Sb):
            D["ring_real"], D["ring_t"] = D["ring_t"], D["shuf"]
        acc["alpha_shuf"].append(pooled_test(Sm, Sb, base, ["ring_t"])["adds"])
        Sm, Sb = sim_pair(rng, Dm, Db, world_effects(0.0, 0.0), pools)
        acc["alpha_null"].append(pooled_test(Sm, Sb, base, ["ring_t"])["adds"])
        Sm, Sb = sim_pair(rng, Dm, Db, world_effects(0.0, dens_pos), pools)
        acc["dens"].append(pooled_test(Sm, Sb, [c for c in base if c != "dens_t"], ["dens_t"])["holds"])
    return {k: float(np.mean(v)) for k, v in acc.items()}


def gates(pw):
    return {"G_D2": pw["d2"] >= POWER_MIN, "G_dens": pw["dens"] >= POWER_MIN,
            "K6_alpha": max(pw["alpha_dens"], pw["alpha_shuf"], pw["alpha_null"]) <= ALPHA_MAX}


# ================================================================ geometry controls (real positions, synthetic labels)
def controls(rng, imgs, n_ctrl, nn=B_NULL):
    """calibration (real labels permuted), planted ring of RING_CELLS, gradients, shuffled-coordinates score against log(n)."""
    TT.RING["n_ring"] = RING_CELLS
    idx = rng.permutation(len(imgs))
    cal, lnn, ring, g2, g4, shz, shn = [], [], [], [], [], [], []
    for i in idx[:n_ctrl]:
        pos, lab = imgs[i]["pos"], imgs[i]["t"]
        if lab.sum() >= NMIN:
            cal.append(TT.image_scores(rng, pos, lab[rng.permutation(len(lab))], nn)[0]); lnn.append(np.log(lab.sum()))
            q = rng.uniform(pos.min(0), pos.max(0), pos.shape)
            shz.append(TT.image_scores(rng, q, lab, nn)[0]); shn.append(np.log(lab.sum()))
        if len(pos) >= 600 and np.ptp(pos[:, 0]) >= 300 and np.ptp(pos[:, 1]) >= 300:
            lb = TT.plant_ring(rng, pos)
            if lb is not None:
                ring.append(TT.image_scores(rng, pos, lb, nn)[0])
        if len(pos) >= 200:
            g2.append(TT.image_scores(rng, pos, TT.plant_gradient(rng, pos, 2), nn)[0])
            g4.append(TT.image_scores(rng, pos, TT.plant_gradient(rng, pos, 4), nn)[0])
    fl = lambda v: float((np.array(v) > TT.FLAG).mean()) if len(v) else float("nan")
    cr = lambda a, b: float(np.corrcoef(a, b)[0, 1]) if len(a) > 2 else float("nan")
    return {"cal": fl(cal), "n_cal": len(cal), "ring": fl(ring), "n_ring": len(ring), "g2": fl(g2), "g4": fl(g4), "shuf": fl(shz), "n_shuf": len(shz),
            "corr_cal": cr(cal, lnn), "corr_shuf": cr(shz, shn)}


def controls_ok(c):
    return bool(c["cal"] <= ALPHA_MAX and c["ring"] >= POS_MIN and c["g2"] <= ALPHA_MAX and c["g4"] <= ALPHA_MAX and c["shuf"] <= ALPHA_MAX
                and abs(c["corr_cal"]) <= 0.10 and abs(c["corr_shuf"]) <= 0.10 and c["n_ring"] >= 20)


# ================================================================ tables
def tables_from(recs_m, recs_b, shuf_m, shuf_b, Cm, Cb):
    Fm, Fb = patient_table(recs_m), patient_table(recs_b)
    Dm, Db, nm = TT.tables(Cm, Fm, Cb, Fb)
    for D, sr in ((Dm, shuf_m), (Db, shuf_b)):
        F = patient_table(sr)[["pid", "ring_t"]].rename(columns={"ring_t": "shuf"})
        v = D[["pid"]].merge(F, on="pid", how="left")["shuf"].fillna(0.0).to_numpy()
        D["shuf"] = (v - v.mean()) / (v.std() if v.std() > 0 else 1.0)
    return Dm, Db, nm


# ================================================================ the analysis
def analyse(rng, imgs_m, Cm, imgs_b, Cb, counts, expect=EXPECT, n_null=B_NULL, n_worlds=400, n_ctrl=600, procs=1, topo=TOPO_LOGHR, preflight_only=False, inject=None, cache=None):
    res = {"stopped": None}
    k1 = all(expect[k] is None or counts.get(k) == expect[k] for k in expect)
    say(f"  K1 counts: {counts} -> {'PASS' if k1 else 'FAIL'}")
    if not k1:
        res["stopped"] = "K1"
        return res
    cand = [im["pos"][im["t"]] for im in imgs_m if im["t"].sum() >= 30][:4]
    k3 = bool(len(cand) >= 1 and TT.euler_check(rng, cand))
    say(f"  K3 alpha-complex H1 against the Euler characteristic recomputed by brute force, T cells of {len(cand)} real images -> {'PASS' if k3 else 'FAIL'}")
    cache = {} if cache is None else cache
    if "c" not in cache:
        cache["c"] = controls(rng, imgs_m, n_ctrl, B_NULL)      # the controls always use the full 99 draws
    c = cache["c"]
    k4 = controls_ok(c)
    say(f"  K4 geometry controls (largest persistence, METABRIC positions, synthetic labels): labels permuted flagged {c['cal']:.3f} of {c['n_cal']} (at most {ALPHA_MAX}) ; "
        f"planted ring of {RING_CELLS} cells found {c['ring']:.3f} of {c['n_ring']} (at least {POS_MIN}) ; gradient x^2 {c['g2']:.3f}, x^4 {c['g4']:.3f} (at most {ALPHA_MAX}) ; "
        f"shuffled coordinates flagged {c['shuf']:.3f} of {c['n_shuf']} (at most {ALPHA_MAX}) ; correlation of the score with log(n): permuted {c['corr_cal']:+.3f}, shuffled {c['corr_shuf']:+.3f} (|r| at most 0.10) -> {'PASS' if k4 else 'FAIL'}")
    if "rm" not in cache:
        cache["rm"], cache["rb"] = image_pass(imgs_m, False, n_null, procs), image_pass(imgs_b, False, n_null, procs)
        cache["sm"], cache["sb"] = image_pass(imgs_m, True, n_null, procs), image_pass(imgs_b, True, n_null, procs)
    Dm, Db, nm = tables_from(cache["rm"], cache["rb"], cache["sm"], cache["sb"], Cm, Cb)
    if inject is not None:                      # SELF-TEST ONLY: replaces the outcome columns by simulated ones (never used on real files)
        Dm, Db = inject(Dm, Db)
    say(f"  features: {len(Dm)} + {len(Db)} patients ; scored (at least {NMIN} T cells in an image): {int((Dm.low_t == 0).sum())} and {int((Db.low_t == 0).sum())} ; "
        f"correlation of the ring score with T density {Dm.ring_t.corr(Dm.dens_t):+.3f} (METABRIC), {Db.ring_t.corr(Db.dens_t):+.3f} (Basel) ; shuffled score with density {Dm.shuf.corr(Dm.dens_t):+.3f}")
    pw = power_study(rng, Dm, Db, n_worlds, topo=topo)
    g = gates(pw)
    say(f"  G_D2 topology effect log-HR {topo:.3f} per SD planted on the real design (density {DENS_NUIS}), {n_worlds} worlds: topology adds in {pw['d2']:.3f} (likelihood ratio alone {pw['d2_lr']:.3f}) -> {'PASS' if g['G_D2'] else 'FAIL'} (at least {POWER_MIN})")
    say(f"  G_dens known answer, density feature log-HR {DENS_POS} per SD (published size) detected beyond the other baseline columns in {pw['dens']:.3f} -> {'PASS' if g['G_dens'] else 'FAIL'} (at least {POWER_MIN})")
    say(f"  K6 false positives, topology 'adds' when it does not: outcome driven by density only {pw['alpha_dens']:.3f} ; same, tested column = shuffled-coordinates score {pw['alpha_shuf']:.3f} ; no effect at all {pw['alpha_null']:.3f} -> {'PASS' if g['K6_alpha'] else 'FAIL'} (each at most {ALPHA_MAX})")
    res.update({"k3": k3, "k4": k4, "pw": pw, "gates": g, "controls": c, "tables": (Dm, Db, nm)})
    gates_ok, safe_ok = all(g.values()), bool(k3 and k4)
    if preflight_only:
        return res
    if not (gates_ok and safe_ok):
        say("  a gate or a safeguard failed: the real outcome is NOT read")
        res["verdict"] = "UNINFORMATIVE"
        return res
    REAL_CALLS.append("pooled")
    base = base_cols()
    test = pooled_test(Dm, Db, base, ["ring_t"])
    REAL_CALLS.append("readouts")
    cm, cb = cohort_fit(Dm, base, "ring_t"), cohort_fit(Db, base, "ring_t")
    say(f"  D2 pooled (cohort = stratum), ring score beyond the baseline (clinical, ER, HER2, immune fraction, T density, Ki-67, mixing, Ripley, indicator): LR {test['lr']:.2f} (bar {CRIT:.2f}), "
        f"log-HR per SD {test['b']:+.3f} (se {test['se']:.3f}), HR {np.exp(test['b']):.3f} [{np.exp(test['b'] - 1.96 * test['se']):.3f}, {np.exp(test['b'] + 1.96 * test['se']):.3f}] ; |log-HR| needed {MIN_B:.3f} -> "
        f"{'ADDS' if test['adds'] else 'DOES NOT ADD'}")
    say(f"  read-outs (no verdict): METABRIC alone log-HR {cm['b']:+.3f} [{cm['lo']:+.3f}, {cm['hi']:+.3f}] ; Basel alone {cb['b']:+.3f} [{cb['lo']:+.3f}, {cb['hi']:+.3f}] ; same sign {same_sign(cm['b'], cb['b'])}")
    res["test"], res["cm"], res["cb"] = test, cm, cb
    res["verdict"] = verdict(gates_ok, safe_ok, test)
    say(f"E50 D2: {res['verdict']}")
    return res


def main(argv):
    t0 = time.process_time()
    pre = "--preflight" in argv
    a = [x for x in argv if not x.startswith("--")]
    if len(a) != 2:
        print(__doc__)
        return 2
    log = HERE.parent / "results" / LOG
    if not pre and log.exists():
        print("one run only: the log exists"); return 3
    rng = np.random.default_rng(SEED)
    say("E50 -- THE ARRANGEMENT OF T CELLS IN BREAST TUMOURS AND DEATH FROM BREAST CANCER BEYOND CELL DENSITIES (written by a language model, not reviewed independently ; associations in tissue, NOTHING HERE IS FOR DIAGNOSIS OR TREATMENT)")
    imgs_m, Cm, cnt_m, agree = TT.load_metabric(a[0])
    imgs_b, Cb, cnt_b = TT.load_basel(a[1])
    cnt = {**cnt_m, **cnt_b}
    k2 = k2_ok(agree)
    say(f"  K2 the two sources of the outcome agree (outcome against outcome): {agree} -> {'PASS' if k2 else 'FAIL'}")
    if not k2:
        say("E50 D2: UNINFORMATIVE"); return 1
    res = analyse(rng, imgs_m, Cm, imgs_b, Cb, cnt, procs=int(os.environ.get("E50_PROCS", "6")), preflight_only=pre)
    say(f"  processor time of the run: {(time.process_time() - t0) / 60:.1f} minutes (main process)")
    if not pre:
        log.write_text("\n".join(OUT) + "\n")
    return 0


# ================================================================ self-test (simulated tissue and outcomes only)
def fake_cohort(rng, n, cohort, ring_loghr, dens_loghr, prev=0.4):
    """n patients, 1-2 images each (E39 simulated tissue) ; latent ring status drives tissue AND (ring_loghr) the hazard ; T density drives the hazard (dens_loghr)."""
    imgs, rows = [], []
    for p in range(n):
        ring = rng.random() < prev
        nT = []
        for _ in range(int(rng.integers(1, 3))):
            pos, t, cd8, imm, tum, ki = TT.sim_image(rng, ring)
            imgs.append({"pid": f"{cohort}{p}", "pos": pos, "t": t, "cd8": cd8, "imm": imm, "tum": tum, "ki": ki})
            nT.append(t.sum() / len(t))
        dz = (np.mean(nT) - 0.045) / 0.012
        rows.append((f"{cohort}{p}", ring, dz))
    return imgs, rows


def fake_clinical(rng, rows, ring_loghr, dens_loghr, cohort):
    n = len(rows)
    ring = np.array([r[1] for r in rows], float)
    dz = np.array([r[2] for r in rows], float)
    nodes = rng.integers(0, 4, n).astype(float)
    lp = 0.4 * nodes + ring_loghr * ring + dens_loghr * dz
    T = rng.exponential(1.0, n) / (0.006 * np.exp(lp))
    Cn = rng.uniform(60, 180, n)
    t = np.minimum(T, Cn)
    C = pd.DataFrame({"pid": [r[0] for r in rows], "age": rng.normal(60, 10, n), "size": rng.normal(3, .4, n), "nodes": nodes, "grade": rng.integers(1, 4, n).astype(float),
                      "er": (rng.random(n) < .7).astype(float), "her2": (rng.random(n) < .2).astype(float),
                      "event": (T <= Cn).astype(float), "time": np.minimum(t, HORIZON)})
    if cohort == "m":
        C["pam50"] = rng.choice(["LumA", "LumB", "Basal"], n)
        C["intclust"] = rng.choice(["a", "b", "c"], n)
    return C


def selftest() -> int:
    t0 = time.process_time()
    rng = np.random.default_rng(SEED + 1000)
    ok = {}
    say("E50 SELF-TEST (simulated tissue and simulated outcomes only ; no real file is opened)")
    # 1 stratified Cox: one stratum equals the plain Cox; two strata with different baselines recover a common coefficient that pooling hides
    n = 1500
    X = rng.normal(size=(n, 2))
    s = (rng.random(n) < .5).astype(float)
    T = rng.exponential(1 / (np.where(s == 1, 0.30, 0.02) * np.exp(X @ np.array([0.5, 0.0]))))
    C = rng.uniform(0, 80, n)
    t, e = np.minimum(T, C), (T <= C)
    f1 = cox_strat(X, t, e, np.zeros(n))
    f0 = TT.cox(X, t, e)
    f2 = cox_strat(X, t, e, s)
    ok["stratified Cox with one stratum = plain Cox"] = bool(np.allclose(f1["b"], f0["b"], atol=1e-6) and abs(f1["ll"] - f0["ll"]) < 1e-6)
    z = (f2["b"] - np.array([0.5, 0.0])) / np.sqrt(np.diag(f2["cov"]))
    ok["stratified Cox recovers the planted coefficient (strata with different baselines)"] = bool(np.all(np.abs(z) < 3.5) and f2["ok"])
    say(f"  stratified Cox: one stratum b {np.round(f1['b'], 4).tolist()} against plain {np.round(f0['b'], 4).tolist()} ; two strata b {np.round(f2['b'], 3).tolist()} (planted 0.5, 0), z {np.round(z, 2).tolist()}")
    # 2 the LR test: positive (planted column) and negative (null column) on hand-made data; the 'adds' magnitude bar
    cols = {"age": rng.normal(size=n), "x": X[:, 0], "y": X[:, 1]}
    Dm = pd.DataFrame({**cols, "time": t, "event": e.astype(float)}).iloc[:750].reset_index(drop=True)
    Db = pd.DataFrame({**cols, "time": t, "event": e.astype(float)}).iloc[750:].reset_index(drop=True)
    pos_, neg_ = pooled_test(Dm, Db, ["age", "y"], ["x"]), pooled_test(Dm, Db, ["age", "x"], ["y"])
    ok["pooled test: planted column adds (positive control)"] = pos_["adds"] and pos_["holds"]
    ok["pooled test: null column does not hold (negative control)"] = not neg_["holds"]
    tiny = pd.DataFrame({"time": t[:750], "event": e[:750].astype(float), "age": rng.normal(size=750), "x": 0.12 * X[:750, 0] + rng.normal(size=750) * 0.0})
    # a column with a real but tiny effect: LR can hold while |b| is below the bar -> does not 'add'
    X2 = rng.normal(size=(6000, 1))
    T2 = rng.exponential(1 / (0.02 * np.exp(0.08 * X2[:, 0])))
    C2 = rng.uniform(0, 120, 6000)
    D2 = pd.DataFrame({"time": np.minimum(T2, C2), "event": (T2 <= C2).astype(float), "age": rng.normal(size=6000), "x": X2[:, 0]})
    r_small = pooled_test(D2.iloc[:3000].reset_index(drop=True), D2.iloc[3000:].reset_index(drop=True), ["age"], ["x"])
    ok["pooled test: a real but tiny effect (log-HR 0.08) holds in LR but does not 'add' (magnitude bar)"] = r_small["holds"] and not r_small["adds"] and abs(r_small["b"]) < MIN_B
    say(f"  pooled test: planted LR {pos_['lr']:.1f} b {pos_['b']:+.2f} adds {pos_['adds']} ; null LR {neg_['lr']:.2f} holds {neg_['holds']} ; tiny effect LR {r_small['lr']:.1f} b {r_small['b']:+.3f} holds {r_small['holds']} adds {r_small['adds']}")
    # 3 verdict rules
    T_ok, T_no = {"adds": True}, {"adds": False}
    ok["verdict rules"] = (verdict(True, True, T_ok) == "CONFIRMED" and verdict(True, True, T_no) == "REFUTED" and verdict(False, True, T_ok) == "UNINFORMATIVE"
                           and verdict(True, False, T_ok) == "UNINFORMATIVE" and verdict(False, False, T_no) == "UNINFORMATIVE")
    ok["gate rule: all three gates needed"] = (all(gates({"d2": .85, "dens": .85, "alpha_dens": .05, "alpha_shuf": .05, "alpha_null": .05}).values())
                                               and not gates({"d2": .79, "dens": .85, "alpha_dens": .05, "alpha_shuf": .05, "alpha_null": .05})["G_D2"]
                                               and not gates({"d2": .85, "dens": .79, "alpha_dens": .05, "alpha_shuf": .05, "alpha_null": .05})["G_dens"]
                                               and not gates({"d2": .85, "dens": .85, "alpha_dens": .05, "alpha_shuf": .09, "alpha_null": .05})["K6_alpha"])
    # 4 the controls on simulated tissue: the function of the real run
    imgs = []
    for _ in range(200):
        p = TT.sim_tissue(rng, float(rng.uniform(360, 560)))
        lb = np.zeros(len(p), bool)
        lb[rng.choice(len(p), int(rng.integers(20, 150)), replace=False)] = True
        imgs.append({"pos": p, "t": lb})
    TT.RING.update(dict(n_rest=24))
    c_ok = controls(rng, imgs, 200, 49)
    say(f"  controls on simulated tissue: {c_ok}")
    ok["controls: calibration, planted ring found, gradients and shuffled coordinates not flagged -> controls_ok"] = controls_ok(c_ok)
    bad = dict(c_ok, ring=0.5, n_ring=100, cal=0.02, g2=0.02, g4=0.02, shuf=0.02, corr_cal=0.0, corr_shuf=0.0)
    ok["controls_ok refuses a ring found in 0.5 (negative control)"] = not controls_ok(bad)
    ok["controls_ok refuses shuffled coordinates flagged in 0.20"] = not controls_ok(dict(bad, ring=0.9, shuf=0.2))
    ok["controls_ok accepts a clean set"] = controls_ok(dict(bad, ring=0.9))
    if not QUICK:                 # --selftest --quick (audit tool for mutation runs) skips the whole-analysis worlds ; the registered self-test is the full one
        # 5 whole analysis on made-up cohorts: four worlds, simulated tissue (small)
        im_m, rows_m = fake_cohort(rng, 230, "m", 0.9, 0.0)
        im_b, rows_b = fake_cohort(rng, 170, "b", 0.9, 0.0)
        cnt = {"met_images": len(im_m)}
        cache = {"c": c_ok}          # K4 of the made-up worlds = the controls just run on made-up tissue (a regular lattice flags gradients more than real tissue: see controls above)

        def sim_outcome(eff):
            def f(Dm_, Db_):
                pools = (int(Dm_.event.sum()), int(Db_.event.sum()), TT.censor_pool(Dm_), TT.censor_pool(Db_))
                return sim_pair(rng, Dm_, Db_, eff, pools)
            return f

        def world(Cm_, Cb_, inject, topo_gate):
            REAL_CALLS.clear()
            res = analyse(rng, im_m, Cm_, im_b, Cb_, cnt, expect={"met_images": len(im_m)}, n_null=39, n_worlds=200, n_ctrl=400, topo=topo_gate, inject=inject, cache=cache)
            return res, list(REAL_CALLS)
        say("  --- whole analysis on made-up cohorts (230 + 170 patients, simulated tissue with a latent ring in 40 %), gate effect enlarged to log-HR 0.7 for this small design ---")
        C0m, C0b = fake_clinical(rng, rows_m, 0.0, 0.0, "m"), fake_clinical(rng, rows_b, 0.0, 0.0, "b")
        r1, calls1 = world(C0m, C0b, sim_outcome(world_effects(0.5, DENS_NUIS)), 0.7)
        say(f"  [world 1: hazard follows the ring score, log-HR 0.5 per SD] verdict {r1.get('verdict')} ; real outcome read: {calls1}")
        ok["world 1 (effect planted on the ring score, safeguards and gates pass): CONFIRMED"] = r1.get("verdict") == "CONFIRMED"
        ok["world 1: the real outcome is read only after the gates (order pooled, readouts)"] = calls1 == ["pooled", "readouts"]
        r2, calls2 = world(C0m, C0b, sim_outcome(world_effects(0.0, DENS_NUIS)), 0.7)
        say(f"  [world 2: ring in the tissue, hazard follows density only (-0.25)] verdict {r2.get('verdict')}")
        ok["world 2 (hazard follows density only): topology does not add (REFUTED)"] = r2.get("verdict") == "REFUTED"
        r3, calls3 = world(C0m, C0b, sim_outcome(world_effects(0.0, 0.0)), 0.7)
        say(f"  [world 3: no effect at all] verdict {r3.get('verdict')}")
        ok["world 3 (no effect at all): REFUTED"] = r3.get("verdict") == "REFUTED"
        r4, calls4 = world(C0m, C0b, sim_outcome(world_effects(0.5, DENS_NUIS)), 0.02)
        say(f"  [world 4: effect planted but the gate effect is set to log-HR 0.02, unreachable] verdict {r4.get('verdict')} ; real outcome read: {calls4}")
        ok["world 4 (gate cannot be met): UNINFORMATIVE and the real outcome is not read"] = r4.get("verdict") == "UNINFORMATIVE" and calls4 == []
        ok["gates in world 1: G_D2, G_dens and K6 pass; in world 4 G_D2 fails"] = all(r1["gates"].values()) and not r4["gates"]["G_D2"]
        r5, calls5 = world(fake_clinical(rng, rows_m, 0.9, 0.0, "m"), fake_clinical(rng, rows_b, 0.9, 0.0, "b"), None, 0.7)
        say(f"  [read-out, not a check: world 5, the LATENT ring raises the hazard, and the baseline holds Ripley, which the ring also raises] verdict {r5.get('verdict')}")
        k1 = analyse(rng, [], pd.DataFrame(), [], pd.DataFrame(), {"met_images": 1}, expect={"met_images": 2})
        ok["K1 mismatch stops the run before anything else"] = k1["stopped"] == "K1"
    # 7 checks added by the audit (rules against code; every printed comparison has a positive and a negative control)
    ok["registered constants equal the pre-registration"] = (NMIN == 10 and B_NULL == 99 and abs(CRIT - 3.841458820694124) < 1e-9 and abs(TOPO_LOGHR - np.log(1.25)) < 1e-12
                                                            and abs(MIN_B - np.log(1.15)) < 1e-12 and DENS_POS == -0.35 and DENS_NUIS == -0.25 and (POWER_MIN, ALPHA_MAX, POS_MIN) == (0.80, 0.08, 0.80)
                                                            and RING_CELLS == 48 and HORIZON == 180.0 and SEED == 50 and TT.FLAG == norm.ppf(0.95) and TT.RIPLEY_R == (10.0, 30.0, 60.0))
    ok["expected counts (K1) equal E39 section 0"] = EXPECT == {"met_images": 794, "met_patients": 718, "met_cells": 1123466, "met_cc": 581, "met_events": 179,
                                                                "bas_cores": 289, "bas_patients": 281, "bas_cc": 266, "bas_events": 55}
    ok["baseline columns"] = base_cols() == ["age", "size", "nodes", "grade", "er", "her2", "immune", "dens_t", "ki67", "mixing", "rip10_t", "rip30_t", "rip60_t", "low_t"]
    we1, we0 = world_effects(0.3, -0.25), world_effects(0.0, -0.25)
    ok["world effects: ring, density, immune, Ki-67 set; ring absent when 0; other assumed effects kept"] = (
        we1["ring_t"] == 0.3 and we1["dens_t"] == -0.25 and we1["immune"] == -0.10 and we1["ki67"] == 0.20 and "ring_t" not in we0 and we0["dens_t"] == -0.25
        and we1["er"] == TT.ASSUMED["er"] and we1["nodes"] == TT.ASSUMED["nodes"] and "dens_cd8" not in we1 and we1["pam_Basal"] == TT.ASSUMED["pam_Basal"])
    # K2 and the same-sign read-out
    ok["K2 rule: 99 % agreement passes, 98 % of events or of times fails, nothing shared fails"] = (
        k2_ok({"shared": 100, "same_event": 99, "time_within_half_year": 99}) and not k2_ok({"shared": 100, "same_event": 98, "time_within_half_year": 100})
        and not k2_ok({"shared": 100, "same_event": 100, "time_within_half_year": 98}) and not k2_ok({"shared": 0, "same_event": 0, "time_within_half_year": 0}))
    ok["same-sign read-out"] = same_sign(0.2, 0.1) and same_sign(-0.2, -0.1) and not same_sign(0.2, -0.1) and not same_sign(-0.2, 0.1) and not same_sign(0.0, 0.0)
    # boundaries of gates and controls
    g_ok = {"d2": .80, "dens": .80, "alpha_dens": .08, "alpha_shuf": .08, "alpha_null": .08}
    ok["gate boundaries: exactly 0.80 and exactly 0.08 pass; just beyond fails; each K6 line counts"] = (
        all(gates(g_ok).values()) and not gates(dict(g_ok, d2=.799))["G_D2"] and not gates(dict(g_ok, dens=.799))["G_dens"]
        and not gates(dict(g_ok, alpha_dens=.081))["K6_alpha"] and not gates(dict(g_ok, alpha_shuf=.081))["K6_alpha"] and not gates(dict(g_ok, alpha_null=.081))["K6_alpha"])
    c_b = {"cal": .08, "ring": .80, "g2": .08, "g4": .08, "shuf": .08, "corr_cal": .10, "corr_shuf": -.10, "n_ring": 20}
    ok["controls boundaries: the limits pass, each one just beyond fails"] = (
        controls_ok(c_b) and not controls_ok(dict(c_b, cal=.081)) and not controls_ok(dict(c_b, ring=.799)) and not controls_ok(dict(c_b, g2=.081)) and not controls_ok(dict(c_b, g4=.081))
        and not controls_ok(dict(c_b, shuf=.081)) and not controls_ok(dict(c_b, corr_cal=.101)) and not controls_ok(dict(c_b, corr_cal=-.101)) and not controls_ok(dict(c_b, corr_shuf=.101))
        and not controls_ok(dict(c_b, corr_shuf=-.101)) and not controls_ok(dict(c_b, n_ring=19)) and not controls_ok(dict(c_b, cal=float("nan"))))
    # Cox: ties (Breslow), negative direction, magnitude bar in both directions
    Tt = np.ceil(np.minimum(T, C) / 4.0)
    ft0, ft1 = TT.cox(X, Tt, e), cox_strat(X, Tt, e, np.zeros(n))
    ok["stratified Cox with tied times = plain Cox (Breslow ties)"] = bool(np.allclose(ft0["b"], ft1["b"], atol=1e-6) and abs(ft0["ll"] - ft1["ll"]) < 1e-6 and len(np.unique(Tt)) < 60)
    Xn = rng.normal(size=(3000, 1))
    Tn = rng.exponential(1 / (0.02 * np.exp(-0.40 * Xn[:, 0])))
    Cn_ = rng.uniform(0, 100, 3000)
    Dn = pd.DataFrame({"time": np.minimum(Tn, Cn_), "event": (Tn <= Cn_).astype(float), "age": rng.normal(size=3000), "x": Xn[:, 0]})
    rn = pooled_test(Dn.iloc[:1500].reset_index(drop=True), Dn.iloc[1500:].reset_index(drop=True), ["age"], ["x"])
    ok["pooled test: a protective (negative) effect of the planted size also 'adds' (no direction registered)"] = rn["adds"] and rn["b"] < -0.3 and rn["se"] > 0
    ok["pooled test: a column constant in one cohort is dropped from the baseline, not the extra"] = pooled_test(Dm.assign(age=1.0), Db, ["age", "y"], ["x"])["adds"]
    cf = cohort_fit(Dm, ["age", "y"], "x")
    ok["cohort read-out: interval = estimate +- 1.96 se around the plain Cox coefficient"] = bool(abs(cf["b"] - TT.cox(Dm[["age", "y", "x"]].to_numpy(float), Dm.time.to_numpy(float), Dm.event.to_numpy(bool))["b"][-1]) < 1e-6
                                                                                                 and abs((cf["hi"] - cf["lo"]) - 2 * 1.96 * cf["se"]) < 1e-9 and abs((cf["hi"] + cf["lo"]) / 2 - cf["b"]) < 1e-9 and cf["se"] > 0)
    # strata, columns, likelihood-ratio scale, calibration threshold
    ns = 1200
    xs = rng.normal(size=ns) + np.r_[np.zeros(ns // 2), np.full(ns // 2, 1.5)]            # the cohort with the high baseline hazard also has higher x: unstratified pooling is biased
    Ts = rng.exponential(1 / (np.r_[np.full(ns // 2, 0.01), np.full(ns // 2, 0.12)] * np.exp(0.4 * xs)))
    Cs = rng.uniform(0, 60, ns)
    DS = pd.DataFrame({"time": np.minimum(Ts, Cs), "event": (Ts <= Cs).astype(float), "age": rng.normal(size=ns), "x": xs})
    rs = pooled_test(DS.iloc[:ns // 2].reset_index(drop=True), DS.iloc[ns // 2:].reset_index(drop=True), ["age"], ["x"])
    ok["pooled test is stratified by cohort: the planted 0.4 is recovered when the cohorts differ in baseline hazard and in x"] = abs(rs["b"] - 0.4) < 3 * rs["se"] and rs["se"] > 0
    ok["pooled test: Wald z-squared and the likelihood ratio agree on the same scale (LR = 2 x log-likelihood gain)"] = abs(pos_["lr"] - (pos_["b"] / pos_["se"]) ** 2) < 0.15 * pos_["lr"]
    DmC, DbC = Dm.assign(c1=np.r_[np.zeros(100), rng.normal(size=len(Dm) - 100)], c2=0.0), Db.assign(c1=rng.normal(size=len(Db)), c2=rng.normal(size=len(Db)))
    ok["pooled test: only columns that vary in BOTH cohorts stay in the baseline (age, c1 vary in both; c2 constant in one is dropped), the extra column is always kept"] = (
        pooled_test(DmC, DbC, ["age", "c1", "c2"], ["x"])["p"] == 3 and pooled_test(DmC, DbC, ["age", "c1", "c2"], ["x", "y"])["p"] == 4)
    imgs10 = [{"pos": TT.sim_tissue(rng, 320.0), "t": np.r_[np.ones(10, bool), np.zeros(len(TT.sim_tissue(rng, 320.0)) - 10, bool)]} for _ in range(3)]
    imgs10 = [dict(im, t=np.r_[np.ones(10, bool), np.zeros(len(im["pos"]) - 10, bool)]) for im in imgs10]
    ok["controls: an image with exactly NMIN labelled cells is used for calibration and shuffled scores"] = controls(rng, imgs10, 3, 9)["n_cal"] == 3 and controls(rng, imgs10, 3, 9)["n_shuf"] == 3
    # patient table by hand
    mk = lambda pid, N_, imm, tum, ki, nt, ti, ii, z=None, rip=None: dict(pid=pid, N=N_, imm=imm, tum=tum, ki=ki, n_t=nt, ti=ti, ii=ii, **({"z": z} if z is not None else {}), **({"rip": rip} if rip is not None else {}))
    recs = [mk("a", 100, 20, 30, 6, 16, 10., 5., 1.0, [.1, .2, .3]), mk("a", 80, 10, 25, 3, 5, 4., 2.), mk("a", 120, 30, 40, 8, 36, 7., 3., -1.0, [.3, .4, .5]), mk("b", 50, 5, 10, 1, 3, 1., 1.)]
    pt = patient_table(recs).set_index("pid")
    a_, b_ = pt.loc["a"], pt.loc["b"]
    ok["patient table: sqrt-weighted mean of image scores, Ripley mean of the scored images, indicator, sums over all images"] = bool(
        abs(a_.ring_t - (1.0 * 4 - 1.0 * 6) / 10) < 1e-12 and abs(a_.rip10_t - 0.2) < 1e-12 and abs(a_.rip30_t - 0.3) < 1e-12 and abs(a_.rip60_t - 0.4) < 1e-12 and a_.low_t == 0.0
        and abs(a_.immune - np.log((60 + .5) / (300 - 60 + .5))) < 1e-12 and abs(a_.ki67 - np.log((17 + .5) / (95 - 17 + .5))) < 1e-12
        and abs(a_.mixing - np.log((21 + 1) / (10 + 1))) < 1e-12 and abs(a_.dens_t - np.log((57 + .5) / (300 + 1))) < 1e-12
        and b_.low_t == 1.0 and b_.ring_t == 0.0 and b_.rip10_t == 0.0 and b_.rip60_t == 0.0 and abs(b_.dens_t - np.log(3.5 / 51)) < 1e-12 and abs(b_.immune - np.log(5.5 / 45.5)) < 1e-12)
    # one image: the 10-cell threshold, shuffled coordinates, determinism, the parallel pool
    global IM
    pos_i = TT.sim_tissue(rng, 320.0)
    lab9, lab10 = np.zeros(len(pos_i), bool), np.zeros(len(pos_i), bool)
    lab9[:9], lab10[:10] = True, True
    imm_i = lab10 | (rng.random(len(pos_i)) < .05)
    tum_i = ~imm_i & (rng.random(len(pos_i)) < .3)
    mkim = lambda lb: {"pid": "x", "pos": pos_i, "t": lb, "imm": imm_i | lb, "tum": tum_i & ~lb, "ki": tum_i & ~lb & (np.arange(len(pos_i)) % 7 == 0), "cd8": lb}
    IM = [mkim(lab9), mkim(lab10)]
    r9, r10, r10s, r10b = _score_image((0, False, 9)), _score_image((1, False, 9)), _score_image((1, True, 9)), _score_image((1, False, 9))
    ok["image record: 9 T cells not scored, 10 scored; counts kept; real image has Ripley and mixing, shuffled has neither; deterministic"] = bool(
        "z" not in r9 and "z" in r10 and "rip" in r10 and "ti" in r10 and "z" in r10s and "rip" not in r10s and "ti" not in r10s and r10["z"] == r10b["z"]
        and r10["N"] == len(pos_i) and r10["n_t"] == 10 and r10["imm"] == int(IM[1]["imm"].sum()) and r10["tum"] == int(IM[1]["tum"].sum()) and r10["ki"] == int(IM[1]["ki"].sum())
        and r10s["N"] == r10["N"] and r10s["n_t"] == 10 and r9["n_t"] == 9 and len(r10["rip"]) == 3)
    rg = np.random.default_rng(5)
    pr = TT.sim_tissue(rg, 320.0)
    ring_lab = np.zeros(len(pr), bool)
    cc_ = np.array([160., 160.])
    d_ = np.linalg.norm(pr - cc_, axis=1)
    ring_lab[rg.choice(np.flatnonzero((d_ > 45) & (d_ < 62)), 40, replace=False)] = True
    ring_lab[rg.choice(np.flatnonzero(d_ >= 62), 20, replace=False)] = True
    IM = [{"pid": "r", "pos": pr, "t": ring_lab, "imm": ring_lab, "tum": d_ < 45, "ki": np.zeros(len(pr), bool), "cd8": ring_lab}] * 3
    rr = [_score_image((i, False, 39))["z"] for i in range(1)] + [_score_image((0, True, 39))["z"]]
    ok["a planted ring scores high in real coordinates and lower once coordinates are shuffled"] = rr[0] > TT.FLAG and rr[1] < rr[0]
    IM = [mkim(lab10)] * 4
    s1 = image_pass(IM, False, 19, 1)
    s2 = image_pass(IM, False, 19, 2)
    ok["image pass: parallel pool = serial, one record per image, per-image seeds differ"] = (len(s1) == 4 and all(abs(x["z"] - y["z"]) < 1e-12 for x, y in zip(s1, s2)) and len({x["z"] for x in s1}) > 1)
    # entry point: wrong arguments exit 2 ; an existing log exits 3 before any file is read
    import io
    import contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        rc_args = main(["only_one"])
        with tempfile.TemporaryDirectory() as td:
            (Path(td) / "sim").mkdir()
            (Path(td) / "results").mkdir()
            (Path(td) / "results" / LOG).write_text("x")
            hold = globals()["HERE"]
            globals()["HERE"] = Path(td) / "sim"
            rc_log = main(["m", "b"])
            try:
                rc_pre = main(["--preflight", "/nonexistent_m", "/nonexistent_b"])      # the preflight is allowed after the run: it goes on to read the data (here missing)
            except Exception:
                rc_pre = "tried to read"
            globals()["HERE"] = hold
    k1b = analyse(rng, [], pd.DataFrame(), [], pd.DataFrame(), {"a": 1, "b": 3}, expect={"a": 1, "b": 2})
    k1c = analyse(rng, [], pd.DataFrame(), [], pd.DataFrame(), {"a": 9, "b": 2}, expect={"a": 1, "b": 2})
    ok["K1: every expected count must match (one wrong count among several stops the run, whichever it is)"] = k1b["stopped"] == "K1" and k1c["stopped"] == "K1"
    ok["entry point: wrong number of arguments exits 2, an existing log exits 3 (one run only)"] = rc_args == 2 and rc_log == 3 and rc_pre == "tried to read"
    if not QUICK:                 # --selftest --quick (audit tool for mutation runs) skips the whole-analysis worlds ; the registered self-test is the full one
        # tables: ring score and shuffled score standardised within the cohort
        Dm_, Db_, _ = r1["tables"]
        ok["tables: ring, shuffled and density columns standardised within each cohort; shuffled column present"] = bool(
            all(abs(D_[c].mean()) < 1e-9 and abs(D_[c].std(ddof=0) - 1) < 1e-9 for D_ in (Dm_, Db_) for c in ("ring_t", "shuf", "dens_t")))
        # wiring of the power study: which effect is planted, which column is tested (recorded by stubs, no outcome involved)
        seen_eff, seen_test = [], []
        real_sim, real_pt = TT.simulate, pooled_test
        TT.simulate = lambda rng_, D_, eff_, ne_, po_: (seen_eff.append(dict(eff_)) if "pam_LumB" in D_ or True else None, real_sim(rng_, D_, eff_, ne_, po_))[1]
        globals()["pooled_test"] = lambda Dm_, Db_, base_, extra_: (seen_test.append((tuple(extra_), "dens_t" in base_, bool(np.allclose(Dm_["ring_t"], Dm_["shuf"])))), real_pt(Dm_, Db_, base_, extra_))[1]
        power_study(rng, Dm_, Db_, 2, topo=0.31, dens_pos=-0.45, dens_nuis=-0.15)
        TT.simulate, globals()["pooled_test"] = real_sim, real_pt
        eff_m = seen_eff[0::2]
        ok["power study wiring: effects planted per scenario (topology+nuisance density / density only / nothing / positive-control density)"] = (
            len(eff_m) == 8 and [(e_.get("ring_t", 0.0), e_["dens_t"]) for e_ in eff_m[:4]] == [(0.31, -0.15), (0.0, -0.15), (0.0, 0.0), (0.0, -0.45)] and [(e_.get("ring_t", 0.0), e_["dens_t"]) for e_ in eff_m[4:]] == [(0.31, -0.15), (0.0, -0.15), (0.0, 0.0), (0.0, -0.45)])
        ok["power study wiring: columns tested (ring score x3 with the shuffled column third; density with density removed from the baseline last)"] = (
            len(seen_test) == 10 and [t_[:2] for t_ in seen_test[:5]] == [(("ring_t",), True), (("ring_t",), True), (("ring_t",), True), (("ring_t",), True), (("dens_t",), False)]
            and [t_[2] for t_ in seen_test[:5]] == [False, False, True, False, False])
        # the controls always use the full number of null draws
        draws = []
        real_is = TT.image_scores
        TT.image_scores = lambda rng_, pos_, lab_, nn_=B_NULL: (draws.append(nn_), real_is(rng_, pos_, lab_, nn_))[1]
        cache_nc = {k_: v_ for k_, v_ in cache.items() if k_ != "c"}
        analyse(rng, im_m, C0m, im_b, C0b, cnt, expect={"met_images": len(im_m)}, n_null=39, n_worlds=2, n_ctrl=3, topo=0.7, inject=sim_outcome(world_effects(0.5, DENS_NUIS)), cache=cache_nc, preflight_only=True)
        TT.image_scores = real_is
        ok["controls use the full number of null draws (99), whatever the per-image setting of the run"] = len(draws) > 0 and set(draws) == {B_NULL}
        # the safeguards alone stop the run (gates pass in the same design); the real outcome is then not read
        good_pw = {"d2": .9, "d2_lr": .9, "dens": .9, "alpha_dens": .03, "alpha_shuf": .03, "alpha_null": .03}      # the power study is replaced by a fixed passing result: only the safeguard under test can stop the run
        saved_power = power_study
        globals()["power_study"] = lambda *a_, **k_: dict(good_pw)
        cache_k4 = dict(cache)
        cache_k4["c"] = dict(c_ok, ring=0.5)
        REAL_CALLS.clear()
        rk4 = analyse(rng, im_m, C0m, im_b, C0b, cnt, expect={"met_images": len(im_m)}, n_null=39, n_worlds=200, n_ctrl=400, topo=0.7, inject=sim_outcome(world_effects(0.5, DENS_NUIS)), cache=cache_k4)
        ok["K4 failure alone: UNINFORMATIVE, gates pass, real outcome not read"] = rk4.get("verdict") == "UNINFORMATIVE" and all(rk4["gates"].values()) and not rk4["k4"] and rk4["k3"] and REAL_CALLS == []
        saved_euler = TT.euler_check
        TT.euler_check = lambda rng_, sets_: False
        REAL_CALLS.clear()
        rk3 = analyse(rng, im_m, C0m, im_b, C0b, cnt, expect={"met_images": len(im_m)}, n_null=39, n_worlds=200, n_ctrl=400, topo=0.7, inject=sim_outcome(world_effects(0.5, DENS_NUIS)), cache=dict(cache))
        TT.euler_check = saved_euler
        ok["K3 failure alone: UNINFORMATIVE, gates pass, real outcome not read"] = rk3.get("verdict") == "UNINFORMATIVE" and all(rk3["gates"].values()) and not rk3["k3"] and rk3["k4"] and REAL_CALLS == []
        few = [im for im in im_m if im["t"].sum() < 30]
        REAL_CALLS.clear()
        rk3b = analyse(rng, few, C0m, im_b, C0b, cnt, expect={"met_images": len(im_m)}, n_null=39, n_worlds=60, n_ctrl=400, topo=0.7, inject=sim_outcome(world_effects(0.5, DENS_NUIS)), cache=dict(cache), preflight_only=True)
        ok["K3 cannot pass on an empty set of images"] = len(few) > 0 and rk3b["k3"] is False
        globals()["power_study"] = saved_power
        # 6 the specificity of the design: a topology column that is pure noise never 'adds' in null worlds (K6 machinery) -- from world 1's design
        Dm, Db, _nm = r1["tables"]
        pw0 = power_study(np.random.default_rng(SEED + 6), Dm, Db, 200, topo=0.0)
        ok["null worlds on the made-up design: topology 'adds' at most 8 %"] = max(pw0["d2"], pw0["alpha_dens"], pw0["alpha_shuf"], pw0["alpha_null"]) <= ALPHA_MAX
        say(f"  null worlds (topology effect 0), 200 worlds: adds {pw0['d2']:.3f} ; density only {pw0['alpha_dens']:.3f} ; shuffled column {pw0['alpha_shuf']:.3f} ; nothing {pw0['alpha_null']:.3f}")
    bad_all = [k for k, v in ok.items() if not v]
    for k, v in ok.items():
        say(f"  [{'ok' if v else 'FAIL'}] {k}")
    say(f"  processor time: {(time.process_time() - t0) / 60:.1f} minutes")
    say("SELF-TEST " + ("PASSED" if not bad_all else f"FAILED: {bad_all}"))
    return 0 if not bad_all else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    sys.exit(main(sys.argv[1:]))
