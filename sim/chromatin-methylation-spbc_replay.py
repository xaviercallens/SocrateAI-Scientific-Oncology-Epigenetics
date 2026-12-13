#!/usr/bin/env python3
"""Replay of Distinct epigenetic alterations and accelerated mitotic aging define second primary breast cancers
(Sci Rep 2026, PMID 42204273, doi 10.1038/s41598-026-54795-4) on the authors' public EPIC methylation matrix, GEO GSE302010.

Written 2026-12-13 by a language model (Claude). Not human-checked. Research only. Rule: protocol/CHROMATIN-METHYLATION-SPBC-REPLAY-PREREG.md,
committed with this script before the run. One run, one analysis. numpy + scipy only.
    python sim/chromatin-methylation-spbc_replay.py --selftest
    python sim/chromatin-methylation-spbc_replay.py --run DATA_DIR --out RESULT.json
Stage names are printed as they start and the result file is rewritten after each stage (partial results survive a crash).
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
import struct
import sys
import time

import numpy as np
from scipy import stats

SHA = {  # pinned before the run (None = filled in and reported by the run, never silently changed)
    "GSE302010_Normalized_beta_values_SPBC_and_FPBC.txt.gz": "13d39420f9a8757f06236b6d6677501384347b3ba685d6775f107d30ca439d0e",
    "GSE302010_series_matrix.txt.gz": "cf9940033784a6685f2afc0693f5230025c41595ba6f19904fc0c9c6228ffdbf",
    "GSE302010_2_SampleAnnotation.csv.gz": "ea33e155513c59f154e2cfeba0cfb365e4163cad29751b61ff120489debd0b7e",
    "EPIC.hg19.manifest.tsv.gz": "81fbb7def0759acb60385eff870f838cbbbb636ead4d4dcc2391d3ad6fb8b72e",
    "dataETOC3.rda": "2720cf457277e4c6831ae365c700aed304d502d6338b3e9c5c1f9b1eb05b9e88",
}
SEED = 20261213
ALPHA, MIN_DIFF = 0.05, 0.15
PAPER = {"dms": 11321, "hypo": 6990, "hyper": 4331, "fdr": 1743, "epitoc_p": 0.028, "epitoc_p_age": 0.026}
B_PERM, B_UNR, B_SETS = 1000, 200, 2000
N_BIN_BETA = 20
DENS_EDGES = [2, 4, 7]           # density classes of context35: 0-1, 2-3, 4-6, 7+
N_FEAS_R1, B_FEAS_R1, PLANT_DELTA, PLANT_K = 5, 100, 0.20, 3000
N_FEAS_R2, B_FEAS_R2, PLANT_D = 10, 200, 1.2


def log(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)


# ---------------------------------------------------------------- input
def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_beta(path):
    """Rows = probes, columns = samples. Probe ids and sample names are matched by id/name, never by position."""
    with gzip.open(path, "rt", encoding="utf-8") as fh:
        names = [x.strip('"') for x in fh.readline().rstrip("\n").split("\t")]
        ids, rows = [], []
        for ln in fh:
            k = ln.index("\t")
            ids.append(ln[:k].strip('"'))
            rows.append(np.array(ln[k + 1:].replace("NA", "nan").split("\t"), dtype=np.float64))
    X = np.vstack(rows)
    if X.shape[1] != len(names):
        raise SystemExit("beta matrix: header and rows disagree")
    return ids, names, X


def read_series_matrix(path):
    """Titles, ages, batch and the JW-SBC sample name of each GEO sample (labels only)."""
    rec = {"title": None, "desc": None, "age": None, "batch": None}
    with gzip.open(path, "rt", encoding="utf-8") as fh:
        for ln in fh:
            if not ln.startswith("!Sample_"):
                continue
            parts = ln.rstrip("\n").split("\t")
            key, vals = parts[0], [v.strip('"') for v in parts[1:]]
            if key == "!Sample_title":
                rec["title"] = vals
            elif key == "!Sample_description" and vals and vals[0].startswith("JW-SBC"):
                rec["desc"] = vals
            elif key == "!Sample_characteristics_ch1" and vals:
                if vals[0].startswith("age at diagnosis:"):
                    rec["age"] = [float(v.split(":")[1]) if v.split(":")[1].strip() not in ("NA", "") else np.nan for v in vals]
                elif vals[0].startswith("batcharray:"):
                    rec["batch"] = [v.split(":")[1].strip() for v in vals]
    if any(v is None for v in rec.values()):
        raise SystemExit("series matrix: a label field is missing")
    return rec


def read_annotation_groups(path):
    with gzip.open(path, "rt", encoding="utf-8") as fh:
        h = [x.strip('"') for x in fh.readline().rstrip("\n").split(",")]
        out = {}
        for ln in fh:
            r = [x.strip('"') for x in ln.rstrip("\n").split(",")]
            out[r[h.index("Sample_Name")]] = r[h.index("Sample_Group")]
    return out


def read_manifest_density(path):
    """probeID -> context35 (number of CpGs in the 35-bp context; a density proxy), NaN if missing."""
    out = {}
    with gzip.open(path, "rt", encoding="utf-8") as fh:
        h = fh.readline().rstrip("\n").split("\t")
        ip, ic = h.index("probeID"), h.index("context35")
        for ln in fh:
            r = ln.rstrip("\n").split("\t")
            out[r[ip]] = float(r[ic]) if r[ic] not in ("NA", "") else np.nan
    return out


def parse_strsxp_vectors(buf):
    """Character vectors (XDR-serialised R STRSXP of CHARSXP) found in an uncompressed .rda; returns list of lists."""
    found, i = [], 0
    while i < len(buf) - 12:
        fl, n = struct.unpack(">II", buf[i:i + 8])
        if (fl & 0xFF) == 0x10 and 1 <= n <= 100000 and (struct.unpack(">I", buf[i + 8:i + 12])[0] & 0xFF) == 9:
            j, out, ok = i + 8, [], True
            for _ in range(n):
                if j + 8 > len(buf):
                    ok = False
                    break
                f2, ln = struct.unpack(">II", buf[j:j + 8])
                if (f2 & 0xFF) != 9 or ln > 64 or j + 8 + ln > len(buf):
                    ok = False
                    break
                out.append(buf[j + 8:j + 8 + ln].decode("ascii", "replace"))
                j += 8 + ln
            if ok:
                found.append(out)
                i = j
                continue
        i += 1
    return found


def epitoc_cpgs(rda_path, n_expected=385):
    vecs = [v for v in parse_strsxp_vectors(open(rda_path, "rb").read()) if len(v) == n_expected]
    if len(vecs) != 1 or not all(x.startswith("cg") for x in vecs[0]):
        raise SystemExit("epiTOC CpG list: expected exactly one character vector of 385 cg ids")
    return vecs[0]


# ---------------------------------------------------------------- statistics
def welch_p(diff, v1, v2, n1, n2):
    """Two-sided Welch p for given mean difference and group variances; NaN where both variances are ~0 (flagged, not a result)."""
    se2 = v1 / n1 + v2 / n2
    ok = se2 > 1e-24
    t = np.full(diff.shape, np.nan)
    p = np.full(diff.shape, np.nan)
    t[ok] = diff[ok] / np.sqrt(se2[ok])
    den = (v1[ok] / n1) ** 2 / (n1 - 1) + (v2[ok] / n2) ** 2 / (n2 - 1)
    df = np.where(den > 0, se2[ok] ** 2 / np.where(den > 0, den, 1), n1 + n2 - 2)
    p[ok] = 2 * stats.t.sf(np.abs(t[ok]), df)
    return p


class Design:
    """Precomputed sums so that a relabelling costs two matrix-vector products."""

    def __init__(self, X):
        self.X = X
        self.rs = X.sum(1)
        self.X2 = X * X
        self.rs2 = self.X2.sum(1)

    def moments(self, g):
        g = np.asarray(g, bool)
        n1, n2 = int(g.sum()), int((~g).sum())
        w = g.astype(float)
        s1, q1 = self.X @ w, self.X2 @ w
        s2, q2 = self.rs - s1, self.rs2 - q1
        m1, m2 = s1 / n1, s2 / n2
        v1 = np.maximum((q1 - n1 * m1 ** 2) / (n1 - 1), 0.0)
        v2 = np.maximum((q2 - n2 * m2 ** 2) / (n2 - 1), 0.0)
        return m1 - m2, v1, v2, n1, n2

    def dms(self, g, full_p=False):
        """Welch DMS under the paper's rule: |difference in mean beta| >= 0.15 and p < 0.05 (group 1 minus group 0)."""
        diff, v1, v2, n1, n2 = self.moments(g)
        if full_p:
            p = welch_p(diff, v1, v2, n1, n2)
            cand = np.abs(diff) >= MIN_DIFF - 1e-12
            sig = cand & (p < ALPHA)
            return diff, p, sig
        cand = np.abs(diff) >= MIN_DIFF - 1e-12
        idx = np.flatnonzero(cand)
        p = np.full(diff.shape, np.nan)
        p[idx] = welch_p(diff[idx], v1[idx], v2[idx], n1, n2)
        return diff, p, cand & (p < ALPHA)


