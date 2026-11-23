#!/usr/bin/env python3
"""E46 - two-sample Mendelian randomisation: does a genetically higher lymphocyte count lower the risk of cancers under
strong immune control (melanoma, lymphoma) MORE than the risk of cancers under weak immune control (lung, colorectal,
breast, prostate)?  Primary contrast D = theta_strong - theta_weak (difference of two pooled IVW estimates, log odds ratio
per SD of lymphocyte count).  Single-site estimates are read-outs.

Pre-registration: protocol/PREREG-E46-mr-lymphocytes-cancer.md

Only free, CC0 GWAS Catalog summary statistics.  Nothing is downloaded by this script (no network at run time).
Written by a language model; not reviewed by a human.  No clinical claim: lifelong genetic differences in a normal range.

Audit 2026-11-23 (PREREG section 9): header pre-check before the one-run log, K2 technical floor of 10 harmonised instruments, 2,000
simulated worlds per power gate, Holm decision printed, lenient number parsing, self-test extended and made to FAIL (not stop) on an exception.
The pre-audit script is kept as mr_lymphocytes_cancer_before_audit.py.

Usage:  python3 -P sim/mr_lymphocytes_cancer.py --selftest
        python3 -P sim/mr_lymphocytes_cancer.py DATA_DIR        (one run; DATA_DIR holds the registered files by name)
"""
from __future__ import annotations

import os
import re
import sys
import warnings
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
warnings.filterwarnings("ignore")

import numpy as np  # noqa: E402
from scipy.stats import chi2, norm  # noqa: E402

HERE = Path(__file__).resolve().parent
LOG = "mr_lymphocytes_cancer_log.txt"
HEAD = "E46 - lymphocyte count and cancer, two-sample MR, immune-controlled versus weakly immune-controlled cancers (written by a language model; not reviewed by a human; no clinical claim)"
OUT: list[str] = []
SEED = 46046

# ------------------------------------------------------------------ registered constants (the pre-registration, section 2-4)
ALPHA = 0.05
Z_INS = 5.4517                  # two-sided p < 5e-8
WINDOW = 1_000_000              # distance pruning (no LD panel is CC0-downloadable here)
MAF_MIN = 0.01
MHC = (6, 25_000_000, 34_000_000)   # GRCh37
PAL_BAND = 0.08                 # palindromic SNP: dropped if either allele frequency is within 0.5 +- 0.08
GATE = 0.80
THETA_S = float(np.log(0.84))   # planted contrast: OR 0.84 per SD (external anchor, doi 10.1002/ijc.34691)
D_FULL = THETA_S
D_HALF = THETA_S / 2
THETA_SMK = float(np.log(2.0))  # smallest effect worth knowing, smoking (log-odds of ever smoking) -> lung
THETA_CLL = float(np.log(1.25))  # smallest effect worth knowing, CLL sanity (per SD)
TAU_GATE = 0.5                  # pleiotropy SD in the run's power gate = 0.5 x median per-SNP outcome SE (the preflight's declared assumption)
HAEM_WINDOW = 500_000           # read-out: lymphocyte instruments within 500 kb of a genome-wide significant CLL SNP are removed
N_GATE = 2000                   # simulated worlds per power gate (audit: 200 gave a Monte-Carlo SD of 0.026 on a power of 0.84 against a floor of 0.80)
MIN_K_EST = 10                  # technical floor: harmonised instruments needed for an estimate used by a gate (weighted median and Egger are defined from 10)
N_BOOT = 500
SE_RATIO = (0.70, 1.40)         # realised median SE / SE expected from the sample sizes
COVERAGE_MIN = 0.80
P_NC = 0.01                     # negative-control gates: p >= 0.01 (two-sided)

EXPOSURES = {"lym": "GCST90468082.tsv.gz", "plt": "GCST90468095.tsv.gz", "rbc": "GCST90468098.tsv.gz", "smk": "GCST90691649.tsv.gz"}
# exposure SE scale: quantitative traits in SD units (SE ~ 1/sqrt(2 f (1-f) N)), smoking a case-control log odds ratio
EXP_N = {"lym": ("q", 394642, 0), "plt": ("q", 394642, 0), "rbc": ("q", 394642, 0), "smk": ("cc", 253507, 165353)}
EXP_BYTES = {"lym": 389472560, "plt": 389742119, "rbc": 389649260, "smk": 535700633}
# line: (file, cases, controls, role)   sizes are the totals of the Catalog study page (all ancestries in the file)
OUTCOMES = {
    "mel":   ("GCST90041914_buildGRCh37.tsv.gz", 3564, 452712, "strong"),
    "lymph": ("GCST90018878_buildGRCh37.tsv.gz", 3546 + 335, 487257 + 177342, "strong"),
    "lung":  ("GCST004748_buildGRCh37.tsv", 29266, 56450, "weak"),
    "crc":   ("GCST90018808_buildGRCh37.tsv.gz", 6581 + 8305, 463421 + 159386, "weak"),
    "brc":   ("GCST90018799_buildGRCh37.tsv.gz", 17389 + 6325, 240341 + 73225, "weak"),
    "pro":   ("GCST90018905_buildGRCh37.tsv.gz", 11599 + 5672, 199628 + 84660, "weak"),
    "cll":   ("GCST90624738.tsv", 4442, 1104335, "sanity"),
    "dlbcl": ("GCST90624739.tsv", 2280, 656255, "readout_strong"),
    "fl":    ("GCST90624741.tsv", 1727, 656255, "readout_strong"),
}
OUT_BYTES = {"mel": 451873276, "lymph": 538762680, "lung": 733791985, "crc": 531066777, "brc": 526197742, "pro": 527372041,
             "cll": 413462560, "dlbcl": 429661935, "fl": 429838218}
STRONG = ["mel", "lymph"]
WEAK = ["lung", "crc", "brc", "pro"]
PLACEBO_REF = ["crc", "brc", "pro"]
READ_STRONG = ["dlbcl", "fl"]
PRIMARY_LINES = STRONG + WEAK
MIN_INS = {"lym": 300, "plt": 100, "rbc": 100, "smk": 20}
CFG_DEFAULT = dict(exp_bytes=EXP_BYTES, out_bytes=OUT_BYTES, min_ins=MIN_INS, n_gate=N_GATE, n_boot=N_BOOT, window=WINDOW,
                   min_r2_lym=0.05, bytes_tol=0.0)


def say(s=""):
    print(s, flush=True)
    OUT.append(s)


def clean(msg):
    """an error message without any directory: paths are cut to their last part"""
    return re.sub(r"(/[^\s/:'\"]+)+/([^\s/:'\"]+)", r"\2", str(msg))


# ------------------------------------------------------------------ estimators
def line_se(f, nc, nk):
    """expected SE of a per-allele log odds ratio from sample sizes only"""
    return 1.0 / np.sqrt(2 * f * (1 - f) * nc * nk / (nc + nk))


def ivw(bx, by, sy):
    """IVW, first-order weights, multiplicative random effects (SE scaled by sqrt(max(1, Q/(k-1)))). returns theta, se, Q, k"""
    w = 1.0 / sy ** 2
    sxx = float((w * bx ** 2).sum())
    th = float((w * bx * by).sum() / sxx)
    k = len(bx)
    q = float((w * (by - th * bx) ** 2).sum())
    phi = max(1.0, q / (k - 1)) if k > 1 else 1.0
    return th, float(np.sqrt(phi / sxx)), q, k


def wmedian_point(b, w):
    o = np.argsort(b)
    b, w = b[o], w[o] / w.sum()
    cum = np.cumsum(w) - 0.5 * w
    below = np.where(cum < 0.5)[0]
    if len(below) == 0:
        return float(b[0])
    i = below.max()
    if i + 1 >= len(b):
        return float(b[-1])
    return float(b[i] + (b[i + 1] - b[i]) * (0.5 - cum[i]) / (cum[i + 1] - cum[i]))


def wmedian(bx, sx, by, sy, rng, n_boot=N_BOOT):
    """weighted median (Bowden 2016), parametric bootstrap SE"""
    def est(bx_, by_):
        r = by_ / bx_
        w = 1.0 / (sy ** 2 / bx_ ** 2)
        return wmedian_point(r, w)
    th = est(bx, by)
    bs = [est(rng.normal(bx, sx), rng.normal(by, sy)) for _ in range(n_boot)]
    return th, float(np.std(bs, ddof=1))


def egger(bx, by, sy):
    """MR-Egger (orientation by sign of bx), multiplicative random effects. returns slope, se, intercept, se_int"""
    s = np.sign(bx)
    x, y = np.abs(bx), by * s
    w = 1.0 / sy ** 2
    X = np.column_stack([np.ones_like(x), x])
    XtW = X.T * w
    cov = np.linalg.inv(XtW @ X)
    beta = cov @ (XtW @ y)
    res = y - X @ beta
    k = len(x)
    s2 = max(1.0, float((w * res ** 2).sum() / (k - 2)))
    se = np.sqrt(np.diag(cov) * s2)
    return float(beta[1]), float(se[1]), float(beta[0]), float(se[0])


def loo(bx, by, sy):
    """leave-one-instrument-out IVW: (max |shift|, min, max, sign stable)"""
    th, *_ = ivw(bx, by, sy)
    w = 1.0 / sy ** 2
    sxx, sxy = (w * bx ** 2).sum(), (w * bx * by).sum()
    t = (sxy - w * bx * by) / (sxx - w * bx ** 2)
    return float(np.abs(t - th).max()), float(t.min()), float(t.max()), bool(np.all(np.sign(t) == np.sign(th)))


def pool(est, names):
    """fixed-effect inverse-variance pooling of line estimates {name: (theta, se)} (lines treated as independent: declared)"""
    th = np.array([est[n][0] for n in names])
    w = 1.0 / np.array([est[n][1] for n in names]) ** 2
    return float((th * w).sum() / w.sum()), float(np.sqrt(1.0 / w.sum()))


def contrast(est, strong, weak):
    a, sa = pool(est, strong)
    b, sb = pool(est, weak)
    d, sd = a - b, float(np.sqrt(sa ** 2 + sb ** 2))
    return d, sd


def p_neg(d, sd):
    """one-sided p for the predicted sign (D < 0)"""
    return float(norm.cdf(d / sd))


def holm(pvals, alpha=ALPHA):
    """Holm step-down. returns (adjusted p list, reject list)"""
    m = len(pvals)
    order = np.argsort(pvals)
    adj = np.empty(m)
    run = 0.0
    for rank, i in enumerate(order):
        run = max(run, (m - rank) * pvals[i])
        adj[i] = min(1.0, run)
    return [float(a) for a in adj], [bool(a < alpha) for a in adj]


# ------------------------------------------------------------------ instruments and harmonisation
def select_instruments(hits, window=WINDOW):
    """hits: dict of arrays chr,pos,ea,oa,beta,se,eaf (already |z| >= Z_INS or not: filtered here). Greedy distance pruning by |z|."""
    chr_, pos = np.asarray(hits["chr"]), np.asarray(hits["pos"])
    ea, oa = np.asarray(hits["ea"]), np.asarray(hits["oa"])
    b, s, f = (np.asarray(hits[k], float) for k in ("beta", "se", "eaf"))
    z = b / s
    ok = (np.abs(z) >= Z_INS) & (f >= MAF_MIN) & (f <= 1 - MAF_MIN)
    ok &= np.array([len(x) == 1 and len(y) == 1 and x in "ACGT" and y in "ACGT" for x, y in zip(ea, oa)])
    ok &= (chr_ >= 1) & (chr_ <= 22)
    ok &= ~((chr_ == MHC[0]) & (pos >= MHC[1]) & (pos <= MHC[2]))
    idx = np.where(ok)[0]
    idx = idx[np.argsort(-np.abs(z[idx]), kind="stable")]
    taken: dict[int, list[int]] = {}
    keep = []
    for i in idx:
        lst = taken.setdefault(int(chr_[i]), [])
        if any(abs(int(pos[i]) - q) <= window for q in lst):
            continue
        lst.append(int(pos[i]))
        keep.append(i)
    keep = np.array(sorted(keep, key=lambda i: (chr_[i], pos[i])), dtype=int)
    return {k: np.asarray(v)[keep] for k, v in hits.items()}


COMP = {"A": "T", "T": "A", "C": "G", "G": "C"}
PAL = {frozenset("AT"), frozenset("CG")}


def harmonise(ins, out):
    """ins: dict chr,pos,ea,oa,beta,se,eaf ; out: dict chr,pos,ea,oa,beta,se,eaf (rows of the outcome file at instrument positions).
    returns (index into ins, by aligned to the instrument effect allele, sy, counts)"""
    cnt = dict(missing=0, mismatch=0, palindromic_dropped=0, palindromic_flipped=0, strand_flipped=0, swapped=0, kept=0)
    okey: dict = {}
    for j in range(len(out["pos"])):
        okey.setdefault((int(out["chr"][j]), int(out["pos"][j])), []).append(j)
    idx, by_, sy_ = [], [], []
    for i in range(len(ins["pos"])):
        rows = okey.get((int(ins["chr"][i]), int(ins["pos"][i])))
        if not rows:
            cnt["missing"] += 1
            continue
        ia, io, fi = ins["ea"][i], ins["oa"][i], float(ins["eaf"][i])
        pal = frozenset((ia, io)) in PAL
        done = False
        for j in rows:
            oa_, oo, bo, so, fo = out["ea"][j], out["oa"][j], float(out["beta"][j]), float(out["se"][j]), float(out["eaf"][j])
            if not (np.isfinite(bo) and np.isfinite(so) and so > 0):
                continue
            sign, how = None, None
            if (oa_, oo) == (ia, io):
                sign, how = 1, "same"
            elif (oa_, oo) == (io, ia):
                sign, how = -1, "swapped"
            elif not pal and (COMP.get(oa_), COMP.get(oo)) == (ia, io):
                sign, how = 1, "strand"
            elif not pal and (COMP.get(oa_), COMP.get(oo)) == (io, ia):
                sign, how = -1, "strand"
            if sign is None:
                continue
            if pal:
                fo_al = fo if sign == 1 else 1 - fo
                if abs(fi - 0.5) < PAL_BAND or not np.isfinite(fo) or abs(fo_al - 0.5) < PAL_BAND:
                    cnt["palindromic_dropped"] += 1
                    done = True
                    break
                if (fi - 0.5) * (fo_al - 0.5) < 0:      # frequencies on opposite sides: the outcome strand is the other one
                    sign = -sign
                    cnt["palindromic_flipped"] += 1
            if how == "swapped":
                cnt["swapped"] += 1
            if how == "strand":
                cnt["strand_flipped"] += 1
            idx.append(i)
            by_.append(sign * bo)
            sy_.append(so)
            cnt["kept"] += 1
            done = True
            break
        if not done:
            cnt["mismatch"] += 1
    return np.array(idx, dtype=int), np.array(by_), np.array(sy_), cnt


# ------------------------------------------------------------------ reading files (made-up tables in the self-test, real files in the run)
COLS = ["chromosome", "base_pair_location", "effect_allele", "other_allele", "beta", "standard_error", "effect_allele_frequency"]
# accepted column names (GWAS-SSF names first; the author names of the UKB fastGWA-GLMM melanoma file: CHR POS A1 A2 AF1 BETA SE, A1 = effect allele)
ALIASES = {"chromosome": ("chromosome", "CHR", "chr", "#CHROM"), "base_pair_location": ("base_pair_location", "POS", "BP"),
           "effect_allele": ("effect_allele", "A1"), "other_allele": ("other_allele", "A2"), "beta": ("beta", "BETA"),
           "standard_error": ("standard_error", "SE"), "effect_allele_frequency": ("effect_allele_frequency", "AF1")}


