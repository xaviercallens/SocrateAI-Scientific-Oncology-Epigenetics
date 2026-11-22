#!/usr/bin/env python3
"""E29 — switchable loci: do sites found in both methylation states across cell lines keep a displaced
state longer after a demethylating pulse, beyond what annotation already says?

Pre-registration: protocol/PREREG-E29-switchable-loci.md

Predictor (no colorectal line): from the day-3 mock samples of 26 breast and 13 ovarian lines of GSE57342,
S = min(share of lines with beta < 0.3, share with beta > 0.7). Outcome: recovery at day 21 in six
colorectal lines (definitions of G4g). One metric: the median over lines, each line left out in turn, of
AUC(annotation + S) - AUC(annotation) for "recovery below the line's median". 200 null loops.

Usage:  python3 -P sim/switchable_loci.py --selftest
        python3 -P sim/switchable_loci.py DIR CROSS_REACTIVE_LIST        (one run)

DIR holds GSE57342_processed_data.txt.gz, GSE51810_average_beta.txt.gz and the GPL13534 manifest.
CROSS_REACTIVE_LIST is the list of Chen et al. 2013 (doi 10.4161/epi.23470), one probe per line after a header.
One core. The self-test reads no real data and writes no log.
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"

import gzip  # noqa: E402
import hashlib  # noqa: E402
import sys  # noqa: E402
import tempfile  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from scipy.stats import mannwhitneyu, norm, rankdata, spearmanr  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "cellmodel"))

LOG = "switchable_loci_log.txt"
F57, F51 = "GSE57342_processed_data.txt.gz", "GSE51810_average_beta.txt.gz"
MAN = "GPL13534_HumanMethylation450_15017482_v.1.1.csv.gz"
STAY_FILE = "g4f_stay_sites_designI.txt"
SHA = {F57: "7c33a357e6fd22bd2182f5b0abc7666890a06479c82b23474d0c9feeae1aa870",
       F51: "dbddb2d2ed8293f05849d0c8fb7cf7ff73b83b1556a23ac1b7bf3ff713ab6b17",
       MAN: "df3d5009d9b5b878507ba330bbcd7d2012455f6d0aa92c2df897f53a28452c33",
       STAY_FILE: "f6ea8dfb2dabc54544ee10d7b7db817f7ad986237858a27926d741912ef7e511",
       "cross-reactive list": "4e962d36821f6f6fcd8b81cc0558090c028e54fbdb2c039a5712f9b471d9d89e"}

# ---- annex of the pre-registration: the exact column of each sample -------------------------------
BREAST = ["breast_MDA231_Mock_day3", "breast_MDA468_Mock_day3", "breast_MDA453_Mock_day3", "breast_HCC1569_Mock_Day3",
          "breast_T47D_Mock_Day3", "breast_EFM19_Mock_Day3", "breast_MCF7_Mock_Day3", "breast_BT20_Mock_Day3",
          "breast_HCC38_Mock_Day3", "breast_SUM149_Mock_Day3", "breast_SUM159_Mock_Day3", "breast_ZR7530_Mock_Day3",
          "breast_HCC1500_Mock_Day3", "breast_MDA415_Mock_Day3", "breast_MDA436_Mock_Day3", "breast_EFM192A_Mock_Day3",
          "breast_HCC1419_Mock_Day3", "breast_MDA175_Mock_Day3", "breast_HCC1954_Mock_Day3", "breast_HCC1187_Mock_Day3",
          "breast_SKBR3_Mock_Day3", "breast_CAMA1_Mock_Day3", "breast_BT474_Mock_Day3", "breast_MDA361_Mock_day3",
          "breast_ZR751_Mock_dye3", "breast_HCC1937_Mock_day3"]
OVARIAN = ["ovarian_A2780_d3_Mock", "ovarian_CAOV3_d3_Mock2", "ovarian_EF027_d3_mock", "ovarian_ES2_d3_mock",
           "ovarian_Hey_d3_mock", "ovarian_Kuramochi_d3_mock", "ovarian_OAW28_d3_mock", "ovarian_OV2008_d3_mock",
           "ovarian_OVCAR3_d3_Mock", "ovarian_OVCAR5_d3_Mock", "ovarian_OVKATE_d3_mock", "ovarian_SKOV3_d3_mock",
           "ovarian_Tyknu_d3_mock"]
PRED = BREAST + OVARIAN
IS_OV = np.array([False] * len(BREAST) + [True] * len(OVARIAN))
COLON = {"HCT116": ("colon_HCT116_Mock_D3", "colon_HCT116_AZA_D3", "colon_HCT116_AZA_D21"),
         "COLO201": ("colon_COLO201_Mock_D3", "colon_COLO201_AZA_D3", "colon_COLO201_AZA_D21"),
         "DLD1": ("colon_DLD1_Mock_Day1", "colon_DLD1_AZA_Day3", "colon_DLD1_AZA_Day21"),
         "Lovo": ("colon_Lovo_Mock_Day1", "colon_Lovo_AZA_Day3", "colon_Lovo_AZA_Day21"),
         "SW620": ("colon_SW620_Mock_D3", "colon_SW620_AZA_D3", "colon_SW620_AZA_D21"),
         "SKCO1": ("colon_SKCO1_Mock_D3", "colon_SKCO1_AZA_D3", "colon_SKCO1_AZA_D21"),
         "CACO2": ("colon_CACO2_Mock_D3", "colon_CACO2_AZA_D3", "colon_CACO2_AZA_D21")}
VERDICT_LINES = ["HCT116", "COLO201", "DLD1", "Lovo", "SW620", "SKCO1"]      # CACO2 never enters a verdict

# ---- registered numbers ----------------------------------------------------------------------------
SEED = 29
LO, HI, SW_MIN = 0.3, 0.7, 0.2           # low state, high state, switchable class
MIN_VALID, MIN_BR, MIN_OV = 35, 22, 11   # valid predictor lines needed: of 39, of 26 breast, of 13 ovarian
PMAX = 0.01                              # detection p
FLOOR, MIN_LINES = 2000, 4               # evaluability
BAR, N_NULL = 0.02, 200                  # the gate
G2_MIN, G2_SHARE = 0.1, 0.5              # switchable inside each tissue
D0 = float(np.sqrt(2) * norm.ppf(0.65))  # planted effect of the power safeguard: class AUC 0.65 (0.545 SD)
POWER_WORLDS, POWER_NULL, POWER_MIN = 20, 19, 0.8
N_BOOT = 200
K4_N = 100000
# Counts on the first 100,000 probes of the file, before exclusions, mock and day-3 samples only
# (computed on 2026-11-22 with predictor() and first_counts() below; no day-21 value was read).
# Per line: eligible, eligible and switchable, eligible and pinned.
K4_EXPECT = {"switchable": 13864, "pinned": 10044, "undefined": 184,
             "HCT116": (4618, 610, 951), "COLO201": (19814, 2268, 5085), "DLD1": (29945, 3902, 5901), "Lovo": (16276, 1519, 3975),
             "SW620": (13495, 1611, 3010), "SKCO1": (9247, 819, 2015), "CACO2": (1871, 233, 454)}
K2_EXPECT = {"auc": 0.776, "nS": 581, "nB": 2446}                     # results/confirm_other_lines_log.txt
PROM = {"TSS200", "TSS1500", "5'UTR", "1stExon"}
FEATURES = ["island", "shore", "shelf", "design I", "promoter", "gene body", "3'UTR", "STAY set of G4f",
            "depth at day 3", "mean beta", "mean beta squared"]
# planted annotation effects of the simulated outcome (in SD of the noise), same order as FEATURES
BASE = np.array([-0.25, -0.10, 0.0, -0.15, -0.10, 0.10, 0.0, -0.30, 0.25, 0.15, 0.0])
RIDGE = 1e-3

OUT: list[str] = []
QUIET = [False]


def say(s=""):
    if not QUIET[0]:
        print(s, flush=True)
    OUT.append(s)


def flag(ok, tag, text):
    say(f"[{'PASS' if ok else 'FAIL'}] {tag} {text}")
    return bool(ok)


# ---------------------------------------------------------------- small statistics
def auc(hi, lo):
    """Probability that a value of `hi` exceeds a value of `lo` (ties count one half). As in G4g."""
    r = rankdata(np.concatenate([hi, lo]))
    return (r[:len(hi)].sum() - len(hi) * (len(hi) + 1) / 2) / (len(hi) * len(lo))


def auc_score(score, y):
    """Area under the curve of a score for a 0/1 outcome."""
    return auc(score[y], score[~y])


def fit_logit(X, y, start=None):
    """Logistic regression by Newton steps; column 0 is the constant; a very small ridge on the others."""
    k = X.shape[1]
    b = np.zeros(k) if start is None else start.copy()
    pen = np.full(k, RIDGE)
    pen[0] = 0.0
    yf = y.astype(float)
    for _ in range(30):
        p = 1.0 / (1.0 + np.exp(-(X @ b)))
        w = p * (1 - p)
        step = np.linalg.solve((X.T * w) @ X + np.diag(pen), X.T @ (yf - p) - pen * b)
        b += step
        if np.max(np.abs(step)) < 1e-7:
            break
    return b


def perm_within(rng, s, strata):
    """Shuffle s among probes inside each stratum."""
    a = np.lexsort((rng.random(len(s)), strata))
    b = np.argsort(strata, kind="stable")
    out = np.empty_like(s)
    out[b] = s[a]
    return out


# ---------------------------------------------------------------- predictor and classes
def predictor(B, P):
    """Per probe, from the 39 mock samples: shares of lines low and high, S, mean, and S inside each tissue."""
    valid = ~np.isnan(B) & (P <= PMAX)

    def shares(cols):
        v = valid[:, cols]
        n = v.sum(1)
        with np.errstate(invalid="ignore", divide="ignore"):
            lo = ((B[:, cols] < LO) & v).sum(1) / n
            hi = ((B[:, cols] > HI) & v).sum(1) / n
        return lo, hi, n

    allc = np.ones(B.shape[1], bool)
    lo, hi, n = shares(allc)
    lob, hib, nb = shares(~IS_OV)
    loo, hio, no = shares(IS_OV)
    with np.errstate(invalid="ignore", divide="ignore"):
        mean = np.where(valid, B, 0.0).sum(1) / n
    defined = n >= MIN_VALID
    S = np.where(defined, np.minimum(lo, hi), np.nan)
    return {"S": S, "lo": lo, "hi": hi, "mean": mean, "defined": defined,
            "sw": defined & (S >= SW_MIN), "pin": defined & (S == 0) & (hi == 1),
            "S_br": np.minimum(lob, hib), "S_ov": np.minimum(loo, hio), "tissue_ok": (nb >= MIN_BR) & (no >= MIN_OV)}


def first_counts(raw, pr, n):
    """Class sizes and eligible probes per line on the first n probes, before exclusions. No day-21 value."""
    k = slice(0, n)
    out = {"switchable": int(pr["sw"][k].sum()), "pinned": int(pr["pin"][k].sum()), "undefined": int((~pr["defined"][k]).sum())}
    for L in COLON:
        c = raw["colon"][L]
        m, x = c["m"][k], c["x"][k]
        with np.errstate(invalid="ignore"):
            el = (m >= 0.8) & (x <= m - 0.2) & (c["pm"][k] <= PMAX) & (c["px"][k] <= PMAX)
        out[L] = (int(el.sum()), int((el & pr["sw"][k]).sum()), int((el & pr["pin"][k]).sum()))
    return out


# ---------------------------------------------------------------- G4g reproduction (safeguard K2)
def frozen_sets(g51, man):
    """STAY and BACK of G4f/G4g, recomputed from GSE51810 (design I probes), as in sim/confirm_other_lines.py."""
    B, P = g51["B"], g51["P"]
    ok = ~np.isnan(B).any(1) & (P <= PMAX).all(1)
    ctrl, d5, d42, d68 = B[:, 0], B[:, 1], B[:, 4], B[:, 6]
    one = (man["Infinium_Design_Type"].reindex(g51["ids"]) == "I").to_numpy()
    with np.errstate(invalid="ignore", divide="ignore"):
        T = ok & (ctrl >= 0.8) & (d5 <= ctrl - 0.3)
        R = (d68 - d5) / (ctrl - d5)
        stay = T & one & ((d68 - d42) / 26 <= 0.001) & (R <= 0.5)
        back = T & one & (R >= 0.9)
    return set(g51["ids"][stay]), set(g51["ids"][back]), T, R


def g4g_line(c, is_stay, is_back):
    """The G4g statistic of one line: no exclusion, three samples valid."""
    m, x, y = c["m"], c["x"], c["y"]
    ok = ~np.isnan(m) & ~np.isnan(x) & ~np.isnan(y) & (c["pm"] <= PMAX) & (c["px"] <= PMAX) & (c["py"] <= PMAX)
    with np.errstate(invalid="ignore", divide="ignore"):
        el = ok & (m >= 0.8) & (x <= m - 0.2)
        R = (y - x) / (m - x)
    s, b = el & is_stay, el & is_back
    return {"auc": auc(R[b], R[s]) if s.any() and b.any() else float("nan"), "nS": int(s.sum()), "nB": int(b.sum())}


# ---------------------------------------------------------------- design of the comparison
def annotation(raw):
    man = raw["man"].reindex(raw["ids"])
    rel = man["Relation_to_UCSC_CpG_Island"].fillna("OpenSea").to_numpy().astype(str)
    grp = man["UCSC_RefGene_Group"].fillna("").to_numpy().astype(str)
    prom = np.array([bool(PROM & set(g.split(";"))) for g in grp])
    isl = np.select([rel == "Island", np.char.endswith(rel, "Shore"), np.char.endswith(rel, "Shelf")], [1, 2, 3], 0)
    chrom = man["CHR"].astype(str).to_numpy()
    ids = raw["ids"].astype(str)
    return {"known": man["Infinium_Design_Type"].notna().to_numpy(), "isl": isl,
            "designI": (man["Infinium_Design_Type"] == "I").to_numpy(), "prom": prom,
            "body": np.array(["Body" in g.split(";") for g in grp]), "utr3": np.array(["3'UTR" in g.split(";") for g in grp]),
            "chrom": chrom, "sex": np.isin(chrom, ["X", "Y"]),
            "snp": (man["Probe_SNPs"].notna() | man["Probe_SNPs_10"].notna()).to_numpy(),
            "cross": np.isin(ids, np.array(sorted(raw["cross"]), dtype=str)),
            "cg": np.char.startswith(ids, "cg"), "stay": np.isin(ids, np.array(sorted(raw["stay_saved"]), dtype=str))}


def line_design(raw, pr, an, keep, L):
    """Eligible probes of one line after exclusions, their annotation matrix and their class. No outcome here."""
    c = raw["colon"][L]
    m, x, y = c["m"], c["x"], c["y"]
    ok = ~np.isnan(m) & ~np.isnan(x) & ~np.isnan(y) & (c["pm"] <= PMAX) & (c["px"] <= PMAX) & (c["py"] <= PMAX)
    with np.errstate(invalid="ignore"):
        idx = np.where(keep & ok & (m >= 0.8) & (x <= m - 0.2))[0]
    mean = pr["mean"][idx]
    A = np.column_stack([an["isl"][idx] == 1, an["isl"][idx] == 2, an["isl"][idx] == 3, an["designI"][idx], an["prom"][idx],
                         an["body"][idx], an["utr3"][idx], an["stay"][idx], (m - x)[idx], mean, mean ** 2]).astype(float)
    return {"name": L, "idx": idx, "A": A, "sw": pr["sw"][idx], "pin": pr["pin"][idx]}


def recovery(raw, ln):
    """R21 of the eligible probes of a line: the outcome. Called only after the safeguards."""
    c = raw["colon"][ln["name"]]
    i = ln["idx"]
    return (c["y"][i] - c["x"][i]) / (c["m"][i] - c["x"][i])


def plant(rng, ln, d):
    """A simulated recovery (in SD units) on the design of a line: annotation effects, noise, and the class effect d."""
    A = ln["A"]
    Z = A.copy()
    for j in (8, 9):
        sd = Z[:, j].std()
        Z[:, j] = (Z[:, j] - Z[:, j].mean()) / (sd if sd > 1e-12 else 1.0)
    return Z @ BASE + rng.normal(size=len(A)) - d * ln["sw"]


class Folds:
    """Each line left out in turn. The annotation columns are standardised on the training lines."""

    def __init__(self, lines):
        self.lines = lines
        self.f = []
        for h in range(len(lines)):
            tr = [l for j, l in enumerate(lines) if j != h]
            A = np.concatenate([l["A"] for l in tr])
            mu, sd = A.mean(0), A.std(0)
            sd[sd < 1e-12] = 1.0
            k = A.shape[1]
            Xtr = np.ones((len(A), k + 2))
            Xtr[:, 1:k + 1] = (A - mu) / sd
            Xte = np.ones((len(lines[h]["A"]), k + 2))
            Xte[:, 1:k + 1] = (lines[h]["A"] - mu) / sd
            self.f.append({"Xtr": Xtr, "Xte": Xte, "itr": np.concatenate([l["idx"] for l in tr]), "ite": lines[h]["idx"],
                           "tr": [j for j in range(len(lines)) if j != h]})

    def set_y(self, ys):
        """ys: per line, the 0/1 outcome 'recovery below the line's median'. Fits the annotation model B0."""
        self.auc0 = np.zeros(len(self.f))
        for h, f in enumerate(self.f):
            f["ytr"] = np.concatenate([ys[j] for j in f["tr"]])
            f["yte"] = ys[h]
            k = f["Xtr"].shape[1] - 1
            f["b0"] = fit_logit(np.ascontiguousarray(f["Xtr"][:, :k]), f["ytr"])
            self.auc0[h] = auc_score(f["Xte"][:, :k] @ f["b0"], f["yte"])

    def gains(self, s):
        """s: one value per probe of the array. Returns AUC(B1) - AUC(B0) per held-out line, and the S coefficients."""
        g, coef = np.zeros(len(self.f)), np.zeros(len(self.f))
        for h, f in enumerate(self.f):
            st = s[f["itr"]]
            mu, sd = st.mean(), st.std()
            sd = sd if sd > 1e-12 else 1.0
            f["Xtr"][:, -1] = (st - mu) / sd
            f["Xte"][:, -1] = (s[f["ite"]] - mu) / sd
            b = fit_logit(f["Xtr"], f["ytr"], start=np.append(f["b0"], 0.0))
            g[h] = auc_score(f["Xte"] @ b, f["yte"]) - self.auc0[h]
            coef[h] = b[-1]
        return g, coef