def bh(p):
    """Benjamini-Hochberg adjusted p over the non-NaN entries (NaN stays NaN)."""
    q = np.full(p.shape, np.nan)
    ok = np.flatnonzero(~np.isnan(p))
    o = ok[np.argsort(p[ok])]
    ranked = p[o] * len(o) / np.arange(1, len(o) + 1)
    q[o] = np.minimum.accumulate(ranked[::-1])[::-1].clip(max=1.0)
    return q


def auc(score, g):
    """P(group-1 score > group-0 score), ties 1/2. Works on a vector or on rows of a matrix (samples on axis -1)."""
    g = np.asarray(g, bool)
    r = stats.rankdata(score, axis=-1)
    n1, n0 = int(g.sum()), int((~g).sum())
    return (r[..., g].sum(-1) - n1 * (n1 + 1) / 2) / (n1 * n0)


def perm_within_batch(g, batch, rng):
    out = g.copy()
    for b in np.unique(batch):
        i = np.flatnonzero(batch == b)
        out[i] = rng.permutation(g[i])
    return out


def rank_pct(v):
    """Average-rank percentile of each entry among the finite ones (NaN stays NaN)."""
    out = np.full(v.shape, np.nan)
    ok = ~np.isnan(v)
    out[ok] = stats.rankdata(v[ok]) / ok.sum()
    return out


