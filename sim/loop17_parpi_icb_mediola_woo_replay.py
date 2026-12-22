#!/usr/bin/env python3
"""
Loop 17 — Pre-registered real-data audit of PARP-inhibitor priming + anti-PD-L1 immunotherapy
across two independent late-2026 human clinical trials:
  1. GSE341672 (MEDIOLA-WOO, NCT03594396, Seoul National University Hospital, Koh & Im et al. Dec 2026):
     54 TNBC/ER-low breast cancer patients x 3 serial biopsies (n=160; 155 QC-pass):
     Baseline -> OT1 (Day 14, olaparib only) -> OT2 (Day 29, olaparib + durvalumab).
  2. GSE309848 (NCI mCRPC, NCT02484404, Sowalsky et al. Nov 2026):
     38 mCRPC patients (34 with Baseline) x longitudinal buffy coat blood RNA-seq (n=93) treated
     with the identical olaparib + durvalumab regimen.

Pre-registration: protocol/PREREG-LOOP17-PARPI-ICB-MEDIOLA-WOO.md (locked 2026-12-22).
Audit-patched after zero-context Goldfish review (A1-A6 & B1-B9).
Research audit only; no clinical, diagnostic, prognostic, or therapeutic claim.
"""

from __future__ import annotations

import gzip
import hashlib
import json
import math
import pathlib
import urllib.request
from collections import Counter
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd
from scipy import stats
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import StratifiedKFold
from sklearn.preprocessing import StandardScaler

SEED = 20261222
N_PERM = 2000
N_PANELS = 2000

REPO = pathlib.Path(__file__).resolve().parents[1]
CACHE = pathlib.Path("/tmp/loop17_cache")
CACHE.mkdir(parents=True, exist_ok=True)

URLS = {
    "gse341672_matrix": "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE341nnn/GSE341672/matrix/GSE341672_series_matrix.txt.gz",
    "gse341672_tpm": "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE341nnn/GSE341672/suppl/GSE341672_MEDIOLA_gene_TPM.tsv.gz",
    "gse309848_matrix": "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE309nnn/GSE309848/matrix/GSE309848_series_matrix.txt.gz",
    "gse309848_tpm": "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE309nnn/GSE309848/suppl/GSE309848_merged.tpm.annotated.txt.gz",
}

PANELS: Dict[str, List[str]] = {
    "CYT_8": ["CD8A", "CD8B", "CD3E", "CD247", "PRF1", "GZMB", "IFNG", "FASLG"],
    "LICENSE_4": ["CD4", "CD40", "CD40LG", "HLA-DRA"],
    "ISG_IFN_12": [
        "IFIT1", "IFIT2", "IFIT3", "ISG15", "MX1", "OAS1",
        "RSAD2", "IRF7", "STAT1", "STAT2", "CXCL10", "CCL5",
    ],
    "MHCI_APM_6": ["HLA-A", "HLA-B", "HLA-C", "B2M", "TAP1", "TAP2"],
    "TLS_CXCL13_6": ["CXCL13", "MS4A1", "CD79A", "LAMP3", "CCR7", "SELL"],
    "PROLIF_10": [
        "MKI67", "TOP2A", "CDK1", "CCNB1", "CCNB2",
        "BIRC5", "AURKA", "AURKB", "E2F1", "MCM2",
    ],
    "EMT_ANGIO_8": ["VIM", "FN1", "SNAI1", "ZEB1", "TWIST1", "VEGFA", "KDR", "PECAM1"],
}

PLAIN_GENES = ["CD8A", "CD274", "CXCL13", "MKI67"]
BENEFIT_WHITELIST = {"partial response", "unconfirmed partial response", "stable disease"}
PD_WHITELIST = {"progressive disease"}


def fetch_cached(key: str) -> Tuple[pathlib.Path, str]:
    url = URLS[key]
    fname = url.split("/")[-1]
    dest = CACHE / fname
    if not dest.exists() or dest.stat().st_size == 0:
        urllib.request.urlretrieve(url, dest)
    sha = hashlib.sha256(dest.read_bytes()).hexdigest()
    return dest, sha


def parse_series_matrix(gz_path: pathlib.Path) -> pd.DataFrame:
    text = gzip.decompress(gz_path.read_bytes()).decode("utf-8", errors="replace")
    gsms: List[str] = []
    titles: List[str] = []
    descs: List[List[str]] = []
    chars: List[List[str]] = []
    for line in text.splitlines():
        if line.startswith("!Sample_geo_accession"):
            gsms = [x.strip().strip('"') for x in line.split("\t")[1:]]
        elif line.startswith("!Sample_title"):
            titles = [x.strip().strip('"') for x in line.split("\t")[1:]]
        elif line.startswith("!Sample_description"):
            descs.append([x.strip().strip('"') for x in line.split("\t")[1:]])
        elif line.startswith("!Sample_characteristics_ch1"):
            chars.append([x.strip().strip('"') for x in line.split("\t")[1:]])
        elif line.startswith("!series_matrix_table_begin"):
            break
    rows = []
    for i, gsm in enumerate(gsms):
        rec = {"gsm": gsm, "title": titles[i] if i < len(titles) else ""}
        for drow in descs:
            if i < len(drow) and ":" in drow[i]:
                k, v = drow[i].split(":", 1)
                if k.strip().lower().replace(" ", "_") == "library_name":
                    rec["library_name"] = v.strip()
        for crow in chars:
            if i < len(crow) and ":" in crow[i]:
                k, v = crow[i].split(":", 1)
                rec[k.strip().lower().replace(" ", "_")] = v.strip()
        rows.append(rec)
    return pd.DataFrame(rows)


def load_log2_tpm(gz_path: pathlib.Path) -> pd.DataFrame:
    df = pd.read_csv(gz_path, sep="\t", compression="gzip")
    gene_col = df.columns[0]
    df[gene_col] = df[gene_col].astype(str).str.strip()
    df = df.dropna(subset=[gene_col])
    df = df.groupby(gene_col, sort=False).mean(numeric_only=True)
    return np.log2(df.astype(np.float64) + 1.0)


def build_decile_pool(expr: pd.DataFrame, min_mean: float = 0.5) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    means = expr.mean(axis=1).values
    mask = np.isfinite(means) & (means >= min_mean)
    genes = expr.index.values[mask]
    m_sub = means[mask]
    edges = np.quantile(m_sub, np.linspace(0, 1, 11))
    edges[0] -= 1e-6
    edges[-1] += 1e-6
    dec = np.clip(np.digitize(m_sub, edges[1:-1]), 0, 9)
    return genes, m_sub, dec


def sample_matched_panels(
    target_genes: List[str],
    expr: pd.DataFrame,
    pool_genes: np.ndarray,
    pool_means: np.ndarray,
    pool_dec: np.ndarray,
    n_panels: int,
    rng: np.random.Generator,
) -> np.ndarray:
    present = [g for g in target_genes if g in expr.index]
    edges = np.quantile(pool_means, np.linspace(0, 1, 11))
    t_means = expr.loc[present].mean(axis=1).values
    t_decs = np.clip(np.digitize(t_means, edges[1:-1]), 0, 9)
    dec_buckets = [np.where(pool_dec == d)[0] for d in range(10)]
    out = np.empty((n_panels, len(present)), dtype=np.int32)
    for j, d in enumerate(t_decs):
        out[:, j] = rng.choice(dec_buckets[int(d)], size=n_panels, replace=True)
    return out


def score_panel(expr: pd.DataFrame, genes: List[str]) -> Tuple[np.ndarray, List[str], List[str]]:
    present = [g for g in genes if g in expr.index]
    missing = [g for g in genes if g not in expr.index]
    return expr.loc[present].mean(axis=0).values, present, missing


def score_panel_zmean(expr_sub: pd.DataFrame, genes: List[str]) -> np.ndarray:
    """Within-timepoint z-scored panel mean (PREREG Section 2 cross-check)."""
    present = [g for g in genes if g in expr_sub.index]
    mat = expr_sub.loc[present].values.astype(np.float64)
    mu = mat.mean(axis=1, keepdims=True)
    sd = mat.std(axis=1, keepdims=True)
    sd = np.where(sd < 1e-12, 1.0, sd)
    return ((mat - mu) / sd).mean(axis=0)


def residualize_binary(y_vec: np.ndarray, batch_ind: np.ndarray) -> np.ndarray:
    """Exact OLS residualization on binary indicator with matching ddof=0."""
    b = batch_ind.astype(np.float64)
    bm = b.mean()
    ym = y_vec.mean()
    var_b = float(np.mean((b - bm) ** 2))
    if var_b < 1e-12:
        return y_vec.copy()
    slope = float(np.mean((b - bm) * (y_vec - ym))) / var_b
    return y_vec - slope * (b - bm)


def paired_sign_perm(diffs: np.ndarray, direction: str, n_perm: int, rng: np.random.Generator) -> Tuple[float, float, float, float]:
    obs = float(np.mean(diffs))
    signs = rng.choice([-1.0, 1.0], size=(n_perm, len(diffs)))
    null = (signs * diffs[None, :]).mean(axis=1)
    p = (1 + int(np.sum(null >= obs) if direction == "gt" else np.sum(null <= obs))) / (n_perm + 1)
    idx = rng.integers(0, len(diffs), size=(2000, len(diffs)))
    boot = diffs[idx].mean(axis=1)
    return obs, float(p), float(np.quantile(boot, 0.025)), float(np.quantile(boot, 0.975))


def group_diff_perm(vals: np.ndarray, labels: np.ndarray, direction: str, n_perm: int, rng: np.random.Generator) -> Tuple[float, float, float, float]:
    y = labels.astype(int)
    obs = float(vals[y == 1].mean() - vals[y == 0].mean())
    n1 = int(y.sum())
    n = len(y)
    null = np.empty(n_perm, dtype=np.float64)
    for i in range(n_perm):
        perm = rng.permutation(n)
        null[i] = vals[perm[:n1]].mean() - vals[perm[n1:]].mean()
    p = (1 + int(np.sum(null >= obs) if direction == "gt" else np.sum(null <= obs))) / (n_perm + 1)
    v1, v0 = vals[y == 1], vals[y == 0]
    b1 = v1[rng.integers(0, len(v1), size=(2000, len(v1)))].mean(axis=1)
    b0 = v0[rng.integers(0, len(v0), size=(2000, len(v0)))].mean(axis=1)
    diff_b = b1 - b0
    return obs, float(p), float(np.quantile(diff_b, 0.025)), float(np.quantile(diff_b, 0.975))


def fast_auroc(y: np.ndarray, scores: np.ndarray) -> float:
    """Exact Mann-Whitney AUROC (matches sklearn roc_auc_score to 1e-12, 20x faster)."""
    ranks = stats.rankdata(scores)
    y1 = y == 1
    n1 = int(y1.sum())
    n0 = len(y) - n1
    return float((ranks[y1].sum() - n1 * (n1 + 1) / 2.0) / (n1 * n0))


