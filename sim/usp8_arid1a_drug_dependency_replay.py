#!/usr/bin/env python3
"""Replay of Saito et al., npj Precision Oncology 2025 (PMID 40074856): USP8 as a synthetic lethal dependency of ARID1A-deficient
ovarian cancer cell lines, tested on DepMap 24Q4 Public (CRISPR gene effect, Chronos), figshare article 27993248.

Written 2026-12-13 by a language model (Claude). Not human-checked. Rule: protocol/USP8-ARID1A-DRUG-DEPENDENCY-REPLAY-PREREG.md,
committed with this script before the run. One run, one analysis. numpy + pandas.
    python -I sim/usp8_arid1a_drug_dependency_replay.py --selftest
    python -I sim/usp8_arid1a_drug_dependency_replay.py --run DATA_DIR --out RESULT.json
"""
from __future__ import annotations
import argparse, hashlib, json, os, sys
import numpy as np
import pandas as pd

SHA = {"CRISPRGeneEffect.csv": "3d8f3ec6dbf2db7ff834b79b508622ec0b226f3518003fe96ecf5a4fcf167e3b",
       "Model.csv": "b7a0c1385e6cef30132b56aff61f1261d11e3f490490b355c430d32ee0dbdcfa",
       "OmicsSomaticMutationsMatrixDamaging.csv": "1b33be5c3bebf30f52421384e268016afbd5e2257b75d65cfe2c09e21daba0f9"}  # pinned before the run
SEED, B_GENE, B_GENOME, B_CTRL = 20261213, 10000, 1000, 10000
TARGET, FOUR = "USP8", ["USP8", "ARID1B", "EGLN1", "EEF1A1"]
THR = -0.3          # paper: dependency index "<= 0.3" read as a difference of -0.3 or lower (deficient minus proficient)
R1_REFUTE, R1_P = -0.15, 0.05
R4_CONF, R4_REFUTE, R4_SHARE, R4_P = -0.10, -0.03, 0.05, 0.05


def diff_index(E, lab):
    """mean(deficient) - mean(proficient) per gene (columns), NaN ignored. lab: bool array, True = deficient."""
    return np.nanmean(E[lab], axis=0) - np.nanmean(E[~lab], axis=0)


def perm_p_gene(x, lab, b, rng):
    """One-sided label-permutation p of the index of one gene being as low as observed."""
    ok = ~np.isnan(x)
    x, lab = x[ok], lab[ok]
    obs = x[lab].mean() - x[~lab].mean()
    n1 = int(lab.sum())
    cnt = 0
    for _ in range(b):
        p = rng.permutation(len(x))
        cnt += (x[p[:n1]].mean() - x[p[n1:]].mean()) <= obs
    return float((1 + cnt) / (b + 1)), float(obs)


def strat_stat(x, mut, lineage, min_n=3):
    """Lineage-stratified difference (mutant - wild type), weighted by n1*n0/(n1+n0); lineages with < min_n of either group dropped."""
    num = den = 0.0
    used = 0
    for l in np.unique(lineage):
        s = lineage == l
        a, c = x[s & mut], x[s & ~mut]
        a, c = a[~np.isnan(a)], c[~np.isnan(c)]
        if len(a) < min_n or len(c) < min_n:
            continue
        w = len(a) * len(c) / (len(a) + len(c))
        num += w * (a.mean() - c.mean()); den += w; used += 1
    return (num / den if den else np.nan), used


def strat_all(E, mut, lineage, min_n=3):
    """Vectorised strat_stat for every gene column (NaN ignored)."""
    num = np.zeros(E.shape[1]); den = np.zeros(E.shape[1])
    for l in np.unique(lineage):
        s = lineage == l
        if (s & mut).sum() < min_n or (s & ~mut).sum() < min_n:
            continue
        A, C = E[s & mut], E[s & ~mut]
        n1, n0 = (~np.isnan(A)).sum(0), (~np.isnan(C)).sum(0)
        w = np.where((n1 > 0) & (n0 > 0), n1 * n0 / np.maximum(n1 + n0, 1), 0.0)
        d = np.nan_to_num(np.nanmean(A, 0) - np.nanmean(C, 0))
        num += w * d; den += w
    return np.where(den > 0, num / np.where(den > 0, den, 1), np.nan)


def verdict_R1(idx, p):
    if idx <= THR and p <= R1_P: return "CONFIRMED"
    if idx >= R1_REFUTE: return "REFUTED"
    return "NOT CONFIRMED"


def verdict_R2(n_hit):
    return "CONFIRMED" if n_hit >= 3 else ("NOT CONFIRMED" if n_hit == 2 else "REFUTED")


def verdict_R3(rank):
    return "CONFIRMED" if rank <= 10 else ("NOT CONFIRMED" if rank <= 50 else "REFUTED")


def verdict_R4(stat, share, p):
    if stat <= R4_CONF and share <= R4_SHARE and p <= R4_P: return "CONFIRMED"
    if stat >= R4_REFUTE: return "REFUTED"
    return "NOT CONFIRMED"