def matched_sets_mean(values, bins, member, rng, b):
    """b random probe sets with the same bin composition as `member` (set excluded from the pool); returns mean of `values` per draw."""
    need = np.bincount(bins[member], minlength=bins.max() + 1)
    pools = [np.flatnonzero((bins == k) & ~member & ~np.isnan(values)) for k in range(len(need))]
    out = np.zeros(b)
    for k, c in enumerate(need):
        if c == 0:
            continue
        if len(pools[k]) < c:
            raise SystemExit(f"matching pool too small in bin {k}")
        for d in range(b):
            out[d] += values[rng.choice(pools[k], size=c, replace=False)].sum()
    return out / need.sum()


def strata_sets(rank_strata, member_idx, pool_mask, rng, b):
    """b random sets: one partner per member CpG from the same stratum (without the member set itself); returns index matrix (b, |member|)."""
    pools = {}
    for i in np.flatnonzero(pool_mask):
        pools.setdefault(rank_strata[i], []).append(i)
    pools = {k: np.array(v) for k, v in pools.items()}
    short = 0
    out = np.empty((b, len(member_idx)), dtype=int)
    for j, m in enumerate(member_idx):
        pool = pools.get(rank_strata[m])
        if pool is None or len(pool) < 20:
            short += 1
            pool = np.flatnonzero(pool_mask)
        out[:, j] = pool[rng.integers(len(pool), size=b)]
    return out, short


def save(path, res):
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))