def low_return(R):
    return R < np.median(R)


def gate(folds, s, strata, rng, n_null, early=False):
    """The registered rule G1. With early=True (power worlds) the loop stops as soon as the answer is known
    and the gain must exceed every one of the n_null shuffles."""
    g, coef = folds.gains(s)
    med, pos = float(np.median(g)), float(np.mean(g > 0))
    res = {"gains": g, "coef": coef, "median": med, "positive": pos, "null": []}
    if early:
        if med < BAR or pos < 2 / 3:
            res["confirmed"] = False
            return res
        for _ in range(n_null):
            m0 = float(np.median(folds.gains(perm_within(rng, s, strata))[0]))
            res["null"].append(m0)
            if m0 >= med:
                res["confirmed"] = False
                return res
        res["confirmed"] = True
        return res
    res["null"] = [float(np.median(folds.gains(perm_within(rng, s, strata))[0])) for _ in range(n_null)]
    res["q95"] = float(np.percentile(res["null"], 95))
    res["confirmed"] = bool(med >= BAR and med > res["q95"] and pos >= 2 / 3)
    return res


def power(folds, lines, s, strata, d, rng, worlds=POWER_WORLDS, n_null=POWER_NULL):
    """Share of planted worlds (class effect d on the given design, simulated outcome) in which G1 is confirmed."""
    hits, meds = 0, []
    for _ in range(worlds):
        folds.set_y([low_return(plant(rng, ln, d)) for ln in lines])
        r = gate(folds, s, strata, rng, n_null, early=True)
        hits += r["confirmed"]
        meds.append(r["median"])
    return hits / worlds, float(np.median(meds))