def load(d):
    for f, s in SHA.items():
        h = hashlib.sha256(open(os.path.join(d, f), "rb").read()).hexdigest()
        if h != s:
            raise SystemExit(f"{f} differs from the pinned sha256")
    ge = pd.read_csv(os.path.join(d, "CRISPRGeneEffect.csv"), index_col=0)
    ge.columns = [c.split(" (")[0] for c in ge.columns]
    ge = ge.loc[:, ~ge.columns.duplicated()]
    model = pd.read_csv(os.path.join(d, "Model.csv"), index_col=0)
    mu = pd.read_csv(os.path.join(d, "OmicsSomaticMutationsMatrixDamaging.csv"), usecols=["Unnamed: 0", "ARID1A (8289)"], index_col=0).iloc[:, 0]
    ids = [i for i in ge.index if i in mu.index and i in model.index]
    return ge.loc[ids], model.loc[ids], mu.loc[ids]


def run(d, out):
    ge, model, mu = load(d)
    genes = np.array(ge.columns)
    E = ge.values.astype(float)
    deficient = (mu.values > 0)
    lineage = model["OncotreeLineage"].values
    rng = np.random.default_rng(SEED)
    res = {"written_by": "a language model (Claude), not human-checked", "files_sha256": SHA, "release": "DepMap 24Q4 Public (figshare 27993248)"}
    # ---- ovarian analysis (R1-R3)
    ov = lineage == "Ovary/Fallopian Tube"
    Eo, lo = E[ov], deficient[ov]
    res["E0"] = {"models_with_crispr_and_mutation_calls": int(len(ids := ge.index)), "ovarian": int(ov.sum()), "ovarian_deficient": int(lo.sum()),
                 "ovarian_proficient": int((~lo).sum()), "all_deficient": int(deficient.sum()), "all_proficient": int((~deficient).sum()),
                 "ovarian_deficient_lines": sorted(model.loc[ge.index[ov][lo], "CellLineName"].tolist())}
    n_def = (~np.isnan(Eo[lo])).sum(0); n_pro = (~np.isnan(Eo[~lo])).sum(0)
    valid = (n_def >= 0.9 * lo.sum()) & (n_pro >= 0.9 * (~lo).sum())
    idx = np.where(valid, diff_index(Eo, lo), np.nan)
    j = int(np.where(genes == TARGET)[0][0])
    p_t, obs_t = perm_p_gene(Eo[:, j], lo, B_GENE, rng)
    res["R1"] = {"gene": TARGET, "index_deficient_minus_proficient": float(idx[j]), "perm_p_one_sided": p_t, "b": B_GENE, "verdict": verdict_R1(idx[j], p_t)}
    hits = {g: float(idx[int(np.where(genes == g)[0][0])]) for g in FOUR if g in genes}
    n_hit = sum(v <= THR for v in hits.values())
    allhits = genes[np.nan_to_num(idx, nan=1.0) <= THR].tolist()
    # chance ceiling: number of genes with index <= THR when labels are permuted within ovarian lines
    chance = []
    for _ in range(B_GENOME):
        pl = rng.permutation(lo)
        chance.append(int((np.nan_to_num(np.where(valid, diff_index(Eo, pl), np.nan), nan=1.0) <= THR).sum()))
    res["R2"] = {"index_of_the_four": hits, "n_of_four_at_or_below_threshold": int(n_hit), "genes_valid": int(valid.sum()), "n_genes_at_or_below_threshold": len(allhits),
                 "genes_at_or_below_threshold": allhits[:60], "chance_count_permuted_labels": {"b": B_GENOME, "median": float(np.median(chance)), "p95": float(np.quantile(chance, .95)), "max": int(max(chance))},
                 "verdict": verdict_R2(n_hit)}
    order = np.argsort(np.nan_to_num(idx, nan=9.0))
    rank = int(np.where(order == j)[0][0]) + 1
    res["R3"] = {"rank_of_USP8_by_index": rank, "of_genes": int(valid.sum()), "top10": [[genes[k], float(idx[k])] for k in order[:10]], "verdict": verdict_R3(rank)}
    # descriptive sensitivity: homozygous-only deficiency (matrix value 2), clear cell only
    two = (mu.values == 2)[ov]; occc = (model["OncotreeSubtype"].values == "Clear Cell Ovarian Cancer")[ov]
    res["descriptive"] = {"ovarian_homozygous_only_n": int(two.sum()), "USP8_index_homozygous_only_vs_rest_ovarian": float(diff_index(Eo[:, [j]], two)[0]) if two.sum() > 1 else None,
                          "clear_cell_n": int(occc.sum()), "clear_cell_deficient_n": int((occc & lo).sum()),
                          "USP8_index_clear_cell_only": float(diff_index(Eo[occc][:, [j]], lo[occc])[0]) if (occc & lo).sum() > 1 and (occc & ~lo).sum() > 1 else None}
    # ---- pan-cancer (R4)
    st = strat_all(E, deficient, lineage)
    s_t, used = strat_stat(E[:, j], deficient, lineage)
    nobs = (~np.isnan(E)).sum(0)
    ok = (nobs >= 0.9 * E.shape[0]) & ~np.isnan(st)
    mean, sd = np.nanmean(E, 0), np.nanstd(E, 0)
    dq = np.searchsorted(np.quantile(mean[ok], np.linspace(0, 1, 11)[1:-1]), mean)
    tq = np.searchsorted(np.quantile(sd[ok], [1 / 3, 2 / 3]), sd)
    stratum = dq * 3 + tq
    pool = np.where(ok & (stratum == stratum[j]) & (genes != TARGET))[0]
    draws = rng.choice(pool, B_CTRL, replace=True)
    share = float((1 + (st[draws] <= s_t).sum()) / (B_CTRL + 1))
    # lineage-restricted label permutation for USP8
    used_l = [l for l in np.unique(lineage) if (lineage == l).sum() > 0]
    cnt = 0; x = E[:, j]; B2 = 2000
    for _ in range(B2):
        pl = deficient.copy()
        for l in used_l:
            s = np.where(lineage == l)[0]; pl[s] = rng.permutation(deficient[s])
        cnt += strat_stat(x, pl, lineage)[0] <= s_t
    p4 = float((1 + cnt) / (B2 + 1))
    res["R4"] = {"stat_USP8_lineage_stratified_diff": float(s_t), "lineages_used": int(used), "matched_pool_size": int(len(pool)), "b_control": B_CTRL,
                 "share_matched_genes_as_low": share, "lineage_perm_p": p4, "b_perm": B2, "verdict": verdict_R4(s_t, share, p4)}
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != "files_sha256"}, indent=1))
    return 0