def colmap(header):
    """header (list of names) -> (canonical name -> actual name, list of missing canonical names)"""
    m, missing = {}, []
    for canon, names in ALIASES.items():
        hit = [n for n in names if n in header]
        if hit:
            m[canon] = hit[0]
        else:
            missing.append(canon)
    return m, missing


def _chrom(s):
    return s.astype(str).str.replace("chr", "", regex=False)


def _chunks(path, size=2_000_000):
    """chunks of the registered columns under their canonical names; numbers parsed leniently; rows without a position dropped"""
    import pandas as pd
    m, missing = colmap(list(pd.read_csv(path, sep="\t", nrows=0).columns))
    if missing:
        raise ValueError(f"missing columns {missing}")
    for ch in pd.read_csv(path, sep="\t", usecols=list(m.values()), chunksize=size, dtype={m["chromosome"]: str}):
        ch = ch.rename(columns={v: k for k, v in m.items()})
        for c in ("base_pair_location", "beta", "standard_error", "effect_allele_frequency"):
            ch[c] = pd.to_numeric(ch[c], errors="coerce")
        yield ch[ch["base_pair_location"].notna()]


def header_problems(data_dir, cfg):
    """P0-safe pre-check (file HEADERS only): for every registered file present with its registered size and a readable header,
    the names of missing columns. A problem here stops the command (exit 2) before the one-run log is created."""
    import pandas as pd
    d, out = Path(data_dir), []
    for tag, fn in list(EXPOSURES.items()) + [(k, v[0]) for k, v in OUTCOMES.items()]:
        p = d / fn
        want = cfg["exp_bytes"].get(tag) if tag in EXPOSURES else cfg["out_bytes"].get(tag)
        if not p.is_file() or want is None or p.stat().st_size != want:
            continue
        try:
            head = list(pd.read_csv(p, sep="\t", nrows=0).columns)
        except Exception:
            continue
        miss = colmap(head)[1]
        if miss:
            out.append(f"{fn}: missing columns {miss}")
    return out


def read_hits(path):
    """exposure file -> (hits dict of rows with |z| >= Z_INS, number of rows). Only the exposure is read here."""
    import pandas as pd
    parts, n = [], 0
    for ch in _chunks(path):
        n += len(ch)
        z = ch["beta"] / ch["standard_error"]
        parts.append(ch[z.abs() >= Z_INS])
    d = pd.concat(parts)
    d = d[_chrom(d["chromosome"]).isin([str(i) for i in range(1, 23)])]
    return dict(chr=_chrom(d["chromosome"]).astype(int).to_numpy(), pos=d["base_pair_location"].astype("int64").to_numpy(),
                ea=d["effect_allele"].astype(str).to_numpy(), oa=d["other_allele"].astype(str).to_numpy(),
                beta=d["beta"].astype(float).to_numpy(), se=d["standard_error"].astype(float).to_numpy(),
                eaf=d["effect_allele_frequency"].astype(float).to_numpy()), n


def read_rows_at(path, keys):
    """outcome file -> rows at the instrument positions only (keys: set of 'chr:pos')"""
    import pandas as pd
    parts = []
    for ch in _chunks(path):
        k = _chrom(ch["chromosome"]) + ":" + ch["base_pair_location"].astype("int64").astype(str)
        parts.append(ch[k.isin(keys)])
    d = pd.concat(parts)
    d = d[_chrom(d["chromosome"]).isin([str(i) for i in range(1, 23)])]
    return dict(chr=_chrom(d["chromosome"]).astype(int).to_numpy(), pos=d["base_pair_location"].astype("int64").to_numpy(),
                ea=d["effect_allele"].astype(str).to_numpy(), oa=d["other_allele"].astype(str).to_numpy(),
                beta=d["beta"].to_numpy(float), se=d["standard_error"].to_numpy(float), eaf=d["effect_allele_frequency"].to_numpy(float))


def load_real(data_dir, cfg):
    """returns the analysis data dict, and the list of K1 file checks (name, ok, text)"""
    d = Path(data_dir)
    checks = []
    for tag, fn in list(EXPOSURES.items()) + [(k, v[0]) for k, v in OUTCOMES.items()]:
        p = d / fn
        want = cfg["exp_bytes"].get(tag) if tag in EXPOSURES else cfg["out_bytes"].get(tag)
        have = p.stat().st_size if p.is_file() else None
        checks.append((tag, have is not None and want is not None and abs(have - want) <= cfg["bytes_tol"] * want, f"{fn}: {have} bytes, registered {want}"))
    if not all(c[1] for c in checks):
        return None, checks
    ins, nrows = {}, {}
    for tag, fn in EXPOSURES.items():
        hits, nrows[tag] = read_hits(d / fn)
        ins[tag] = select_instruments(hits, cfg["window"])
    keys = set()
    for tag in ins:
        keys |= {f"{c}:{p}" for c, p in zip(ins[tag]["chr"], ins[tag]["pos"])}
    outs, cov, sers = {}, {}, {}
    for line, (fn, nc, nk, role) in OUTCOMES.items():
        rows = read_rows_at(d / fn, keys)
        outs[line], cov[line], sers[line] = {}, {}, {}
        for tag in ins:
            ii, by, sy, cnt = harmonise(ins[tag], rows)
            outs[line][tag] = dict(idx=ii, by=by, sy=sy)
            cov[line][tag] = (len(ii), len(ins[tag]["pos"]), cnt)
    cll_hits, _ = read_hits(d / OUTCOMES["cll"][0])           # genome-wide significant CLL SNPs: used ONLY for the registered haematopoietic-locus read-out
    mask = haem_mask(ins["lym"]["chr"], ins["lym"]["pos"], cll_hits["chr"], cll_hits["pos"])
    return dict(ins=ins, outs=outs, cov=cov, nrows=nrows, haem_mask={"lym": mask}), checks


# ------------------------------------------------------------------ simulation used by the power gates (sizes only; no outcome beta)
def sim_line(f, g, nc, nk, theta, tau_factor, rng):
    se = line_se(f, nc, nk)
    tau = tau_factor * float(np.median(se))
    return theta * g + rng.normal(0, tau, len(g)) + rng.normal(0, se), se


def realised_power(sd):
    """power to see the anchored contrast D_FULL at one-sided 0.025 given a realised SE of D"""
    return float(norm.cdf(abs(D_FULL) / sd - 1.96))


def primary_verdict(reject, dw, de, pw_real, full_excl):
    """the registered verdict rule for D_all. reject: Holm-significant IVW contrast in the predicted direction; dw, de: weighted-median and
    Egger contrasts; pw_real: realised power at the anchored contrast; full_excl: the anchored contrast is excluded at one-sided 95 %"""
    if reject and dw < 0 and de < 0:
        return "CONFIRMED"
    if reject:
        return "NOT CONFIRMED (IVW significant, but the weighted-median or Egger contrast has the other sign)"
    if not gate_pass(pw_real):
        return "UNINFORMATIVE (no contrast seen, and the realised power at the anchored contrast is under the gate: the pleiotropy-widened SE is too large)"
    if full_excl:
        return "REFUTED (a contrast as large as the external anchor, OR ratio 0.84, is excluded at one-sided 95 %)"
    return "NOT CONFIRMED (the anchored contrast is not excluded)"


def gate_pass(p):
    return p >= GATE


POWER_KEYS = ("all", "lung", "smk", "cll")


def power_ok(pw):
    """every one of the four simulated powers reaches the gate"""
    return all(gate_pass(pw[k]) for k in POWER_KEYS)


def ka1_pass(th, se, wm):
    """KA1: IVW log OR positive, one-sided p < ALPHA, weighted median also positive"""
    return bool(th > 0 and p_neg(-th, se) < ALPHA and wm > 0)


def ka2_pass(th, se):
    """KA2: OR above 1, one-sided p < ALPHA"""
    return bool(th > 0 and p_neg(-th, se) < ALPHA)


def nc_pass(d, sd):
    """KA3 / KA4: two-sided p of the contrast must be >= P_NC. returns (pass, p)"""
    p2 = float(2 * norm.sf(abs(d / sd)))
    return bool(p2 >= P_NC), p2


def excluded(d, sd):
    """the anchored contrast (full, half) is excluded at one-sided 95 %"""
    return bool((d - 1.645 * sd) > D_FULL), bool((d - 1.645 * sd) > D_HALF)


def haem_mask(ins_chr, ins_pos, cll_chr, cll_pos, window=HAEM_WINDOW):
    """lymphocyte instruments within `window` bp (inclusive) of a genome-wide significant CLL SNP on the same chromosome"""
    cll_chr, cll_pos = np.asarray(cll_chr), np.asarray(cll_pos)
    mask = np.zeros(len(ins_pos), bool)
    for i, (c, q) in enumerate(zip(ins_chr, ins_pos)):
        mask[i] = bool(np.any((cll_chr == c) & (np.abs(cll_pos - q) <= window)))
    return mask


def power_gates(data, cfg, rng, sizes=OUTCOMES):
    """simulated power of the confirmatory contrasts and of the known-answer lines, from the realised instruments and the SAMPLE SIZES.
    returns dict of powers"""
    B = cfg["n_gate"]
    ins = data["ins"]
    sub = {}
    for line in PRIMARY_LINES:
        o = data["outs"][line]["lym"]
        sub[line] = o["idx"]
    f0, g0 = ins["lym"]["eaf"], ins["lym"]["beta"]
    hit = dict(all=0, lung=0, smk=0, cll=0)
    n = dict(all=0, lung=0, smk=0, cll=0)
    for _ in range(B):
        est = {}
        for line in PRIMARY_LINES:
            ii = sub[line]
            nc, nk = sizes[line][1], sizes[line][2]
            by, se = sim_line(f0[ii], g0[ii], nc, nk, THETA_S if line in STRONG else 0.0, TAU_GATE, rng)
            th, s, _, _ = ivw(g0[ii], by, se)
            est[line] = (th, s)
        d, sd = contrast(est, STRONG, WEAK)
        hit["all"] += p_neg(d, sd) < ALPHA / 2
        d2, sd2 = contrast(est, STRONG, ["lung"])
        hit["lung"] += p_neg(d2, sd2) < ALPHA / 2
        n["all"] += 1
        n["lung"] += 1
    for key, exp_, line, theta in (("smk", "smk", "lung", THETA_SMK), ("cll", "lym", "cll", THETA_CLL)):
        ii = data["outs"][line][exp_]["idx"]
        f, g = ins[exp_]["eaf"][ii], ins[exp_]["beta"][ii]
        nc, nk = sizes[line][1], sizes[line][2]
        for _ in range(B):
            by, se = sim_line(f, g, nc, nk, theta, TAU_GATE, rng)
            th, s, _, _ = ivw(g, by, se)
            hit[key] += (th / s) > norm.ppf(1 - ALPHA)
            n[key] += 1
    return {k: hit[k] / n[k] for k in hit}


# ------------------------------------------------------------------ the analysis (pure: takes the aligned data)
def line_estimates(data, exp_, lines, cfg, rng, with_robust=True):
    """per line: IVW (theta, se, Q, k), and optionally WM and Egger. returns dict line -> dict"""
    ins = data["ins"][exp_]
    res = {}
    for line in lines:
        o = data["outs"][line][exp_]
        ii = o["idx"]
        bx, sx = ins["beta"][ii], ins["se"][ii]
        th, se, q, k = ivw(bx, o["by"], o["sy"])
        r = dict(ivw=(th, se), q=q, k=k)
        if with_robust and k >= 10:
            r["wm"] = wmedian(bx, sx, o["by"], o["sy"], rng, cfg["n_boot"])
            r["egger"] = egger(bx, o["by"], o["sy"])[:2]
            r["egger_int"] = egger(bx, o["by"], o["sy"])[2:]
            r["loo"] = loo(bx, o["by"], o["sy"])
        res[line] = r
    return res


def restrict(data, tag, keep):
    """data with the instruments of exposure `tag` limited to those where keep (bool over that exposure's instruments) is True"""
    outs = {}
    for line, tt in data["outs"].items():
        outs[line] = {}
        for t, o in tt.items():
            if t == tag:
                m = keep[o["idx"]]
                outs[line][t] = dict(idx=o["idx"][m], by=o["by"][m], sy=o["sy"][m])
            else:
                outs[line][t] = o
    return {**data, "outs": outs}


def fmt_or(th, se):
    return f"OR {np.exp(th):.3f} [{np.exp(th - 1.96 * se):.3f}, {np.exp(th + 1.96 * se):.3f}]"