def make_strata(an, pr, keep):
    """Island class x decile of the mean beta, among the kept probes (others get stratum -1 and S = 0)."""
    cuts = np.quantile(pr["mean"][keep], np.arange(1, 10) / 10)
    return np.where(keep, an["isl"] * 10 + np.searchsorted(cuts, pr["mean"]), -1)


# ---------------------------------------------------------------- read-outs
def direction(R, sw, pin, chrom, rng):
    """P(R of a switchable probe < R of a pinned probe), with a bootstrap over chromosomes."""
    a = auc(R[pin], R[sw])
    chs = np.unique(chrom[sw | pin])
    isw = {c: np.where(sw & (chrom == c))[0] for c in chs}
    ipn = {c: np.where(pin & (chrom == c))[0] for c in chs}
    bs = []
    for _ in range(N_BOOT):
        pick = rng.choice(chs, len(chs))
        a1, a2 = np.concatenate([ipn[c] for c in pick]), np.concatenate([isw[c] for c in pick])
        if len(a1) and len(a2):
            bs.append(auc(R[a1], R[a2]))
    lo, hi = np.percentile(bs, [2.5, 97.5])
    return a, lo, hi


# ---------------------------------------------------------------- the analysis (real run and self-test)
def analyse(raw, k4_expect, k2_expect, k4_n=K4_N, n_null=N_NULL, floor=FLOOR, power_worlds=POWER_WORLDS):
    rng = np.random.default_rng(SEED)
    res = {"verdicts": {}, "ok": True}
    P = len(raw["ids"])
    pr = predictor(raw["pred_B"], raw["pred_P"])
    an = annotation(raw)
    say(f"\nPROBES AND PREDICTOR ({len(BREAST)} breast and {len(OVARIAN)} ovarian lines, day-3 mock; no colorectal line)")
    say(f"  probes in the file {P} ; predictor undefined (fewer than {MIN_VALID} valid lines) {int((~pr['defined']).sum())}")
    say(f"  before exclusions: switchable {int(pr['sw'].sum())} ; pinned {int(pr['pin'].sum())} ; "
        f"other {int((pr['defined'] & ~pr['sw'] & ~pr['pin']).sum())}")

    say("\nSAFEGUARDS")
    ok = True
    fc = first_counts(raw, pr, k4_n)
    res["first_counts"] = fc
    same = fc == k4_expect
    ok &= flag(same, "K4", f"class sizes on the first {k4_n} probes, before exclusions: switchable {fc['switchable']}, "
               f"pinned {fc['pinned']}, undefined {fc['undefined']} ; eligible / switchable / pinned per line: "
               + ", ".join(f"{L} {fc[L][0]}/{fc[L][1]}/{fc[L][2]}" for L in COLON)
               + (" (as registered)" if same else f" ; REGISTERED {k4_expect}"))
    stay, back, T51, R51 = frozen_sets(raw["g51"], raw["man"])
    ids = raw["ids"].astype(str)
    g = g4g_line(raw["colon"]["HCT116"], np.isin(ids, np.array(sorted(stay), dtype=str)), np.isin(ids, np.array(sorted(back), dtype=str)))
    res["k2"] = g
    c = stay == raw["stay_saved"] and g["nS"] == k2_expect["nS"] and g["nB"] == k2_expect["nB"] and abs(g["auc"] - k2_expect["auc"]) < 0.0005
    ok &= flag(c, "K2", f"G4g reproduced: STAY recomputed {'equals' if stay == raw['stay_saved'] else 'DIFFERS FROM'} the saved list "
               f"({len(stay)} probes) ; HCT116 STAY {g['nS']}, BACK {g['nB']}, AUC {g['auc']:.3f} "
               f"(registered {k2_expect['nS']}, {k2_expect['nB']}, {k2_expect['auc']:.3f})")

    reasons = [("not a CpG probe or not in the manifest", ~an["cg"] | ~an["known"]), ("chromosome X or Y", an["sex"]),
               ("SNP flagged in the manifest", an["snp"]), ("cross-reactive (Chen 2013)", an["cross"]),
               ("predictor undefined", ~pr["defined"])]
    keep = np.ones(P, bool)
    say("  exclusions, in order (a probe is counted at the first reason that applies):")
    for name, m in reasons:
        say(f"    {name}: {int((keep & m).sum())}")
        keep &= ~m
    sw, pin = pr["sw"] & keep, pr["pin"] & keep
    say(f"  kept {int(keep.sum())} probes: switchable {int(sw.sum())} ; pinned {int(pin.sum())} ; other {int((keep & ~sw & ~pin).sum())}")
    res.update(keep=keep, sw=sw, pin=pin, pr=pr)

    both = sw & pr["tissue_ok"]
    share = float(np.mean((pr["S_br"][both] >= G2_MIN) & (pr["S_ov"][both] >= G2_MIN))) if both.any() else float("nan")
    kk = keep & pr["tissue_ok"]
    rho = float(spearmanr(pr["S_br"][kk], pr["S_ov"][kk])[0])
    res.update(g2_share=share, g2_rho=rho)

    lines_all = {L: line_design(raw, pr, an, keep, L) for L in COLON}
    say("\n  line     | eligible | switchable | pinned | evaluable")
    ev = []
    for L in COLON:
        ln = lines_all[L]
        e = L in VERDICT_LINES and ln["sw"].sum() >= floor and ln["pin"].sum() >= floor
        ev += [L] if e else []
        say(f"  {L:8s} | {len(ln['idx']):8d} | {int(ln['sw'].sum()):10d} | {int(ln['pin'].sum()):6d} | "
            + ("yes" if e else ("never in a verdict" if L not in VERDICT_LINES else "no")))
    res["evaluable"] = ev
    say("  how far the mean beta across the 39 lines already tells the class (eligible probes; no outcome involved):")
    res["collinear"] = {}
    for L in ev:
        ln = lines_all[L]
        mb, sv = ln["A"][:, 9], pr["S"][ln["idx"]]
        a = auc(mb[~ln["sw"]], mb[ln["sw"]])
        r2 = 1 - np.var(sv - np.polyval(np.polyfit(mb, sv, 2), mb)) / np.var(sv)
        res["collinear"][L] = (a, r2)
        say(f"    {L:8s} switchable {100 * ln['sw'].mean():.1f} % of the eligible probes ; AUC of the mean beta for 'switchable' {a:.3f} ; "
            f"share of the variance of S given by the mean beta and its square {r2:.2f}")
    say(f"  switchable probes with both states inside each tissue (S >= {G2_MIN} among breast lines and among ovarian lines): "
        f"{100 * share:.1f} % of {int(both.sum())} ; Spearman of S(breast) and S(ovarian) over kept probes {rho:+.3f}")
    c3 = len(ev) >= MIN_LINES
    ok &= flag(c3, "K3", f"evaluable lines (at least {floor} switchable and {floor} pinned eligible probes): {len(ev)} (needs >= {MIN_LINES})")

    lines = [lines_all[L] for L in ev]
    s = np.where(keep, pr["S"], 0.0)
    strata = make_strata(an, pr, keep)
    folds = None
    if c3 and power_worlds:
        t0 = time.time()
        folds = Folds(lines)
        pw, gm = power(folds, lines, s, strata, D0, rng, worlds=power_worlds)
        res["power"] = pw
        ok &= flag(pw >= POWER_MIN, "K6", f"power on this design, outcome simulated: a switchable class whose recovery is lower by "
                   f"{D0:.3f} SD (class AUC 0.65) is CONFIRMED by G1 in {round(pw * power_worlds)} of {power_worlds} planted worlds "
                   f"(needs >= {POWER_MIN:.0%}) ; median planted gain {gm:+.4f} ; {time.time() - t0:.0f} s")
    elif c3:
        say("  K6 not computed in this self-test world")
    res["ok"] = ok
    if not ok:
        say("")
        say("E29: UNINFORMATIVE")
        say("A safeguard failed. No verdict is given and no day-21 value was set against the predictor.")
        if "power" in res and res["power"] < POWER_MIN:
            say("K6: on this design the gate cannot see the registered effect. This is not a refutation of the hypothesis.")
        return res

    say("\nPREDICTIONS")
    g2 = share >= G2_SHARE
    res["verdicts"]["G2"] = "CONFIRMED" if g2 else "REFUTED"
    say(f"G2 (at least {G2_SHARE:.0%} of the switchable probes show both states inside each tissue): {res['verdicts']['G2']}")
    if not g2:
        res["verdicts"]["G1"] = "UNINFORMATIVE"
        say("G1 (switchability adds to annotation for low recovery at day 21): UNINFORMATIVE")
        say("Switchability follows the tissue of the line. No day-21 value was set against the predictor.")
        return res

    # ---- from here on the outcome is read
    R = {L: recovery(raw, lines_all[L]) for L in COLON}
    folds = folds or Folds(lines)
    folds.set_y([low_return(R[L]) for L in ev])
    t0 = time.time()
    r = gate(folds, s, strata, rng, n_null)
    res["gate"] = r
    say("  line     | AUC annotation | AUC annotation + S | gain    | coefficient of S (per SD, training lines)")
    for j, L in enumerate(ev):
        say(f"  {L:8s} | {folds.auc0[j]:.4f}         | {folds.auc0[j] + r['gains'][j]:.4f}             | {r['gains'][j]:+.4f} | {r['coef'][j]:+.3f}")
    nu = np.array(r["null"])
    say(f"  median gain {r['median']:+.4f} ; positive in {int(np.sum(r['gains'] > 0))} of {len(ev)} lines")
    say(f"  {len(nu)} null loops (S shuffled inside island class x decile of mean beta): median gain from {nu.min():+.4f} to {nu.max():+.4f}, "
        f"95th percentile {r['q95']:+.4f} ; {100 * np.mean(nu >= BAR):.1f} % of null loops reach {BAR} ; "
        f"{100 * np.mean(nu >= r['median']):.1f} % reach the observed gain ; {time.time() - t0:.0f} s")
    res["verdicts"]["G1"] = "CONFIRMED" if r["confirmed"] else "REFUTED"
    say(f"G1 (median gain >= {BAR}, above the 95th percentile of the null loops, positive in at least two thirds of the lines): "
        f"{res['verdicts']['G1']}")

    say("\nREAD-OUTS WITHOUT VERDICT")
    say("  P(recovery of a switchable probe < recovery of a pinned probe), bootstrap over chromosomes ; same on depth at day 3")
    res["direction"] = {}
    for L in COLON:
        ln = lines_all[L]
        if ln["sw"].sum() < 50 or ln["pin"].sum() < 50:
            say(f"  {L:8s} too few probes")
            continue
        a, lo, hi = direction(R[L], ln["sw"], ln["pin"], an["chrom"][ln["idx"]], rng)
        ad = auc(ln["A"][ln["pin"], 8], ln["A"][ln["sw"], 8])
        res["direction"][L] = a
        say(f"  {L:8s} AUC {a:.3f} [{lo:.3f}, {hi:.3f}] ; median R21 switchable {np.median(R[L][ln['sw']]):.3f}, pinned {np.median(R[L][ln['pin']]):.3f} ; "
            f"depth AUC {ad:.3f}{'' if 0.35 <= ad <= 0.65 else ' (OUTSIDE 0.35-0.65: confounded with depth)'}"
            + ("" if L in VERDICT_LINES else " ; shown apart, never in a verdict"))
    i51 = pd.Series(np.arange(len(raw["g51"]["ids"])), index=raw["g51"]["ids"]).reindex(raw["ids"]).to_numpy()
    has = ~np.isnan(i51)
    j51 = i51[has].astype(int)
    t = T51[j51]
    s68, p68 = (sw[has] & t), (pin[has] & t)
    if s68.sum() >= 50 and p68.sum() >= 50:
        r68 = R51[j51]
        res["r68"] = auc(r68[p68], r68[s68])
        say(f"  GSE51810 (HCT116, decitabine, day 68): AUC {res['r68']:.3f} ; switchable {int(s68.sum())}, pinned {int(p68.sum())} probes ; "
            f"median R68 switchable {np.median(r68[s68]):.3f}, pinned {np.median(r68[p68]):.3f}")
    else:
        say("  GSE51810 (HCT116, day 68): too few probes")
    return res