def selftest():
    rng = np.random.default_rng(5)
    ok = []
    n1, n0, G = 15, 44, 400
    lab = np.r_[np.ones(n1, bool), np.zeros(n0, bool)]
    # feasibility: planted -0.4 shift, gene SD 0.3 (assumed), detected by the R1 rule?  null gene falsely passing?
    det = fp = 0
    for _ in range(200):
        x = rng.normal(0, 0.3, n1 + n0); y = x.copy(); y[:n1] -= 0.4
        det += verdict_R1(*(lambda p, o: (o, p))(*perm_p_gene(y, lab, 300, rng))) == "CONFIRMED"
        fp += verdict_R1(*(lambda p, o: (o, p))(*perm_p_gene(x, lab, 300, rng))) == "CONFIRMED"
    ok.append((f"planted -0.4 shift passes R1 rule ({det}/200 >= 160)", det >= 160))
    ok.append((f"null gene rarely passes R1 rule ({fp}/200 <= 10)", fp <= 10))
    E = rng.normal(0, 0.3, (n1 + n0, G)); E[:n1, 0] -= 0.5
    d = diff_index(E, lab)
    ok.append(("diff_index recovers the planted shift on gene 0", d[0] < -0.3 and abs(np.median(d)) < 0.1))
    E2 = E.copy(); E2[3, 5] = np.nan
    ok.append(("NaN ignored", np.isfinite(diff_index(E2, lab)[5])))
    ok.append(("verdict R2 mapping", [verdict_R2(k) for k in (4, 3, 2, 1, 0)] == ["CONFIRMED", "CONFIRMED", "NOT CONFIRMED", "REFUTED", "REFUTED"]))
    ok.append(("verdict R3 mapping", [verdict_R3(k) for k in (1, 10, 11, 50, 51)] == ["CONFIRMED", "CONFIRMED", "NOT CONFIRMED", "NOT CONFIRMED", "REFUTED"]))
    # pan-cancer: 8 lineages x (12 mutants + 60 wt); plant -0.2 in gene 0 of mutants
    lin = np.repeat(np.arange(8), 72); mut = np.tile(np.r_[np.ones(12, bool), np.zeros(60, bool)], 8)
    P = rng.normal(0, 0.3, (576, 300)); P += rng.normal(0, 0.2, (8, 1))[lin]
    P[mut, 0] -= 0.2
    s = strat_all(P, mut, lin)
    ok.append(("stratified stat recovers planted -0.2 and ranks gene 0 first", s[0] < -0.1 and np.argmin(s) == 0))
    ok.append(("vectorised == scalar stratified stat", abs(strat_stat(P[:, 0], mut, lin)[0] - s[0]) < 1e-9))
    ok.append(("verdict R4 mapping", verdict_R4(-0.2, .01, .01) == "CONFIRMED" and verdict_R4(-0.01, .01, .01) == "REFUTED" and verdict_R4(-0.06, .01, .01) == "NOT CONFIRMED"))
    for n, c in ok:
        print("PASS" if c else "FAIL", n)
    print(f"\nUSP8 ARID1A REPLAY SELF-TEST: {sum(c for _, c in ok)}/{len(ok)} pass")
    return 0 if all(c for _, c in ok) else 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true"); ap.add_argument("--run"); ap.add_argument("--out")
    a = ap.parse_args()
    sys.exit(selftest() if a.selftest else run(a.run, a.out))