def analyse(data, cfg, rng, sizes=OUTCOMES, say_=say):
    """runs the registered order. returns a dict (verdict etc.)"""
    res = dict(stopped=None, verdict=None, order=[])
    say_("")
    # ---- K2 instruments and coverage (no outcome beta used)
    res["order"].append("K2")
    ins = data["ins"]
    k2 = True
    for tag in ("lym", "plt", "rbc", "smk"):
        n = len(ins[tag]["pos"])
        ok = n >= cfg["min_ins"][tag]
        k2 &= ok
        r2 = float((2 * ins[tag]["eaf"] * (1 - ins[tag]["eaf"]) * ins[tag]["beta"] ** 2).sum())
        say_(f"  K2 instruments {tag}: {n} (floor {cfg['min_ins'][tag]}) F mean {np.mean((ins[tag]['beta'] / ins[tag]['se']) ** 2):.1f} sum 2f(1-f)b^2 {r2:.4f} -> {'ok' if ok else 'FAILED'}")
        if tag == "lym" and r2 < cfg["min_r2_lym"]:
            k2 = False
            say_(f"  K2 lymphocyte R2 {r2:.4f} under the floor {cfg['min_r2_lym']} -> FAILED")
    for line in OUTCOMES:
        for tag in ("lym",):
            kept, tot, cnt = data["cov"][line][tag] if "cov" in data else (len(data["outs"][line][tag]["idx"]), len(ins[tag]["pos"]), {})
            ok = kept / tot >= COVERAGE_MIN
            if line in PRIMARY_LINES + ["cll"]:
                k2 &= ok
            say_(f"  K2 coverage {line} at lymphocyte instruments: {kept}/{tot} = {kept / tot:.2f} (floor {COVERAGE_MIN}) -> {'ok' if ok else ('FAILED' if line in PRIMARY_LINES + ['cll'] else 'read-out line, not a gate')}")
    # technical floor (audit): every estimate that a gate or a known answer uses must rest on at least MIN_K_EST harmonised instruments
    for exp_, line in (("smk", "lung"), ("plt", None), ("rbc", None)):
        for ln in ([line] if line else PRIMARY_LINES):
            kk = len(data["outs"][ln][exp_]["idx"])
            ok = kk >= MIN_K_EST
            k2 &= ok
            if not ok:
                say_(f"  K2 harmonised instruments {exp_} at {ln}: {kk} (technical floor {MIN_K_EST}) -> FAILED")
    if not k2:
        return stop(res, "K2", say_)
    # ---- K1 SE scale (standard errors only, compared with the sample sizes)
    res["order"].append("K1se")
    k1 = True
    for tag, (kind, n1, n2) in EXP_N.items():
        f = ins[tag]["eaf"]
        exp_se = float(np.median(1.0 / np.sqrt(2 * f * (1 - f) * n1) if kind == "q" else line_se(f, n1, n2)))
        ratio = float(np.median(ins[tag]["se"])) / exp_se
        ok = SE_RATIO[0] <= ratio <= SE_RATIO[1]
        k1 &= ok
        say_(f"  K1 SE scale exposure {tag}: median realised SE / SE expected from its sample size = {ratio:.2f} (limits {SE_RATIO[0]} to {SE_RATIO[1]}) -> {'ok' if ok else 'FAILED'}")
    for line in OUTCOMES:
        o = data["outs"][line]["lym"]
        ii = o["idx"]
        exp_se = float(np.median(line_se(ins["lym"]["eaf"][ii], sizes[line][1], sizes[line][2])))
        ratio = float(np.median(o["sy"])) / exp_se
        ok = SE_RATIO[0] <= ratio <= SE_RATIO[1]
        if line in PRIMARY_LINES + ["cll"]:
            k1 &= ok
        say_(f"  K1 SE scale {line}: median realised SE / SE expected from {sizes[line][1]:,} cases, {sizes[line][2]:,} controls = {ratio:.2f} (limits {SE_RATIO[0]} to {SE_RATIO[1]}) -> {'ok' if ok else ('FAILED' if line in PRIMARY_LINES + ['cll'] else 'read-out line excluded')}")
    if not k1:
        return stop(res, "K1", say_)
    # ---- power gates (sizes only)
    res["order"].append("power")
    pw = power_gates(data, cfg, rng, sizes)
    res["power"] = pw
    ok = power_ok(pw)
    for key, label in (("all", "primary contrast, strong (melanoma, lymphoma) vs weak (lung, colorectal, breast, prostate)"),
                       ("lung", "contrast strong vs lung alone (no UKB overlap)"),
                       ("smk", "known answer KA1, smoking -> lung"), ("cll", "sanity KA2, CLL")):
        g = gate_pass(pw[key])
        say_(f"  POWER GATE {label}: simulated power {pw[key]:.2f} (gate {GATE}) -> {'ok' if g else 'FAILED'}")
    if not ok:
        return stop(res, "power", say_)
    # ---- known answers
    res["order"].append("KA")
    ka = True
    sm = line_estimates(data, "smk", ["lung"], cfg, rng)["lung"]
    th, se = sm["ivw"]
    ok = ka1_pass(th, se, sm["wm"][0])
    ka &= ok
    say_(f"  KA1 smoking (ever smoked) -> lung, IVW log OR per log-odds {th:+.3f} (SE {se:.3f}), weighted median {sm['wm'][0]:+.3f}; required: positive, one-sided p < {ALPHA}, same sign -> {'PASS' if ok else 'FAILED'}")
    cl = line_estimates(data, "lym", ["cll"], cfg, rng)["cll"]
    th, se = cl["ivw"]
    ok = ka2_pass(th, se)
    ka &= ok
    say_(f"  KA2 sanity, lymphocyte count -> CLL (reverse causation expected, a sanity check and not a causal estimate): {fmt_or(th, se)} per SD; required: OR above 1, one-sided p < {ALPHA} -> {'PASS' if ok else 'FAILED'}")
    for tag, nm in (("plt", "platelet count"), ("rbc", "red-cell count")):
        est = {k: v["ivw"] for k, v in line_estimates(data, tag, PRIMARY_LINES, cfg, rng, with_robust=False).items()}
        d, sd = contrast(est, STRONG, WEAK)
        ok, p2 = nc_pass(d, sd)
        ka &= ok
        say_(f"  KA3 negative-control exposure {nm}: contrast D {d:+.3f} (SE {sd:.3f}), two-sided p {p2:.3f}; required p >= {P_NC} -> {'PASS' if ok else 'FAILED'}")
    est = {k: v["ivw"] for k, v in line_estimates(data, "lym", PRIMARY_LINES, cfg, rng, with_robust=False).items()}
    d, sd = contrast(est, ["lung"], PLACEBO_REF)
    ok, p2 = nc_pass(d, sd)
    ka &= ok
    say_(f"  KA4 negative-control outcome (placebo contrast inside the weak group, lung minus colorectal+breast+prostate): D {d:+.3f} (SE {sd:.3f}), two-sided p {p2:.3f}; required p >= {P_NC} -> {'PASS' if ok else 'FAILED'}")
    if not ka:
        return stop(res, "KA", say_)
    # ---- primary
    res["order"].append("primary")
    full = line_estimates(data, "lym", PRIMARY_LINES, cfg, rng)
    ivw_est = {k: v["ivw"] for k, v in full.items()}
    wm_est = {k: v["wm"] for k, v in full.items()}
    eg_est = {k: v["egger"] for k, v in full.items()}
    sets = {"D_all": (STRONG, WEAK), "D_lung": (STRONG, ["lung"])}
    pvals, dd = [], {}
    for name, (a, b) in sets.items():
        d, sd = contrast(ivw_est, a, b)
        dd[name] = (d, sd)
        pvals.append(p_neg(d, sd))
    adj, rej = holm(pvals)
    for (name, (a, b)), p, ad, rj in zip(sets.items(), pvals, adj, rej):
        d, sd = dd[name]
        dw, _ = contrast(wm_est, a, b)
        de, _ = contrast(eg_est, a, b)
        say_(f"  PRIMARY {name}: IVW D {d:+.3f} (SE {sd:.3f}); one-sided p (D<0) {p:.4f}, Holm-adjusted {ad:.4f} (Holm decision at {ALPHA}: {'rejected' if rj else 'not rejected'}); ratio of odds ratios {np.exp(d):.3f} [{np.exp(d - 1.96 * sd):.3f}, {np.exp(d + 1.96 * sd):.3f}]; weighted-median D {dw:+.3f}; Egger D {de:+.3f}")
        dd[name] = (d, sd, ad, rj, dw, de)
    d, sd, ad, rj, dw, de = dd["D_all"]
    full_excl, half_excl = excluded(d, sd)
    pw_real = realised_power(sd)
    res["realised_power"] = pw_real
    say_(f"  PRIMARY realised power of D_all at the anchored contrast (OR ratio 0.84), from the realised SE {sd:.3f}: {pw_real:.2f} (a null is informative only if >= {GATE})")
    verdict = primary_verdict(rj, dw, de, pw_real, full_excl)
    res["verdict"] = verdict
    res["D"] = (d, sd)
    res["D_all"], res["D_lung"] = dd["D_all"][:2], dd["D_lung"][:2]
    res["p_one_sided"], res["p_holm"] = list(pvals), list(adj)
    res["half_excluded"] = bool(half_excl)
    say_(f"  PRIMARY anchored contrast excluded at one-sided 95 %: full (OR ratio 0.84) {full_excl}; half (OR ratio 0.917) {half_excl}")
    # ---- read-outs (no verdict)
    res["order"].append("readouts")
    ro = line_estimates(data, "lym", list(OUTCOMES), cfg, rng)
    for line, r in ro.items():
        th, se = r["ivw"]
        role = OUTCOMES[line][3]
        if "loo" not in r:
            say_(f"  READ-OUT {line} ({role}): IVW {fmt_or(th, se)} per SD, k {r['k']} (under {MIN_K_EST} instruments: no weighted median, Egger or leave-one-out)")
            continue
        lo_sh, lo_min, lo_max, stable = r["loo"]
        say_(f"  READ-OUT {line} ({role}): IVW {fmt_or(th, se)} per SD, k {r['k']}, Cochran Q {r['q']:.0f} (p {chi2.sf(r['q'], r['k'] - 1):.3g}); weighted median OR {np.exp(r['wm'][0]):.3f}; Egger OR {np.exp(r['egger'][0]):.3f}, intercept {r['egger_int'][0]:+.4f} (SE {r['egger_int'][1]:.4f}); leave-one-out largest shift {lo_sh:.3f}, sign stable {stable}")
    for name, strong in (("D_all with the read-out strong lines (DLBCL, FL) added", STRONG + READ_STRONG),):
        d2, sd2 = contrast(ivw_est | {k: ro[k]["ivw"] for k in READ_STRONG}, strong, WEAK)
        res["D_readout"] = (d2, sd2)
        say_(f"  READ-OUT {name}: D {d2:+.3f} (SE {sd2:.3f}), one-sided p {p_neg(d2, sd2):.4f}")
    if "haem_mask" in data:
        mask = data["haem_mask"]["lym"]
        d3 = restrict(data, "lym", ~mask)
        e3 = {k: v["ivw"] for k, v in line_estimates(d3, "lym", PRIMARY_LINES + ["cll"], cfg, rng, with_robust=False).items()}
        dd3, sd3 = contrast(e3, STRONG, WEAK)
        say_(f"  READ-OUT haematopoietic loci: {int(mask.sum())} of {len(mask)} lymphocyte instruments lie within {HAEM_WINDOW // 1000} kb of a genome-wide significant CLL SNP and are removed; D_all {dd3:+.3f} (SE {sd3:.3f}), one-sided p {p_neg(dd3, sd3):.4f}; CLL IVW {fmt_or(*e3['cll'])} per SD (the sanity association should shrink)")
        res["haem_D"] = (dd3, sd3)
        res["haem_n"] = int(mask.sum())
    say_(f"E46: {verdict}")
    return res


def stop(res, which, say_=say):
    say_(f"E46: UNINFORMATIVE (safeguard {which} failed ; no verdict line)")
    res["stopped"] = which
    return res


# ------------------------------------------------------------------ run, guards
def guarded(fn):
    try:
        fn()
        return 0
    except BaseException as err:
        say(f"E46: UNINFORMATIVE (the run stopped on an error: {type(err).__name__}: {clean(err)} ; any verdict line printed above it is void)")
        return 1


def claim(log):
    try:
        with open(log, "x") as f:
            f.write(HEAD + "\n  THE RUN HAS STARTED ; this file is rewritten when the run ends ; if this line is the last one, the run did not end\n")
        return True
    except FileExistsError:
        print(f"E46 has already been launched: {Path(log).name} exists ; the pre-registration allows one run ; nothing was computed and nothing was written")
        return False


USAGE = "usage: python3 -P sim/mr_lymphocytes_cancer.py DATA_DIR   |   python3 -P sim/mr_lymphocytes_cancer.py --selftest"


def parse(argv):
    """strict: exactly ['--selftest'] or one existing directory and no option. -> ('selftest',) | ('run', dir) | None"""
    if argv == ["--selftest"]:
        return ("selftest",)
    if len(argv) != 1 or argv[0].startswith("-"):
        return None
    p = Path(argv[0])
    return ("run", p) if p.is_dir() else None


def run_real(data_dir, cfg, rng):
    data, checks = load_real(data_dir, cfg)
    for tag, ok, text in checks:
        say(f"  K1 file {tag}: {text} -> {'ok' if ok else 'FAILED'}")
    if data is None:
        stop({}, "K1", say)
        return
    say(f"  rows in the exposure files: " + ", ".join(f"{k} {v:,}" for k, v in data["nrows"].items()))
    analyse(data, cfg, rng)


def main(argv=None, here=HERE, cfg=None):
    argv = sys.argv[1:] if argv is None else argv
    a = parse(argv)
    if a is None:
        print(USAGE)
        return 2
    if a[0] == "selftest":
        return selftest()
    results = here.parent / "results"
    if not results.is_dir():
        print(USAGE + "   (the script must be in sim/, beside results/)")
        return 2
    log = results / LOG
    probs = header_problems(a[1], cfg or CFG_DEFAULT)
    if probs:
        for t in probs:
            print("E46 header check: " + t)
        print("E46 header check failed ; the run was not started ; nothing was computed and nothing was written (headers only were read)")
        return 2
    if not claim(log):
        return 3
    OUT.clear()
    say(HEAD)
    rng = np.random.default_rng(SEED)
    code = guarded(lambda: run_real(a[1], cfg or CFG_DEFAULT, rng))
    log.write_text("\n".join(OUT) + "\n")
    return code


# ------------------------------------------------------------------ self-test (simulated worlds and made-up tables only; writes no log)
def make_world(rng, k=None, theta=None, tau=0.5, sizes=None, se_mult=None, cover=None):
    """a simulated world: instrument arrays for the four exposures and harmonised outcome arrays for the nine lines.
    theta: {(line, exposure): log OR per unit of exposure}"""
    k = k or dict(lym=400, plt=500, rbc=450, smk=60)
    sizes = sizes or OUTCOMES
    theta = theta or {}
    se_mult, cover = se_mult or {}, cover or {}
    ins, outs, cov = {}, {line: {} for line in sizes}, {line: {} for line in sizes}
    for tag, n in k.items():
        f = rng.uniform(0.05, 0.95, n)
        r2 = {"lym": 0.07, "plt": 0.14, "rbc": 0.07, "smk": 0.04}[tag]
        if tag == "smk":
            sx = 1.0 / np.sqrt(2 * f * (1 - f) * 100000.0)
            bx = rng.choice([-1, 1], n) * np.maximum(np.abs(rng.normal(0, 0.04, n)), 6.0 * sx)
        else:
            sx = 1.0 / np.sqrt(2 * f * (1 - f) * 394642.0)
            part = rng.gamma(1.5, 1.0, n)
            part = part / part.sum() * r2
            bx = rng.choice([-1, 1], n) * np.maximum(np.sqrt(part / (2 * f * (1 - f))), 6.0 * sx)
        ins[tag] = dict(pos=np.arange(n), beta=bx, se=sx, eaf=f)
        for line, (_, nc, nk, _) in sizes.items():
            sy = line_se(f, nc, nk) * se_mult.get(line, 1.0)
            th = theta.get((line, tag), 0.0)
            by = th * bx + rng.normal(0, tau * float(np.median(sy)), n) + rng.normal(0, sy)
            idx = np.arange(n)
            if line in cover and tag == "lym":
                idx = np.sort(rng.choice(n, int(cover[line] * n), replace=False))
            outs[line][tag] = dict(idx=idx, by=by[idx], sy=sy[idx])
            cov[line][tag] = (len(idx), n, {})
    return dict(ins=ins, outs=outs, cov=cov, haem_mask={"lym": rng.random(k["lym"]) < 0.10})


H1 = {(l, "lym"): THETA_S for l in STRONG + READ_STRONG} | {("cll", "lym"): THETA_CLL, ("lung", "smk"): THETA_SMK}
CFG_T = dict(CFG_DEFAULT, n_gate=60, n_boot=60)


def run_world(seed, theta=None, **kw):
    rng = np.random.default_rng(seed)
    data = make_world(rng, theta=theta, **{k: v for k, v in kw.items() if k in ("k", "tau", "sizes", "se_mult", "cover")})
    lines: list[str] = []
    res = analyse(data, CFG_T, rng, sizes=kw.get("sizes", OUTCOMES), say_=lines.append)
    return res, "\n".join(lines)