# ---------------------------------------------------------------- files
def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for blk in iter(lambda: fh.read(1 << 24), b""):
            h.update(blk)
    return h.hexdigest()


def k1(paths, expected):
    ok = True
    for name, p in paths.items():
        got = sha256(p) if Path(p).exists() else "MISSING"
        ok &= got == expected[name]
        say(f"  {name}: sha256 {'ok' if got == expected[name] else 'MISMATCH ' + got}")
    return flag(ok, "K1", "checksums of the five input files")


def load_raw(d, cross_path, stay_path):
    """Reads the registered columns only. Prints the annex. Returns None if a registered column is not found once."""
    with gzip.open(d / F57, "rt") as fh:
        header = fh.readline().rstrip("\n").split("\t")
    need = PRED + [c for v in COLON.values() for c in v]
    found = all(header.count(c) == 1 and header[header.index(c) + 1].startswith("Detection") for c in need)
    say("  columns used (annex of the pre-registration):")
    say("    predictor, breast: " + ", ".join(BREAST))
    say("    predictor, ovarian: " + ", ".join(OVARIAN))
    for L, v in COLON.items():
        say(f"    {L}: mock {v[0]} ; day 3 {v[1]} ; day 21 {v[2]}")
    if not flag(found, "K5", f"each of the {len(need)} registered columns is found exactly once, followed by its detection p, among the {len(header)} columns of the file"):
        return None
    pos = {c: header.index(c) for c in need}
    use = sorted([0] + [i for c in need for i in (pos[c], pos[c] + 1)])
    df = pd.read_csv(d / F57, sep="\t", usecols=use, index_col=0, header=0)
    df.columns = [header[i] if not header[i].startswith("Detection") else header[i - 1] + "|p" for i in use[1:]]
    raw = {"ids": df.index.to_numpy().astype(str), "pred_B": df[PRED].to_numpy(float), "pred_P": df[[c + "|p" for c in PRED]].to_numpy(float),
           "colon": {L: {"m": df[v[0]].to_numpy(float), "x": df[v[1]].to_numpy(float), "y": df[v[2]].to_numpy(float),
                         "pm": df[v[0] + "|p"].to_numpy(float), "px": df[v[1] + "|p"].to_numpy(float), "py": df[v[2] + "|p"].to_numpy(float)}
                     for L, v in COLON.items()}}
    del df
    raw["man"] = pd.read_csv(d / MAN, skiprows=7, index_col=0, low_memory=False,
                             usecols=["IlmnID", "Infinium_Design_Type", "CHR", "UCSC_RefGene_Group", "Relation_to_UCSC_CpG_Island",
                                      "Probe_SNPs", "Probe_SNPs_10"])
    raw["man"] = raw["man"][~raw["man"].index.duplicated()]
    t = pd.read_csv(d / F51, sep="\t", index_col=0)
    cols = [f"SAMPLE {i}" for i in range(1, 8)]
    raw["g51"] = {"ids": t.index.to_numpy().astype(str), "B": t[cols].to_numpy(float),
                  "P": t[[t.columns[t.columns.get_loc(c) + 1] for c in cols]].to_numpy(float)}
    raw["cross"] = set(pd.read_csv(cross_path, usecols=[0]).iloc[:, 0].astype(str))
    raw["stay_saved"] = set(Path(stay_path).read_text().split())
    say(f"  read: {len(raw['ids'])} probes ; manifest {len(raw['man'])} rows ; GSE51810 {len(raw['g51']['ids'])} probes ; "
        f"cross-reactive list {len(raw['cross'])} probes ; saved STAY list {len(raw['stay_saved'])} probes")
    return raw