# ---------------------------------------------------------------- the run
def run(d, out):
    t0 = time.time()
    res = {"written_by": "a language model (Claude), not human-checked", "paper": "Sci Rep 2026, PMID 42204273, doi 10.1038/s41598-026-54795-4, GEO GSE302010", "stages": []}
    log("stage 0: pinned files")
    for f in SHA:
        h = sha256(os.path.join(d, f))
        if not SHA[f].startswith("PIN_") and h != SHA[f]:
            raise SystemExit(f"{f} differs from the pinned sha256")
        SHA[f] = h
    res["files_sha256"] = dict(SHA)
    ids, names, X = read_beta(os.path.join(d, "GSE302010_Normalized_beta_values_SPBC_and_FPBC.txt.gz"))
    sm = read_series_matrix(os.path.join(d, "GSE302010_series_matrix.txt.gz"))
    order = [sm["desc"].index(n) for n in names]            # match by sample name
    g = np.array([sm["title"][i].startswith("SPBC") for i in order])
    age = np.array([sm["age"][i] for i in order])
    batch = np.array([sm["batch"][i] for i in order])
    ann = read_annotation_groups(os.path.join(d, "GSE302010_2_SampleAnnotation.csv.gz"))
    g_ann = np.array([ann[n] != "No" for n in names])
    # drop probes with a missing value (reported)
    keep = ~np.isnan(X).any(1)
    ids = [i for i, k in zip(ids, keep) if k]
    X = X[keep]
    dens_map = read_manifest_density(os.path.join(d, "EPIC.hg19.manifest.tsv.gz"))
    ctx = np.array([dens_map.get(i, np.nan) for i in ids])
    res["E0"] = {"samples": len(names), "n_SPBC_GEO_titles": int(g.sum()), "n_FPBC_GEO_titles": int((~g).sum()),
                 "n_SPBC_annotation_file": int(g_ann.sum()), "n_disagree_title_vs_annotation": int((g != g_ann).sum()),
                 "disagreeing_samples": [n for n, a, b in zip(names, g, g_ann) if a != b],
                 "batch_counts_SPBC": {b: int((g & (batch == b)).sum()) for b in np.unique(batch)},
                 "batch_counts_FPBC": {b: int((~g & (batch == b)).sum()) for b in np.unique(batch)},
                 "probes_analysed": len(ids), "probes_dropped_missing": int((~keep).sum()), "probes_without_density": int(np.isnan(ctx).sum()),
                 "age_median_SPBC": float(np.nanmedian(age[g])), "age_median_FPBC": float(np.nanmedian(age[~g])), "age_missing": int(np.isnan(age).sum())}
    save(out, res)
    log(f"E0 {res['E0']}")
    D = Design(X)
    rng = np.random.default_rng(SEED)
    mean_beta = X.mean(1)
    bins_beta = np.searchsorted(np.quantile(mean_beta, np.linspace(0, 1, N_BIN_BETA + 1)[1:-1]), mean_beta)
    dens_rank = rank_pct(ctx)
    dens_cls = np.where(np.isnan(ctx), -1, np.searchsorted(DENS_EDGES, ctx, side="right"))

    # --- feasibility (planted signal), pseudo-labels respecting batch; nothing here uses the real SPBC/FPBC contrast as an outcome
    log("stage F1: planted-signal feasibility for R1 / R3")
    feas1 = []
    cand_pl = np.flatnonzero((mean_beta > 0.3) & (mean_beta < 0.7))
    for t in range(N_FEAS_R1):
        gp = perm_within_batch(g, batch, rng)
        plant = rng.choice(cand_pl, PLANT_K, replace=False)
        Xp = X.copy()
        Xp[np.ix_(plant, np.flatnonzero(gp))] = np.clip(Xp[np.ix_(plant, np.flatnonzero(gp))] + PLANT_DELTA, 0, 1)
        Dp = Design(Xp)
        _, _, sig = Dp.dms(gp)
        nobs = int(sig.sum())
        nulls = np.array([int(Dp.dms(perm_within_batch(gp, batch, rng))[2].sum()) for _ in range(B_FEAS_R1)])
        feas1.append({"observed": nobs, "null_mean": float(nulls.mean()), "null_p95": float(np.quantile(nulls, 0.95)),
                      "p": float((1 + (nulls >= nobs).sum()) / (B_FEAS_R1 + 1)), "planted_recovered": float(sig[plant].mean())})
        del Xp, Dp
        log(f"  F1 trial {t}: {feas1[-1]}")
    r1_feasible = sum(f["p"] <= ALPHA and f["planted_recovered"] >= 0.5 for f in feas1) >= 4
    res["F1_planted_dms"] = {"delta": PLANT_DELTA, "k": PLANT_K, "trials": feas1, "feasible": bool(r1_feasible)}
    save(out, res)

    # --- R1
    log("stage R1: differentially methylated sites, Welch, |diff| >= 0.15 and p < 0.05")
    diff, p_all, sig = D.dms(g, full_p=True)
    n_dms, n_hyper, n_hypo = int(sig.sum()), int((sig & (diff > 0)).sum()), int((sig & (diff < 0)).sum())
    q_all = bh(p_all)
    n_fdr = int((sig & (q_all < ALPHA)).sum())
    q_dms = bh(np.where(sig, p_all, np.nan))
    n_fdr_dms_only = int((q_dms < ALPHA).sum())
    # descriptive variants (no verdict): Student and Mann-Whitney
    g1, g0 = X[:, g], X[:, ~g]
    st = stats.ttest_ind(g1, g0, axis=1, equal_var=True)
    n_student = int(((np.abs(diff) >= MIN_DIFF - 1e-12) & (st.pvalue < ALPHA)).sum())
    mw = stats.mannwhitneyu(g1, g0, axis=1, method="asymptotic")
    n_mwu = int(((np.abs(diff) >= MIN_DIFF - 1e-12) & (mw.pvalue < ALPHA)).sum())
    n_novar = int(np.isnan(p_all[np.abs(diff) >= MIN_DIFF - 1e-12]).sum())
    hyper_mask, hypo_mask = sig & (diff > 0), sig & (diff < 0)
    log(f"  DMS {n_dms} (hypo {n_hypo}, hyper {n_hyper}); BH over all probes {n_fdr}; BH over DMS only {n_fdr_dms_only}; Student {n_student}; Mann-Whitney {n_mwu}")

    log("stage R1b: batch-respecting label permutations")
    nulls = np.zeros((B_PERM, 5))   # total, hyper, hypo, mean density rank hyper, mean density rank hypo
    for b in range(B_PERM):
        gp = perm_within_batch(g, batch, rng)
        dp, _, s = D.dms(gp)
        hy, ho = s & (dp > 0), s & (dp < 0)
        nulls[b] = [s.sum(), hy.sum(), ho.sum(), np.nanmean(dens_rank[hy]) if hy.sum() else np.nan, np.nanmean(dens_rank[ho]) if ho.sum() else np.nan]
        if (b + 1) % 200 == 0:
            log(f"  permutation {b + 1}/{B_PERM}")
    nulls_unr = np.zeros(B_UNR)
    for b in range(B_UNR):
        nulls_unr[b] = D.dms(rng.permutation(g))[2].sum()
    p_perm = float((1 + (nulls[:, 0] >= n_dms).sum()) / (B_PERM + 1))
    frac_hypo = n_hypo / max(n_dms, 1)
    fh_null = nulls[:, 2] / np.maximum(nulls[:, 0], 1)
    ratio = n_dms / PAPER["dms"]
    v_a = "CONFIRMED" if 0.8 <= ratio <= 1.2 else ("REFUTED" if (ratio < 0.5 or ratio > 1.5) else "NOT CONFIRMED")
    v_b = "CONFIRMED" if p_perm <= ALPHA else ("NOT CONFIRMED" if r1_feasible else "INCONCLUSIVE")
    v_c = "CONFIRMED" if n_hypo > n_hyper else "REFUTED"
    rf = n_fdr / PAPER["fdr"]
    v_d = "CONFIRMED" if 0.5 <= rf <= 1.5 else ("REFUTED" if (rf < 0.25 or rf > 4) else "NOT CONFIRMED")
    res["R1"] = {"observed": {"dms": n_dms, "hypo": n_hypo, "hyper": n_hyper, "fraction_hypo": frac_hypo, "bh_all_probes": n_fdr, "bh_dms_only": n_fdr_dms_only,
                              "student_dms": n_student, "mannwhitney_dms": n_mwu, "candidate_probes_without_variance": n_novar},
                 "paper": PAPER, "ratio_dms": ratio, "ratio_fdr": rf,
                 "null_batch_perm": {"b": B_PERM, "dms_mean": float(nulls[:, 0].mean()), "dms_p95": float(np.quantile(nulls[:, 0], 0.95)), "dms_max": float(nulls[:, 0].max()),
                                     "p_one_sided": p_perm, "fraction_hypo_mean": float(np.nanmean(fh_null)),
                                     "p_fraction_hypo_ge": float((1 + (fh_null >= frac_hypo).sum()) / (B_PERM + 1))},
                 "null_unrestricted_perm": {"b": B_UNR, "dms_mean": float(nulls_unr.mean()), "dms_p95": float(np.quantile(nulls_unr, 0.95))},
                 "verdict": {"R1a_count_within_20pct": v_a, "R1b_not_random_vs_batch_permutation": v_b, "R1c_hypo_exceeds_hyper": v_c, "R1d_fdr_count_within_50pct": v_d}}
    save(out, res)
    log(f"  R1 verdicts {res['R1']['verdict']}; permutation p {p_perm:.4f}; null mean {nulls[:, 0].mean():.0f}")

    # --- R3 (density proxy)
    log("stage R3: CpG density of hyper / hypo DMS against mean-beta matched random probe sets")
    obs_hy, obs_ho = float(np.nanmean(dens_rank[hyper_mask])), float(np.nanmean(dens_rank[hypo_mask]))
    null_hy = matched_sets_mean(dens_rank, bins_beta, hyper_mask & ~np.isnan(dens_rank), rng, B_SETS)
    null_ho = matched_sets_mean(dens_rank, bins_beta, hypo_mask & ~np.isnan(dens_rank), rng, B_SETS)
    p_hy = float((1 + (null_hy >= obs_hy).sum()) / (B_SETS + 1))
    p_ho = float((1 + (null_ho <= obs_ho).sum()) / (B_SETS + 1))
    # feasibility: a same-size set drawn from the densest third must be detected
    top = np.flatnonzero(dens_rank > 2 / 3)
    feas3 = []
    for _ in range(5):
        fake = np.zeros(len(ids), bool)
        fake[rng.choice(top, int((hyper_mask & ~np.isnan(dens_rank)).sum()), replace=False)] = True
        o = float(np.nanmean(dens_rank[fake]))
        nl = matched_sets_mean(dens_rank, bins_beta, fake, rng, 200)
        feas3.append(float((1 + (nl >= o).sum()) / 201))
    r3_feasible = all(x <= ALPHA for x in feas3)
    if p_hy <= ALPHA and p_ho <= ALPHA:
        v3 = "CONFIRMED"
    elif obs_hy < np.median(null_hy) and obs_ho > np.median(null_ho):
        v3 = "REFUTED"
    else:
        v3 = "NOT CONFIRMED"
    if v3 != "CONFIRMED" and not r3_feasible:
        v3 = "INCONCLUSIVE"
    hy_perm = np.nanmean(nulls[:, 3] >= obs_hy)
    ho_perm = np.nanmean(nulls[:, 4] <= obs_ho)
    res["R3"] = {"proxy": "context35 (CpGs in the 35-bp context, EPIC manifest), average-rank percentile; CpG-island labels were not available", "n_hyper": int(hyper_mask.sum()), "n_hypo": int(hypo_mask.sum()),
                 "mean_density_rank_hyper": obs_hy, "null_hyper_mean": float(null_hy.mean()), "p_hyper_high_one_sided": p_hy,
                 "mean_density_rank_hypo": obs_ho, "null_hypo_mean": float(null_ho.mean()), "p_hypo_low_one_sided": p_ho,
                 "share_of_label_permutations_with_hyper_rank_ge_observed": float(hy_perm), "share_of_label_permutations_with_hypo_rank_le_observed": float(ho_perm),
                 "feasibility_p_planted_dense_sets": feas3, "feasible": bool(r3_feasible), "verdict": v3}
    save(out, res)
    log(f"  R3 {v3}: hyper {obs_hy:.3f} vs {null_hy.mean():.3f} (p {p_hy:.4f}); hypo {obs_ho:.3f} vs {null_ho.mean():.3f} (p {p_ho:.4f})")

    # --- R2 epiTOC
    log("stage R2: epiTOC (mean beta of the 385 CpGs)")
    cpgs = epitoc_cpgs(os.path.join(d, "dataETOC3.rda"))
    pos = {c: i for i, c in enumerate(ids)}
    et = np.array([pos[c] for c in cpgs if c in pos])
    score = X[et].mean(0)
    ok_age = ~np.isnan(age)
    coef = np.polyfit(age[ok_age], score[ok_age], 1)
    resid = np.full(score.shape, np.nan)
    resid[ok_age] = score[ok_age] - np.polyval(coef, age[ok_age])
    p_raw = float(stats.mannwhitneyu(score[g], score[~g], alternative="two-sided", method="exact").pvalue)
    p_age = float(stats.mannwhitneyu(resid[g & ok_age], resid[~g & ok_age], alternative="two-sided", method="exact").pvalue)
    med_s, med_f = float(np.median(score[g])), float(np.median(score[~g]))
    auc_obs = float(auc(score, g))
    # sets matched on mean-beta bin x density class
    strata_id = bins_beta * 10 + dens_cls
    pool = np.ones(len(ids), bool)
    pool[et] = False
    pool &= dens_cls >= 0
    sets, short = strata_sets(strata_id, et, pool, rng, B_SETS)
    null_auc = np.array([auc(X[s].mean(0), g) for s in sets])
    share = float((1 + (null_auc >= auc_obs).sum()) / (B_SETS + 1))
    # feasibility (planted shift of d = 1.2 sd of the score on pseudo-labels)
    log("stage F2: planted-signal feasibility for R2")
    feas2 = []
    for t in range(N_FEAS_R2):
        gp = perm_within_batch(g, batch, rng)
        sc = X[et].mean(0)
        sc = sc + PLANT_D * sc.std(ddof=1) * gp
        pp = float(stats.mannwhitneyu(sc[gp], sc[~gp], alternative="two-sided", method="exact").pvalue)
        a0 = float(auc(sc, gp))
        sub = sets[:B_FEAS_R2]
        na = np.array([auc(X[s].mean(0), gp) for s in sub])        # unplanted matched sets under the same pseudo-labels
        feas2.append({"p": pp, "auc": a0, "share": float((1 + (na >= a0).sum()) / (len(na) + 1))})
    r2_feasible = sum(f["p"] <= ALPHA for f in feas2) >= 7
    r2s_feasible = r2_feasible and sum(f["share"] <= ALPHA for f in feas2) >= 6
    if med_s > med_f and p_raw <= ALPHA and p_age <= ALPHA:
        v2 = "CONFIRMED"
    elif med_s < med_f and p_raw <= ALPHA:
        v2 = "REFUTED"
    else:
        v2 = "NOT CONFIRMED" if r2_feasible else "INCONCLUSIVE"
    if len(et) < 300:
        v2 = "INCONCLUSIVE"
    v2s = "SPECIFIC" if share <= ALPHA else ("NOT SPECIFIC" if r2s_feasible else "INCONCLUSIVE")
    # descriptive: Array 1 only, annotation-file labels, bimodality of the 385 CpGs (post hoc block in the facts file)
    a1 = batch == "Array 1"
    desc = {"array1_only": {"n_SPBC": int((g & a1).sum()), "n_FPBC": int((~g & a1).sum()), "auc": float(auc(score[a1], g[a1])),
                            "p_exact": float(stats.mannwhitneyu(score[g & a1], score[~g & a1], method="exact").pvalue)},
            "annotation_file_labels": {"n_SPBC": int(g_ann.sum()), "auc": float(auc(score, g_ann)), "p_exact": float(stats.mannwhitneyu(score[g_ann], score[~g_ann], method="exact").pvalue)},
            "student_p": float(stats.ttest_ind(score[g], score[~g], equal_var=False).pvalue),
            "shapiro_p_SPBC": float(stats.shapiro(score[g]).pvalue), "shapiro_p_FPBC": float(stats.shapiro(score[~g]).pvalue),
            "epitoc_cpg_mean_beta_SPBC": float(X[et][:, g].mean()), "epitoc_cpg_mean_beta_FPBC": float(X[et][:, ~g].mean()),
            "fraction_epitoc_betas_below_0.2": {"SPBC": float((X[et][:, g] < 0.2).mean()), "FPBC": float((X[et][:, ~g] < 0.2).mean())},
            "fraction_epitoc_betas_above_0.8": {"SPBC": float((X[et][:, g] > 0.8).mean()), "FPBC": float((X[et][:, ~g] > 0.8).mean())},
            "age_slope_per_year": float(coef[0])}
    res["R2"] = {"n_epitoc_cpgs_present": int(len(et)), "median_score_SPBC": med_s, "median_score_FPBC": med_f, "auc_SPBC_higher": auc_obs,
                 "p_wilcoxon_exact": p_raw, "p_wilcoxon_age_adjusted_residuals": p_age, "paper_p": PAPER["epitoc_p"], "paper_p_age": PAPER["epitoc_p_age"],
                 "matched_sets": {"b": B_SETS, "strata": "mean-beta bin (20) x context35 class (4)", "members_with_fallback_pool": int(short), "auc_mean": float(null_auc.mean()),
                                  "auc_sd": float(null_auc.std(ddof=1)), "auc_p95": float(np.quantile(null_auc, 0.95)), "share_ge_observed": share},
                 "feasibility": {"trials": feas2, "R2_feasible": bool(r2_feasible), "R2s_feasible": bool(r2s_feasible), "planted_d": PLANT_D},
                 "descriptive": desc, "verdict": {"R2_epitoc_higher_in_SPBC": v2, "R2s_specific_to_epitoc_set": v2s}}
    save(out, res)
    log(f"  R2 {v2}; R2s {v2s}; p {p_raw:.4f}; age-adjusted {p_age:.4f}; AUC {auc_obs:.3f}; null p95 {np.quantile(null_auc, 0.95):.3f}")
    res["run_seconds"] = round(time.time() - t0, 1)
    save(out, res)
    log("done")
    print(json.dumps({"verdicts": {"R1": res["R1"]["verdict"], "R2": res["R2"]["verdict"], "R3": v3}}, indent=1))
    return 0