def write_world_files(d, data, rng):
    """writes the registered file names with made-up content from a world; alleles in the outcome files are partly swapped and strand-flipped"""
    import gzip
    pairs = [("A", "G"), ("C", "T"), ("A", "C"), ("G", "T")]
    comp = {"A": "T", "T": "A", "C": "G", "G": "C"}
    bank = {}

    def pos_of(tag, i):
        t = {"lym": 0, "plt": 1, "rbc": 2, "smk": 3}[tag]
        chrom = [c for c in range(1, 23) if c != 6][i % 21]
        return chrom, 1_000_000 + (i // 21) * 2_500_000 + t * 100_000

    def alle(tag, i):
        return pairs[(i + {"lym": 0, "plt": 1, "rbc": 2, "smk": 3}[tag]) % 4]

    head = "chromosome\tbase_pair_location\teffect_allele\tother_allele\tbeta\tstandard_error\teffect_allele_frequency\tp_value\textra\n"

    def write(path, rows):
        txt = head + "".join(rows)
        if str(path).endswith(".gz"):
            with gzip.open(path, "wt") as fh:
                fh.write(txt)
        else:
            Path(path).write_text(txt)

    for tag, fn in EXPOSURES.items():
        rows = []
        ins = data["ins"][tag]
        for i in range(len(ins["pos"])):
            c, p = pos_of(tag, i)
            a, o = alle(tag, i)
            rows.append(f"{c}\t{p}\t{a}\t{o}\t{ins['beta'][i]:.6g}\t{ins['se'][i]:.6g}\t{ins['eaf'][i]:.5g}\t1e-20\tx\n")
        rows.append("6\t30000000\tA\tG\t5\t0.1\t0.3\t1e-300\tMHC\n")            # in the MHC: removed
        rows.append("2\t99000000\tA\tG\t0.1\t0.1\t0.3\t0.3\tdecoy\n")           # not significant
        rows.append("2\t99100000\tA\tAT\t5\t0.1\t0.3\t1e-300\tindel\n")         # indel: removed
        rows.append("23\t5000000\tA\tG\t5\t0.1\t0.3\t1e-300\tchrX\n")           # X: removed
        write(Path(d) / fn, rows)
    for line, (fn, nc, nk, role) in OUTCOMES.items():
        rows = []
        for tag in ("lym", "plt", "rbc", "smk"):
            ins, o = data["ins"][tag], data["outs"][line][tag]
            for j, i in enumerate(o["idx"]):
                c, p = pos_of(tag, int(i))
                a, oa = alle(tag, int(i))
                b, f = o["by"][j], ins["eaf"][i]
                u = rng.random()
                if u < 0.25:                     # alleles swapped: sign and frequency flip
                    a, oa, b, f = oa, a, -b, 1 - f
                elif u < 0.45:                   # other strand
                    a, oa = comp[a], comp[oa]
                rows.append(f"{c}\t{p}\t{a}\t{oa}\t{b:.6g}\t{o['sy'][j]:.6g}\t{f:.5g}\t0.5\tx\n")
        write(Path(d) / fn, rows)
    bank["cfg"] = dict(CFG_T,
                       exp_bytes={t: (Path(d) / f).stat().st_size for t, f in EXPOSURES.items()},
                       out_bytes={l: (Path(d) / v[0]).stat().st_size for l, v in OUTCOMES.items()})
    return bank["cfg"]


def quiet(fn, *a, **k):
    import contextlib
    import io
    with contextlib.redirect_stdout(io.StringIO()):
        return fn(*a, **k)


def selftest() -> int:
    """the self-test; an exception inside it is a FAIL, never a silent stop (audit)"""
    try:
        return _selftest()
    except BaseException as err:
        print(f"  FAIL  the self-test stopped on an exception: {type(err).__name__}: {clean(err)}", flush=True)
        print("SELFTEST FAIL (stopped before the end)")
        OUT.clear()
        return 1


def _selftest() -> int:
    import tempfile
    import time
    clock = time.process_time()
    ok: dict[str, bool] = {}

    def check(name, cond, detail=""):
        ok[name] = bool(cond)
        print(("  ok    " if cond else "  FAIL  ") + name + ("" if cond else f"   [{detail}]"), flush=True)

    # --- constants of the registration
    check("gate is 0.80, alpha 0.05, anchored OR 0.84, window 1 Mb, p 5e-8 as |z| 5.4517",
          GATE == 0.80 and ALPHA == 0.05 and abs(np.exp(THETA_S) - 0.84) < 1e-12 and WINDOW == 1_000_000 and abs(2 * norm.sf(Z_INS) - 5e-8) < 2e-10,
          str(2 * norm.sf(Z_INS)))
    check("gate at exactly 0.80 passes, just under fails", gate_pass(0.80) and not gate_pass(0.7999))
    check("realised power: SE giving exactly 0.80 at the anchored contrast", abs(realised_power(abs(D_FULL) / (1.96 + 0.8416212)) - 0.80) < 1e-3)
    check("sizes only: expected SE of a case-control log OR by hand (f 0.5, 100/100 -> 0.2)", abs(line_se(0.5, 100, 100) - 0.2) < 1e-12)
    # --- estimators by hand
    bx, by, sy = np.array([1.0, 2.0]), np.array([2.0, 4.2]), np.array([1.0, 1.0])
    th, se, q, k = ivw(bx, by, sy)
    check("IVW by hand (theta 2.08, SE 1/sqrt(5), Q 0.008)", abs(th - 2.08) < 1e-12 and abs(se - 1 / np.sqrt(5)) < 1e-12 and abs(q - 0.008) < 1e-12 and k == 2, f"{th} {se} {q}")
    th2, se2, q2, _ = ivw(np.array([1.0, 1.0, 1.0]), np.array([0.0, 2.0, 4.0]), np.ones(3))
    check("IVW multiplicative random effects: Q 8 on 2 df scales the SE by 2 (theta 2)", abs(th2 - 2) < 1e-12 and abs(q2 - 8) < 1e-12 and abs(se2 - np.sqrt(4 / 3)) < 1e-12, f"{se2}")
    check("weighted median by hand: equal weights -> 2; weights 0.1/0.1/0.8 -> 2.7778",
          abs(wmedian_point(np.array([1., 2, 3]), np.ones(3)) - 2) < 1e-12 and abs(wmedian_point(np.array([1., 2, 3]), np.array([.1, .1, .8])) - (2 + 0.35 / 0.45)) < 1e-12)
    mx, ms, mv, st = loo(np.array([1.0, 2.0, 3.0]), np.array([1.0, 2.0, 6.0]), np.ones(3))
    check("leave-one-out by hand (theta 23/14; drop the third -> 1.0, the largest shift 0.642857; max 1.9; sign stable)", abs(mx - (23 / 14 - 1.0)) < 1e-9 and abs(ms - 1.0) < 1e-12 and abs(mv - 1.9) < 1e-12 and st, f"{mx} {ms} {mv}")
    pa, ra = holm([0.01, 0.04, 0.03])
    check("Holm by hand: [0.03, 0.06, 0.06], one rejection", all(abs(x - y) < 1e-12 for x, y in zip(pa, [0.03, 0.06, 0.06])) and ra == [True, False, False], str(pa))
    pa, ra = holm([0.02, 0.5])
    check("Holm with two lines: 0.02 -> 0.04 rejected", abs(pa[0] - 0.04) < 1e-12 and ra == [True, False])
    est = {"a": (-0.2, 0.1), "b": (-0.1, 0.1), "c": (0.0, 0.05)}
    check("pool and contrast by hand", abs(pool(est, ["a", "b"])[0] + 0.15) < 1e-12 and abs(pool(est, ["a", "b"])[1] - 0.1 / np.sqrt(2)) < 1e-12
          and abs(contrast(est, ["a", "b"], ["c"])[0] + 0.15) < 1e-12 and abs(contrast(est, ["a", "b"], ["c"])[1] - np.sqrt(0.005 + 0.0025)) < 1e-12)
    check("one-sided p of the predicted sign: D -1.645 SE -> 0.05; D positive -> large", abs(p_neg(-1.6448536, 1.0) - 0.05) < 1e-6 and p_neg(1.0, 1.0) > 0.8)
    # --- estimators on worlds
    rng = np.random.default_rng(1)
    n = 300
    bxs = rng.choice([-1, 1], n) * rng.uniform(0.02, 0.08, n)
    sys_ = np.full(n, 0.05)
    byc = 0.3 * bxs + rng.normal(0, sys_)
    byp = 0.3 * bxs + 0.02 * np.sign(bxs) + rng.normal(0, sys_)       # directional (intercept) pleiotropy
    t_clean, *_ = ivw(bxs, byc, sys_)
    t_pl, *_ = ivw(bxs, byp, sys_)
    e_slope, e_se, e_int, e_ise = egger(bxs, byp, sys_)
    check("planted causal effect: IVW recovers 0.3 within 2 SE", abs(t_clean - 0.3) < 2 * ivw(bxs, byc, sys_)[1], f"{t_clean}")
    check("planted directional pleiotropy: IVW is biased (> 0.1 off), Egger recovers 0.3 and sees the intercept 0.02",
          abs(t_pl - 0.3) > 0.1 and abs(e_slope - 0.3) < 2.5 * e_se and abs(e_int - 0.02) < 3 * e_ise and e_int / e_ise > 3, f"{t_pl} {e_slope} {e_int} {e_ise}")
    byi = byc.copy()
    bad = rng.choice(n, 70, replace=False)                              # 23 % invalid instruments, unbalanced
    byi[bad] += 0.15 * np.sign(bxs[bad]) * 3
    wm, wse = wmedian(bxs, np.full(n, 0.002), byi, sys_, np.random.default_rng(3), 100)
    check("planted invalid instruments (23 %, one-sided): the weighted median is moved by less than 0.4 and by far less than IVW (more than 1.5 off)", abs(wm - 0.3) < 0.4 and abs(ivw(bxs, byi, sys_)[0] - 0.3) > 1.5, f"{wm} {ivw(bxs, byi, sys_)[0]}")
    byn = rng.normal(0, sys_)
    tn, sn, *_ = ivw(bxs, byn, sys_)
    check("null: IVW within 2.5 SE of 0", abs(tn / sn) < 2.5, f"{tn / sn}")
    # --- instruments
    h = dict(chr=np.array([1, 1, 1, 1, 2, 2, 6, 3, 3, 4, 23, 5]), pos=np.array([1000, 500_000, 2_200_000, 2_400_000, 100, 700_000, 30_000_000, 5, 6, 7, 8, 9]),
             ea=np.array(["A", "C", "A", "A", "A", "A", "A", "A", "AT", "A", "A", "A"]), oa=np.array(["G", "T", "G", "G", "G", "G", "G", "G", "A", "G", "G", "G"]),
             beta=np.array([6.0, 5.8, 5.6, 5.45, 7.0, 5.5, 9.0, 5.46, 9.0, 9.0, 9.0, 9.0]), se=np.ones(12),
             eaf=np.array([0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.3, 0.005, 0.3, 0.3]))
    sel = select_instruments(h)
    check("instruments: |z| 5.45 (under 5.4517) out, MHC, indel, MAF 0.005, chromosome 23 out; a neighbour at 0.5 Mb or 0.7 Mb pruned, a neighbour at 2.2 Mb kept, 5.46 kept",
          sorted(zip(sel["chr"], sel["pos"])) == [(1, 1000), (1, 2_200_000), (2, 100), (3, 5), (5, 9)], str(list(zip(sel["chr"], sel["pos"]))))
    # --- harmonisation
    ins = dict(chr=np.array([1, 1, 1, 1, 1, 1, 1, 1]), pos=np.arange(1, 9), ea=np.array(["A", "A", "A", "A", "A", "C", "A", "A"]),
               oa=np.array(["G", "G", "G", "T", "T", "G", "G", "G"]), beta=np.ones(8), se=np.ones(8),
               eaf=np.array([0.2, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2]))
    ins["ea"][3], ins["oa"][3] = "A", "T"       # palindromic A/T, eaf 0.2
    ins["ea"][4], ins["oa"][4] = "A", "T"       # palindromic, outcome on the other side
    ins["eaf"][5] = 0.5
    ins["ea"][5], ins["oa"][5] = "C", "G"       # palindromic, ambiguous exposure frequency
    out = dict(chr=np.array([1, 1, 1, 1, 1, 1, 1, 1, 1]), pos=np.array([1, 2, 3, 4, 5, 6, 7, 7, 8]),
               ea=np.array(["A", "G", "T", "A", "A", "C", "A", "A", "A"]), oa=np.array(["G", "A", "C", "T", "T", "G", "C", "G", "C"]),
               beta=np.array([0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5]), se=np.full(9, 0.1),
               eaf=np.array([0.2, 0.8, 0.2, 0.25, 0.8, 0.5, 0.3, 0.3, 0.2]))
    ii, byh, syh, cnt = harmonise(ins, out)
    check("harmonise: same (+0.5), swapped (-0.5), strand-flipped A/G vs T/C (+0.5), palindromic same side (+0.5), palindromic other side (-0.5, flipped), ambiguous dropped, multi-allelic row chosen (+0.5), mismatch dropped",
          list(ii) == [0, 1, 2, 3, 4, 6] and np.allclose(byh, [0.5, -0.5, 0.5, 0.5, -0.5, 0.5]) and cnt["palindromic_dropped"] == 1 and cnt["mismatch"] == 1 and cnt["palindromic_flipped"] == 1, f"{ii} {byh} {cnt}")
    ii, byh, syh, cnt = harmonise(ins, dict(chr=np.array([1]), pos=np.array([2]), ea=np.array(["A"]), oa=np.array(["G"]), beta=np.array([0.1]), se=np.array([0.0]), eaf=np.array([0.2])))
    check("harmonise: a zero SE row is not used; missing positions are counted", len(ii) == 0 and cnt["missing"] == 7 and cnt["mismatch"] == 1)
    # --- readers on made-up tables
    with tempfile.TemporaryDirectory() as t:
        p = Path(t) / "e.tsv"
        p.write_text("chromosome\tbase_pair_location\teffect_allele\tother_allele\tbeta\tstandard_error\teffect_allele_frequency\tx\nchr1\t10\tA\tG\t6\t1\t0.3\t.\n1\t20\tA\tG\t5\t1\t0.3\t.\nX\t30\tA\tG\t9\t1\t0.3\t.\n2\t40\tC\tT\t-7\t1\t0.4\t.\n")
        hits, nrow = read_hits(p)
        check("reader: rows counted, only |z| >= 5.4517 on autosomes kept, 'chr' prefix handled",
              nrow == 4 and list(hits["pos"]) == [10, 40] and list(hits["chr"]) == [1, 2] and list(hits["beta"]) == [6.0, -7.0])
        rows = read_rows_at(p, {"1:20", "2:40", "9:9"})
        check("reader: outcome rows at the requested positions only", sorted(rows["pos"]) == [20, 40])
        bad = Path(t) / "b.tsv"
        bad.write_text("chromosome\tbase_pair_location\n1\t2\n")
        try:
            read_hits(bad)
            bad_ok = False
        except Exception:
            bad_ok = True
        check("reader: a file without the registered columns is an error", bad_ok)
    # --- verdict rule by hand
    pv = primary_verdict
    check("verdict rule: CONFIRMED / IVW-only / UNINFORMATIVE at power 0.79 / REFUTED / NOT CONFIRMED",
          pv(True, -0.1, -0.1, 0.9, False) == "CONFIRMED" and pv(True, 0.1, -0.1, 0.9, False).startswith("NOT CONFIRMED (IVW")
          and pv(False, -0.1, -0.1, 0.79, True).startswith("UNINFORMATIVE") and pv(False, 0.0, 0.0, 0.8, True).startswith("REFUTED")
          and pv(False, 0.0, 0.0, 0.9, False).startswith("NOT CONFIRMED (the anchored"))
    check("verdict rule: a gate-power exactly 0.80 is informative", pv(False, 0.0, 0.0, 0.80, True).startswith("REFUTED"))
    check("arguments: strict (a lone directory or --selftest only)",
          parse(["--selftest"]) == ("selftest",) and parse([]) is None and parse(["--selftest", "x"]) is None and parse(["-v"]) is None
          and parse(["/nonexistent_dir_e46"]) is None and parse([str(HERE), "x"]) is None and parse([str(HERE)]) == ("run", HERE))
    check("clean() strips directories from a message", clean("No such file: '/home/x/y/z.xpt'") == "No such file: 'z.xpt'")
    dr = make_world(np.random.default_rng(8), theta=H1)
    keep = ~dr["haem_mask"]["lym"]
    d_sub = restrict(dr, "lym", keep)
    o_full, o_sub = dr["outs"]["lung"]["lym"], d_sub["outs"]["lung"]["lym"]
    mm = keep[o_full["idx"]]
    check("restrict: removes exactly the masked instruments (indices, betas and SEs stay aligned); other exposures untouched",
          len(o_sub["idx"]) == int(keep.sum()) and np.array_equal(o_sub["idx"], o_full["idx"][mm]) and np.array_equal(o_sub["by"], o_full["by"][mm])
          and d_sub["outs"]["lung"]["plt"] is dr["outs"]["lung"]["plt"])
    check("restrict with nothing masked gives the same IVW as the full set; masking everything but 5 instruments changes it",
          ivw(dr["ins"]["lym"]["beta"][o_full["idx"]], o_full["by"], o_full["sy"])[0] == ivw(dr["ins"]["lym"]["beta"][restrict(dr, "lym", np.ones(400, bool))["outs"]["lung"]["lym"]["idx"]], o_full["by"], o_full["sy"])[0]
          and len(restrict(dr, "lym", np.arange(400) < 5)["outs"]["lung"]["lym"]["idx"]) == 5)
    # --- P0: the power gate never uses an outcome beta
    rng = np.random.default_rng(5)
    dw = make_world(rng, theta=H1)
    p_a = power_gates(dw, CFG_T, np.random.default_rng(9))
    dn = {**dw, "outs": {l: {t: dict(idx=v["idx"], by=np.full(len(v["by"]), np.nan), sy=v["sy"]) for t, v in tt.items()} for l, tt in dw["outs"].items()}}
    p_b = power_gates(dn, CFG_T, np.random.default_rng(9))
    check("P0: the power gates give the same numbers with every outcome beta replaced by NaN (sizes only)", p_a == p_b, f"{p_a} {p_b}")
    check("power gates: the registered design passes at 0.80 (D_all, D_lung, KA1, KA2)", all(p_a[k] >= GATE for k in p_a), str(p_a))
    rb_ = np.random.default_rng(6)
    dr_ = {**dw, "outs": {l: {t: dict(idx=v["idx"], by=rb_.normal(0, 1e6, len(v["by"])), sy=v["sy"]) for t, v in tt.items()} for l, tt in dw["outs"].items()}}
    check("P0: the power gates give the same numbers with every outcome beta replaced by a different random vector (also catches a NaN-safe dependence)", power_gates(dr_, CFG_T, np.random.default_rng(9)) == p_a)
    calls_ = []
    contrast_orig = globals()["contrast"]
    globals()["contrast"] = lambda e, a, b: (calls_.append((tuple(a), tuple(b))), contrast_orig(e, a, b))[1]
    try:
        power_gates(dw, dict(CFG_T, n_gate=2), np.random.default_rng(9))
    finally:
        globals()["contrast"] = contrast_orig
    check("the power gate contrasts are strong (melanoma, lymphoma) versus all four weak lines and versus lung alone",
          (("mel", "lymph"), ("lung", "crc", "brc", "pro")) in calls_ and (("mel", "lymph"), ("lung",)) in calls_ and len(set(calls_)) == 2, str(set(calls_)))
    # --- whole runs on simulated worlds
    outs_all = []
    conf = refu = 0
    orders = []
    for s in range(6):
        r, txt = run_world(100 + s, theta=H1)
        outs_all.append(txt)
        conf += r["verdict"] == "CONFIRMED" if r["verdict"] else 0
        orders.append(r["order"])
    check("world with the planted contrast (strong lines OR 0.84): CONFIRMED in at least 4 of 6 worlds", conf >= 4, f"{conf}")
    check("order of the run: K2, K1se, power, KA, primary, read-outs (gates before any verdict)", all(o == ["K2", "K1se", "power", "KA", "primary", "readouts"] for o in orders if "primary" in o) and any("primary" in o for o in orders), str(orders[0]))
    null_theta = {("cll", "lym"): THETA_CLL, ("lung", "smk"): THETA_SMK}
    nconf = nref = nrun = 0
    for s in range(20):
        r, txt = run_world(200 + s, theta=null_theta)
        outs_all.append(txt)
        if r["verdict"]:
            nrun += 1
            nconf += r["verdict"] == "CONFIRMED"
            nref += r["verdict"].startswith("REFUTED")
    check("null world (no lymphocyte effect anywhere; controls planted): CONFIRMED in at most 3 of 20 and REFUTED in at least 11 (the others are stopped by a chance failure of a gate)", nconf <= 3 and nref >= 11, f"run {nrun} confirmed {nconf} refuted {nref}")
    both = H1 | {(l, "lym"): THETA_S for l in WEAK}
    nconf = 0
    for s in range(20):
        r, txt = run_world(300 + s, theta=both)
        outs_all.append(txt)
        nconf += r["verdict"] == "CONFIRMED"
    check("world where weak lines are as protected as strong lines (no contrast): CONFIRMED in at most 3 of 20", nconf <= 3, f"{nconf}")
    rev = {(l, "lym"): THETA_S for l in WEAK} | {("cll", "lym"): THETA_CLL, ("lung", "smk"): THETA_SMK}
    nconf = 0
    for s in range(10):
        r, txt = run_world(400 + s, theta=rev)
        outs_all.append(txt)
        nconf += r["verdict"] == "CONFIRMED"
    check("opposite world (weak lines protected, strong not): never CONFIRMED", nconf == 0, f"{nconf}")

    def stops(seed, which, **kw):
        r, txt = run_world(seed, **kw)
        outs_all.append(txt)
        return r["stopped"] == which and f"E46: UNINFORMATIVE (safeguard {which} failed" in txt and r["verdict"] is None, (r["stopped"], txt[-300:])

    c, d_ = stops(11, "KA", theta=H1 | {("lung", "smk"): 0.0})
    check("known answer KA1 fails when smoking does not raise lung cancer -> UNINFORMATIVE", c and "  KA1 smoking" in outs_all[-1] and "FAILED" in outs_all[-1].split("  KA1 smoking")[1].split("\n")[0], str(d_))
    c, d_ = stops(12, "KA", theta=H1 | {("cll", "lym"): 0.0})
    check("sanity KA2 fails when CLL is not raised -> UNINFORMATIVE", c and "FAILED" in outs_all[-1].split("  KA2 sanity")[1].split("\n")[0], str(d_))
    hem = H1 | {(l, t): THETA_S for l in STRONG for t in ("plt", "rbc")}
    c, d_ = stops(13, "KA", theta=hem)
    check("haematopoietic pleiotropy planted (platelet and red-cell instruments show the same contrast): KA3 fails -> UNINFORMATIVE", c and outs_all[-1].count("KA3") == 2 and "FAILED" in outs_all[-1].split("  KA3 negative")[1].split("\n")[0], str(d_))
    c, d_ = stops(14, "KA", theta=H1 | {("lung", "lym"): 0.25})
    check("negative-control outcome KA4 fails when lung alone moves away from the other weak lines -> UNINFORMATIVE", c and "FAILED" in outs_all[-1].split("  KA4 negative")[1].split("\n")[0], str(d_))
    c, d_ = stops(15, "K1", theta=H1, se_mult={"mel": 3.0})
    check("K1: an outcome whose SEs are 3 times those expected from its sample sizes (not a log odds ratio scale) -> UNINFORMATIVE", c, str(d_))
    rng_ = np.random.default_rng(19)
    dsc = make_world(rng_, theta=H1)
    dsc["ins"]["smk"]["se"] = dsc["ins"]["smk"]["se"] * 3.0
    lines_: list[str] = []
    r_ = analyse(dsc, CFG_T, rng_, say_=lines_.append)
    outs_all.append("\n".join(lines_))
    check("K1: an exposure whose SEs are 3 times those expected from its sample size (smoking) -> UNINFORMATIVE", r_["stopped"] == "K1" and "K1 SE scale exposure smk" in outs_all[-1] and "FAILED" in outs_all[-1].split("K1 SE scale exposure smk")[1].split("\n")[0])
    c, d_ = stops(16, "K2", theta=H1, cover={"mel": 0.5})
    check("K2: coverage of the primary lines under 80 % -> UNINFORMATIVE", c, str(d_))
    c, d_ = stops(17, "K2", theta=H1, k=dict(lym=100, plt=500, rbc=450, smk=60))
    check("K2: 100 lymphocyte instruments (floor 300) -> UNINFORMATIVE", c, str(d_))
    small = {l: (v[0], max(50, v[1] // 8), max(500, v[2] // 4), v[3]) for l, v in OUTCOMES.items()}
    c, d_ = stops(18, "power", theta=H1, sizes=small)
    check("power gate: outcome sample sizes cut (cases / 8) -> UNINFORMATIVE before any outcome beta is read", c, str(d_))
    # a null with big pleiotropy: realised power under the gate -> UNINFORMATIVE verdict (not REFUTED)
    nun = 0
    for s in range(8):
        r, txt = run_world(500 + s, theta=null_theta, tau=2.5)
        outs_all.append(txt)
        nun += (r["verdict"] or "").startswith("UNINFORMATIVE") or r["stopped"] is not None
    check("world with large unmodelled pleiotropy (tau 2.5): a null is never reported REFUTED; it is UNINFORMATIVE or stopped by a gate", nun >= 6, f"{nun}")
    # --- the Holm family printed in the run is {D_all, D_lung}: reconstruct the adjusted p-values from the printed one-sided p-values
    holm_ok, n_h = True, 0
    for txt in outs_all:
        m1 = re.search(r"PRIMARY D_all: .*?one-sided p \(D<0\) ([0-9.]+), Holm-adjusted ([0-9.]+)", txt)
        m2 = re.search(r"PRIMARY D_lung: .*?one-sided p \(D<0\) ([0-9.]+), Holm-adjusted ([0-9.]+)", txt)
        if m1 and m2:
            n_h += 1
            want, _ = holm([float(m1.group(1)), float(m2.group(1))])
            holm_ok &= abs(want[0] - float(m1.group(2))) < 3e-4 and abs(want[1] - float(m2.group(2))) < 3e-4
    check("Holm family of the run is {D_all, D_lung}: the printed adjusted p-values are those of Holm on the two printed p-values", holm_ok and n_h >= 10, f"{n_h}")
    # --- every printed comparison, positive and negative
    big = "\n".join(outs_all)
    for tag in ("K2 instruments lym", "K2 coverage mel", "K1 SE scale mel", "K1 SE scale exposure lym", "POWER GATE primary contrast", "POWER GATE contrast strong vs lung", "POWER GATE known answer KA1",
                "POWER GATE sanity KA2", "KA1 smoking", "KA2 sanity", "KA3 negative-control exposure platelet", "KA3 negative-control exposure red-cell", "KA4 negative-control outcome",
                "PRIMARY D_all", "PRIMARY D_lung", "PRIMARY realised power", "PRIMARY anchored contrast", "READ-OUT mel", "READ-OUT cll", "READ-OUT dlbcl", "READ-OUT D_all with the read-out strong", "READ-OUT haematopoietic loci"):
        found = tag in big
        check(f"printed line exists in the simulated runs: {tag}", found)
    for tag, pos_, neg_ in (("K2 instruments lym", "-> ok", "FAILED"), ("K1 SE scale mel", "-> ok", "FAILED"), ("POWER GATE primary", "-> ok", "FAILED"),
                            ("KA1 smoking", "-> PASS", "-> FAILED"), ("KA2 sanity", "-> PASS", "-> FAILED"), ("KA3 negative-control exposure platelet", "-> PASS", "-> FAILED"),
                            ("KA4 negative-control outcome", "-> PASS", "-> FAILED")):
        lines_ = [x for x in big.split("\n") if tag in x]
        check(f"both outcomes of the check were seen in the simulated runs (positive and negative control): {tag}",
              any(pos_ in x for x in lines_) and any(neg_ in x for x in lines_))
    # ================= checks added by the audit (see PREREG section 9) =================
    # --- the registered tables and constants, typed again from PREREG sections 2 to 4 (independent literal copy)
    reg_out = {"mel": ("GCST90041914_buildGRCh37.tsv.gz", 3564, 452712, "strong", 451873276),
               "lymph": ("GCST90018878_buildGRCh37.tsv.gz", 3546 + 335, 487257 + 177342, "strong", 538762680),
               "lung": ("GCST004748_buildGRCh37.tsv", 29266, 56450, "weak", 733791985),
               "crc": ("GCST90018808_buildGRCh37.tsv.gz", 6581 + 8305, 463421 + 159386, "weak", 531066777),
               "brc": ("GCST90018799_buildGRCh37.tsv.gz", 17389 + 6325, 240341 + 73225, "weak", 526197742),
               "pro": ("GCST90018905_buildGRCh37.tsv.gz", 11599 + 5672, 199628 + 84660, "weak", 527372041),
               "cll": ("GCST90624738.tsv", 4442, 1104335, "sanity", 413462560),
               "dlbcl": ("GCST90624739.tsv", 2280, 656255, "readout_strong", 429661935),
               "fl": ("GCST90624741.tsv", 1727, 656255, "readout_strong", 429838218)}
    check("registered outcome table (file names, cases, controls, role, bytes) equals the prereg table",
          list(OUTCOMES) == list(reg_out) and all(OUTCOMES[k] == reg_out[k][:4] and OUT_BYTES[k] == reg_out[k][4] for k in reg_out), "")
    check("registered exposure table (file names, bytes, sample sizes) equals the prereg table",
          EXPOSURES == {"lym": "GCST90468082.tsv.gz", "plt": "GCST90468095.tsv.gz", "rbc": "GCST90468098.tsv.gz", "smk": "GCST90691649.tsv.gz"}
          and EXP_BYTES == {"lym": 389472560, "plt": 389742119, "rbc": 389649260, "smk": 535700633}
          and EXP_N == {"lym": ("q", 394642, 0), "plt": ("q", 394642, 0), "rbc": ("q", 394642, 0), "smk": ("cc", 253507, 165353)})
    check("registered groups: strong melanoma + lymphoma; weak lung, colorectal, breast, prostate; placebo reference colorectal + breast + prostate; read-outs DLBCL, FL",
          STRONG == ["mel", "lymph"] and WEAK == ["lung", "crc", "brc", "pro"] and PLACEBO_REF == ["crc", "brc", "pro"] and READ_STRONG == ["dlbcl", "fl"]
          and PRIMARY_LINES == ["mel", "lymph", "lung", "crc", "brc", "pro"])
    check("registered constants: floors 300/100/100/20, R2 0.05, coverage 0.80, SE ratio 0.70-1.40, P_NC 0.01, pleiotropy 0.5, MHC 25-34 Mb, MAF 0.01, band 0.08, seed, planted effects, haematopoietic window, gate worlds >= 1000, bootstrap 500",
          MIN_INS == {"lym": 300, "plt": 100, "rbc": 100, "smk": 20} and CFG_DEFAULT["min_r2_lym"] == 0.05 and COVERAGE_MIN == 0.80 and SE_RATIO == (0.70, 1.40)
          and P_NC == 0.01 and TAU_GATE == 0.5 and MHC == (6, 25_000_000, 34_000_000) and MAF_MIN == 0.01 and PAL_BAND == 0.08 and SEED == 46046
          and abs(THETA_SMK - np.log(2.0)) < 1e-12 and abs(THETA_CLL - np.log(1.25)) < 1e-12 and abs(D_FULL - np.log(0.84)) < 1e-12 and abs(D_HALF - np.log(0.84) / 2) < 1e-12
          and HAEM_WINDOW == 500_000 and N_GATE >= 1000 and N_BOOT == 500 and CFG_DEFAULT["bytes_tol"] == 0.0 and MIN_K_EST == 10 and Z_INS == 5.4517)
    # --- decision functions on hand numbers
    check("power_ok: every one of the four powers must reach 0.80 (each one failing alone fails the gate)",
          power_ok(dict(all=0.9, lung=0.85, smk=1.0, cll=0.8)) and not power_ok(dict(all=0.79, lung=0.85, smk=1.0, cll=0.9)) and not power_ok(dict(all=0.9, lung=0.79, smk=1.0, cll=0.9))
          and not power_ok(dict(all=0.9, lung=0.85, smk=0.79, cll=0.9)) and not power_ok(dict(all=0.9, lung=0.85, smk=1.0, cll=0.79)))
    check("KA1 decision: positive, significant at one-sided 0.05 and weighted median positive (each condition alone can fail it)",
          ka1_pass(0.5, 0.1, 0.3) and not ka1_pass(-0.5, 0.1, 0.3) and not ka1_pass(0.5, 0.1, -0.1) and not ka1_pass(0.1, 0.1, 0.3) and ka1_pass(0.17, 0.1, 0.3) and not ka1_pass(0.16, 0.1, 0.3))
    check("KA2 decision: OR above 1 and significant at one-sided 0.05",
          ka2_pass(0.5, 0.1) and not ka2_pass(-0.5, 0.1) and not ka2_pass(0.1, 0.1) and ka2_pass(0.17, 0.1) and not ka2_pass(0.16, 0.1))
    check("KA3/KA4 decision: two-sided p >= 0.01 (|z| 2.5 passes, |z| 2.6 fails, in both signs)",
          nc_pass(2.5, 1.0)[0] and not nc_pass(2.6, 1.0)[0] and not nc_pass(-2.6, 1.0)[0] and nc_pass(-2.5, 1.0)[0] and abs(nc_pass(1.0, 1.0)[1] - 0.3173105) < 1e-6)
    check("exclusion of the anchored contrast at one-sided 95 % (1.645 SE): hand numbers",
          excluded(-0.09, 0.05) == (True, False) and excluded(0.0, 0.05) == (True, True) and excluded(-0.15, 0.05) == (False, False) and excluded(-0.01, 0.05) == (True, False)
          and excluded(-0.17, 0.0001) == (True, False) and excluded(-0.1, 0.05) == (False, False) and excluded(-0.1, 0.06) == (False, False) and excluded(-0.087, 1e-9) == (True, True))
    check("verdict rule, every branch on its own: IVW-only needs both robust contrasts, zero is not negative, 0.80 exactly informative, uninformative before REFUTED",
          pv(True, -0.1, 0.1, 0.9, False).startswith("NOT CONFIRMED (IVW") and pv(True, 0.1, -0.1, 0.9, False).startswith("NOT CONFIRMED (IVW")
          and pv(True, 0.0, -0.1, 0.9, False).startswith("NOT CONFIRMED (IVW") and pv(True, -0.1, 0.0, 0.9, False).startswith("NOT CONFIRMED (IVW")
          and pv(True, -0.1, -0.1, 0.1, False) == "CONFIRMED" and pv(False, -0.1, -0.1, 0.5, True).startswith("UNINFORMATIVE") and pv(False, 0.1, 0.1, 0.79999, False).startswith("UNINFORMATIVE")
          and pv(False, 0.1, 0.1, 0.8, True).startswith("REFUTED") and pv(False, -0.5, -0.5, 0.95, False).startswith("NOT CONFIRMED (the anchored"))
    # --- more hand computations (an independent matrix implementation as reference)
    def ref_ivw(bx_, by_, sy_):
        X = bx_[:, None]
        W = np.diag(1.0 / sy_ ** 2)
        cov = np.linalg.inv(X.T @ W @ X)
        th_ = float((cov @ X.T @ W @ by_)[0])
        q_ = float(((by_ - th_ * bx_) ** 2 / sy_ ** 2).sum())
        return th_, float(np.sqrt(cov[0, 0] * max(1.0, q_ / (len(bx_) - 1)))), q_

    rg = np.random.default_rng(11)
    bxr, syr = rg.uniform(0.01, 0.1, 40) * rg.choice([-1, 1], 40), rg.uniform(0.02, 0.2, 40)
    byr = 0.4 * bxr + rg.normal(0, syr)
    a_ = ivw(bxr, byr, syr)
    r_ = ref_ivw(bxr, byr, syr)
    check("IVW equals an independent matrix implementation (unequal SEs, theta, SE and Q)", abs(a_[0] - r_[0]) < 1e-10 and abs(a_[1] - r_[1]) < 1e-10 and abs(a_[2] - r_[2]) < 1e-8, f"{a_} {r_}")
    byo = byr + rg.normal(0, 3 * syr)
    a_, r_ = ivw(bxr, byo, syr), ref_ivw(bxr, byo, syr)
    check("IVW with large heterogeneity (phi well above 1) equals the independent implementation", r_[2] / 39 > 2 and abs(a_[1] - r_[1]) < 1e-10, f"{a_} {r_}")
    t_, s_, q_, k_ = ivw(np.array([1.0, 2.0, 3.0, 4.0]), np.array([1.0, 2.1, 2.9, 4.05]), np.ones(4))
    check("IVW with Q below k-1: the SE is not scaled below the first-order SE", abs(s_ - 1 / np.sqrt(30)) < 1e-12 and q_ < 3, f"{s_} {q_}")
    rs = np.random.default_rng(4)
    b3 = rs.uniform(0.02, 0.1, 60)
    s3 = rs.uniform(0.01, 0.05, 60)
    y3 = 0.3 * b3 + rs.normal(0, s3)
    w3, _ = wmedian(b3, np.full(60, 1e-9), y3, s3, np.random.default_rng(2), 5)
    check("weighted median: ratio estimates weighted by bx^2/sy^2 (the first-order weights of Bowden 2016)", abs(w3 - wmedian_point(y3 / b3, b3 ** 2 / s3 ** 2)) < 1e-6, f"{w3}")
    _, se_big = wmedian(b3, np.full(60, 0.03), 0.3 * b3, np.full(60, 1e-9), np.random.default_rng(2), 100)
    _, se_small = wmedian(b3, np.full(60, 1e-9), 0.3 * b3, np.full(60, 1e-9), np.random.default_rng(2), 100)
    check("weighted median bootstrap resamples the exposure effects as well as the outcome effects (exact data: the SE is 0 without exposure error and positive with it)", se_big > 1e-3 and se_small < 1e-6, f"{se_big} {se_small}")
    rr = np.random.default_rng(21)
    d1, d2 = rr.normal(b3, 0.01), rr.normal(y3, s3)
    d3, d4 = rr.normal(b3, 0.01), rr.normal(y3, s3)
    e1, e2 = wmedian_point(d2 / d1, d1 ** 2 / s3 ** 2), wmedian_point(d4 / d3, d3 ** 2 / s3 ** 2)
    _, se2 = wmedian(b3, np.full(60, 0.01), y3, s3, np.random.default_rng(21), 2)
    check("weighted median bootstrap SE is the sample SD with n-1 (reconstructed from the same random numbers)", abs(se2 - abs(e1 - e2) / np.sqrt(2)) < 1e-10, f"{se2} {abs(e1 - e2) / np.sqrt(2)}")
    for name, by_e in (("clean", y3), ("directional pleiotropy", y3 + 0.01 * np.sign(b3))):
        sl, se_, ic, ise = egger(b3, by_e, s3)
        Xo = np.column_stack([np.ones(60), b3])
        sw = 1 / s3
        beta_ref, *_ = np.linalg.lstsq(Xo * sw[:, None], by_e * sw, rcond=None)
        rss = float((((by_e - Xo @ beta_ref) * sw) ** 2).sum())
        cov_ref = np.linalg.inv((Xo * sw[:, None]).T @ (Xo * sw[:, None]))
        se_ref = np.sqrt(np.diag(cov_ref) * max(1.0, rss / 58))
        check(f"Egger equals an independent weighted least squares with intercept and multiplicative SE ({name})",
              abs(sl - beta_ref[1]) < 1e-9 and abs(ic - beta_ref[0]) < 1e-9 and abs(se_ - se_ref[1]) < 1e-9 and abs(ise - se_ref[0]) < 1e-9, f"{sl} {beta_ref}")
    bneg = np.concatenate([b3, -b3[:20]])
    yneg = 0.3 * bneg + rs.normal(0, 0.01, 80)
    sn_ = np.concatenate([s3, s3[:20]])
    sl2, _, ic2, _ = egger(bneg, yneg, sn_)
    check("Egger orients the instruments by the sign of the exposure effect (mixed signs: slope 0.3, intercept 0)", abs(sl2 - 0.3) < 0.1 and abs(ic2) < 0.02, f"{sl2} {ic2}")
    bl, yl, sl_ = np.array([1.0, 2.0, 3.0, 0.5]), np.array([2.0, 3.9, -3.0, 1.1]), np.array([1.0, 2.0, 0.5, 1.5])
    sh, mn, mx, stb = loo(bl, yl, sl_)
    ref_t = [ivw(np.delete(bl, i), np.delete(yl, i), np.delete(sl_, i))[0] for i in range(4)]
    th_all = ivw(bl, yl, sl_)[0]
    check("leave-one-out equals brute-force IVW without each instrument (unequal weights) and the sign stability is False when one removal flips the sign",
          abs(mn - min(ref_t)) < 1e-9 and abs(mx - max(ref_t)) < 1e-9 and abs(sh - max(abs(np.array(ref_t) - th_all))) < 1e-9 and stb == bool(np.all(np.sign(ref_t) == np.sign(th_all))) and not stb, f"{ref_t} {th_all}")
    est2 = {"a": (-0.2, 0.1), "c": (0.0, 0.05)}
    pp = pool(est2, ["a", "c"])
    check("pool with unequal SEs: weights 1/SE^2 (theta -0.04, SE 1/sqrt(500))", abs(pp[0] + 0.04) < 1e-12 and abs(pp[1] - 1 / np.sqrt(500)) < 1e-12, str(pp))
    fv = np.random.default_rng(3).uniform(0.05, 0.95, 200000)
    byv, sev = sim_line(fv, np.zeros(200000), 5000, 50000, 0.0, 1.0, np.random.default_rng(4))
    check("simulation of the gate: pleiotropy SD = factor x median SE, noise = per-SNP SE (total variance matches), effect = theta x gamma",
          abs(float(np.mean(byv ** 2)) / (float(np.median(sev)) ** 2 + float(np.mean(sev ** 2))) - 1) < 0.02 and abs(float(np.mean(sim_line(fv[:5], np.ones(5) * 2.0, 5000, 50000, 0.3, 0.0, np.random.default_rng(1))[0])) - 0.6) < 0.5, "")
    # --- instrument selection at the boundaries, one scenario each (SE 1, so beta = z)
    def sel_(rows):
        c_, p_, ea_, oa_, b_, f_ = zip(*rows)
        h_ = dict(chr=np.array(c_), pos=np.array(p_), ea=np.array(ea_), oa=np.array(oa_), beta=np.array(b_, float), se=np.ones(len(rows)), eaf=np.array(f_, float))
        s_ = select_instruments(h_)
        return [(int(c), int(p)) for c, p in zip(s_["chr"], s_["pos"])]

    A_ = ("A", "G")
    check("pruning window: a neighbour exactly 1,000,000 bp away is pruned, 1,000,001 bp is kept (greedy chain 1,000,000 / 2,000,000 / 2,000,001 / 3,000,001)",
          sel_([(1, 1_000_000, *A_, 9, .3), (1, 2_000_000, *A_, 8, .3), (1, 2_000_001, *A_, 7, .3), (1, 3_000_001, *A_, 6, .3)]) == [(1, 1_000_000), (1, 2_000_001)])
    check("pruning keeps the larger |z| of two neighbours whatever the order in the file; negative z counts by |z|",
          sel_([(3, 100, *A_, 5.6, .3), (3, 400_000, *A_, -9, .3)]) == [(3, 400_000)] and sel_([(3, 400_000, *A_, -9, .3), (3, 100, *A_, 5.6, .3)]) == [(3, 400_000)])
    check("pruning is per chromosome (same position on two chromosomes: both kept)", sel_([(1, 500, *A_, 9, .3), (2, 500, *A_, 8, .3), (22, 500, *A_, 7, .3)]) == [(1, 500), (2, 500), (22, 500)])
    check("MHC window is chr6 25,000,000 to 34,000,000 inclusive: 24,999,999 and 34,000,001 kept; 25,000,000, 34,000,000, 30,000,000 removed; chr7 at 30 Mb kept",
          sel_([(6, 24_999_999, *A_, 9, .3)]) == [(6, 24_999_999)] and sel_([(6, 34_000_001, *A_, 9, .3)]) == [(6, 34_000_001)] and sel_([(6, 25_000_000, *A_, 9, .3)]) == []
          and sel_([(6, 34_000_000, *A_, 9, .3)]) == [] and sel_([(6, 30_000_000, *A_, 9, .3)]) == [] and sel_([(7, 30_000_000, *A_, 9, .3)]) == [(7, 30_000_000)])
    check("allele frequency window [0.01, 0.99] inclusive; chromosome 1 to 22 only; |z| >= 5.4517 on either sign",
          sel_([(1, 1, *A_, 9, .005)]) == [] and sel_([(1, 1, *A_, 9, .995)]) == [] and sel_([(1, 1, *A_, 9, .0099)]) == [] and sel_([(1, 1, *A_, 9, .01)]) == [(1, 1)] and sel_([(1, 1, *A_, 9, .99)]) == [(1, 1)]
          and sel_([(23, 1, *A_, 9, .3)]) == [] and sel_([(0, 1, *A_, 9, .3)]) == [] and sel_([(22, 1, *A_, 9, .3)]) == [(22, 1)]
          and sel_([(1, 1, *A_, -6, .3)]) == [(1, 1)] and sel_([(1, 1, *A_, 5.4516, .3)]) == [] and sel_([(1, 1, *A_, 5.4518, .3)]) == [(1, 1)] and sel_([(1, 1, *A_, -5.4516, .3)]) == [])
    check("alleles: only single A, C, G, T letters (indel, N, - removed)", sel_([(1, 1, "A", "AT", 9, .3)]) == [] and sel_([(1, 1, "N", "A", 9, .3)]) == [] and sel_([(1, 1, "A", "-", 9, .3)]) == [] and sel_([(1, 1, "C", "T", 9, .3)]) == [(1, 1)])
    # --- harmonisation, one scenario each
    def hz(ia, io, fi, oa, oo, fo, bo=0.5, so=0.1, co=1):
        i_ = dict(chr=np.array([1]), pos=np.array([5]), ea=np.array([ia]), oa=np.array([io]), beta=np.array([1.0]), se=np.array([1.0]), eaf=np.array([fi]))
        o_ = dict(chr=np.array([co]), pos=np.array([5]), ea=np.array([oa]), oa=np.array([oo]), beta=np.array([bo]), se=np.array([so]), eaf=np.array([fo]))
        ii_, by_, sy_, c_ = harmonise(i_, o_)
        return (float(by_[0]), float(sy_[0])) if len(ii_) else None

    cases_h = [(("A", "G", .2, "A", "G", .2), (0.5, 0.1)), (("A", "G", .2, "G", "A", .8), (-0.5, 0.1)), (("A", "G", .2, "T", "C", .2), (0.5, 0.1)), (("A", "G", .2, "C", "T", .8), (-0.5, 0.1)),
               (("A", "T", .2, "A", "T", .25), (0.5, 0.1)), (("A", "T", .2, "T", "A", .75), (-0.5, 0.1)), (("A", "T", .2, "T", "A", .25), (0.5, 0.1)), (("A", "T", .2, "A", "T", .8), (-0.5, 0.1)),
               (("A", "T", .2, "A", "T", .5), None), (("A", "T", .5, "A", "T", .2), None), (("A", "T", .41, "A", "T", .2), (0.5, 0.1)), (("A", "T", .43, "A", "T", .2), None),
               (("A", "T", .35, "A", "T", .3), (0.5, 0.1)), (("A", "T", .2, "A", "T", .43), None), (("A", "T", .2, "A", "T", .41), (0.5, 0.1)), (("A", "T", .2, "A", "T", float("nan")), None),
               (("A", "G", .2, "A", "C", .2), None), (("A", "C", .3, "T", "G", .3), (0.5, 0.1)), (("C", "G", .2, "G", "C", .8), (-0.5, 0.1)), (("A", "G", .5, "A", "G", .5), (0.5, 0.1))]
    bad_h = [(c, hz(*c), want) for c, want in cases_h if (hz(*c) is None) != (want is None) or (want is not None and (abs(hz(*c)[0] - want[0]) > 1e-12 or abs(hz(*c)[1] - want[1]) > 1e-12))]
    check("harmonisation, 20 scenarios (same, swapped, strand, strand swapped, palindromic on each side of 0.5, band edges 0.41/0.43, NaN frequency, mismatch, non-palindromic at 0.5): effect, SE and drop decision", not bad_h, str(bad_h[:3]))
    check("harmonisation: zero or negative SE, NaN or infinite beta rows are not used; a row on another chromosome at the same position is not a match",
          hz("A", "G", .2, "A", "G", .2, so=0.0) is None and hz("A", "G", .2, "A", "G", .2, so=-0.1) is None and hz("A", "G", .2, "A", "G", .2, bo=float("nan")) is None
          and hz("A", "G", .2, "A", "G", .2, bo=float("inf")) is None and hz("A", "G", .2, "A", "G", .2, co=2) is None)
    # --- readers: author column names, header check
    with tempfile.TemporaryDirectory() as t:
        pa_ = Path(t) / "a.tsv"
        pa_.write_text("CHR\tSNP\tPOS\tA1\tA2\tN\tAF1\tT\tSE_T\tBETA\tSE\tP\n1\tx\t20\tA\tG\t1\t0.3\t0\t0\t0.5\t0.1\t0.1\n2\tx\t40\tC\tT\t1\t0.4\t0\t0\t-0.7\t0.2\t0.1\n")
        rw = read_rows_at(pa_, {"1:20", "2:40"})
        check("reader accepts the author column names (CHR POS A1 A2 AF1 BETA SE; A1 is the effect allele) and maps them correctly",
              sorted(zip(rw["pos"], rw["ea"], rw["oa"], rw["beta"], rw["se"], rw["eaf"])) == [(20, "A", "G", 0.5, 0.1, 0.3), (40, "C", "T", -0.7, 0.2, 0.4)], str(rw))
        pb_ = Path(t) / "b.tsv"
        pb_.write_text("chromosome\tbase_pair_location\teffect_allele\tother_allele\tbeta\tstandard_error\teffect_allele_frequency\n1\tNA\tA\tG\t1\t1\t.3\n1\t20\tA\tG\tNA\t1\t.3\n1\t30\tA\tG\t1\t0.5\t.3\n")
        rb = read_rows_at(pb_, {"1:20", "1:30"})
        check("reader: a missing position does not break the key (no '20.0' keys); a missing beta is read as NaN and later dropped by the harmonisation", sorted(rb["pos"]) == [20, 30] and int(np.isnan(rb["beta"]).sum()) == 1, str(rb))
        pc_ = Path(t) / "c.tsv"
        pc_.write_text("chromosome\tbase_pair_location\teffect_allele\tother_allele\tbeta\tstandard_error\teffect_allele_frequency\n1\t20\tA\tG\t.\tx\t-\n1\t30\tA\tG\t0.5\t0.1\t0.3\n")
        rc_ = read_rows_at(pc_, {"1:20", "1:30"})
        check("reader: non-numeric junk in a number column ('.', 'x', '-') becomes NaN and does not break the file", len(rc_["pos"]) == 2 and int(np.isnan(rc_["beta"]).sum()) == 1 and int(np.isnan(rc_["se"]).sum()) == 1 and int(np.isnan(rc_["eaf"]).sum()) == 1, str(rc_))
        check("colmap: all seven canonical columns found by the GWAS-SSF names; a missing one reported", colmap(COLS)[1] == [] and colmap([c for c in COLS if c != "beta"])[1] == ["beta"])
    # --- whole worlds: independent recomputation of everything printed
    wd = make_world(np.random.default_rng(31), theta=H1)
    lines_w: list[str] = []
    rw_ = analyse(wd, CFG_T, np.random.default_rng(32), say_=lines_w.append)
    txt_w = "\n".join(lines_w)
    ind = {}
    for ln in OUTCOMES:
        o_ = wd["outs"][ln]["lym"]
        ind[ln] = ref_ivw(wd["ins"]["lym"]["beta"][o_["idx"]], o_["by"], o_["sy"])[:2]

    def ref_contrast(a_names, b_names):
        def pl(names):
            w_ = np.array([1 / ind[n][1] ** 2 for n in names])
            return float(sum(ind[n][0] * w for n, w in zip(names, w_)) / w_.sum()), float(1 / np.sqrt(w_.sum()))
        (ta, sa), (tb, sb) = pl(a_names), pl(b_names)
        return ta - tb, float(np.sqrt(sa ** 2 + sb ** 2))

    dA, sA = ref_contrast(["mel", "lymph"], ["lung", "crc", "brc", "pro"])
    dL, sL = ref_contrast(["mel", "lymph"], ["lung"])
    dR, sR = ref_contrast(["mel", "lymph", "dlbcl", "fl"], ["lung", "crc", "brc", "pro"])
    pA, pL = float(norm.cdf(dA / sA)), float(norm.cdf(dL / sL))
    hA = sorted([pA, pL])
    adjA = [min(1.0, 2 * hA[0]), min(1.0, max(2 * hA[0], hA[1]))]
    adj_ref = {pA: adjA[0] if pA <= pL else adjA[1], pL: adjA[0] if pL < pA else adjA[1]}
    check("primary contrasts recomputed independently: D_all, D_lung (strong versus lung alone), their SDs, the one-sided p-values and the Holm-adjusted p-values (res and printed)",
          rw_["verdict"] is not None and abs(rw_["D_all"][0] - dA) < 1e-9 and abs(rw_["D_all"][1] - sA) < 1e-9 and abs(rw_["D_lung"][0] - dL) < 1e-9 and abs(rw_["D_lung"][1] - sL) < 1e-9
          and abs(rw_["D"][0] - dA) < 1e-9 and abs(rw_["p_one_sided"][0] - pA) < 1e-9 and abs(rw_["p_one_sided"][1] - pL) < 1e-9
          and abs(rw_["p_holm"][0] - adj_ref[pA]) < 1e-9 and abs(rw_["p_holm"][1] - adj_ref[pL]) < 1e-9
          and f"PRIMARY D_all: IVW D {dA:+.3f} (SE {sA:.3f})" in txt_w and f"PRIMARY D_lung: IVW D {dL:+.3f} (SE {sL:.3f})" in txt_w, f"{rw_.get('D_all')} {dA} {sA} {dL} {sL}")
    check("read-out contrast with DLBCL and FL added is recomputed independently", abs(rw_["D_readout"][0] - dR) < 1e-9 and abs(rw_["D_readout"][1] - sR) < 1e-9 and f"D {dR:+.3f} (SE {sR:.3f})" in txt_w, f"{rw_.get('D_readout')} {dR}")
    mk_ = wd["haem_mask"]["lym"]
    ind_h = {}
    for ln in PRIMARY_LINES + ["cll"]:
        o_ = wd["outs"][ln]["lym"]
        keep_ = ~mk_[o_["idx"]]
        ind_h[ln] = ref_ivw(wd["ins"]["lym"]["beta"][o_["idx"]][keep_], o_["by"][keep_], o_["sy"][keep_])[:2]

    def ref_c2(a_names, b_names):
        def pl(names):
            w_ = np.array([1 / ind_h[n][1] ** 2 for n in names])
            return float(sum(ind_h[n][0] * w for n, w in zip(names, w_)) / w_.sum()), float(1 / np.sqrt(w_.sum()))
        (ta, sa), (tb, sb) = pl(a_names), pl(b_names)
        return ta - tb, float(np.sqrt(sa ** 2 + sb ** 2))
    dH, sH = ref_c2(["mel", "lymph"], ["lung", "crc", "brc", "pro"])
    check("haematopoietic-locus read-out: the number removed is the mask size and D_all without those instruments is recomputed independently",
          rw_["haem_n"] == int(mk_.sum()) and abs(rw_["haem_D"][0] - dH) < 1e-9 and abs(rw_["haem_D"][1] - sH) < 1e-9 and f"{int(mk_.sum())} of {len(mk_)} lymphocyte instruments lie within 500 kb" in txt_w, f"{rw_.get('haem_D')} {dH}")
    hm_ = haem_mask(np.array([1, 1, 1, 2, 3]), np.array([1_000_000, 1_500_000, 1_500_001, 1_000_000, 5]), np.array([1, 3]), np.array([2_000_000, 5]))
    check("haematopoietic window: same position on another chromosome is not a hit", list(haem_mask(np.array([2]), np.array([2_000_000]), np.array([1]), np.array([2_000_000]))) == [False]
          and list(haem_mask(np.array([1]), np.array([2_000_000]), np.array([1]), np.array([2_000_000]))) == [True])
    check("haematopoietic window: 500,000 bp inclusive, same chromosome only", list(hm_) == [False, True, True, False, True] and list(haem_mask(np.array([1]), np.array([1_000_000]), np.array([1]), np.array([1_500_000]))) == [True]
          and list(haem_mask(np.array([1]), np.array([1_000_000]), np.array([1]), np.array([1_500_001]))) == [False] and list(haem_mask(np.array([1]), np.array([1]), np.array([]), np.array([]))) == [False])
    m_k2 = re.search(r"K2 instruments lym: (\d+) \(floor 300\) F mean ([0-9.]+) sum 2f\(1-f\)b\^2 ([0-9.]+)", txt_w)
    zl = wd["ins"]["lym"]["beta"] / wd["ins"]["lym"]["se"]
    r2l = float((2 * wd["ins"]["lym"]["eaf"] * (1 - wd["ins"]["lym"]["eaf"]) * wd["ins"]["lym"]["beta"] ** 2).sum())
    check("K2 prints the instrument count, the mean F (z squared) and the variance explained, each equal to an independent computation",
          m_k2 is not None and int(m_k2.group(1)) == 400 and abs(float(m_k2.group(2)) - float((zl ** 2).mean())) < 0.06 and abs(float(m_k2.group(3)) - r2l) < 6e-5, f"{m_k2.groups() if m_k2 else None} {zl.var()} {r2l}")
    ratios = [float(x) for x in re.findall(r"K1 SE scale exposure \w+: median realised SE / SE expected from its sample size = ([0-9.]+)", txt_w)]
    check("K1 exposure SE ratio is 1.00 in a world built with exactly the expected SEs (quantitative and case-control formulas)", len(ratios) == 4 and all(abs(x - 1.0) < 0.02 for x in ratios), str(ratios))
    ratios_o = [float(x) for x in re.findall(r"K1 SE scale \w+: median realised SE / SE expected from [0-9,]+ cases, [0-9,]+ controls = ([0-9.]+)", txt_w)]
    check("K1 outcome SE ratio is 1.00 in a world built with exactly the expected SEs, for all nine lines", len(ratios_o) == 9 and all(abs(x - 1.0) < 0.02 for x in ratios_o), str(ratios_o))
    check("each printed Cochran Q p-value is the chi-square tail of the printed Q on k-1 degrees of freedom",
          all(abs(np.log(float(pq) / max(chi2.sf(float(qq), int(kk) - 1), 1e-300))) < 0.05 or float(pq) < 1e-6 for kk, qq, pq in re.findall(r"k (\d+), Cochran Q ([0-9.]+) \(p ([0-9.e+-]+)\)", txt_w)) and len(re.findall(r"Cochran Q", txt_w)) == 9, "")
    le_ = line_estimates(wd, "lym", ["mel"], CFG_T, np.random.default_rng(1))["mel"]
    sm_ = make_world(np.random.default_rng(9), k=dict(lym=9, plt=500, rbc=450, smk=60))
    le9 = line_estimates(sm_, "lym", ["mel"], CFG_T, np.random.default_rng(1))["mel"]
    check("robust estimators (weighted median, Egger, leave-one-out) are computed from 10 instruments and not from 9", all(x in le_ for x in ("wm", "egger", "loo")) and not any(x in le9 for x in ("wm", "egger", "loo")))
    # --- the power gate against an independent simulation (mid-range power: sensitive to alpha, tau, the planted effect and the test)
    def ref_gate(wdat, sz, B, seed):
        rg_ = np.random.default_rng(seed)
        f_, g_ = wdat["ins"]["lym"]["eaf"], wdat["ins"]["lym"]["beta"]
        res_ = {"all": 0, "lung": 0, "cll": 0, "smk": 0}
        for _ in range(B):
            est_ = {}
            for ln in ("mel", "lymph", "lung", "crc", "brc", "pro"):
                nc_, nk_ = sz[ln][1], sz[ln][2]
                se_ = 1 / np.sqrt(2 * f_ * (1 - f_) * nc_ * nk_ / (nc_ + nk_))
                eff = np.log(0.84) if ln in ("mel", "lymph") else 0.0
                by_ = eff * g_ + rg_.normal(0, 0.5 * np.median(se_), len(g_)) + rg_.normal(0, se_)
                est_[ln] = ref_ivw(g_, by_, se_)[:2]

            def pl_(names):
                w_ = np.array([1 / est_[n][1] ** 2 for n in names])
                return float(sum(est_[n][0] * w for n, w in zip(names, w_)) / w_.sum()), float(1 / np.sqrt(w_.sum()))
            for key, weak in (("all", ["lung", "crc", "brc", "pro"]), ("lung", ["lung"])):
                (ta, sa), (tb, sb) = pl_(["mel", "lymph"]), pl_(weak)
                z_ = (ta - tb) / np.sqrt(sa ** 2 + sb ** 2)
                res_[key] += z_ < -1.959964
            nc_, nk_ = sz["cll"][1], sz["cll"][2]
            se_ = 1 / np.sqrt(2 * f_ * (1 - f_) * nc_ * nk_ / (nc_ + nk_))
            by_ = np.log(1.25) * g_ + rg_.normal(0, 0.5 * np.median(se_), len(g_)) + rg_.normal(0, se_)
            t_, s_ = ref_ivw(g_, by_, se_)[:2]
            res_["cll"] += t_ / s_ > 1.644854
            fs_, gs_ = wdat["ins"]["smk"]["eaf"], wdat["ins"]["smk"]["beta"]
            nc_, nk_ = sz["lung"][1], sz["lung"][2]
            se_ = 1 / np.sqrt(2 * fs_ * (1 - fs_) * nc_ * nk_ / (nc_ + nk_))
            by_ = np.log(2.0) * gs_ + rg_.normal(0, 0.5 * np.median(se_), len(gs_)) + rg_.normal(0, se_)
            t_, s_ = ref_ivw(gs_, by_, se_)[:2]
            res_["smk"] += t_ / s_ > 1.644854
        return {k: v / B for k, v in res_.items()}

    wg = make_world(np.random.default_rng(5), theta=H1)
    sz3 = {l: (v[0], max(30, v[1] // 3), max(300, v[2] // 3), v[3]) for l, v in OUTCOMES.items()}
    sz4 = dict(sz3, lung=(OUTCOMES["lung"][0], 29266 // 70, 56450 // 70, "weak"))
    pg_ = power_gates(wg, dict(CFG_T, n_gate=2500), np.random.default_rng(3), sz3)
    pr_ = ref_gate(wg, sz3, 2500, 8)
    rb2_ = np.random.default_rng(12)
    wg_r = {**wg, "outs": {l: {t: dict(idx=v["idx"], by=rb2_.normal(0, 1e6, len(v["by"])), sy=v["sy"]) for t, v in tt.items()} for l, tt in wg["outs"].items()}}
    check("P0 at mid-range powers (not saturated): the power gates give exactly the same numbers with every outcome beta replaced by huge random values", power_gates(wg_r, dict(CFG_T, n_gate=2500), np.random.default_rng(3), sz3) == pg_)
    pg4 = power_gates(wg, dict(CFG_T, n_gate=2500), np.random.default_rng(4), sz4)
    pr4 = ref_gate(wg, sz4, 2500, 9)
    check("the power gate agrees with an independent simulation (all, lung contrast, CLL within 0.06 at a design with mid-range powers; smoking at a second design): it detects a changed alpha, tau, planted effect or test",
          all(abs(pg_[k] - pr_[k]) < 0.06 for k in ("all", "lung", "cll")) and abs(pg4["smk"] - pr4["smk"]) < 0.06 and all(0.15 < pr_[k] < 0.9 for k in ("all", "lung", "cll")) and 0.15 < pr4["smk"] < 0.9,
          f"{pg_} {pr_} {pg4['smk']} {pr4['smk']}")
    # --- more failing worlds, each safeguard on every line
    def stops2(seed, which, text, **kw):
        r, txt = run_world(seed, **kw)
        outs_all.append(txt)
        return r["stopped"] == which and r["verdict"] is None and (text in txt), (r["stopped"], txt[-200:])

    for i_, ln in enumerate(PRIMARY_LINES + ["cll"]):
        c, d_ = stops2(600 + i_, "K1", f"K1 SE scale {ln}: ", theta=H1, se_mult={ln: 3.0})
        c2, d2_ = stops2(620 + i_, "K1", f"K1 SE scale {ln}: ", theta=H1, se_mult={ln: 0.5})
        check(f"K1: SE of the {ln} line 3 times or half of the expected one -> UNINFORMATIVE (a gate for every primary line and the CLL line)", c and c2, str((d_, d2_)))
    c, d_ = stops2(640, "K2", "K2 coverage cll", theta=H1, cover={"cll": 0.5})
    check("K2: coverage of the CLL line under 80 % -> UNINFORMATIVE", c, str(d_))
    okcov = all(run_world(650 + i_, theta=H1, cover={ln: 0.85})[0]["stopped"] is None for i_, ln in enumerate(PRIMARY_LINES + ["cll"]))
    check("K2: coverage of 85 % is not a failure, for every primary line and CLL (floor 80 %)", okcov)
    for i_, ln in enumerate(PRIMARY_LINES + ["cll"]):
        c, d_ = stops2(660 + i_, "K2", f"K2 coverage {ln}", theta=H1, cover={ln: 0.7})
        check(f"K2: coverage of the {ln} line at 70 % -> UNINFORMATIVE", c, str(d_))
    wx = make_world(np.random.default_rng(41), theta=H1)
    wx["outs"]["lung"]["smk"] = dict(idx=wx["outs"]["lung"]["smk"]["idx"][:5], by=wx["outs"]["lung"]["smk"]["by"][:5], sy=wx["outs"]["lung"]["smk"]["sy"][:5])
    lw_: list[str] = []
    rx_ = analyse(wx, CFG_T, np.random.default_rng(1), say_=lw_.append)
    check("K2 technical floor: fewer than 10 harmonised smoking instruments at lung -> UNINFORMATIVE (not a crash in the weighted median)", rx_["stopped"] == "K2" and "K2 harmonised instruments smk at lung: 5" in "\n".join(lw_), "\n".join(lw_)[-200:])
    for tg in ("plt", "rbc"):
        wy = make_world(np.random.default_rng(42), theta=H1)
        o_ = wy["outs"]["crc"][tg]
        wy["outs"]["crc"][tg] = dict(idx=o_["idx"][:4], by=o_["by"][:4], sy=o_["sy"][:4])
        lw_ = []
        ry_ = analyse(wy, CFG_T, np.random.default_rng(1), say_=lw_.append)
        check(f"K2 technical floor: fewer than 10 harmonised {tg} instruments at a primary line -> UNINFORMATIVE", ry_["stopped"] == "K2" and f"K2 harmonised instruments {tg} at crc: 4" in "\n".join(lw_))
    for tag_, nm_, th_ in (("plt", "platelet", {("mel", "plt"): THETA_S, ("lymph", "plt"): THETA_S}), ("rbc", "red-cell", {("mel", "rbc"): THETA_S, ("lymph", "rbc"): THETA_S})):
        c, d_ = stops2(700 + len(tag_), "KA", f"KA3 negative-control exposure {nm_}", theta=H1 | th_)
        txt_ = outs_all[-1]
        check(f"KA3 fails for the {nm_} exposure alone (contrast planted on that exposure only)", c and "FAILED" in txt_.split(f"KA3 negative-control exposure {nm_}")[1].split("\n")[0] and "PASS" in txt_.split("KA3 negative-control exposure " + ("red-cell" if nm_ == "platelet" else "platelet"))[1].split("\n")[0], str(d_))
    for i_, ln in enumerate(("crc", "brc", "pro")):
        c, d_ = stops2(720 + i_, "KA", "KA4 negative-control outcome", theta=H1 | {(ln, "lym"): 0.9})
        check(f"KA4 fails when the {ln} line alone departs from the other weak lines (the placebo reference holds all three)", c and "FAILED" in outs_all[-1].split("KA4 negative-control outcome")[1].split("\n")[0], str(d_))
    # --- Holm really decides: raw one-sided p about 0.04 on D_all, 0.11 on D_lung -> adjusted 0.08, not rejected, no CONFIRMED
    r_h, txt_h = run_world(1046, theta=H1 | {(l, "lym"): THETA_S * 0.45 for l in STRONG})
    check("Holm decides the verdict: a raw p of 0.039 with D_lung at 0.11 is adjusted to 0.078 and is not rejected (no CONFIRMED, no 'IVW significant')",
          r_h["verdict"] is not None and 0.03 < r_h["p_one_sided"][0] < 0.05 and r_h["p_holm"][0] > 0.05 and not r_h["verdict"].startswith("CONFIRMED") and "IVW significant" not in r_h["verdict"]
          and "Holm decision at 0.05: not rejected" in txt_h, f"{r_h.get('p_one_sided')} {r_h.get('p_holm')} {r_h.get('verdict')}")
    # --- run-level guards added
    with tempfile.TemporaryDirectory() as t:
        root = Path(t)
        for sub in ("sim", "data"):
            (root / sub).mkdir()
        check("a missing results folder beside sim/ exits with code 2", quiet(main, [str(root / "data")], here=root / "sim") == 2)
        (root / "results").mkdir()
        cwd0 = os.getcwd()
        os.chdir(root)
        try:
            (root / "-opt").mkdir()
            opt_ok = parse(["-opt"]) is None and parse(["--selftest", "--selftest"]) is None
        finally:
            os.chdir(cwd0)
        check("an existing directory whose name starts with '-' is refused (no option-like argument)", opt_ok)
    with tempfile.TemporaryDirectory() as t:
        root = Path(t)
        for sub in ("sim", "results", "data"):
            (root / sub).mkdir()
        rng = np.random.default_rng(81)
        cfg = write_world_files(root / "data", make_world(rng, theta=H1), rng)
        import io
        import contextlib
        # a header without the registered columns (same size as registered): the command stops with exit 2 BEFORE the one-run log exists
        pbad = root / "data" / OUTCOMES["mel"][0]
        import gzip
        with gzip.open(pbad, "wt") as fh:
            fh.write("a\tb\tc\n1\t2\t3\n")
        cfg = dict(cfg, out_bytes=dict(cfg["out_bytes"], mel=pbad.stat().st_size))
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code_h = main([str(root / "data")], here=root / "sim", cfg=cfg)
        out_h = buf.getvalue()
        check("header check: an outcome file whose header lacks the registered columns stops the command with exit 2, names the file and the columns, shows no directory and creates no log (the one run is not consumed)",
              code_h == 2 and not (root / "results" / LOG).exists() and OUTCOMES["mel"][0] in out_h and "missing columns" in out_h and "chromosome" in out_h and str(root) not in out_h and "not started" in out_h, out_h[-300:])
    with tempfile.TemporaryDirectory() as t:
        root = Path(t)
        for sub in ("sim", "results", "data"):
            (root / sub).mkdir()
        rng = np.random.default_rng(82)
        cfg = write_world_files(root / "data", make_world(rng, theta=H1), rng)
        (root / "data" / OUTCOMES["fl"][0]).write_text("short")
        code = quiet(main, [str(root / "data")], here=root / "sim", cfg=cfg)
        log_text = (root / "results" / LOG).read_text()
        check("K1: the wrong-size file is reported FAILED on its own line, the others ok", code == 0 and re.search(r"K1 file fl: .* -> FAILED", log_text) is not None and log_text.count("-> ok") == 12, log_text[-400:])
    with tempfile.TemporaryDirectory() as t:
        root = Path(t)
        for sub in ("sim", "results", "data"):
            (root / sub).mkdir()
        rng = np.random.default_rng(83)
        cfg = write_world_files(root / "data", make_world(rng, theta=H1), rng)
        os.unlink(root / "data" / EXPOSURES["plt"])
        code = quiet(main, [str(root / "data")], here=root / "sim", cfg=cfg)
        log_text = (root / "results" / LOG).read_text()
        check("K1: a missing file -> UNINFORMATIVE (exit 0, no analysis), the line says None bytes and FAILED", code == 0 and "E46: UNINFORMATIVE (safeguard K1 failed" in log_text and "-> FAILED" in log_text and "K2" not in log_text, log_text[-300:])
    # --- files, arguments, one run, error path
    with tempfile.TemporaryDirectory() as t:
        root = Path(t)
        for sub in ("sim", "results", "data"):
            (root / sub).mkdir()
        rng = np.random.default_rng(77)
        world = make_world(rng, theta=H1)
        cfg = write_world_files(root / "data", world, rng)
        bad_args = [[], ["--selftest", str(root / "data")], ["--run", str(root / "data")], [str(root / "data"), "x"], [str(root / "missing")], ["--selfest"]]
        codes = [quiet(main, a, here=root / "sim", cfg=cfg) for a in bad_args]
        check("a refused command line exits with code 2 and writes nothing", codes == [2] * len(bad_args) and not (root / "results" / LOG).exists(), str(codes))
        code = quiet(main, [str(root / "data")], here=root / "sim", cfg=cfg)
        log_text = (root / "results" / LOG).read_text()
        check("end to end on made-up files (gz and plain, alleles swapped and strand-flipped): exit 0, a verdict line, no directory, no 'started' line",
              code == 0 and re.search(r"^E46: (CONFIRMED|NOT CONFIRMED|REFUTED|UNINFORMATIVE)", log_text, re.M) is not None and str(root) not in log_text and "/home" not in log_text
              and "THE RUN HAS STARTED" not in log_text, log_text[-400:])
        check("end to end: the planted contrast is recovered through the file readers and harmonisation (CONFIRMED)", "E46: CONFIRMED" in log_text, log_text[-600:])
        check("end to end: K1 file checks printed for the 4 exposure and 9 outcome files", log_text.count("K1 file ") == 13 and log_text.count("-> ok") >= 13)
        before = log_text
        code3 = quiet(main, [str(root / "data")], here=root / "sim", cfg=cfg)
        check("one run: a second launch stops with exit code 3 and leaves the log as it was", code3 == 3 and (root / "results" / LOG).read_text() == before)
    with tempfile.TemporaryDirectory() as t:
        root = Path(t)
        for sub in ("sim", "results", "data"):
            (root / sub).mkdir()
        rng = np.random.default_rng(78)
        cfg = write_world_files(root / "data", make_world(rng, theta=H1), rng)
        (root / "data" / EXPOSURES["rbc"]).write_bytes(b"x" * cfg["exp_bytes"]["rbc"])        # same size, not a gzip file: reading fails
        code = quiet(main, [str(root / "data")], here=root / "sim", cfg=cfg)
        log_text = (root / "results" / LOG).read_text()
        check("error path: a corrupt file makes the log end with 'E46: UNINFORMATIVE (the run stopped on an error', exit code 1, no directory in the log",
              code == 1 and "E46: UNINFORMATIVE (the run stopped on an error" in log_text.strip().split("\n")[-1] and str(root) not in log_text and "/home" not in log_text and "/tmp" not in log_text, log_text[-300:])
    with tempfile.TemporaryDirectory() as t:
        root = Path(t)
        for sub in ("sim", "results", "data"):
            (root / sub).mkdir()
        rng = np.random.default_rng(79)
        cfg = write_world_files(root / "data", make_world(rng, theta=H1), rng)
        (root / "data" / OUTCOMES["fl"][0]).write_text("short")                                # size differs from the registered size
        code = quiet(main, [str(root / "data")], here=root / "sim", cfg=cfg)
        log_text = (root / "results" / LOG).read_text()
        check("K1: a file whose size differs from the registered size -> UNINFORMATIVE (exit 0, no analysis)", code == 0 and "E46: UNINFORMATIVE (safeguard K1 failed" in log_text and "K2" not in log_text, log_text[-300:])
    print(f"  processor time of the self-test: {(time.process_time() - clock) / 60:.1f} minutes")
    n_ok = sum(ok.values())
    print("SELFTEST", "PASS" if all(ok.values()) else "FAIL", f"({n_ok} of {len(ok)} checks)")
    OUT.clear()
    return 0 if all(ok.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