def run(d, cross_path, stay_path, sha, k4_expect, k2_expect, **kw):
    """The whole real run, also exercised by the self-test on synthetic files."""
    say("E29 — SWITCHABLE LOCI: GSE57342 (azacitidine, 450K arrays); predictor from breast and ovarian lines, outcome in colorectal lines")
    say("One verdict on the hypothesis (G1). Cultured cancer cell lines, 21 days: nothing here concerns a tissue, a person or a treatment.")
    say("\nINPUT")
    paths = {F57: d / F57, F51: d / F51, MAN: d / MAN, STAY_FILE: stay_path, "cross-reactive list": cross_path}
    if not k1(paths, sha):
        say("")
        say("E29: UNINFORMATIVE")
        return None
    raw = load_raw(d, cross_path, stay_path)
    if raw is None:
        say("")
        say("E29: UNINFORMATIVE")
        return None
    return analyse(raw, k4_expect, k2_expect, **kw)


# ---------------------------------------------------------------- simulated worlds (self-test only)
ELIG = {"HCT116": 0.60, "COLO201": 0.70, "DLD1": 0.70, "Lovo": 0.65, "SW620": 0.60, "SKCO1": 0.25, "CACO2": 0.08}


LAYOUT = {"separable": [0.22, 0.06, 0.02, 0.26, 0.02, 0.42], "collinear": [0.33, 0.10, 0.33, 0.14, 0.04, 0.06]}


def world(rng, P, d, mode="class", elig=None, layout="separable"):
    """A synthetic array. mode: 'class' (effect d on two-state probes), 'coincide' (two-state probes are exactly
    the shore probes, the effect is on the shores), 'mean' (effect on every probe of intermediate mean beta,
    two-state or not), 'tissue' (two-state probes are high in one tissue and low in the other).
    layout: 'separable' (many probes are intermediate in every line, so the mean beta does not tell the two-state
    probes apart) or 'collinear' (few such probes: the mean beta nearly tells the class, as on the real array)."""
    elig = elig or ELIG
    ty = rng.choice(6, P, p=LAYOUT[layout])   # low, pinned, mostly high, two-state, nearly pinned, intermediate
    q = rng.uniform(0.25, 0.75, P)
    lev = rng.uniform(0.3, 0.7, P)            # level of an intermediate probe, the same in every line
    notcg = rng.random(P) < 0.006
    ids = np.array([f"ch.{i}" if notcg[i] else f"cg{i:08d}" for i in range(P)])

    def betas(n, tissue_high=None):
        u = rng.random((P, n))
        hi = np.select([ty[:, None] == 0, ty[:, None] == 1, ty[:, None] == 2, ty[:, None] == 3, ty[:, None] == 4],
                       [u < 0, u < 2, u < 0.9, u < q[:, None], u < 0.93], u < 0)
        if tissue_high is not None:
            hi = np.where(ty[:, None] == 3, tissue_high[:, None], hi)
        mid = (ty[:, None] == 5) | ((ty[:, None] == 2) & ~hi)
        B = np.where(hi, rng.normal(0.9, 0.04, (P, n)), np.where(mid, rng.normal(np.where(ty == 5, lev, 0.5)[:, None], 0.05, (P, n)),
                                                                 rng.normal(0.06, 0.04, (P, n))))
        return np.clip(B, 0.001, 0.999)

    if mode == "tissue":
        side = rng.random(P) < 0.5
        predB = np.column_stack([betas(len(BREAST), side), betas(len(OVARIAN), ~side)])
    else:
        predB = betas(len(PRED))
    predP = np.where(rng.random(predB.shape) < 0.002, 0.05, 0.0)
    predB[rng.random(predB.shape) < 0.001] = np.nan

    cum = np.cumsum(np.where((ty == 0)[:, None], [0.80, 0.12, 0.03, 0.05],
                             np.where((ty == 3)[:, None], [0.25, 0.45, 0.10, 0.20], [0.10, 0.20, 0.15, 0.55])), axis=1)
    isl = (rng.random(P)[:, None] > cum[:, :3]).sum(1)
    if mode == "coincide":
        isl = np.where(ty == 3, 1, np.where(isl == 1, 3, isl))
    names = np.array(["Island", "N_Shore", "N_Shelf", ""])[isl]
    names = np.where((names == "N_Shore") & (rng.random(P) < 0.5), "S_Shore", names)
    design = np.where(rng.random(P) < np.where(isl == 0, 0.5, 0.2), "I", "II")
    grp = rng.choice(["TSS200", "TSS1500;Body", "Body", "Body;3'UTR", "3'UTR", "", "5'UTR;1stExon"], P, p=[0.12, 0.1, 0.3, 0.05, 0.05, 0.3, 0.08])
    chrom = rng.choice([str(i) for i in range(1, 23)] + ["X", "Y"], P, p=[0.976 / 22] * 22 + [0.023, 0.001])
    snp = rng.random(P) < 0.18
    man = pd.DataFrame({"Infinium_Design_Type": design, "CHR": chrom, "Probe_SNPs": np.where(snp & (rng.random(P) < 0.6), "rs1", None),
                        "Probe_SNPs_10": np.where(snp, "rs2", None), "UCSC_RefGene_Group": np.where(grp == "", None, grp),
                        "Relation_to_UCSC_CpG_Island": np.where(names == "", None, names)}, index=pd.Index(ids, name="IlmnID"))
    man.loc[snp & man["Probe_SNPs"].notna() & (rng.random(P) < 0.3), "Probe_SNPs_10"] = None
    cross = set(ids[rng.random(P) < 0.06])

    # HCT116 time course of G4e/G4f (GSE51810): STAY and BACK among design I probes that are high
    highish = np.isin(ty, [1, 2, 4])
    u = rng.random(P)
    kind = np.where(highish & (design == "I") & (u < 0.05), 1, np.where(highish & (design == "I") & (u < 0.25), 2,
                    np.where((highish | (ty == 3)) & (u < 0.4), 3, 0)))
    ctrl = np.where(highish | (ty == 3), 0.9, 0.1) + rng.normal(0, 0.01, P)
    d5 = np.where(kind > 0, ctrl - 0.45, ctrl - rng.uniform(0, 0.1, P))
    r42 = np.select([kind == 1, kind == 2], [0.30, 0.70], 0.5)
    r68 = np.select([kind == 1, kind == 2], [0.30, 0.95], 0.7 - 0.15 * (ty == 3) * (d > 0) + rng.normal(0, 0.05, P))
    B7 = np.column_stack([ctrl, d5, d5, d5, d5 + r42 * (ctrl - d5), d5, d5 + r68 * (ctrl - d5)])
    B7[:, 6] = np.where(kind == 1, B7[:, 4], B7[:, 6])
    o = rng.permutation(P)[: int(0.99 * P)]
    g51 = {"ids": ids[o], "B": np.round(B7[o], 5), "P": np.where(rng.random((len(o), 7)) < 0.002, 0.05, 0.0)}
    stay_saved = frozen_sets(g51, man)[0]

    eff = {"class": ty == 3, "tissue": ty == 3, "coincide": isl == 1, "mean": np.isin(ty, [3, 5])}[mode]
    colon = {}
    for L in COLON:
        u = rng.random(P)
        hi = np.select([ty == 0, ty == 1, ty == 2, ty == 3, ty == 4], [u < 0, u < 2, u < 0.9, u < q, u < 0.93], u < 0.5)
        if L == "HCT116":
            hi = hi | (kind > 0)
        m = np.clip(np.where(hi, rng.normal(0.9, 0.03, P), np.where(np.isin(ty, [0, 3, 4]), rng.normal(0.06, 0.04, P), rng.normal(np.where(ty == 5, lev, 0.5), 0.05, P))),
                    0.001, 0.999)
        drop = np.where(rng.random(P) < elig[L], rng.uniform(0.22, 0.6, P), rng.uniform(0, 0.15, P))
        x = m - drop
        zdepth = (drop - 0.41) / 0.11
        lat = -0.25 * (isl == 0) - 0.10 * (isl == 1) + 0.25 * np.where(drop > 0.2, zdepth, 0) - 1.0 * (kind == 1) + 0.6 * (kind == 2) \
            - d * eff + rng.normal(size=P)
        Rr = 1.0 + 0.05 * lat if L == "CACO2" else 0.55 + 0.3 * lat
        y = x + Rr * (m - x)
        pv = [np.where(rng.random(P) < 0.002, 0.05, 0.0) for _ in range(3)]
        y[rng.random(P) < 0.001] = np.nan
        colon[L] = {"m": np.round(m, 5), "x": np.round(x, 5), "y": np.round(y, 5), "pm": pv[0], "px": pv[1], "py": pv[2]}
    return {"ids": ids, "pred_B": np.round(predB, 5), "pred_P": predP, "colon": colon, "man": man, "cross": cross,
            "stay_saved": stay_saved, "g51": g51, "_ty": ty, "_eff": eff}