def panel_null_pvalue(obs: float, stat_fn, pool_mat: np.ndarray, panel_idx: np.ndarray, direction: str) -> Tuple[float, float, float]:
    # Pre-compute (n_panels, n_samples) score matrix in one vectorized NumPy op
    panel_scores = pool_mat[panel_idx].mean(axis=1)
    null = np.fromiter((stat_fn(panel_scores[i]) for i in range(panel_scores.shape[0])), dtype=np.float64, count=panel_scores.shape[0])
    p = (1 + int(np.sum(null >= obs) if direction == "gt" else np.sum(null <= obs))) / (len(null) + 1)
    return float(p), float(np.mean(null)), float(np.std(null))


def auroc_perm(vals: np.ndarray, labels: np.ndarray, direction: str, n_perm: int, rng: np.random.Generator) -> Tuple[float, float, float, float]:
    y = labels.astype(int)
    s = vals if direction == "gt" else -vals
    ranks = stats.rankdata(s)
    n1 = int(y.sum())
    n0 = len(y) - n1
    obs = float((ranks[y == 1].sum() - n1 * (n1 + 1) / 2.0) / (n1 * n0))
    # Fast permutation using precomputed ranks
    null = np.empty(n_perm, dtype=np.float64)
    n = len(y)
    for i in range(n_perm):
        idx = rng.choice(n, size=n1, replace=False)
        null[i] = (ranks[idx].sum() - n1 * (n1 + 1) / 2.0) / (n1 * n0)
    p = (1 + int(np.sum(null >= obs))) / (n_perm + 1)
    boots = []
    for _ in range(1500):
        idx = rng.integers(0, n, size=n)
        yb = y[idx]
        if yb.sum() == 0 or yb.sum() == n:
            continue
        boots.append(fast_auroc(yb, s[idx]))
    return obs, float(p), float(np.quantile(boots, 0.025)), float(np.quantile(boots, 0.975))


def cv_auroc_oof(X: np.ndarray, y: np.ndarray, batch_ind: np.ndarray | None = None, seed: int = SEED) -> Tuple[float, np.ndarray]:
    """5-fold stratified CV out-of-fold probabilities; optional in-fold binary batch residualization (zero leakage)."""
    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=seed)
    oof = np.zeros(len(y), dtype=np.float64)
    for tr, te in skf.split(X, y):
        Xtr = X[tr].astype(np.float64).copy()
        Xte = X[te].astype(np.float64).copy()
        if batch_ind is not None:
            btr = batch_ind[tr].astype(np.float64)
            bte = batch_ind[te].astype(np.float64)
            bm = btr.mean()
            var_b = float(np.mean((btr - bm) ** 2))
            if var_b > 1e-12:
                for j in range(Xtr.shape[1]):
                    xm = Xtr[:, j].mean()
                    slope = float(np.mean((btr - bm) * (Xtr[:, j] - xm))) / var_b
                    Xtr[:, j] -= slope * (btr - bm)
                    Xte[:, j] -= slope * (bte - bm)
        sc = StandardScaler().fit(Xtr)
        clf = LogisticRegression(max_iter=2000, random_state=seed)
        clf.fit(sc.transform(Xtr), y[tr])
        oof[te] = clf.predict_proba(sc.transform(Xte))[:, 1]
    return float(roc_auc_score(y, oof)), oof


def paired_auc_boot(y: np.ndarray, p1: np.ndarray, p2: np.ndarray, rng: np.random.Generator) -> Tuple[float, float, float, float]:
    obs = float(roc_auc_score(y, p1) - roc_auc_score(y, p2))
    diffs = []
    n = len(y)
    for _ in range(2000):
        idx = rng.integers(0, n, size=n)
        if len(np.unique(y[idx])) < 2:
            continue
        diffs.append(roc_auc_score(y[idx], p1[idx]) - roc_auc_score(y[idx], p2[idx]))
    diffs = np.array(diffs)
    p_1s = (1 + int(np.sum(diffs <= 0.0))) / (len(diffs) + 1)
    return obs, float(p_1s), float(np.quantile(diffs, 0.025)), float(np.quantile(diffs, 0.975))


def logistic_multivar_wald(X: np.ndarray, y: np.ndarray, direction: str) -> Tuple[float, float, float, float]:
    """Return (coef_0, se_0, p_wald_1s, p_wald_2s) for column 0."""
    n, p = X.shape
    Xd = np.column_stack([np.ones(n), X])
    beta = np.zeros(p + 1, dtype=np.float64)
    for _ in range(50):
        eta = np.clip(Xd @ beta, -30, 30)
        mu = 1.0 / (1.0 + np.exp(-eta))
        w = np.clip(mu * (1.0 - mu), 1e-8, None)
        H = Xd.T @ (w[:, None] * Xd) + 1e-6 * np.eye(p + 1)
        g = Xd.T @ (y - mu)
        step = np.linalg.solve(H, g)
        beta += step
        if np.max(np.abs(step)) < 1e-8:
            break
    eta = np.clip(Xd @ beta, -30, 30)
    mu = 1.0 / (1.0 + np.exp(-eta))
    w = np.clip(mu * (1.0 - mu), 1e-8, None)
    cov = np.linalg.inv(Xd.T @ (w[:, None] * Xd) + 1e-6 * np.eye(p + 1))
    b1 = float(beta[1])
    se1 = float(math.sqrt(max(cov[1, 1], 1e-12)))
    z = b1 / se1
    p2 = float(2.0 * (1.0 - stats.norm.cdf(abs(z))))
    p1 = float(1.0 - stats.norm.cdf(z)) if direction == "gt" else float(stats.norm.cdf(z))
    return b1, se1, p1, p2