# ---------------------------------------------------------------- self-test
def selftest():
    rng = np.random.default_rng(3)
    ok = []
    n1, n0, P = 13, 29, 4000
    g = np.r_[np.ones(n1, bool), np.zeros(n0, bool)]
    batch = np.array(["Array 1"] * 19 + ["Array 2"] * 23)
    base = rng.uniform(0.05, 0.95, P)
    X = np.clip(base[:, None] + rng.normal(0, 0.06, (P, 42)), 0.001, 0.999)
    plant = np.arange(400)
    Xp = X.copy()
    Xp[np.ix_(plant, np.flatnonzero(g))] = np.clip(Xp[np.ix_(plant, np.flatnonzero(g))] + 0.25, 0, 1)
    D = Design(Xp)
    diff, p, sig = D.dms(g, full_p=True)
    t = stats.ttest_ind(Xp[:, g], Xp[:, ~g], axis=1, equal_var=False)
    ok.append(("Welch p agrees with scipy", np.nanmax(np.abs(p - t.pvalue)) < 1e-9))
    d2, p2, s2 = D.dms(g)
    ok.append(("candidate-only p gives the same DMS set", bool((s2 == sig).all())))
    ok.append(("planted sites are recovered (>= 90 percent)", sig[plant].mean() >= 0.9))
    ok.append(("false DMS outside the planted set are rare", sig[400:].sum() <= 5))
    # permuted probe order gives the same count (features matched by id, not position)
    perm = rng.permutation(P)
    Dq = Design(Xp[perm])
    ok.append(("permuted probe order: same DMS count", int(Dq.dms(g)[2].sum()) == int(sig.sum())))
    # constant probe and constant-in-group probe do not produce NaN counts or crashes
    Xc = Xp.copy()
    Xc[0] = 0.5
    Xc[1, g] = 0.9
    Xc[1, ~g] = 0.2
    dd, pc, sc = Design(Xc).dms(g, full_p=True)
    ok.append(("constant probe is excluded, not counted", (not sc[0]) and np.isnan(pc[0])))
    # BH
    pv = np.array([0.001, 0.01, 0.02, 0.5, np.nan])
    qv = bh(pv)
    ok.append(("BH matches the hand value", np.allclose(qv[:4], [0.004, 0.02, 0.02 * 4 / 3, 0.5]) and np.isnan(qv[4])))
    # batch-respecting permutation keeps Array 2 all FPBC and the group size
    gp = perm_within_batch(g, batch, rng)
    ok.append(("permutation keeps batch counts", gp.sum() == 13 and not gp[19:].any()))
    # AUC
    ok.append(("AUC 1 for perfect separation, 0.5 for ties", auc(np.r_[np.ones(13) * 2, np.zeros(29)], g) == 1.0 and auc(np.zeros(42), g) == 0.5))
    # planted epiTOC-like score shift detected, null shift not
    sc = rng.normal(0, 1, 42) + 1.2 * g
    ok.append(("exact Wilcoxon detects a 1.2 sd shift (this seed)", stats.mannwhitneyu(sc[g], sc[~g], method="exact").pvalue < 0.05))
    # density rank and matched sets
    ctx = rng.integers(0, 12, P).astype(float)
    ctx[:5] = np.nan
    rk = rank_pct(ctx)
    bins = np.searchsorted(np.quantile(base, np.linspace(0, 1, 21)[1:-1]), base)
    member = np.zeros(P, bool)
    member[np.flatnonzero(ctx >= 9)[:300]] = True
    nl = matched_sets_mean(rk, bins, member, rng, 200)
    ok.append(("matched sets detect a planted dense set", (nl >= np.nanmean(rk[member])).mean() < 0.01 and np.isnan(rk[:5]).all()))
    # epiTOC parser: finds the 385-vector among others in a synthetic XDR buffer
    def strsxp(v):
        b = struct.pack(">II", 0x10, len(v))
        for s in v:
            e = s.encode()
            b += struct.pack(">II", 0x00040009, len(e)) + e
        return b
    ids385 = [f"cg{i:08d}" for i in range(385)]
    buf = b"RDX3\n" + strsxp([f"cg{i:08d}" for i in range(170)]) + b"\x00" * 7 + strsxp(ids385) + strsxp(["a", "b"])
    vs = [v for v in parse_strsxp_vectors(buf) if len(v) == 385]
    ok.append(("rda parser returns the 385 ids in order", len(vs) == 1 and vs[0] == ids385))
    # matched strata sets: same stratum, member excluded
    st = rng.integers(0, 5, P)
    mem = np.arange(50)
    pool = np.ones(P, bool)
    pool[mem] = False
    sets, short = strata_sets(st, mem, pool, rng, 20)
    ok.append(("strata sets respect stratum and exclude members", bool((st[sets] == st[mem][None, :]).all()) and not np.isin(sets, mem).any()))
    for n, c in ok:
        print("PASS" if c else "FAIL", n)
    print(f"\nCHROMATIN-METHYLATION-SPBC REPLAY SELF-TEST: {sum(bool(c) for _, c in ok)}/{len(ok)} pass")
    return 0 if all(c for _, c in ok) else 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--run")
    ap.add_argument("--out")
    a = ap.parse_args()
    sys.exit(selftest() if a.selftest else run(a.run, a.out))