def write_files(raw, d):
    """Writes a synthetic world in the formats of the real files."""
    cols, data = [""], [raw["ids"]]
    for j, c in enumerate(PRED):
        cols += [c, "Detection Pval"]
        data += [raw["pred_B"][:, j], raw["pred_P"][:, j]]
    for L, v in COLON.items():
        for name, a, p in zip(v, "mxy", ("pm", "px", "py")):
            cols += [name, "Detection Pval"]
            data += [raw["colon"][L][a], raw["colon"][L][p]]
    cols += ["colon_RKO_Mock_D3", "Detection Pval", ""]
    data += [raw["pred_B"][:, 0], raw["pred_P"][:, 0], np.full(len(raw["ids"]), "")]
    df = pd.DataFrame(dict(enumerate(data)))
    with gzip.open(d / F57, "wt", compresslevel=1) as fh:
        fh.write("\t".join(cols) + "\n")
        df.to_csv(fh, sep="\t", header=False, index=False)
    with gzip.open(d / MAN, "wt", compresslevel=1) as fh:
        fh.write("Illumina, Inc.\n[Heading]\nDescriptor File Name,sim\nAssay Format,Infinium 2\nDate Manufactured,sim\nLoci Count ,sim\n[Assay]\n")
        raw["man"].assign(Name=raw["man"].index).to_csv(fh)
    g = raw["g51"]
    t = pd.DataFrame({"ID_REF": g["ids"]})
    for i in range(7):
        t[f"SAMPLE {i + 1}"] = g["B"][:, i]
        t[f"p{i}"] = g["P"][:, i]
    with gzip.open(d / F51, "wt", compresslevel=1) as fh:
        fh.write("\t".join(["ID_REF"] + [x for i in range(7) for x in (f"SAMPLE {i + 1}", "Detection Pval")]) + "\n")
        t.to_csv(fh, sep="\t", header=False, index=False)
    (d / "cross.csv").write_text("TargetID,47,48,49,50\n" + "".join(f"{i},1,0,0,0\n" for i in sorted(raw["cross"])))
    (d / STAY_FILE).write_text("\n".join(sorted(raw["stay_saved"])) + "\n")


def independent_expect(raw, n):
    """The K2 and K4 expectations of a synthetic world, computed another way (pandas and Mann-Whitney)."""
    B = pd.DataFrame(raw["pred_B"]).mask(pd.DataFrame(raw["pred_P"]) > PMAX)
    nv = B.notna().sum(1)
    lo, hi = (B < LO).sum(1) / nv, (B > HI).sum(1) / nv
    S = pd.concat([lo, hi], axis=1).min(1)
    sw, pin, und = (nv >= MIN_VALID) & (S >= SW_MIN), (nv >= MIN_VALID) & (S == 0) & (hi == 1), nv < MIN_VALID
    k4 = {"switchable": int(sw[:n].sum()), "pinned": int(pin[:n].sum()), "undefined": int(und[:n].sum())}
    for L in COLON:
        c = pd.DataFrame(raw["colon"][L]).iloc[:n]
        el = (c.m >= 0.8) & (c.m - c.x >= 0.2 - 1e-12) & (c.pm <= PMAX) & (c.px <= PMAX)
        k4[L] = (int(el.sum()), int((el & sw[:n]).sum()), int((el & pin[:n]).sum()))
    g = raw["g51"]
    t = pd.DataFrame(g["B"], index=g["ids"])[(g["P"] <= PMAX).all(1)]
    t = t[t.index.isin(raw["man"].index[raw["man"]["Infinium_Design_Type"] == "I"])]
    t = t[(t[0] >= 0.8) & (t[1] <= t[0] - 0.3)]
    r = (t[6] - t[1]) / (t[0] - t[1])
    stay, back = set(t.index[((t[6] - t[4]) / 26 <= 0.001) & (r <= 0.5)]), set(t.index[r >= 0.9])
    c = pd.DataFrame(raw["colon"]["HCT116"], index=raw["ids"]).dropna()
    c = c[(c.pm <= PMAX) & (c.px <= PMAX) & (c.py <= PMAX) & (c.m >= 0.8) & (c.x <= c.m - 0.2)]
    R = (c.y - c.x) / (c.m - c.x)
    rs, rb = R[R.index.isin(stay)], R[R.index.isin(back)]
    return k4, {"auc": float(mannwhitneyu(rb, rs).statistic / (len(rb) * len(rs))), "nS": len(rs), "nB": len(rb)}, stay


def design_of(raw, floor=FLOOR):
    """The design of a synthetic world, as analyse() builds it (for the power studies of the self-test)."""
    pr, an = predictor(raw["pred_B"], raw["pred_P"]), annotation(raw)
    keep = an["cg"] & an["known"] & ~an["sex"] & ~an["snp"] & ~an["cross"] & pr["defined"]
    pr["sw"], pr["pin"] = pr["sw"] & keep, pr["pin"] & keep
    lines = [line_design(raw, pr, an, keep, L) for L in VERDICT_LINES]
    lines = [l for l in lines if l["sw"].sum() >= floor and l["pin"].sum() >= floor]
    return lines, np.where(keep, pr["S"], 0.0), make_strata(an, pr, keep)


def at_floor(rng, lines, n):
    """Each line cut down at random so that it has exactly n switchable eligible probes (the others in proportion)."""
    out = []
    for ln in lines:
        frac = n / ln["sw"].sum()
        pick = np.sort(np.concatenate([rng.choice(np.where(ln["sw"])[0], n, replace=False),
                                       np.where(~ln["sw"] & (rng.random(len(ln["sw"])) < frac))[0]]))
        out.append({"name": ln["name"], "idx": ln["idx"][pick], "A": ln["A"][pick], "sw": ln["sw"][pick], "pin": ln["pin"][pick]})
    return out


def quiet(fn, *a, **kw):
    """Runs fn without printing; returns its result and the lines it would have printed."""
    n0, q0 = len(OUT), QUIET[0]
    QUIET[0] = True
    try:
        r = fn(*a, **kw)
    finally:
        QUIET[0] = q0
    lines = OUT[n0:]
    del OUT[n0:]
    return r, lines


class _GivenGains:
    """Stands for Folds in the checks of the rule G1: the gains are given in advance, the observed ones first,
    then one set per shuffle."""

    def __init__(self, seq):
        self.seq = [np.array(g, float) for g in seq]

    def gains(self, s):
        g = self.seq.pop(0)
        return g, np.zeros(len(g))