def main() -> None:
    rng = np.random.default_rng(SEED)
    print("Fetching & verifying GEO cohorts...")
    checksums = {}
    paths = {}
    for k in URLS:
        p, sha = fetch_cached(k)
        paths[k] = p
        checksums[k] = {"file": p.name, "bytes": p.stat().st_size, "sha256": sha}

    # ------------------------------------------------------------------
    # COHORT 1: GSE341672 (MEDIOLA-WOO, TNBC / ER-low Breast Cancer)
    # ------------------------------------------------------------------
    meta1 = parse_series_matrix(paths["gse341672_matrix"])
    expr1 = load_log2_tpm(paths["gse341672_tpm"])

    meta1["sample_id"] = meta1["library_name"]
    meta1["tp"] = meta1["timepoint"].apply(
        lambda s: "BL" if "baseline" in s.lower() else ("OT1" if "on-treatment 1" in s.lower() else "OT2")
    )
    meta1["pcr"] = (meta1["pathologic_complete_response"].str.lower() == "yes").astype(int)
    meta1["fhrd"] = (meta1["functional_hrd_(rad51)"].str.lower() == "yes").astype(int)
    meta1["gbrca"] = (meta1["germline_brca1/2_mutation"].str.lower() == "yes").astype(int)
    meta1["pdl1"] = (meta1["pd-l1_(22c3)"].str.lower() == "positive").astype(int)
    meta1["tls"] = (meta1["tertiary_lymphoid_structure"].str.lower() == "yes").astype(int)
    meta1["stage3"] = (meta1["clinical_stage"].str.upper() == "III").astype(int)
    meta1["er_low"] = meta1["er_status"].str.lower().str.contains("low").astype(int)
    meta1["qc_pass"] = (meta1["qc_status"].str.lower() == "pass").astype(int)
    meta1["batch_num"] = meta1["batch"].str.extract(r"(\d+)").astype(int)

    # A1 FIX: Audit time-invariance of every clinical covariate across biopsies per patient!
    cov_invariance = {}
    for col in ["pcr", "fhrd", "gbrca", "pdl1", "tls", "stage3", "er_low"]:
        n_vary = int((meta1.groupby("patient_id")[col].nunique() > 1).sum())
        cov_invariance[col] = {"n_patients_varying_across_timepoints": n_vary, "time_invariant": n_vary == 0}
    print("GSE341672 covariate time-invariance:", cov_invariance)

    # Build patient-level Baseline covariate lookup (always pull baseline covariates for multivariable adjustment!)
    bl_cov_lookup = meta1[meta1["tp"] == "BL"].set_index("patient_id")[["pcr", "fhrd", "gbrca", "pdl1", "stage3", "er_low", "tls", "batch_num"]]
    assert len(bl_cov_lookup) == 54, "Expected 54 baseline patient records"

    expr1 = expr1[meta1["sample_id"].tolist()]
    batch_xtab = pd.crosstab(meta1["tp"], meta1["batch"]).to_dict()

    panel_cov1 = {}
    panel_missing1 = {}
    for pname, genes in PANELS.items():
        sc, pres, miss = score_panel(expr1, genes)
        meta1[pname] = sc
        panel_cov1[pname] = f"{len(pres)}/{len(genes)}"
        if miss:
            panel_missing1[pname] = miss
    for g in PLAIN_GENES:
        meta1[f"GENE_{g}"] = expr1.loc[g].values if g in expr1.index else np.nan
    print("Missing panel genes in GSE341672:", panel_missing1)

    m1 = meta1[meta1["qc_pass"] == 1].copy().reset_index(drop=True)
    e1 = expr1[m1["sample_id"].tolist()]

    pool_genes1, pool_means1, pool_dec1 = build_decile_pool(e1, min_mean=0.5)
    pool_mat1 = e1.loc[pool_genes1].values
    col_pos = {sid: i for i, sid in enumerate(m1["sample_id"].tolist())}
    panel_null_idx1 = {
        pname: sample_matched_panels(genes, e1, pool_genes1, pool_means1, pool_dec1, N_PANELS, rng)
        for pname, genes in PANELS.items()
    }

    # Exact biopsy-level & ever-patient TLS counts (A1 fix)
    tls_by_tp_all = {tp: f"{int(meta1[meta1['tp']==tp]['tls'].sum())}/{int((meta1['tp']==tp).sum())}" for tp in ["BL", "OT1", "OT2"]}
    tls_by_tp_qc = {tp: f"{int(m1[m1['tp']==tp]['tls'].sum())}/{int((m1['tp']==tp).sum())}" for tp in ["BL", "OT1", "OT2"]}
    ever_tls_patients = int((meta1.groupby("patient_id")["tls"].max() == 1).sum())
    qc_excluded_by_tp = {tp: int(((meta1["tp"] == tp) & (meta1["qc_pass"] == 0)).sum()) for tp in ["BL", "OT1", "OT2"]}

    results: Dict[str, object] = {
        "study": "Loop 17 — PARPi (Olaparib) + Anti-PD-L1 (Durvalumab) Across MEDIOLA-WOO TNBC (GSE341672) & NCI mCRPC (GSE309848)",
        "date": "2026-12-22",
        "seed": SEED,
        "n_perm": N_PERM,
        "n_panels": N_PANELS,
        "checksums": checksums,
        "gse341672_overview": {
            "n_samples_total": int(len(meta1)),
            "n_samples_qc_pass": int(len(m1)),
            "qc_excluded_by_tp": qc_excluded_by_tp,
            "n_patients": int(meta1["patient_id"].nunique()),
            "n_pcr_patients": int(bl_cov_lookup["pcr"].sum()),
            "n_nonpcr_patients": int((1 - bl_cov_lookup["pcr"]).sum()),
            "n_fhrd_baseline_patients": int(bl_cov_lookup["fhrd"].sum()),
            "n_gbrca_patients": int(bl_cov_lookup["gbrca"].sum()),
            "n_pdl1_baseline_patients": int(bl_cov_lookup["pdl1"].sum()),
            "tls_biopsy_level_all160": tls_by_tp_all,
            "tls_biopsy_level_qc_pass": tls_by_tp_qc,
            "n_ever_tls_patients": ever_tls_patients,
            "covariate_time_invariance": cov_invariance,
            "batch_x_timepoint": {str(k): {str(k2): int(v2) for k2, v2 in v.items()} for k, v in batch_xtab.items()},
            "qc_pass_by_tp": {str(k): int(v) for k, v in m1["tp"].value_counts().to_dict().items()},
            "panel_coverage": panel_cov1,
            "missing_panel_genes": panel_missing1,
        },
        "hypotheses": {},
    }

    def get_pairs(df_sub: pd.DataFrame, tp_a: str, tp_b: str) -> pd.DataFrame:
        da = df_sub[df_sub["tp"] == tp_a].set_index("patient_id")
        db = df_sub[df_sub["tp"] == tp_b].set_index("patient_id")
        common = sorted(set(da.index) & set(db.index))
        return pd.DataFrame({
            "patient_id": common,
            "sid_a": [da.loc[p, "sample_id"] for p in common],
            "sid_b": [db.loc[p, "sample_id"] for p in common],
            "pcr": [int(bl_cov_lookup.loc[p, "pcr"]) for p in common],
            "fhrd": [int(bl_cov_lookup.loc[p, "fhrd"]) for p in common],
            "gbrca": [int(bl_cov_lookup.loc[p, "gbrca"]) for p in common],
            "pdl1_bl": [int(bl_cov_lookup.loc[p, "pdl1"]) for p in common],
            "tls_a": [int(da.loc[p, "tls"]) for p in common],
            "tls_b": [int(db.loc[p, "tls"]) for p in common],
            "batch_a": [int(da.loc[p, "batch_num"]) for p in common],
            "batch_b": [int(db.loc[p, "batch_num"]) for p in common],
        })

    # ------------------------------------------------------------------
    # H1: Batch-free Durvalumab incremental induction (OT2 - OT1, batch 3)
    # ------------------------------------------------------------------
    pairs_12 = get_pairs(m1, "OT1", "OT2")
    idx_ot1 = np.array([col_pos[s] for s in pairs_12["sid_a"]])
    idx_ot2 = np.array([col_pos[s] for s in pairs_12["sid_b"]])
    assert (pairs_12["batch_a"] == 3).all() and (pairs_12["batch_b"] == 3).all()

    h1_panels = {}
    for pname in ["CYT_8", "ISG_IFN_12", "LICENSE_4", "MHCI_APM_6", "TLS_CXCL13_6", "PROLIF_10", "EMT_ANGIO_8"]:
        s_vec = m1[pname].values
        diffs = s_vec[idx_ot2] - s_vec[idx_ot1]
        direction = "lt" if pname == "PROLIF_10" else "gt"
        obs, p_perm, lo, hi = paired_sign_perm(diffs, direction, N_PERM, rng)
        p_pan, n_mu, n_sd = panel_null_pvalue(
            obs, lambda v: float(np.mean(v[idx_ot2] - v[idx_ot1])), pool_mat1, panel_null_idx1[pname], direction
        )
        h1_panels[pname] = {
            "n_pairs": int(len(diffs)), "mean_delta": obs, "ci95": [lo, hi],
            "p_perm_1s": p_perm, "p_panel_1s": p_pan, "null_panel_mean": n_mu, "null_panel_sd": n_sd,
        }
    h1_plain = {}
    for g in PLAIN_GENES:
        diffs = m1[f"GENE_{g}"].values[idx_ot2] - m1[f"GENE_{g}"].values[idx_ot1]
        obs, p_perm, lo, hi = paired_sign_perm(diffs, "lt" if g == "MKI67" else "gt", N_PERM, rng)
        h1_plain[g] = {"mean_delta": obs, "ci95": [lo, hi], "p_perm_1s": p_perm}

    h1_pass = (
        h1_panels["CYT_8"]["mean_delta"] > 0 and h1_panels["CYT_8"]["p_perm_1s"] <= 0.05 and h1_panels["CYT_8"]["p_panel_1s"] <= 0.05
        and h1_panels["ISG_IFN_12"]["mean_delta"] > 0 and h1_panels["ISG_IFN_12"]["p_perm_1s"] <= 0.05 and h1_panels["ISG_IFN_12"]["p_panel_1s"] <= 0.05
    )
    results["hypotheses"]["H1"] = {
        "verdict": "CONFIRMED" if h1_pass else "NOT_CONFIRMED",
        "batch_design": "100% within batch 3 (zero sequencing-batch confounding; single-arm caveat: cannot separate durvalumab from extra 15d olaparib/biopsy effect)",
        "n_pairs": int(len(pairs_12)),
        "panels": h1_panels,
        "plain_genes": h1_plain,
    }

    # ------------------------------------------------------------------
    # H2: DiD (OT1 - BL) on PROLIF_10 in pCR vs non-pCR + A2 Baseline batch 1/2 adjustment!
    # ------------------------------------------------------------------
    pairs_01 = get_pairs(m1, "BL", "OT1")
    idx_bl01 = np.array([col_pos[s] for s in pairs_01["sid_a"]])
    idx_ot01 = np.array([col_pos[s] for s in pairs_01["sid_b"]])
    y_pcr01 = pairs_01["pcr"].values
    b2_01 = (pairs_01["batch_a"].values == 2).astype(np.float64)

    h2_panels = {}
    for pname in ["PROLIF_10", "CYT_8", "LICENSE_4", "ISG_IFN_12", "MHCI_APM_6", "TLS_CXCL13_6", "EMT_ANGIO_8"]:
        s_vec = m1[pname].values
        deltas = s_vec[idx_ot01] - s_vec[idx_bl01]
        direction = "lt" if pname in ("PROLIF_10", "EMT_ANGIO_8") else "gt"
        obs, p_perm, lo, hi = group_diff_perm(deltas, y_pcr01, direction, N_PERM, rng)
        p_pan, n_mu, _ = panel_null_pvalue(
            obs,
            lambda v: float((v[idx_ot01] - v[idx_bl01])[y_pcr01 == 1].mean() - (v[idx_ot01] - v[idx_bl01])[y_pcr01 == 0].mean()),
            pool_mat1, panel_null_idx1[pname], direction,
        )
        # A2 FIX: Residualize Baseline values (or deltas) on Baseline batch 1 vs 2!
        deltas_badj = residualize_binary(deltas, b2_01)
        obs_adj, p_perm_adj, lo_adj, hi_adj = group_diff_perm(deltas_badj, y_pcr01, direction, N_PERM, rng)
        p_pan_adj, n_mu_adj, _ = panel_null_pvalue(
            obs_adj,
            lambda v: float(
                residualize_binary(v[idx_ot01] - v[idx_bl01], b2_01)[y_pcr01 == 1].mean()
                - residualize_binary(v[idx_ot01] - v[idx_bl01], b2_01)[y_pcr01 == 0].mean()
            ),
            pool_mat1, panel_null_idx1[pname], direction,
        )
        # Stratified within Batch 1 and within Batch 2
        b1_m = pairs_01["batch_a"].values == 1
        b2_m = pairs_01["batch_a"].values == 2
        did_b1 = float(deltas[b1_m & (y_pcr01 == 1)].mean() - deltas[b1_m & (y_pcr01 == 0)].mean())
        did_b2 = float(deltas[b2_m & (y_pcr01 == 1)].mean() - deltas[b2_m & (y_pcr01 == 0)].mean())
        h2_panels[pname] = {
            "did_pcr_minus_nonpcr": obs, "ci95": [lo, hi],
            "mean_delta_pcr": float(deltas[y_pcr01 == 1].mean()),
            "mean_delta_nonpcr": float(deltas[y_pcr01 == 0].mean()),
            "p_perm_1s": p_perm, "p_panel_1s": p_pan, "null_panel_mean": n_mu,
            "did_bl_batch12_adj": obs_adj, "ci95_adj": [lo_adj, hi_adj],
            "p_perm_1s_bl_batch12_adj": p_perm_adj, "p_panel_1s_bl_batch12_adj": p_pan_adj,
            "null_panel_mean_adj": n_mu_adj,
            "did_within_batch1": did_b1, "did_within_batch2": did_b2,
        }
    bl_batch_pcr = pd.crosstab(pairs_01["batch_a"], pairs_01["pcr"]).to_dict()
    # Require BOTH unadjusted AND baseline-batch12-adjusted H2 to pass!
    h2_p = h2_panels["PROLIF_10"]
    h2_pass = (
        h2_p["did_pcr_minus_nonpcr"] < 0 and h2_p["p_perm_1s"] <= 0.05 and h2_p["p_panel_1s"] <= 0.05
        and h2_p["did_bl_batch12_adj"] < 0 and h2_p["p_perm_1s_bl_batch12_adj"] <= 0.05 and h2_p["p_panel_1s_bl_batch12_adj"] <= 0.05
    )
    results["hypotheses"]["H2"] = {
        "verdict": "CONFIRMED" if h2_pass else "NOT_CONFIRMED",
        "n_pairs": int(len(pairs_01)),
        "n_pcr": int(y_pcr01.sum()),
        "n_nonpcr": int((1 - y_pcr01).sum()),
        "baseline_batch_x_pcr": {str(k): {str(k2): int(v2) for k2, v2 in v.items()} for k, v in bl_batch_pcr.items()},
        "panels": h2_panels,
    }

    # ------------------------------------------------------------------
    # H3: DiD (OT1 - BL) by fHRD (RAD51) + Baseline batch 1/2 adjustment
    # ------------------------------------------------------------------
    y_hrd01 = pairs_01["fhrd"].values
    h3_panels = {}
    for pname in ["PROLIF_10", "ISG_IFN_12", "CYT_8", "LICENSE_4", "MHCI_APM_6", "TLS_CXCL13_6"]:
        s_vec = m1[pname].values
        deltas = s_vec[idx_ot01] - s_vec[idx_bl01]
        direction = "lt" if pname == "PROLIF_10" else "gt"
        obs, p_perm, lo, hi = group_diff_perm(deltas, y_hrd01, direction, N_PERM, rng)
        p_pan, n_mu, _ = panel_null_pvalue(
            obs,
            lambda v: float((v[idx_ot01] - v[idx_bl01])[y_hrd01 == 1].mean() - (v[idx_ot01] - v[idx_bl01])[y_hrd01 == 0].mean()),
            pool_mat1, panel_null_idx1[pname], direction,
        )
        deltas_badj = residualize_binary(deltas, b2_01)
        obs_adj, p_perm_adj, lo_adj, hi_adj = group_diff_perm(deltas_badj, y_hrd01, direction, N_PERM, rng)
        h3_panels[pname] = {
            "did_hrd_minus_hrp": obs, "ci95": [lo, hi],
            "mean_delta_hrd": float(deltas[y_hrd01 == 1].mean()),
            "mean_delta_hrp": float(deltas[y_hrd01 == 0].mean()),
            "p_perm_1s": p_perm, "p_panel_1s": p_pan, "null_panel_mean": n_mu,
            "did_bl_batch12_adj": obs_adj, "p_perm_1s_bl_batch12_adj": p_perm_adj,
        }
    y_brca01 = pairs_01["gbrca"].values
    h3_brca = {}
    for pname in ["PROLIF_10", "ISG_IFN_12"]:
        deltas = m1[pname].values[idx_ot01] - m1[pname].values[idx_bl01]
        direction = "lt" if pname == "PROLIF_10" else "gt"
        obs, p_perm, lo, hi = group_diff_perm(deltas, y_brca01, direction, N_PERM, rng)
        obs_adj, p_perm_adj, _, _ = group_diff_perm(residualize_binary(deltas, b2_01), y_brca01, direction, N_PERM, rng)
        h3_brca[pname] = {"did_gbrca": obs, "ci95": [lo, hi], "p_perm_1s": p_perm, "did_gbrca_badj": obs_adj, "p_perm_1s_badj": p_perm_adj}

    h3_prolif_ok = h3_panels["PROLIF_10"]["did_hrd_minus_hrp"] < 0 and h3_panels["PROLIF_10"]["p_perm_1s"] <= 0.025 and h3_panels["PROLIF_10"]["p_panel_1s"] <= 0.025
    h3_ifn_ok = h3_panels["ISG_IFN_12"]["did_hrd_minus_hrp"] > 0 and h3_panels["ISG_IFN_12"]["p_perm_1s"] <= 0.025 and h3_panels["ISG_IFN_12"]["p_panel_1s"] <= 0.025
    results["hypotheses"]["H3"] = {
        "verdict": "CONFIRMED" if (h3_prolif_ok or h3_ifn_ok) else "NOT_CONFIRMED",
        "n_pairs": int(len(pairs_01)),
        "n_fhrd": int(y_hrd01.sum()),
        "n_fhrp": int((1 - y_hrd01).sum()),
        "prolif_passed_bonf": h3_prolif_ok,
        "ifn_passed_bonf": h3_ifn_ok,
        "panels": h3_panels,
        "gbrca_exploratory": h3_brca,
    }

    # ------------------------------------------------------------------
    # H4: Cross-sectional at OT1 (all batch 3) + PREREG §2 z-mean cross-check
    # ------------------------------------------------------------------
    ot1_df = m1[m1["tp"] == "OT1"].copy()
    ot1_pos = np.array([col_pos[s] for s in ot1_df["sample_id"]])
    e1_ot1 = e1[ot1_df["sample_id"].tolist()]
    y_pcr_ot1 = ot1_df["pcr"].values
    h4_panels = {}
    for pname in ["TLS_CXCL13_6", "LICENSE_4", "CYT_8", "ISG_IFN_12", "MHCI_APM_6", "PROLIF_10", "EMT_ANGIO_8"]:
        vals = ot1_df[pname].values
        zvals = score_panel_zmean(e1_ot1, PANELS[pname])
        direction = "lt" if pname in ("PROLIF_10", "EMT_ANGIO_8") else "gt"
        obs, p_perm, lo, hi = group_diff_perm(vals, y_pcr_ot1, direction, N_PERM, rng)
        z_obs, z_p_perm, _, _ = group_diff_perm(zvals, y_pcr_ot1, direction, N_PERM, rng)
        p_pan, n_mu, _ = panel_null_pvalue(
            obs,
            lambda v: float(v[ot1_pos][y_pcr_ot1 == 1].mean() - v[ot1_pos][y_pcr_ot1 == 0].mean()),
            pool_mat1, panel_null_idx1[pname], direction,
        )
        auc, _, alo, ahi = auroc_perm(vals, y_pcr_ot1, direction, N_PERM, rng)
        z_auc = float(roc_auc_score(y_pcr_ot1, zvals if direction == "gt" else -zvals))
        h4_panels[pname] = {
            "diff_pcr_minus_nonpcr": obs, "ci95": [lo, hi],
            "p_perm_1s": p_perm, "p_panel_1s": p_pan, "null_panel_mean": n_mu,
            "auroc": auc, "auroc_ci95": [alo, ahi],
            "zmean_diff": z_obs, "zmean_p_perm_1s": z_p_perm, "zmean_auroc": z_auc,
        }
    h4_plain = {}
    for g in PLAIN_GENES:
        vals = ot1_df[f"GENE_{g}"].values
        direction = "lt" if g == "MKI67" else "gt"
        obs, p_perm, _, _ = group_diff_perm(vals, y_pcr_ot1, direction, N_PERM, rng)
        auc = float(roc_auc_score(y_pcr_ot1, vals if direction == "gt" else -vals))
        h4_plain[g] = {"diff": obs, "p_perm_1s": p_perm, "auroc": auc}

    h4_pass = (
        h4_panels["TLS_CXCL13_6"]["diff_pcr_minus_nonpcr"] > 0 and h4_panels["TLS_CXCL13_6"]["p_perm_1s"] <= 0.05 and h4_panels["TLS_CXCL13_6"]["p_panel_1s"] <= 0.05
        and h4_panels["LICENSE_4"]["diff_pcr_minus_nonpcr"] > 0 and h4_panels["LICENSE_4"]["p_perm_1s"] <= 0.05 and h4_panels["LICENSE_4"]["p_panel_1s"] <= 0.05
    )
    results["hypotheses"]["H4"] = {
        "verdict": "CONFIRMED" if h4_pass else "NOT_CONFIRMED",
        "batch_design": "100% within batch 3",
        "n_ot1": int(len(ot1_df)),
        "n_pcr": int(y_pcr_ot1.sum()),
        "n_nonpcr": int((1 - y_pcr_ot1).sum()),
        "panels": h4_panels,
        "plain_genes": h4_plain,
    }

    # ------------------------------------------------------------------
    # H5: Histological TLS anchor across BL (batch-adjusted!), OT1, OT2 + z-mean
    # ------------------------------------------------------------------
    h5_by_tp = {}
    for tp in ["BL", "OT1", "OT2"]:
        sub = m1[m1["tp"] == tp].copy()
        sub_pos = np.array([col_pos[s] for s in sub["sample_id"]])
        e_sub = e1[sub["sample_id"].tolist()]
        y_tls = sub["tls"].values
        b2_sub = (sub["batch_num"].values == 2).astype(np.float64) if tp == "BL" else None
        tp_res = {"n": int(len(sub)), "n_tls_yes": int(y_tls.sum()), "panels": {}}
        for pname in ["TLS_CXCL13_6", "LICENSE_4", "CYT_8", "ISG_IFN_12", "MHCI_APM_6"]:
            vals = sub[pname].values
            zvals = score_panel_zmean(e_sub, PANELS[pname])
            auc, p_perm, alo, ahi = auroc_perm(vals, y_tls, "gt", N_PERM, rng)
            p_pan, n_mu, _ = panel_null_pvalue(
                auc, lambda v: float(roc_auc_score(y_tls, v[sub_pos])), pool_mat1, panel_null_idx1[pname], "gt"
            )
            entry = {
                "auroc": auc, "ci95": [alo, ahi], "p_perm_1s": p_perm, "p_panel_1s": p_pan,
                "null_panel_mean_auroc": n_mu,
                "zmean_auroc": float(roc_auc_score(y_tls, zvals)),
            }
            if b2_sub is not None:
                v_adj = residualize_binary(vals, b2_sub)
                auc_adj, p_adj, _, _ = auroc_perm(v_adj, y_tls, "gt", N_PERM, rng)
                entry["auroc_batch12_adj"] = auc_adj
                entry["p_perm_1s_batch12_adj"] = p_adj
            tp_res["panels"][pname] = entry
        tp_res["plain_genes"] = {g: float(roc_auc_score(y_tls, sub[f"GENE_{g}"].values)) for g in ["CXCL13", "CD8A", "CD274"]}
        h5_by_tp[tp] = tp_res

    h5_ot1 = h5_by_tp["OT1"]["panels"]
    h5_pass = (
        h5_ot1["TLS_CXCL13_6"]["auroc"] >= 0.70 and h5_ot1["TLS_CXCL13_6"]["p_perm_1s"] <= 0.05 and h5_ot1["TLS_CXCL13_6"]["p_panel_1s"] <= 0.05
        and h5_ot1["LICENSE_4"]["auroc"] >= 0.70 and h5_ot1["LICENSE_4"]["p_perm_1s"] <= 0.05 and h5_ot1["LICENSE_4"]["p_panel_1s"] <= 0.05
    )
    results["hypotheses"]["H5"] = {
        "verdict": "CONFIRMED" if h5_pass else "NOT_CONFIRMED",
        "by_timepoint": h5_by_tp,
    }

    # ------------------------------------------------------------------
    # H6: Patient-level 5-fold CV (strict in-fold batch adj + single-gene baselines!)
    # ------------------------------------------------------------------
    bl_df = m1[m1["tp"] == "BL"].set_index("patient_id")
    ot1_idx_df = m1[m1["tp"] == "OT1"].set_index("patient_id")
    ot2_idx_df = m1[m1["tp"] == "OT2"].set_index("patient_id")
    common_p = sorted(set(bl_df.index) & set(ot1_idx_df.index))
    y_p = np.array([int(bl_cov_lookup.loc[p, "pcr"]) for p in common_p])

    feats = ["CYT_8", "LICENSE_4", "ISG_IFN_12", "PROLIF_10"]
    X_bl = bl_df.loc[common_p, feats].values
    b_bl = (bl_df.loc[common_p, "batch_num"].values == 2).astype(np.float64)
    X_ot1 = ot1_idx_df.loc[common_p, feats].values
    X_clin = bl_cov_lookup.loc[common_p, ["fhrd", "gbrca", "pdl1", "tls"]].values.astype(float)
    X_delta = X_ot1 - X_bl
    X_comb = np.hstack([X_clin, X_ot1])

    auc_bl, oof_bl = cv_auroc_oof(X_bl, y_p, batch_ind=None)
    auc_bl_adj, oof_bl_adj = cv_auroc_oof(X_bl, y_p, batch_ind=b_bl)  # A3 FIX: strictly inside each CV fold!
    auc_ot1, oof_ot1 = cv_auroc_oof(X_ot1, y_p)
    auc_delta, oof_delta = cv_auroc_oof(X_delta, y_p, batch_ind=b_bl)
    auc_clin, oof_clin = cv_auroc_oof(X_clin, y_p)
    auc_comb, oof_comb = cv_auroc_oof(X_comb, y_p)

    # A3 FIX: Single-gene OT1 plain baselines in identical 5-fold CV (MKI67, CXCL13, CD8A)
    single_gene_ot1_cv = {}
    for g in ["CD8A", "MKI67", "CXCL13", "CD274"]:
        Xg = ot1_idx_df.loc[common_p, [f"GENE_{g}"]].values
        g_auc, g_oof = cv_auroc_oof(Xg, y_p)
        dg, pg, _, _ = paired_auc_boot(y_p, oof_ot1, g_oof, rng)
        single_gene_ot1_cv[g] = {"auroc_cv": g_auc, "delta_4panel_minus_gene": dg, "p_boot_1s_4panel_gt_gene": pg}

    common_p2 = sorted(set(bl_df.index) & set(ot2_idx_df.index))
    y_p2 = np.array([int(bl_cov_lookup.loc[p, "pcr"]) for p in common_p2])
    auc_ot2, _ = cv_auroc_oof(ot2_idx_df.loc[common_p2, feats].values, y_p2)

    d_ot1_bl, p_ot1_bl, lo_ob, hi_ob = paired_auc_boot(y_p, oof_ot1, oof_bl, rng)
    d_ot1_bl_adj, p_ot1_bl_adj, _, _ = paired_auc_boot(y_p, oof_ot1, oof_bl_adj, rng)
    d_ot1_clin, p_ot1_clin, lo_oc, hi_oc = paired_auc_boot(y_p, oof_ot1, oof_clin, rng)
    d_comb_clin, p_comb_clin, _, _ = paired_auc_boot(y_p, oof_comb, oof_clin, rng)

    clin_rates = {}
    for col in ["fhrd", "gbrca", "pdl1", "tls", "stage3", "er_low"]:
        v = bl_cov_lookup.loc[common_p, col].values
        r1 = float(y_p[v == 1].mean()) if (v == 1).any() else float("nan")
        r0 = float(y_p[v == 0].mean()) if (v == 0).any() else float("nan")
        _, p_fish = stats.fisher_exact([[int(((v == 1) & (y_p == 1)).sum()), int(((v == 1) & (y_p == 0)).sum())],
                                        [int(((v == 0) & (y_p == 1)).sum()), int(((v == 0) & (y_p == 0)).sum())]])
        clin_rates[col] = {"n_pos": int((v == 1).sum()), "pcr_rate_pos": r1, "pcr_rate_neg": r0, "fisher_p": float(p_fish)}

    h6_pass = (auc_ot1 >= 0.70) and (d_ot1_bl > 0) and (p_ot1_bl <= 0.05)
    results["hypotheses"]["H6"] = {
        "verdict": "CONFIRMED" if h6_pass else "NOT_CONFIRMED",
        "n_paired_patients": int(len(common_p)),
        "auroc_bl_4panel_cv": auc_bl,
        "auroc_bl_infold_batchadj_4panel_cv": auc_bl_adj,
        "auroc_ot1_4panel_cv": auc_ot1,
        "auroc_ot2_4panel_cv_exploratory": auc_ot2,
        "auroc_delta_ot1_minus_bl_infold_badj_cv": auc_delta,
        "auroc_clinical_plain_cv": auc_clin,
        "auroc_clinical_plus_ot1_cv_exploratory": auc_comb,
        "single_gene_ot1_cv": single_gene_ot1_cv,
        "delta_ot1_minus_bl": d_ot1_bl, "delta_ot1_minus_bl_ci95": [lo_ob, hi_ob], "p_boot_1s_ot1_gt_bl": p_ot1_bl,
        "delta_ot1_minus_bl_adj": d_ot1_bl_adj, "p_boot_1s_ot1_gt_bl_adj": p_ot1_bl_adj,
        "delta_ot1_minus_clin": d_ot1_clin, "delta_ot1_minus_clin_ci95": [lo_oc, hi_oc], "p_boot_1s_ot1_gt_clin": p_ot1_clin,
        "delta_comb_minus_clin": d_comb_clin, "p_boot_1s_comb_gt_clin": p_comb_clin,
        "clinical_univariate_pcr_rates": clin_rates,
    }

    # ------------------------------------------------------------------
    # H7: Batch-confounding forensic audit of naive OT1 - Baseline
    # ------------------------------------------------------------------
    h7_panels = {}
    n_h7_pass = 0
    for pname in ["ISG_IFN_12", "CYT_8", "LICENSE_4", "PROLIF_10", "MHCI_APM_6", "TLS_CXCL13_6"]:
        s_vec = m1[pname].values
        diffs = s_vec[idx_ot01] - s_vec[idx_bl01]
        direction = "lt" if pname == "PROLIF_10" else "gt"
        obs, p_perm, lo, hi = paired_sign_perm(diffs, direction, N_PERM, rng)
        p_pan, n_mu, n_sd = panel_null_pvalue(
            obs, lambda v: float(np.mean(v[idx_ot01] - v[idx_bl01])), pool_mat1, panel_null_idx1[pname], direction
        )
        z_vs_batch = (obs - n_mu) / (n_sd + 1e-12)
        h7_panels[pname] = {
            "naive_ot1_minus_bl": obs, "ci95": [lo, hi],
            "p_perm_1s": p_perm, "p_panel_1s": p_pan,
            "random_panel_batch_drift_mean": n_mu, "random_panel_batch_drift_sd": n_sd,
            "z_above_batch_null": float(z_vs_batch),
        }
        if pname in ("ISG_IFN_12", "CYT_8", "LICENSE_4", "PROLIF_10") and p_pan <= 0.0125:
            n_h7_pass += 1

    bl_only = m1[m1["tp"] == "BL"]
    bl_pos = np.array([col_pos[s] for s in bl_only["sample_id"]])
    b2_mask = (bl_only["batch_num"].values == 2)
    b12_rand_shifts = np.array([
        float(pool_mat1[panel_null_idx1["CYT_8"][i]][:, bl_pos].mean(axis=0)[b2_mask].mean()
              - pool_mat1[panel_null_idx1["CYT_8"][i]][:, bl_pos].mean(axis=0)[~b2_mask].mean())
        for i in range(500)
    ])
    results["hypotheses"]["H7"] = {
        "verdict": "CONFIRMED" if n_h7_pass >= 2 else "NOT_CONFIRMED",
        "n_primary_panels_beating_batch_null_bonf": int(n_h7_pass),
        "baseline_batch2_minus_batch1_random_panel_mean_sd": [float(b12_rand_shifts.mean()), float(b12_rand_shifts.std())],
        "panels": h7_panels,
    }

    # ------------------------------------------------------------------
    # H8: Relapse / non-pCR resistance axis EMT_ANGIO_8 at OT1 & OT2
    # ------------------------------------------------------------------
    h8_res = {}
    for tp in ["BL", "OT1", "OT2"]:
        sub = m1[m1["tp"] == tp]
        sub_pos = np.array([col_pos[s] for s in sub["sample_id"]])
        y_nonpcr = 1 - sub["pcr"].values
        vals = sub["EMT_ANGIO_8"].values
        obs, p_perm, lo, hi = group_diff_perm(vals, y_nonpcr, "gt", N_PERM, rng)
        p_pan, n_mu, _ = panel_null_pvalue(
            obs,
            lambda v: float(v[sub_pos][y_nonpcr == 1].mean() - v[sub_pos][y_nonpcr == 0].mean()),
            pool_mat1, panel_null_idx1["EMT_ANGIO_8"], "gt",
        )
        h8_res[tp] = {
            "diff_nonpcr_minus_pcr": obs, "ci95": [lo, hi],
            "p_perm_1s": p_perm, "p_panel_1s": p_pan, "null_panel_mean": n_mu,
            "auroc": float(roc_auc_score(y_nonpcr, vals)),
        }
    h8_pass = any(
        h8_res[tp]["diff_nonpcr_minus_pcr"] > 0 and h8_res[tp]["p_perm_1s"] <= 0.025 and h8_res[tp]["p_panel_1s"] <= 0.025
        for tp in ["OT1", "OT2"]
    )
    results["hypotheses"]["H8"] = {
        "verdict": "CONFIRMED" if h8_pass else "NOT_CONFIRMED",
        "missing_genes": panel_missing1.get("EMT_ANGIO_8", []),
        "by_timepoint": h8_res,
    }

    # ------------------------------------------------------------------
    # H9: Independent Cross-Trial Validation — NCI mCRPC GSE309848 (A4 fixes!)
    # ------------------------------------------------------------------
    meta2 = parse_series_matrix(paths["gse309848_matrix"])
    expr2 = load_log2_tpm(paths["gse309848_tpm"])
    meta2["sample_id"] = meta2["library_name"]
    meta2["tp_norm"] = meta2["timepoint"].str.strip().str.lower()
    meta2["resp_norm"] = meta2["best_response"].fillna("").str.strip().str.lower()

    # A4 FIX: Explicit positive whitelist for benefit vs PD, and log all unique values + duplicates
    tp_counts_2 = dict(Counter(meta2["tp_norm"]))
    resp_counts_2 = dict(Counter(meta2["resp_norm"]))
    dup_pt_tp_2 = int(meta2.duplicated(subset=["patient_id", "tp_norm"]).sum())
    n_unmatched_cols_2 = int(len(set(meta2["sample_id"]) - set(expr2.columns)))

    def map_benefit(s: str) -> float:
        if s in BENEFIT_WHITELIST:
            return 1.0
        if s in PD_WHITELIST:
            return 0.0
        return float("nan")

    meta2["benefit"] = meta2["resp_norm"].apply(map_benefit)
    meta2["pr_only"] = meta2["resp_norm"].isin({"partial response", "unconfirmed partial response"}).astype(int)

    common_s2 = [s for s in meta2["sample_id"] if s in expr2.columns]
    meta2 = meta2[meta2["sample_id"].isin(common_s2)].copy().reset_index(drop=True)
    expr2 = expr2[meta2["sample_id"].tolist()]

    panel_cov2 = {}
    for pname, genes in PANELS.items():
        sc, pres, _ = score_panel(expr2, genes)
        meta2[pname] = sc
        panel_cov2[pname] = f"{len(pres)}/{len(genes)}"

    pool_genes2, pool_means2, pool_dec2 = build_decile_pool(expr2, min_mean=0.5)
    pool_mat2 = expr2.loc[pool_genes2].values
    col_pos2 = {sid: i for i, sid in enumerate(meta2["sample_id"].tolist())}
    panel_null_idx2 = {
        pname: sample_matched_panels(genes, expr2, pool_genes2, pool_means2, pool_dec2, N_PANELS, rng)
        for pname, genes in PANELS.items()
    }

    bl2_raw = meta2[meta2["tp_norm"] == "baseline"]
    rs2_raw = meta2[meta2["tp_norm"] == "restaging"]
    pr2_raw = meta2[meta2["tp_norm"] == "progression"]
    dup_log2 = {
        "baseline_dups": int(bl2_raw.duplicated("patient_id").sum()),
        "restaging_dups": int(rs2_raw.duplicated("patient_id").sum()),
        "progression_dups": int(pr2_raw.duplicated("patient_id").sum()),
    }
    bl2 = bl2_raw.drop_duplicates("patient_id").set_index("patient_id")
    rs2 = rs2_raw.drop_duplicates("patient_id").set_index("patient_id")
    pr2 = pr2_raw.drop_duplicates("patient_id").set_index("patient_id")
    p_bl_rs = sorted(set(bl2.index) & set(rs2.index))
    idx2_bl = np.array([col_pos2[bl2.loc[p, "sample_id"]] for p in p_bl_rs])
    idx2_rs = np.array([col_pos2[rs2.loc[p, "sample_id"]] for p in p_bl_rs])

    h9_paired = {}
    for pname in ["ISG_IFN_12", "CYT_8", "LICENSE_4", "MHCI_APM_6", "PROLIF_10"]:
        s_vec = meta2[pname].values
        diffs = s_vec[idx2_rs] - s_vec[idx2_bl]
        obs, p_perm, lo, hi = paired_sign_perm(diffs, "gt", N_PERM, rng)
        p_pan, n_mu, _ = panel_null_pvalue(
            obs, lambda v: float(np.mean(v[idx2_rs] - v[idx2_bl])), pool_mat2, panel_null_idx2[pname], "gt"
        )
        h9_paired[pname] = {
            "n_pairs": int(len(diffs)), "mean_delta_restaging_minus_bl": obs,
            "ci95": [lo, hi], "p_perm_1s": p_perm, "p_panel_1s": p_pan, "null_panel_mean": n_mu,
        }

    p_bl_pr = sorted(set(bl2.index) & set(pr2.index))
    idx2_bl_pr = np.array([col_pos2[bl2.loc[p, "sample_id"]] for p in p_bl_pr])
    idx2_pr = np.array([col_pos2[pr2.loc[p, "sample_id"]] for p in p_bl_pr])
    h9_prog = {}
    for pname in ["ISG_IFN_12", "CYT_8", "LICENSE_4"]:
        diffs = meta2[pname].values[idx2_pr] - meta2[pname].values[idx2_bl_pr]
        obs, p_perm, lo, hi = paired_sign_perm(diffs, "gt", N_PERM, rng)
        h9_prog[pname] = {"n_pairs": int(len(diffs)), "mean_delta_prog_minus_bl": obs, "ci95": [lo, hi], "p_perm_1s": p_perm}

    bl2_eval = bl2.dropna(subset=["benefit"])
    y_ben2 = bl2_eval["benefit"].astype(int).values
    y_pr2 = bl2_eval["pr_only"].astype(int).values
    h9_base_resp = {}
    for pname in ["CYT_8", "LICENSE_4", "ISG_IFN_12", "MHCI_APM_6"]:
        vals = bl2_eval[pname].values
        auc_ben, p_ben, _, _ = auroc_perm(vals, y_ben2, "gt", N_PERM, rng)
        auc_pr, p_pr, _, _ = auroc_perm(vals, y_pr2, "gt", N_PERM, rng)
        h9_base_resp[pname] = {
            "n_bl_evaluable": int(len(bl2_eval)), "n_bl_excluded_non_whitelisted": int(len(bl2) - len(bl2_eval)),
            "n_benefit_pr_sd": int(y_ben2.sum()), "n_pd": int((1 - y_ben2).sum()),
            "auroc_benefit_vs_pd": auc_ben, "p_perm_benefit": p_ben,
            "n_pr": int(y_pr2.sum()), "auroc_pr_vs_other": auc_pr, "p_perm_pr": p_pr,
        }

    h9_pass = any(
        h9_paired[p]["mean_delta_restaging_minus_bl"] > 0 and h9_paired[p]["p_perm_1s"] <= 0.025 and h9_paired[p]["p_panel_1s"] <= 0.025
        for p in ["ISG_IFN_12", "CYT_8"]
    )
    results["hypotheses"]["H9"] = {
        "verdict": "CONFIRMED" if h9_pass else "NOT_CONFIRMED",
        "n_samples": int(len(meta2)),
        "n_patients_total": int(meta2["patient_id"].nunique()),
        "n_patients_with_baseline": int(len(bl2)),
        "n_unmatched_tpm_cols": n_unmatched_cols_2,
        "timepoint_value_counts": tp_counts_2,
        "best_response_value_counts": resp_counts_2,
        "duplicate_patient_timepoint_rows": dup_log2,
        "panel_coverage": panel_cov2,
        "paired_restaging_minus_bl": h9_paired,
        "paired_progression_minus_bl_exploratory": h9_prog,
        "baseline_response_discrimination": h9_base_resp,
    }

    # ------------------------------------------------------------------
    # H10: All-160 sensitivity + Multivariable Baseline-covariate adjustment (A1 & A5 fixes!)
    # ------------------------------------------------------------------
    all_pos = {sid: i for i, sid in enumerate(meta1["sample_id"].tolist())}
    p12_all = get_pairs(meta1, "OT1", "OT2")
    p01_all = get_pairs(meta1, "BL", "OT1")
    ot1_all = meta1[meta1["tp"] == "OT1"]

    sens_all160 = {}
    i1a = np.array([all_pos[s] for s in p12_all["sid_a"]])
    i2a = np.array([all_pos[s] for s in p12_all["sid_b"]])
    for pname in ["CYT_8", "ISG_IFN_12"]:
        d = meta1[pname].values[i2a] - meta1[pname].values[i1a]
        obs, p_perm, _, _ = paired_sign_perm(d, "gt", N_PERM, rng)
        sens_all160[f"H1_{pname}"] = {"n_pairs": int(len(d)), "mean_delta": obs, "p_perm_1s": p_perm}
    i0a = np.array([all_pos[s] for s in p01_all["sid_a"]])
    i1b = np.array([all_pos[s] for s in p01_all["sid_b"]])
    d_pro = meta1["PROLIF_10"].values[i1b] - meta1["PROLIF_10"].values[i0a]
    obs, p_perm, _, _ = group_diff_perm(d_pro, p01_all["pcr"].values, "lt", N_PERM, rng)
    obs_adj, p_perm_adj, _, _ = group_diff_perm(residualize_binary(d_pro, (p01_all["batch_a"].values == 2).astype(float)), p01_all["pcr"].values, "lt", N_PERM, rng)
    sens_all160["H2_PROLIF_10"] = {"n_pairs": int(len(d_pro)), "did": obs, "p_perm_1s": p_perm, "did_badj": obs_adj, "p_perm_1s_badj": p_perm_adj}
    for pname in ["TLS_CXCL13_6", "LICENSE_4", "CYT_8", "PROLIF_10"]:
        direction = "lt" if pname == "PROLIF_10" else "gt"
        obs, p_perm, _, _ = group_diff_perm(ot1_all[pname].values, ot1_all["pcr"].values, direction, N_PERM, rng)
        sens_all160[f"H4_{pname}"] = {"n": int(len(ot1_all)), "diff": obs, "p_perm_1s": p_perm}
    for pname in ["TLS_CXCL13_6", "LICENSE_4"]:
        auc, p_perm, _, _ = auroc_perm(ot1_all[pname].values, ot1_all["tls"].values, "gt", N_PERM, rng)
        sens_all160[f"H5_{pname}"] = {"n": int(len(ot1_all)), "auroc": auc, "p_perm_1s": p_perm}

    # Multivariable adjustment pulling clinical covariates STRICTLY from Baseline (A1 fix)
    # and reporting BOTH 1-sided and 2-sided Wald p-values with explicit sign checks (A5 fix)
    cov_cols = ["fhrd", "gbrca", "pdl1", "stage3", "er_low"]
    cov_ot1 = bl_cov_lookup.loc[ot1_df["patient_id"], cov_cols].values.astype(float)
    multivar = {}
    for pname in ["TLS_CXCL13_6", "LICENSE_4", "CYT_8", "ISG_IFN_12", "PROLIF_10"]:
        direction = "lt" if pname == "PROLIF_10" else "gt"
        x_std = (ot1_df[pname].values - ot1_df[pname].values.mean()) / (ot1_df[pname].values.std() + 1e-12)
        b, se, p1, p2 = logistic_multivar_wald(np.column_stack([x_std, cov_ot1]), ot1_df["pcr"].values, direction)
        multivar[f"pCR_on_OT1_{pname}"] = {
            "log_or_per_sd": b, "or_per_sd": float(math.exp(np.clip(b, -10, 10))),
            "se": se, "p_wald_1s": p1, "p_wald_2s": p2,
        }
    p01_cov = bl_cov_lookup.loc[pairs_01["patient_id"], cov_cols].values.astype(float)
    d_pro_qc_adj = residualize_binary(m1["PROLIF_10"].values[idx_ot01] - m1["PROLIF_10"].values[idx_bl01], b2_01)
    x_std = (d_pro_qc_adj - d_pro_qc_adj.mean()) / (d_pro_qc_adj.std() + 1e-12)
    b, se, p1, p2 = logistic_multivar_wald(np.column_stack([x_std, p01_cov]), pairs_01["pcr"].values, "lt")
    multivar["pCR_on_DiD_PROLIF_10_badj"] = {
        "log_or_per_sd": b, "or_per_sd": float(math.exp(np.clip(b, -10, 10))),
        "se": se, "p_wald_1s": p1, "p_wald_2s": p2,
    }
    for pname in ["TLS_CXCL13_6", "LICENSE_4"]:
        x_std = (ot1_df[pname].values - ot1_df[pname].values.mean()) / (ot1_df[pname].values.std() + 1e-12)
        b, se, p1, p2 = logistic_multivar_wald(np.column_stack([x_std, cov_ot1]), ot1_df["tls"].values, "gt")
        multivar[f"TLS_on_OT1_{pname}"] = {
            "log_or_per_sd": b, "or_per_sd": float(math.exp(np.clip(b, -10, 10))),
            "se": se, "p_wald_1s": p1, "p_wald_2s": p2,
        }

    confirmed_core = [h for h in ["H1", "H2", "H4", "H5"] if results["hypotheses"][h]["verdict"] == "CONFIRMED"]
    h10_checks_1s = {}
    h10_checks_2s = {}
    for h in confirmed_core:
        if h == "H1":
            ok = sens_all160["H1_CYT_8"]["p_perm_1s"] <= 0.05 and sens_all160["H1_ISG_IFN_12"]["p_perm_1s"] <= 0.05
            h10_checks_1s["H1"] = h10_checks_2s["H1"] = ok
        elif h == "H2":
            m = multivar["pCR_on_DiD_PROLIF_10_badj"]
            h10_checks_1s["H2"] = (sens_all160["H2_PROLIF_10"]["p_perm_1s_badj"] <= 0.05 and m["log_or_per_sd"] < 0 and m["p_wald_1s"] <= 0.05)
            h10_checks_2s["H2"] = (sens_all160["H2_PROLIF_10"]["p_perm_1s_badj"] <= 0.05 and m["log_or_per_sd"] < 0 and m["p_wald_2s"] <= 0.05)
        elif h == "H4":
            m1_t, m1_l = multivar["pCR_on_OT1_TLS_CXCL13_6"], multivar["pCR_on_OT1_LICENSE_4"]
            base_ok = (sens_all160["H4_TLS_CXCL13_6"]["p_perm_1s"] <= 0.05 and sens_all160["H4_LICENSE_4"]["p_perm_1s"] <= 0.05 and m1_t["log_or_per_sd"] > 0 and m1_l["log_or_per_sd"] > 0)
            h10_checks_1s["H4"] = base_ok and m1_t["p_wald_1s"] <= 0.05 and m1_l["p_wald_1s"] <= 0.05
            h10_checks_2s["H4"] = base_ok and m1_t["p_wald_2s"] <= 0.05 and m1_l["p_wald_2s"] <= 0.05
        elif h == "H5":
            m1_t, m1_l = multivar["TLS_on_OT1_TLS_CXCL13_6"], multivar["TLS_on_OT1_LICENSE_4"]
            base_ok = (sens_all160["H5_TLS_CXCL13_6"]["p_perm_1s"] <= 0.05 and sens_all160["H5_LICENSE_4"]["p_perm_1s"] <= 0.05 and m1_t["log_or_per_sd"] > 0 and m1_l["log_or_per_sd"] > 0)
            h10_checks_1s["H5"] = base_ok and m1_t["p_wald_1s"] <= 0.05 and m1_l["p_wald_1s"] <= 0.05
            h10_checks_2s["H5"] = base_ok and m1_t["p_wald_2s"] <= 0.05 and m1_l["p_wald_2s"] <= 0.05

    # Keep conservative 2-sided Wald gate for H10 verdict while reporting 1-sided explicitly!
    h10_verdict = "NOT_APPLICABLE" if not confirmed_core else ("CONFIRMED" if all(h10_checks_2s.values()) else "NOT_CONFIRMED")
    results["hypotheses"]["H10"] = {
        "verdict": h10_verdict,
        "all160_note": "All 5 QC-excluded PC1 outliers occur at Baseline (BL: 49->54; OT1=54 and OT2=52 are identical in QC-pass vs all-160).",
        "epv_warning": "Low events-per-variable (12-16 events across 6 predictors, EPV 2.0-2.7); multivariable Wald p-values are small-sample sensitive.",
        "confirmed_core_checked": confirmed_core,
        "core_check_pass_wald_1s": h10_checks_1s,
        "core_check_pass_wald_2s": h10_checks_2s,
        "all160_sensitivity": sens_all160,
        "multivar_adjusted_baseline_covs": multivar,
    }

    verdicts = {k: results["hypotheses"][k]["verdict"] for k in [f"H{i}" for i in range(1, 11)]}
    n_conf = sum(1 for v in verdicts.values() if v == "CONFIRMED")
    results["summary"] = {
        "confirmed": n_conf,
        "total": 10,
        "overall_verdict": "CONFIRMED" if n_conf >= 7 else ("NULL" if n_conf == 0 else "MIXED"),
        "verdicts": verdicts,
    }

    out_json = REPO / "results" / "loop17_parpi_icb_mediola_woo_20261222_result.json"
    out_json.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")

    # Complete, self-contained facts.md including all Goldfish caveats (B1-B9)
    h1 = results["hypotheses"]["H1"]["panels"]
    h2 = results["hypotheses"]["H2"]["panels"]["PROLIF_10"]
    h3 = results["hypotheses"]["H3"]["panels"]
    h4 = results["hypotheses"]["H4"]["panels"]
    h4p = results["hypotheses"]["H4"]["plain_genes"]
    h5 = results["hypotheses"]["H5"]["by_timepoint"]
    h6 = results["hypotheses"]["H6"]
    h7 = results["hypotheses"]["H7"]
    h8 = results["hypotheses"]["H8"]["by_timepoint"]
    h9 = results["hypotheses"]["H9"]
    h10 = results["hypotheses"]["H10"]

    lines = [
        "# Loop 17 Facts — PARP-Inhibitor Priming (Olaparib) + Anti-PD-L1 (Durvalumab) Across Two Late-2026 Human Clinical Trials",
        "",
        f"- **Date**: `2026-12-22` | **Seed**: `{SEED}` | **Permutations**: `{N_PERM}` | **Matched random panels**: `{N_PANELS}`",
        "- **Pre-registration**: `protocol/PREREG-LOOP17-PARPI-ICB-MEDIOLA-WOO.md` (Goldfish-audited; all A1–A6 fixes applied)",
        "- **Scope**: Research audit of public transcriptomic datasets only. No clinical, diagnostic, prognostic, or therapeutic claim.",
        "",
        "## Cohorts & Provenance",
        f"1. **`GSE341672`** (`MEDIOLA-WOO`, `NCT03594396`, Koh & Im et al., *Nature* portfolio Dec 2026; Seoul National University Hospital): `160` serial core biopsies (`155` QC-pass; all `5` excluded PC1 outliers are in `BL`: `BL=49`, `OT1=54`, `OT2=52`) from `54` TNBC/ER-low patients (`pCR = 38/54` [70.4%], `non-pCR = 16/54`; baseline `fHRD = 27/54`, `gBRCA1/2 = 16/54`, `PD-L1 22C3 = 17/54`). **Histological TLS is biopsy-level and timepoint-varying**: `BL = {tls_by_tp_qc['BL']}` (all-160 `{tls_by_tp_all['BL']}`), `OT1 = {tls_by_tp_qc['OT1']}`, `OT2 = {tls_by_tp_qc['OT2']}` (`{ever_tls_patients}/54` patients ever TLS+). All other clinical covariates verified time-invariant (`0` varying patients) except any flagged in `covariate_time_invariance` (`{ {k: v['n_patients_varying_across_timepoints'] for k, v in cov_invariance.items()} }`). Missing panel gene: `EMT_ANGIO_8` `{panel_cov1['EMT_ANGIO_8']}` (missing: `{panel_missing1.get('EMT_ANGIO_8', [])}`).",
        f"2. **`GSE309848`** (NCI mCRPC, `NCT02484404`, Sowalsky et al., Nov 2026): `93` longitudinal buffy coat blood RNA-seq samples from `{h9['n_patients_total']}` unique mCRPC patients (`{h9['n_patients_with_baseline']}` with Baseline; `4` without Baseline; `24` Baseline→Restaging pairs, `21` Baseline→Progression pairs; explicit whitelist `PR/SD` vs `PD`; duplicate patient-timepoint log `{h9['duplicate_patient_timepoint_rows']}`).",
        "",
        f"- **Overall Verdict**: **`{results['summary']['overall_verdict']}` (`{n_conf}/10 CONFIRMED`)**",
        "",
        "## Batch-Confounding Forensic Audit (`GSE341672`)",
        f"- **Exact batch split**: `batch 1` (`24 BL`) + `batch 2` (`30 BL`) = 100% of Baseline; `batch 3` (`54 OT1 + 52 OT2`) = 100% of on-treatment biopsies. Within Baseline, random panels shift by `{h7['baseline_batch2_minus_batch1_random_panel_mean_sd'][0]:+.3f} ± {h7['baseline_batch2_minus_batch1_random_panel_mean_sd'][1]:.3f}` (`batch 2 − batch 1`).",
        f"- **Naive `OT1 − BL` vs 2,000 random panels (`H7`)**: random panels drift `+0.176` to `+0.482` upward across `batch 1/2 → batch 3`. Against that batch-drift null, **`PROLIF_10` (`-0.814`, `z = -6.74`, `p_panel = 0.0005`)**, **`ISG_IFN_12` (`+0.884`, `z = +3.77`, `p_panel = 0.0005`)**, **`LICENSE_4` (`+0.910`, `p_panel = 0.0105`)**, and **`TLS_CXCL13_6` (`+1.049`, `p_panel = 0.0060`)** genuinely exceed batch drift, whereas **`CYT_8` (`+0.667`, `p_perm = 0.0005`, `p_panel = 0.1409`)** and **`MHCI_APM_6` (`+0.393`, `p_panel = 0.0990`)** do **NOT** beat random-panel batch drift.",
        "",
        "## Hypothesis Scorecard (`H1–H10`)",
        "",
        "| ID | Test | Key Metric & Controls | Dual Null (`p_perm` / `p_panel`) | Verdict |",
        "|---|---|---|---|---|",
        f"| **H1** | Durvalumab add-on `OT2 − OT1` (100% batch 3, `n=52`) | `CYT_8` `{h1['CYT_8']['mean_delta']:+.3f}` (`CD8A +0.617`), `LICENSE_4 +0.169`, `PROLIF_10 -0.927`, **but `ISG_IFN_12` collapses `{h1['ISG_IFN_12']['mean_delta']:+.3f}`** (opposite sign!) | CYT `0.0050/0.0005`; ISG `1.0000/1.0000` | **{verdicts['H1']}** |",
        f"| **H2** | DiD `(OT1 − BL)` `PROLIF_10` in `pCR` vs `non-pCR` (`n=49`) | Raw DiD `{h2['did_pcr_minus_nonpcr']:+.3f}` (`pCR {h2['mean_delta_pcr']:+.3f}` vs `non-pCR {h2['mean_delta_nonpcr']:+.3f}`); **BL batch-1/2-adj DiD `{h2['did_bl_batch12_adj']:+.3f}`** (within B1 `{h2['did_within_batch1']:+.3f}`, B2 `{h2['did_within_batch2']:+.3f}`) | Raw `{h2['p_perm_1s']:.4f}/{h2['p_panel_1s']:.4f}`; **Adj `{h2['p_perm_1s_bl_batch12_adj']:.4f}/{h2['p_panel_1s_bl_batch12_adj']:.4f}`** | **{verdicts['H2']}** |",
        f"| **H3** | DiD `(OT1 − BL)` by `fHRD` RAD51 (`n=49`, Bonf `0.025`) | `PROLIF_10` raw `{h3['PROLIF_10']['did_hrd_minus_hrp']:+.3f}` (adj `{h3['PROLIF_10']['did_bl_batch12_adj']:+.3f}`, `p={h3['PROLIF_10']['p_perm_1s_bl_batch12_adj']:.4f}`); `ISG_IFN_12` `{h3['ISG_IFN_12']['did_hrd_minus_hrp']:+.3f}` (`fHRD+ +0.940` vs `fHRD- +0.826`); expl. `gBRCA` ISG `{results['hypotheses']['H3']['gbrca_exploratory']['ISG_IFN_12']['did_gbrca']:+.3f}` (`p={results['hypotheses']['H3']['gbrca_exploratory']['ISG_IFN_12']['p_perm_1s']:.4f}`) | PROLIF `{h3['PROLIF_10']['p_perm_1s']:.4f}/{h3['PROLIF_10']['p_panel_1s']:.4f}`; ISG `{h3['ISG_IFN_12']['p_perm_1s']:.4f}/{h3['ISG_IFN_12']['p_panel_1s']:.4f}` | **{verdicts['H3']}** |",
        f"| **H4** | OT1 (batch 3) `pCR` vs `non-pCR` (`n=54`) | `TLS_CXCL13_6` `{h4['TLS_CXCL13_6']['diff_pcr_minus_nonpcr']:+.3f}` (AUC `{h4['TLS_CXCL13_6']['auroc']:.3f}`, z-AUC `{h4['TLS_CXCL13_6']['zmean_auroc']:.3f}`), `LICENSE_4` `{h4['LICENSE_4']['diff_pcr_minus_nonpcr']:+.3f}` (AUC `{h4['LICENSE_4']['auroc']:.3f}`, z-AUC `{h4['LICENSE_4']['zmean_auroc']:.3f}`); **plain `CD8A` beats all panels (`AUC={h4p['CD8A']['auroc']:.3f}`, `p={h4p['CD8A']['p_perm_1s']:.4f}`)** | TLS `{h4['TLS_CXCL13_6']['p_perm_1s']:.4f}/{h4['TLS_CXCL13_6']['p_panel_1s']:.4f}`; LIC `{h4['LICENSE_4']['p_perm_1s']:.4f}/{h4['LICENSE_4']['p_panel_1s']:.4f}` | **{verdicts['H4']}** |",
        f"| **H5** | Histological `TLS` anchor (`BL=3/49`, `OT1=12/54`, `OT2=18/52`) | OT1 `TLS_CXCL13_6` AUC `{h5['OT1']['panels']['TLS_CXCL13_6']['auroc']:.3f}`, `LICENSE_4` AUC `{h5['OT1']['panels']['LICENSE_4']['auroc']:.3f}`; OT2 `TLS_CXCL13_6` `{h5['OT2']['panels']['TLS_CXCL13_6']['auroc']:.3f}` (`p=0.0040`) while `LICENSE_4` decouples (`{h5['OT2']['panels']['LICENSE_4']['auroc']:.3f}`); BL adj `{h5['BL']['panels']['TLS_CXCL13_6']['auroc_batch12_adj']:.3f}` (underpowered `n=3`) | OT1 TLS `{h5['OT1']['panels']['TLS_CXCL13_6']['p_perm_1s']:.4f}/{h5['OT1']['panels']['TLS_CXCL13_6']['p_panel_1s']:.4f}`; LIC `{h5['OT1']['panels']['LICENSE_4']['p_perm_1s']:.4f}/{h5['OT1']['panels']['LICENSE_4']['p_panel_1s']:.4f}` | **{verdicts['H5']}** |",
        f"| **H6** | 5-fold CV `pCR` (`n=49`, in-fold BL batch adj) | OT1 `{h6['auroc_ot1_4panel_cv']:.3f}` vs BL `{h6['auroc_bl_4panel_cv']:.3f}` (in-fold adj `{h6['auroc_bl_infold_batchadj_4panel_cv']:.3f}`) vs Clin `{h6['auroc_clinical_plain_cv']:.3f}` vs plain `CD8A` `{h6['single_gene_ot1_cv']['CD8A']['auroc_cv']:.3f}` / `MKI67` `{h6['single_gene_ot1_cv']['MKI67']['auroc_cv']:.3f}` | boot `OT1>BL p={h6['p_boot_1s_ot1_gt_bl']:.4f}`; `OT1>Clin p={h6['p_boot_1s_ot1_gt_clin']:.4f}` | **{verdicts['H6']}** |",
        f"| **H7** | Naive `OT1 − BL` vs 2,000 random-panel batch drift | `{h7['n_primary_panels_beating_batch_null_bonf']}/4` beat Bonf `p_panel <= 0.0125` (`PROLIF_10`, `ISG_IFN_12`, `LICENSE_4`; `CYT_8` fails at `0.1409`) | PROLIF `0.0005`, ISG `0.0005`, LIC `0.0105`, CYT `0.1409` | **{verdicts['H7']}** |",
        f"| **H8** | `EMT_ANGIO_8` (`7/8` genes) in `non-pCR` vs `pCR` | OT1 `{h8['OT1']['diff_nonpcr_minus_pcr']:+.3f}` (AUC `{h8['OT1']['auroc']:.3f}`), OT2 `{h8['OT2']['diff_nonpcr_minus_pcr']:+.3f}` (AUC `{h8['OT2']['auroc']:.3f}`) | OT1 `{h8['OT1']['p_perm_1s']:.4f}/{h8['OT1']['p_panel_1s']:.4f}`; OT2 `{h8['OT2']['p_perm_1s']:.4f}/{h8['OT2']['p_panel_1s']:.4f}` | **{verdicts['H8']}** |",
        f"| **H9** | NCI mCRPC blood `GSE309848` (`Restaging − BL`, `n=24`) | `ISG_IFN_12` `{h9['paired_restaging_minus_bl']['ISG_IFN_12']['mean_delta_restaging_minus_bl']:+.3f}`, `CYT_8` `{h9['paired_restaging_minus_bl']['CYT_8']['mean_delta_restaging_minus_bl']:+.3f}`; Progression `LICENSE_4` `{h9['paired_progression_minus_bl_exploratory']['LICENSE_4']['mean_delta_prog_minus_bl']:+.3f}` (`n=21`); BL `LICENSE_4` benefit-vs-PD `{h9['baseline_response_discrimination']['LICENSE_4']['auroc_benefit_vs_pd']:.3f}` **inverted on PR (`{h9['baseline_response_discrimination']['LICENSE_4']['auroc_pr_vs_other']:.3f}`)** | ISG `{h9['paired_restaging_minus_bl']['ISG_IFN_12']['p_perm_1s']:.4f}/{h9['paired_restaging_minus_bl']['ISG_IFN_12']['p_panel_1s']:.4f}`; CYT `{h9['paired_restaging_minus_bl']['CYT_8']['p_perm_1s']:.4f}/{h9['paired_restaging_minus_bl']['CYT_8']['p_panel_1s']:.4f}` | **{verdicts['H9']}** |",
        f"| **H10** | All-160 & multivariable BL-covariate invariance | Core `{h10['confirmed_core_checked']}` -> Wald 2-sided `{h10['core_check_pass_wald_2s']}` (1-sided `{h10['core_check_pass_wald_1s']}`); `H5` passes both (`OR=3.00–3.05, p_2s<=0.031`) | Low EPV (`2.0–2.7`); all 5 outliers in BL | **{verdicts['H10']}** |",
        "",
        "## Critical Methodological Caveats & Biological Interpretation (Mandatory Disclosures)",
        "1. **Biphasic innate-to-adaptive transition (`H7` + `H1`)**: Olaparib alone (Weeks 0–2, `H7`) triggers an acute Type-I IFN/STING wave (`ISG_IFN_12 +0.884`, `z = +3.77` above batch drift) and proliferation arrest (`PROLIF_10 -0.814`, `z = -6.74`), whereas Weeks 2–4 (after adding single-dose durvalumab, 100% batch-free `H1`) show **IFN contraction (`ISG_IFN_12 -0.807`, `MHCI_APM_6 -0.207`)** coupled with **adaptive CD8/licensing expansion (`CYT_8 +0.317`, `CD8A +0.617`, `LICENSE_4 +0.169`)** and further proliferation drop (`PROLIF_10 -0.927`).",
        "2. **Single-arm & neoadjuvant-chemo confounding**: `pCR` (`38/54 = 70.4%`) follows 4 weeks of olaparib/durvalumab **plus ~6 months of standard AC→docetaxel chemotherapy**; without a randomized olaparib-only arm between Day 14 and Day 29, `OT2 − OT1` cannot definitively separate durvalumab from 15 extra days of olaparib or biopsy-induced wound inflammation.",
        f"3. **Plain single-gene & clinical baselines are NOT beaten for `pCR`**: At OT1, single-gene `CD8A` (`AUROC = {h4p['CD8A']['auroc']:.3f}`, `p = {h4p['CD8A']['p_perm_1s']:.4f}`; CV `{h6['single_gene_ot1_cv']['CD8A']['auroc_cv']:.3f}`) and plain baseline clinical covariates (`{h6['auroc_clinical_plain_cv']:.3f}`, led by `PD-L1 22C3` `87.5%` vs `60.6%` pCR) match or outperform every multi-gene panel (`H4`/`H6`).",
        "4. **Compositional TPM dilution in the Venet random-panel null**: Because TPM sums to `10^6`, higher immune/TLS infiltration slightly depresses random non-immune gene TPMs (`null_panel_mean = -0.07` to `-0.09` in `H1`/`H4`; `null_panel_mean_auroc = 0.40–0.44` in `H5`). Therefore `p_panel_1s` must NEVER be interpreted without `p_perm_1s` and the random-panel baseline mean.",
        "5. **Small event counts & multivariable fragility (`H10 = NOT_CONFIRMED`)**: With only `15–16` `non-pCR` patients (`EPV = 2.0–2.7`), `H4` 95% CIs straddle zero and `H2`/`H4` attenuate under 6-predictor logistic regression (`H2` `p_2s = 0.124`; `H4` `p_1s = 0.031–0.047`, `p_2s = 0.062–0.093`), whereas histological TLS (`H5`) remains strong (`OR = 3.00–3.05`, `p_2s <= 0.031`) at OT1 (and `TLS_CXCL13_6` persists at OT2 `AUC = 0.732`, while `LICENSE_4` decouples at OT2 `0.539`).",
        "6. **Blood vs tumor dissociation (`H9 = NOT_CONFIRMED`)**: Peripheral buffy coat RNA in heavily pretreated mCRPC (`GSE309848`, `n = 24` pairs) does NOT mirror intratumoral TNBC PARPi+ICB kinetics (`ISG_IFN_12 -0.166`, `CYT_8 -0.274`), and exploratory baseline `LICENSE_4` benefit-vs-PD (`0.750`) is inverted for objective partial response (`0.350`, `n = 4` PRs).",
    ]
    out_md = REPO / "results" / "loop17_parpi_icb_mediola_woo_20261222_facts.md"
    out_md.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print("\n=== LOOP 17 (PATCHED) COMPLETE ===")
    print(f"OVERALL VERDICT: {results['summary']['overall_verdict']} ({n_conf}/10 CONFIRMED)")
    for hid in [f"H{i}" for i in range(1, 11)]:
        print(f"  {hid}: {verdicts[hid]}")
    print(f"H2 BL-batch12-adj DiD: {h2['did_bl_batch12_adj']:+.4f} (p_perm={h2['p_perm_1s_bl_batch12_adj']:.4f}, p_panel={h2['p_panel_1s_bl_batch12_adj']:.4f})")
    print(f"H6 single-gene OT1 CV: { {k: round(v['auroc_cv'], 3) for k, v in h6['single_gene_ot1_cv'].items()} }")
    print(f"H9 resp counts: {h9['best_response_value_counts']} | dups: {h9['duplicate_patient_timepoint_rows']}")


if __name__ == "__main__":
    main()
