#!/usr/bin/env python3
"""Replay of Zhao et al., Nat Commun 2026 (PMID 42768014): cell-state abundance changes under neoadjuvant chemo-immunotherapy in ESCC
(scRNA-seq, 52 patients, 81 samples). Authors' public per-cell metadata, GEO GSE314906 (GSE314906_whole_obs.csv.gz).

Written 2026-12-13 by a language model (Claude). Not human-checked. Rule: protocol/TUMOUR-MICROENVIRONMENT-ESCC-CX3CR1-REPLAY-PREREG.md,
committed with this script before the run. One run, one analysis. Needs numpy, scipy, pandas.
    python sim/tumour_microenvironment_escc_cx3cr1_replay.py --selftest
    python -I -B sim/tumour_microenvironment_escc_cx3cr1_replay.py --run DATA_DIR --out RESULT.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys

import numpy as np
import pandas as pd
from scipy.stats import mannwhitneyu

FILE = "GSE314906_whole_obs.csv.gz"
SHA = "3cf02eaf7f58ec6f6c5013faa51c35459a3999937aece62189e819b6fef2e8ea"  # pinned before the run
SEED, B_PERM, B_PLANT, FOLD, ALPHA, POWER_MIN = 20261213, 2000, 300, 3.0, 0.05, 0.8
T_CLUSTERS = ["CD4_CXCL13", "CD4_KLRB1", "CD8_ANXA1", "CD8_CCL5", "CD8_CD74", "CD8_CX3CR1", "CD8_CXCL13", "CD8_FOS", "CD8_GZMK", "CD8_IFIT1",
              "CD8_KLRB1", "CD8_TYMS", "NK", "NK_CX3CR1", "T_IL7R", "T_Mito", "T_Prolif", "T_Ribo", "Treg_LTB", "Treg_TNFRSF4"]
MAJOR = ["Epithelial", "Endothelial", "Fibroblast", "Myeloid", "Plasma", "T", "B"]
# claims: name -> list of (family, feature, expected direction); family T = share within T compartment, M = share of all cells
CLAIMS = {
    "R1": [("T", "CD8_ANXA1", 1), ("T", "CD8_CCL5", 1), ("T", "CD8_GZMK", 1)],
    "R2": [("T", "CD8_CXCL13", -1), ("T", "CD8_TYMS", -1)],
    "R3": [("T", "CD8_CX3CR1", 0)],
    "R4": [("M", "Fibroblast", 1), ("M", "Endothelial", 1), ("M", "Myeloid", -1), ("M", "Plasma", -1), ("M", "T", -1)],
    "R5": [("T", "Treg_LTB", -1), ("T", "Treg_TNFRSF4", -1)],
    "R6": [("T", "T_Mito", 1)],
}


def bh(p):
    p = np.asarray(p, float)
    n = len(p)
    o = np.argsort(p)
    q = np.empty(n)
    q[o] = np.minimum.accumulate((p[o] * n / np.arange(1, n + 1))[::-1])[::-1]
    return np.minimum(q, 1.0)


def mwu(post, pre):
    """Two-sided Mann-Whitney per column (post: samples x features). Returns p, AUC(post > pre). Constant columns give p = 1."""
    with np.errstate(all="ignore"):
        r = mannwhitneyu(post, pre, axis=0, method="asymptotic", use_continuity=True)
    p = np.where(np.isfinite(r.pvalue), r.pvalue, 1.0)
    return p, r.statistic / (post.shape[0] * pre.shape[0])


def tables(obs):
    """Per-sample count tables and sample metadata. obs needs sample, cell_type, subtype, patient, sample_type, mandard_score."""
    obs = obs.copy()
    pm = obs.groupby("patient")["mandard_score"].agg(lambda x: x.dropna().iloc[0] if x.notna().any() else np.nan)
    resp = pm.map(lambda m: "R" if m in (1, 2) else ("NR" if m in (3, 4, 5) else "NE"))
    meta = obs.drop_duplicates("sample")[["sample", "patient", "sample_type"]].set_index("sample")
    meta["resp"] = meta["patient"].map(resp)
    meta["time"] = meta["sample_type"].map({"Baseline": "pre", "Treat": "post"})
    tc = obs[obs.cell_type == "T"].groupby(["sample", "subtype"]).size().unstack(fill_value=0).reindex(meta.index, fill_value=0)
    mc = obs.groupby(["sample", "cell_type"]).size().unstack(fill_value=0).reindex(meta.index, fill_value=0)
    return meta, tc, mc, sorted(set(obs.loc[obs.cell_type == "T", "subtype"]))


def props(tc, mc):
    tc = tc.reindex(columns=T_CLUSTERS, fill_value=0)
    mc = mc.reindex(columns=MAJOR, fill_value=0)
    return (tc.div(tc.sum(axis=1), axis=0) * 100.0, mc.div(mc.sum(axis=1), axis=0) * 100.0)


def group_tests(P, meta, time=None):
    """For each response group: BH-adjusted two-sided MWU post vs pre per feature. time overrides meta['time'] (for permutations)."""
    t = meta["time"].values if time is None else time
    out = {}
    for g in ("R", "NR"):
        m = (meta["resp"] == g).values
        post, pre = P.values[m & (t == "post")], P.values[m & (t == "pre")]
        p, auc = mwu(post, pre)
        out[g] = {"n_pre": int(len(pre)), "n_post": int(len(post)), "p": p, "padj": bh(p), "auc": auc, "delta": np.median(post, 0) - np.median(pre, 0)}
    return out


def evaluate(tests, feasible):
    """Verdict per claim under the registered rule. tests[family][group]; feasible[(family, feature, group)] -> power at the planted fold."""
    items, verdict = {}, {}
    for cl, lst in CLAIMS.items():
        rows = []
        for fam, f, d in lst:
            cols = T_CLUSTERS if fam == "T" else MAJOR
            j = cols.index(f)
            tr, tn = tests[fam]["R"], tests[fam]["NR"]
            sig = lambda t: bool(t["padj"][j] < ALPHA)
            up = lambda t: t["auc"][j] > 0.5
            if d != 0:
                r_ok = sig(tr) and (up(tr) == (d > 0))
                n_ns = not sig(tn)
            else:
                r_ok = (not sig(tr))
                n_ns = not sig(tn)
            rows.append({"family": fam, "feature": f, "expected": d, "R_padj": float(tr["padj"][j]), "R_auc_post_gt_pre": float(tr["auc"][j]), "R_delta_pp": float(tr["delta"][j]),
                         "NR_padj": float(tn["padj"][j]), "NR_auc_post_gt_pre": float(tn["auc"][j]), "NR_delta_pp": float(tn["delta"][j]),
                         "R_significant_in_expected_direction": bool(r_ok) if d != 0 else None, "NR_not_significant": bool(n_ns),
                         "more_pronounced_in_R": bool(abs(tr["delta"][j]) > abs(tn["delta"][j])),
                         "power_R": feasible.get((fam, f, "R")), "power_NR": feasible.get((fam, f, "NR"))})
        items[cl] = rows
        feas = all((r["power_R"] or 0) >= POWER_MIN for r in rows)
        if cl in ("R1", "R2"):
            ok = [r["R_significant_in_expected_direction"] and r["NR_not_significant"] for r in rows]
            anyR = any(r["R_significant_in_expected_direction"] for r in rows)
            v = "CONFIRMED" if all(ok) else ("NOT CONFIRMED" if anyR else ("REFUTED" if feas else "INCONCLUSIVE"))
        elif cl == "R3":
            r = rows[0]
            v = "CONFIRMED" if (r["R_significant_in_expected_direction"] and r["NR_not_significant"] and feas) else ("INCONCLUSIVE" if (r["R_significant_in_expected_direction"] and r["NR_not_significant"]) else "NOT CONFIRMED")
        elif cl == "R4":
            nsig = sum(bool(r["R_significant_in_expected_direction"]) for r in rows)
            more = sum(r["more_pronounced_in_R"] for r in rows)
            v = "CONFIRMED" if (nsig == 5 and more >= 4) else ("NOT CONFIRMED" if nsig >= 1 else ("REFUTED" if feas else "INCONCLUSIVE"))
        else:  # R5, R6: significant in R in expected direction, same direction of the NR median change, more pronounced in R
            ok = [bool(r["R_significant_in_expected_direction"]) and r["NR_delta_pp"] * r["expected"] > 0 and r["more_pronounced_in_R"] for r in rows]
            anyR = any(r["R_significant_in_expected_direction"] for r in rows)
            v = "CONFIRMED" if all(ok) else ("NOT CONFIRMED" if anyR else ("REFUTED" if feas else "INCONCLUSIVE"))
        verdict[cl] = v
    return items, verdict


def n_sig(tests, claim):
    c = 0
    for fam, f, d in CLAIMS[claim]:
        cols = T_CLUSTERS if fam == "T" else MAJOR
        j = cols.index(f)
        t = tests[fam]["R"]
        c += int(t["padj"][j] < ALPHA and d != 0 and ((t["auc"][j] > 0.5) == (d > 0)))
    return c


def planted_power(Pfam, meta, rng, target, fold, group, n_pre, n_post):
    """Bootstrap pre-treatment samples of one response group into fake pre/post sets of the real sizes, multiply the target share of the fake post
    set by fold (renormalise to 100; fold 3 or 1/3 as registered), and report how often BH-adjusted MWU on the target is < ALPHA in the planted direction."""
    base = Pfam.values[((meta["resp"] == group) & (meta["time"] == "pre")).values]
    j = list(Pfam.columns).index(target)
    hit = 0
    for _ in range(B_PLANT):
        pre = base[rng.integers(len(base), size=n_pre)]
        post = base[rng.integers(len(base), size=n_post)].copy()
        post[:, j] *= fold
        post = post / post.sum(axis=1, keepdims=True) * 100.0
        p, auc = mwu(post, pre)
        q = bh(p)
        hit += int(q[j] < ALPHA and ((auc[j] > 0.5) == (fold > 1)))
    return hit / B_PLANT


def analyse(obs, quick=False):
    meta, tc, mc, tsub = tables(obs)
    PT, PM = props(tc, mc)
    keep = (meta["resp"] != "NE").values
    meta, PT, PM = meta[keep], PT[keep], PM[keep]
    tests = {"T": group_tests(PT, meta), "M": group_tests(PM, meta)}
    # E0: design counts
    e0 = {g: {t: int(((meta["resp"] == g) & (meta["time"] == t)).sum()) for t in ("pre", "post")} for g in ("R", "NR")}
    # planted-signal feasibility (baseline samples only; the outcome contrast is not used)
    rng = np.random.default_rng(SEED)
    feas = {}
    for cl, lst in CLAIMS.items():
        for fam, f, d in lst:
            P = PT if fam == "T" else PM
            folds = [FOLD, 1.0 / FOLD] if d == 0 else [FOLD if d > 0 else 1.0 / FOLD]   # R3 (no change): both directions, the smaller power counts
            for g in ("R", "NR"):
                if (fam, f, g) in feas:
                    continue
                n = tests[fam][g]
                feas[(fam, f, g)] = min(planted_power(P, meta, rng, f, fo, g, n["n_pre"], n["n_post"]) if not quick else 1.0 for fo in folds)
    items, verdict = evaluate(tests, feas)
    # label-permutation control: permute pre/post labels among the samples of each response group (2000 draws); statistic = number of the claim's
    # features significant in the expected direction in R
    perm = {cl: [] for cl in CLAIMS if cl != "R3"}
    rng2 = np.random.default_rng(SEED + 1)
    t0 = meta["time"].values
    for _ in range(B_PERM if not quick else 50):
        t = t0.copy()
        for g in ("R", "NR"):
            idx = np.where((meta["resp"] == g).values)[0]
            t[idx] = rng2.permutation(t0[idx])
        tt = {"T": group_tests(PT, meta, t), "M": group_tests(PM, meta, t)}
        for cl in perm:
            perm[cl].append(n_sig(tt, cl))
    obs_n = {cl: n_sig(tests, cl) for cl in perm}
    perm_p = {cl: float((1 + sum(x >= obs_n[cl] for x in perm[cl])) / (1 + len(perm[cl]))) for cl in perm}
    # descriptive tables (not part of the rule)
    desc = {fam: {g: {f: {"padj": float(tests[fam][g]["padj"][j]), "auc": float(tests[fam][g]["auc"][j]), "delta_pp": float(tests[fam][g]["delta"][j])}
                      for j, f in enumerate(T_CLUSTERS if fam == "T" else MAJOR)} for g in ("R", "NR")} for fam in ("T", "M")}
    return {"E0_samples_by_group_and_time": e0, "E0_t_subtypes_found": tsub, "E0_n_patients_by_response": meta.drop_duplicates("patient")["resp"].value_counts().to_dict(),
            "items": items, "verdict": verdict, "n_significant_in_R_observed": obs_n, "label_permutation_p": perm_p, "B_perm": B_PERM, "descriptive_all_features": desc}


def run(d, out):
    path = os.path.join(d, FILE)
    h = hashlib.sha256(open(path, "rb").read()).hexdigest()
    if h != SHA:
        raise SystemExit(f"{FILE} differs from the pinned sha256")
    obs = pd.read_csv(path, usecols=["sample", "cell_type", "subtype", "patient", "sample_type", "mandard_score"])
    res = analyse(obs)
    res = {"written_by": "a language model (Claude), not human-checked", "file_sha256": h, "n_cells": int(len(obs)), **res}
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps({k: res[k] for k in ("n_cells", "E0_samples_by_group_and_time", "E0_n_patients_by_response", "verdict", "n_significant_in_R_observed", "label_permutation_p")}, indent=1))
    return 0


def synth(effect, seed=1):
    """Synthetic per-cell table with the real design (sizes), Dirichlet-gamma sample variation and a planted post-treatment effect in R."""
    rng = np.random.default_rng(seed)
    resp = ["R"] * 25 + ["NR"] * 16
    rows = []
    base_t = rng.dirichlet(np.ones(len(T_CLUSTERS)) * 3)
    base_m = rng.dirichlet(np.ones(len(MAJOR)) * 4)
    sid = 0
    for i, r in enumerate(resp):
        for tm in ("Baseline", "Treat"):
            if tm == "Treat" and i % 5 == 4:
                continue
            w_t = base_t * rng.gamma(20, 1 / 20, len(T_CLUSTERS))
            w_m = base_m * rng.gamma(20, 1 / 20, len(MAJOR))
            if tm == "Treat" and effect:
                if r == "R":   # strong effect on the claimed clusters in R
                    for f, k in (("CD8_ANXA1", 2.5), ("CD8_CCL5", 2.5), ("CD8_GZMK", 2.5), ("CD8_CXCL13", 0.4), ("CD8_TYMS", 0.4)):
                        w_t[T_CLUSTERS.index(f)] *= k
                # Treg and T_Mito (R5, R6) and the major types (R4) change in both groups, more in R
                k5 = 0.4 if r == "R" else 0.8
                for f in ("Treg_LTB", "Treg_TNFRSF4"):
                    w_t[T_CLUSTERS.index(f)] *= k5
                w_t[T_CLUSTERS.index("T_Mito")] *= 2.5 if r == "R" else 1.2
                for f, k in (("Fibroblast", 2.0), ("Endothelial", 2.0), ("Myeloid", 0.5), ("Plasma", 0.5), ("T", 0.5)):
                    w_m[MAJOR.index(f)] *= k if r == "R" else (1 + (k - 1) * 0.3)
            nm = rng.multinomial(8000, w_m / w_m.sum())
            nt = rng.multinomial(int(nm[MAJOR.index("T")]), w_t / w_t.sum())
            s = f"S{sid}"
            sid += 1
            for k, c in zip(T_CLUSTERS, nt):
                rows += [(s, "T", k, f"P{i}", tm, 1 if r == "R" else 4)] * int(c)
            for k, c in zip(MAJOR, nm):
                if k != "T":
                    rows += [(s, k, k, f"P{i}", tm, 1 if r == "R" else 4)] * int(c)
    return pd.DataFrame(rows, columns=["sample", "cell_type", "subtype", "patient", "sample_type", "mandard_score"])


def selftest():
    global B_PERM, B_PLANT
    B_PERM, B_PLANT = 100, 40
    ok = []
    q = bh([0.01, 0.04, 0.03, 0.5])
    ok.append(("BH adjustment matches the hand value", np.allclose(q, [0.04, 0.0533333, 0.0533333, 0.5], atol=1e-4)))
    p, auc = mwu(np.array([[5.0, 1], [6, 1], [7, 1], [8, 1], [9, 1.0]]), np.array([[1.0, 1], [2, 1], [3, 1], [4, 1], [4.5, 1]]))
    ok.append(("MWU direction and AUC (post > pre)", auc[0] == 1.0 and p[0] < 0.02))
    ok.append(("constant column gives p = 1 and AUC 0.5", p[1] == 1.0 and auc[1] == 0.5))
    res1 = analyse(synth(True), quick=False)
    v1 = res1["verdict"]
    print("planted verdicts", v1)
    ok.append(("planted effect: R1 R2 R4 R5 R6 CONFIRMED", all(v1[k] == "CONFIRMED" for k in ("R1", "R2", "R4", "R5", "R6"))))
    ok.append(("planted effect: design counts match (R pre 25)", res1["E0_samples_by_group_and_time"]["R"]["pre"] == 25))
    res0 = analyse(synth(False, seed=2))
    v0 = res0["verdict"]
    ok.append(("no effect: R1 R2 R4 R5 R6 not CONFIRMED", all(v0[k] != "CONFIRMED" for k in ("R1", "R2", "R4", "R5", "R6"))))
    ok.append(("planted-effect permutation p small for R1", res1["label_permutation_p"]["R1"] < 0.05))
    pw = res1["items"]["R1"][0]["power_R"]
    ok.append(("planted fold power reported in [0,1]", pw is not None and 0 <= pw <= 1))
    for n, c in ok:
        print("PASS" if c else "FAIL", n)
    print(f"\nESCC TME REPLAY SELF-TEST: {sum(c for _, c in ok)}/{len(ok)} pass")
    return 0 if all(c for _, c in ok) else 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--run")
    ap.add_argument("--out")
    a = ap.parse_args()
    sys.exit(selftest() if a.selftest else run(a.run, a.out))