def gate_rule_checks(check):
    """Each of the three conditions of G1 decides alone (added by the audit; the rule itself is unchanged)."""
    rng = np.random.default_rng(1)
    s, st = np.zeros(4), np.zeros(4, int)

    def verdict(obs, nulls, early=False):
        f = _GivenGains([obs] + [[v] * len(obs) for v in nulls])
        return gate(f, s, st, rng, len(nulls), early=early)["confirmed"], len(f.seq)

    low = [0.001] * 200
    check(verdict([0.03] * 6, low)[0], "rule G1: gain 0.03 in six lines, null loops near zero: CONFIRMED")
    check(verdict([BAR] * 6, low)[0] and not verdict([BAR - 0.0001] * 6, low)[0],
          f"rule G1: a median gain of exactly {BAR} passes the bar, {BAR - 0.0001:.4f} does not")
    check(not verdict([0.03] * 6, [0.001] * 189 + [0.05] * 11)[0] and verdict([0.03] * 6, [0.001] * 191 + [0.05] * 9)[0],
          "rule G1: a gain above the bar but not above the 95th percentile of the 200 null loops is not CONFIRMED "
          "(11 null loops above it: no ; 9: yes)")
    check(not verdict([0.03] * 6, [0.03] * 200)[0], "rule G1: a gain equal to the 95th percentile of the null loops is not CONFIRMED")
    check(not verdict([0.06, 0.06, 0.06, -0.001, -0.001, -0.001], low)[0] and verdict([0.06, 0.06, 0.06, 0.06, -0.001, -0.001], low)[0]
          and not verdict([0.06, 0.06, 0.06, -0.001, -0.001], low)[0] and verdict([0.06, 0.06, 0.06, -0.001], low)[0],
          "rule G1: a median gain above the bar with a positive gain in fewer than two thirds of the lines is not CONFIRMED "
          "(3 of 6: no ; 4 of 6: yes ; 3 of 5: no ; 3 of 4: yes)")
    check(verdict([0.03] * 6, [0.001] * 19, early=True) == (True, 0) and not verdict([0.03] * 6, [0.001] * 18 + [0.03], early=True)[0]
          and verdict([0.019] * 6, [0.001] * 19, early=True) == (False, 19)
          and not verdict([0.06, 0.06, 0.06, -0.001, -0.001, -0.001], [0.001] * 19, early=True)[0],
          "rule G1 in the power worlds: CONFIRMED only if the bar and the two-thirds rule hold and the gain is above every one of the 19 shuffles")


def selftest() -> int:
    t_start = time.process_time()
    rng = np.random.default_rng(2029)
    fails = []

    def check(c, text):
        print(f"[{'PASS' if c else 'FAIL'}] self-test: {text}", flush=True)
        if not c:
            fails.append(text)

    gate_rule_checks(check)

    print("E29 SELF-TEST — simulated data only; no real file is opened and no log is written.\n")
    P = 100000
    print("=" * 100 + f"\nWORLD 1 — planted effect ({D0:.3f} SD on two-state probes, class AUC 0.65), written to files and read back "
          f"by the real-run code ({P} probes).\nFavourable design: many probes are intermediate in every line, so the mean beta does not "
          f"tell the two-state probes apart.\n" + "=" * 100)
    w1 = world(rng, P, D0)
    k4, k2, stay_ind = independent_expect(w1, 20000)
    check(stay_ind == w1["stay_saved"] and len(stay_ind) > 100, f"STAY of the synthetic time course, computed two ways: {len(stay_ind)} probes, same set")
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp)
        write_files(w1, d)
        paths = {F57: d / F57, F51: d / F51, MAN: d / MAN, STAY_FILE: d / STAY_FILE, "cross-reactive list": d / "cross.csv"}
        sha = {k: sha256(p) for k, p in paths.items()}
        t0 = time.process_time()
        r1 = run(d, d / "cross.csv", d / STAY_FILE, sha, k4, k2, k4_n=20000)
        t_w1 = time.process_time() - t0
        bad = dict(sha)
        bad[F51] = "0" * 64
        rb, lb = quiet(run, d, d / "cross.csv", d / STAY_FILE, bad, k4, k2, k4_n=20000)
        raw_back = quiet(load_raw, d, d / "cross.csv", d / STAY_FILE)[0]
    print()
    check(r1 is not None and r1["ok"], "all safeguards pass on the synthetic files (K1, K5, K4, K2, K3, K6)")
    check(r1["verdicts"].get("G2") == "CONFIRMED" and r1["verdicts"].get("G1") == "CONFIRMED", "planted effect: G2 CONFIRMED and G1 CONFIRMED")
    check(all(abs(a - 0.65) < 0.05 for L, a in r1["direction"].items() if L != "CACO2"),
          "planted class AUC 0.65 recovered in every verdict line (within 0.05): "
          + ", ".join(f"{L} {a:.3f}" for L, a in r1["direction"].items() if L != "CACO2"))
    check(r1["evaluable"] == [L for L in VERDICT_LINES if L != "SKCO1"],
          f"the line built under the floor (SKCO1) is not evaluable; evaluable: {', '.join(r1['evaluable'])}")
    check(r1.get("r68", 0.5) > 0.55, f"day-68 read-out sees the planted direction (AUC {r1.get('r68', float('nan')):.3f})")
    check(np.array_equal(raw_back["ids"], w1["ids"]) and np.allclose(raw_back["pred_B"], w1["pred_B"], equal_nan=True)
          and all(np.allclose(raw_back["colon"][L][k], w1["colon"][L][k], equal_nan=True) for L in COLON for k in "mxy"),
          "the loader returns the values that were written (round trip)")
    check(rb is None and "E29: UNINFORMATIVE" in lb and not any(x.startswith(("G1 (", "G2 (")) for x in lb),
          "a wrong checksum gives '[FAIL] K1', 'E29: UNINFORMATIVE' and no verdict line")
    wrong = dict(k4, switchable=k4["switchable"] + 1)
    rq, lq = quiet(analyse, w1, wrong, k2, k4_n=20000, n_null=5, power_worlds=0)
    check(not rq["ok"] and "E29: UNINFORMATIVE" in lq and any(x.startswith("[FAIL] K4") for x in lq)
          and not any(x.startswith(("G1 (", "G2 (")) for x in lq) and "gate" not in rq,
          "a wrong K4 expectation gives '[FAIL] K4', 'E29: UNINFORMATIVE', no verdict line, and the outcome is not read")
    rq, lq = quiet(analyse, w1, k4, dict(k2, auc=k2["auc"] + 0.01), k4_n=20000, n_null=5, power_worlds=0)
    check(not rq["ok"] and any(x.startswith("[FAIL] K2") for x in lq) and "gate" not in rq, "a wrong K2 expectation gives '[FAIL] K2' and no verdict")
    rq, lq = quiet(analyse, w1, k4, k2, k4_n=20000, n_null=5, power_worlds=0, floor=10 ** 6)
    check(not rq["ok"] and any(x.startswith("[FAIL] K3") for x in lq) and "gate" not in rq, "too few evaluable lines gives '[FAIL] K3' and no verdict")
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp)
        with gzip.open(d / F57, "wt") as fh:
            fh.write("\t" + "\t".join(PRED[:-1]) + "\n")
        hdr_bad, lq = quiet(load_raw, d, "x", "y")
    check(hdr_bad is None and any(x.startswith("[FAIL] K5") for x in lq), "a missing registered column gives '[FAIL] K5'")

    print("\n" + "=" * 100 + "\nWORLD 2 — no effect of the class (same design, other seed)\n" + "=" * 100)
    w2 = world(rng, P, 0.0)
    k4, k2, _ = independent_expect(w2, 20000)
    r2 = analyse(w2, k4, k2, k4_n=20000, power_worlds=0)
    print()
    check(r2["ok"] and r2["verdicts"].get("G1") == "REFUTED", "null world: G1 REFUTED")
    check(abs(r2["gate"]["median"]) < 0.005, f"null world: median gain {r2['gate']['median']:+.4f}, near zero")
    check(r1.get("r68", 0) - r2.get("r68", 1) > 0.3, f"day-68 read-out: {r2.get('r68', float('nan')):.3f} in the null world against "
          f"{r1.get('r68', float('nan')):.3f} in the planted world (not 0.5 in the null world: the pinned class holds the STAY and BACK "
          "probes of the synthetic time course)")
    print("  note: with no effect of the class, the class read-out is not 0.5 (" + ", ".join(f"{L} {a:.3f}" for L, a in r2["direction"].items())
          + "):\n  the classes differ by annotation (island, shore), which has its own planted effect. The read-out is not a verdict.")
    lines2, s2, st2 = design_of(w2)
    f2 = Folds(lines2)
    p0, _ = power(f2, lines2, s2, st2, 0.0, rng)
    check(p0 <= 0.05, f"20 further null worlds on this design: G1 CONFIRMED in {round(20 * p0)} of 20 (the null world is not flagged)")

    print("\n" + "=" * 100 + "\nWORLD 3 — the two-state probes are exactly the CpG-shore probes and the effect belongs to the shores\n" + "=" * 100)
    w3 = world(rng, P, 0.8, mode="coincide")
    k4, k2, _ = independent_expect(w3, 20000)
    r3 = analyse(w3, k4, k2, k4_n=20000, n_null=40, power_worlds=0)
    print()
    check(r3["ok"] and r3["verdicts"].get("G1") == "REFUTED", "class identical to an annotation class: G1 REFUTED (annotation already says it)")
    check(max(r3["direction"][L] for L in r3["evaluable"]) > 0.65,
          "…although the class read-out alone is strong there (largest class AUC "
          f"{max(r3['direction'][L] for L in r3['evaluable']):.3f}): the read-out is not the verdict")
    lines3, s3, st3 = design_of(w3)
    p3, _ = power(Folds(lines3), lines3, s3, st3, D0, rng, worlds=10)
    check(p3 < POWER_MIN, f"on such a design the power safeguard K6 would stop the test before any outcome is read (power {p3:.2f})")

    print("\n" + "=" * 100 + "\nWORLD 4 — the effect follows the mean beta (every probe of intermediate mean, two-state or not)\n" + "=" * 100)
    w4 = world(rng, P, 0.8, mode="mean")
    k4, k2, _ = independent_expect(w4, 20000)
    r4 = analyse(w4, k4, k2, k4_n=20000, n_null=40, power_worlds=0)
    print()
    check(r4["ok"] and r4["verdicts"].get("G1") == "REFUTED", "effect of the mean beta, not of the two states: G1 REFUTED")

    print("\n" + "=" * 100 + "\nWORLD 5 — switchability is tissue identity (high in one tissue, low in the other), with a planted effect\n" + "=" * 100)
    w5 = world(rng, P, D0, mode="tissue")
    k4, k2, _ = independent_expect(w5, 20000)
    r5 = analyse(w5, k4, k2, k4_n=20000, n_null=5, power_worlds=0)
    print()
    check(r5["verdicts"].get("G2") == "REFUTED" and r5["verdicts"].get("G1") == "UNINFORMATIVE" and "gate" not in r5,
          "tissue marker: G2 REFUTED, G1 UNINFORMATIVE, outcome not read")
    print(f"  note: the rule of the draft (Spearman of S(breast) and S(ovarian) over all probes >= 0.5) gives {r5['g2_rho']:+.3f} here and "
          f"{r1['g2_rho']:+.3f} in world 1;\n  the registered rule (share of switchable probes with both states inside each tissue) gives "
          f"{100 * r5['g2_share']:.1f} % here and {100 * r1['g2_share']:.1f} % in world 1.")
    check(r1["g2_share"] > 0.8 and r5["g2_share"] < 0.1, "the registered G2 statistic separates world 1 from world 5")

    print("\n" + "=" * 100 + "\nPOWER — the evaluability floor and the smallest effect the gate can see\n" + "=" * 100)
    print("  favourable design (as world 1):")
    big = world(rng, 90000, 0.0, elig={L: 0.6 for L in COLON})
    linesB, sB, stB = design_of(big)
    share_sw = np.mean([l["sw"].mean() for l in linesB])
    print(f"  {len(linesB)} lines ; switchable share of the eligible probes {100 * share_sw:.1f} % "
          f"(on the real first 100,000 probes, after exclusions: 9 to 14 % by line)")
    grid = [1 / 3, 0.45, D0, 0.70]
    table = {}
    for n in (1000, 2000):
        ln = at_floor(rng, linesB, n)
        f = Folds(ln)
        for dd in (grid if n == 2000 else [1 / 3, D0]):
            nw = 40 if dd == D0 else 20
            table[(n, dd)] = power(f, ln, sB, stB, dd, rng, worlds=nw)
            print(f"  each line cut to {n} switchable eligible probes ({int(np.mean([len(l['idx']) for l in ln]))} eligible) ; planted {dd:.3f} SD "
                  f"(class AUC {norm.cdf(dd / np.sqrt(2)):.3f}) : power {table[(n, dd)][0]:.2f} over {nw} worlds ; "
                  f"median gain {table[(n, dd)][1]:+.4f}", flush=True)
    okd = [dd for dd in grid if table[(2000, dd)][0] >= POWER_MIN]
    print("  floor 2000: smallest planted effect of the grid seen with power >= 0.8: " + (f"{min(okd):.3f} SD" if okd else "none"))
    check(table[(FLOOR, D0)][0] >= POWER_MIN, f"at the registered floor of {FLOOR} probes the registered effect ({D0:.3f} SD) is seen with power "
          f"{table[(FLOOR, D0)][0]:.2f} (needs >= 0.8) ; at the draft's floor of 1,000 the power is {table[(1000, D0)][0]:.2f}")
    check(abs(table[(1000, D0)][1] - table[(2000, D0)][1]) < 0.004 and abs(table[(1000, 1 / 3)][1] - table[(2000, 1 / 3)][1]) < 0.004,
          "the floor changes the noise, not the median gain: what the gate can see is set by the bar and by the share of the class")
    print(f"  the draft's rule ('raise the floor if the smallest effect seen is above a third of the spread') cannot be met by any floor:\n"
          f"  at 1/3 SD the median gain is {table[(1000, 1 / 3)][1]:+.4f} with 1,000 probes and {table[(2000, 1 / 3)][1]:+.4f} with 2,000, "
          f"for a bar of {BAR}.")
    check(r1["power"] >= POWER_MIN, f"K6 on the design of world 1: power {r1['power']:.2f}")

    print("\n" + "=" * 100 + f"\nWORLD 6 — the same planted effect ({D0:.3f} SD) on a design built like the real array: few probes are "
          "intermediate in every line,\nso the mean beta across lines nearly tells the class (seen on the real first 100,000 probes, "
          "predictor only: AUC 0.90 to 0.96)\n" + "=" * 100)
    w6 = world(rng, 80000, D0, layout="collinear")
    k4, k2, _ = independent_expect(w6, 20000)
    r6 = analyse(w6, k4, k2, k4_n=20000)
    print()
    check(not r6["ok"] and r6.get("power", 1) < POWER_MIN and "gate" not in r6 and not r6["verdicts"],
          "design like the real array: K6 fails, 'E29: UNINFORMATIVE', no verdict, outcome not read")
    check(all(a > 0.9 for a, _ in r6["collinear"].values()), "in world 6 the mean beta tells the class (AUC above 0.9 in every line)")
    lines6, s6, st6 = design_of(w6)
    f6 = Folds(lines6)
    g6 = {}
    for dd in (D0, 0.8, 1.2):
        g6[dd] = power(f6, lines6, s6, st6, dd, rng, worlds=10)
        print(f"  world 6 design, planted {dd:.3f} SD (class AUC {norm.cdf(dd / np.sqrt(2)):.3f}) : power {g6[dd][0]:.2f} ; median gain {g6[dd][1]:+.4f} "
              f"for a bar of {BAR}", flush=True)
    check(g6[1.2][0] < POWER_MIN, "on a design like the real array no class effect up to 1.2 SD reaches the bar: "
          "there a REFUTED would say nothing, which is why K6 comes before the verdict")

    cpu = time.process_time() - t_start
    print(f"\n  CPU time of the self-test {cpu / 60:.1f} min ; world 1 through the real-run code {t_w1:.0f} s for {P} probes")
    print("\nSELF-TEST " + ("PASSED" if not fails else f"FAILED ({len(fails)}): " + " | ".join(fails)))
    return 0 if not fails else 1


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    t0 = time.time()
    res = None
    try:
        res = run(Path(sys.argv[1]), Path(sys.argv[2]), HERE.parent / "results" / STAY_FILE, SHA, K4_EXPECT, K2_EXPECT)
        say(f"\nrun time {(time.time() - t0) / 60:.0f} min ; one core")
    finally:
        # the log is written even if the run stops on an error, so that what was printed is kept
        (HERE.parent / "results" / LOG).write_text("\n".join(OUT) + "\n")
    return 0 if res is not None and res["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
