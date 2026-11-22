#!/usr/bin/env python3
"""E28 — do blood clones in one person slow each other down by the amount a well-mixed pool predicts?

Pre-registration: protocol/PREREG-E28-clone-competition.md

Data (not redistributed; Fabre et al., Nature 2022, doi 10.1038/s41586-022-04785-z, supplementary tables):
  fabre/MOESM5.xlsx    Supplementary Table 2   fraction of mutated reads (VAF) of each mutation at each visit
  fabre/MOESM11.xlsx   Supplementary Table 8   the 621 clones (person, site) that are the units of this test
  fabre/MOESM15.xlsx   Supplementary Table 12a samples sequenced three times (noise of one measurement)

The algebra. In a well-mixed pool with wild-type fitness 0, clone i with advantage s_i has
d ln x_i/dt = s_i - W(t). The wild type has d ln(1 - X)/dt = -W(t), X the summed fraction of all clones.
So ln(x_i / (1 - X)) is a straight line in age with slope s_i, whatever the visits. With X_-i = X - x_i:
    y_i = slope on age of ln( x_i (1 - X_-i) / (1 - X) )        corrected growth
    L_i = - slope on age of ln( 1 - X_-i )                      leave-one-out load
    y_i = s_i - L_i  exactly.
y_i + L_i is the slope of ln(x_i / (1 - X)) by construction, in any world. The test is therefore whether the
plain growth of a clone falls when the other clones grow, or does not.
The slope b of y on L is -1.000 only when s_i is the same for all clones of a gene group. With a spread of
advantages a pool gives a steeper slope (a fast clone slows the others, so its own load is smaller), and clones
blind to each other give a positive one. Both are measured in the self-test; the verdict compares b with the
slope b* that a simulated pool returns through the same pipeline, not with -1.

Usage:  python3 -P sim/clone_competition.py --selftest
        python3 -P sim/clone_competition.py            (one run)
"""
from __future__ import annotations

import hashlib
import os
import re
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "cellmodel"))
import clone_growth_measured as e22  # noqa: E402

DATA = os.environ.get("ELENCHUS_CLONES", "/mnt/data/xdev-cache/elenchus-geo/clones")
SHA = {"fabre/MOESM5.xlsx": "302e01e3fee1abc42de8af66bf2230b1460d20b3b9962797293b31604e84e1ba",
       "fabre/MOESM11.xlsx": "c7d05031aaaf8298b2525b3a5489c2620e78e31e16c1eba006d3ab719ea4fedc",
       "fabre/MOESM15.xlsx": "3995946b11ea26791883328f4010413506e9318116504b373eadc48f9bf3bedb"}
LOG = "clone_competition_log.txt"
SEED = 28
NBOOT, N_NULL, N_COH = 2000, 2000, 500        # resamples of people ; null loops ; simulated cohorts per depth
POWER_FLOOR = 0.80
DEPTHS = (500, 1000, 2000)                    # assumed reads per site ; the article gives a mean of 1,065
GATE_DEPTHS = (500, 1000)                     # the power floor binds at the depths not above the article's mean
CAP = 0.90                                    # a person is left out if the summed fraction passes this at any visit
TWIN = (0.80, 1.25)                           # two mutations whose fractions stay in this ratio at 3 visits or more: possibly one clone
MIN_GROUP = 5                                 # genes with fewer clones are pooled
DETECT = 0.002                                # assumed smallest reported VAF (simulation only)
HIDDEN, DUP = 1.0, 0.05                       # planted defects: unlisted clones per person (Poisson mean) ; share of people with one clone listed twice
CV_FOLDS, CV_MARGIN = 10, 2.0
E22_MEDIAN, E22_N = 0.069, 791
M11_COUNTS = (621, 287, 176, 510)             # clones, people, people with at least two clones, their clones
# simulated design: read from the tables as counts only, or from the article
N_CLONES = {2: 87, 3: 47, 4: 27, 5: 8, 6: 4, 7: 1, 8: 2}                   # MOESM11: people by number of clones
N_VISITS = {2: 7, 3: 42, 4: 66, 5: 61}                                     # those people by number of visits
GENE_N = {"TET2": 212, "DNMT3A": 187, "PPM1D": 32, "TP53": 32, "SF3B1": 31, "ASXL1": 26, "CBL": 25, "BRCC3": 12, "SRSF2": 12,
          "CTCF": 10, "KRAS": 8, "U2AF1": 8, "GNB1": 7, "JAK2": 7, "PTPN11": 7, "IDH2": 3, "IDH1": 2}
S_MEAN = {"DNMT3A": 0.05, "TP53": 0.05, "TET2": 0.10, "ASXL1": 0.10, "PPM1D": 0.10, "SF3B1": 0.10,
          "SRSF2": 0.175, "PTPN11": 0.175, "U2AF1": 0.175}                 # per year, article text ; other genes 0.10
S_OTHER, S_SD = 0.10, 0.05                                                 # spread between clones of one mutation, article text
SIZE_MU, SIZE_SD, SIZE_PERSON_SD = np.log(0.020), 1.2, 0.9                 # clone fraction at the middle visit (log-normal)
OUT = []


def say(s=""):
    print(s, flush=True)
    OUT.append(s)


# ---------------------------------------------------------------- reading
def table(path, sheet, key):
    rows = [r for r in e22.read_xlsx(path)[sheet] if any(c != "" for c in r)]
    hi = next(i for i, r in enumerate(rows) if key in r)
    off = rows[hi].index(key)
    h = [c for c in rows[hi] if c != ""]
    return [dict(zip(h, (r + [""] * 60)[off:off + len(h)])) for r in rows[hi + 1:]]


def tokens(label):
    return [t[2:] if t.startswith("p.") else t for t in re.split(r"[:;,]", label)]


def shape(p):
    m = re.fullmatch(r"([A-Z])(\d+)(.+)", p)
    return (m.group(1), m.group(3)) if m else None


def match_site(site, cands):
    """MOESM11 site label -> the keys of the person's MOESM5 mutations of that gene that carry it.
    cands: [(key, protein)]. Exact label first; else same residues with another numbering of the protein."""
    label = site.split("-", 1)[1] if "-" in site else site
    T = tokens(label)
    hit = [k for k, prot in cands if (prot[2:] if prot.startswith("p.") else prot) in T]
    if not hit and shape(label):
        hit = [k for k, prot in cands if shape(prot[2:] if prot.startswith("p.") else prot) == shape(label)]
    return hit


def fraction(vaf, on_x, sex):
    """fraction of cells carrying the mutation: 2 x VAF ; VAF itself on the X chromosome of a man."""
    return np.asarray(vaf, float) * (1.0 if (on_x and sex == "M") else 2.0)


def read_people(p5, p11):
    """-> (people, counts). A person: {pid, sex, ages, clones: [{gene, site, x (fraction per visit), unit}]}.
    unit = the mutation is one of the MOESM11 clones ; other non-synonymous mutations are kept with unit False."""
    T5 = [d for d in table(p5, "Sheet 1", "Sample ID") if d["Age"] != "" and d["VAF"] != ""]
    T11 = table(p11, "historical_growth", "PID")
    mut = {}
    for d in T5:
        mut.setdefault((d["Sample ID"], d["Chromosome"], d["Start"], d["WT"], d["MT"]), []).append(d)
    by_pg = {}
    for k, v in mut.items():
        by_pg.setdefault((k[0], v[0]["Gene"]), []).append((k, v[0]["Protein"]))
    unit, n_match = {}, {0: 0, 1: 0, 2: 0}
    for d in T11:
        hit = match_site(d["Site"], by_pg.get((d["PID"], d["Gene"]), []))
        n_match[min(len(hit), 2)] += 1
        if len(hit) == 1:
            unit[hit[0]] = d["Site"]
    per = {}
    for d in T11:
        per[d["PID"]] = per.get(d["PID"], 0) + 1
    people, uneven = [], 0
    for pid in sorted(per):
        keys = [k for k in mut if k[0] == pid]
        ages = sorted({float(d["Age"]) for k in keys if k in unit for d in mut[k]})
        clones, bad = [], False
        for k in keys:
            rows = mut[k]
            if k not in unit and rows[0]["Effect"] == "Synonymous":
                continue
            a = sorted((float(d["Age"]), float(d["VAF"])) for d in rows)
            if [t for t, _ in a] != ages:
                bad = bad or k in unit
                continue
            clones.append({"gene": rows[0]["Gene"], "site": unit.get(k, "-"), "unit": k in unit,
                           "x": fraction([v for _, v in a], k[1] == "X", rows[0]["Sex"])})
        if bad:
            uneven += 1
            continue
        people.append({"pid": pid, "sex": mut[keys[0]][0]["Sex"] if keys else "", "ages": np.array(ages), "clones": clones})
    counts = {"clones": len(T11), "people": len(per), "multi": sum(v >= 2 for v in per.values()),
              "multi_clones": sum(v for v in per.values() if v >= 2), "matched_once": n_match[1], "unmatched": n_match[0],
              "ambiguous": n_match[2], "uneven": uneven, "mutations": len(mut), "observations": len(T5)}
    return people, counts


def read_replicates(p15):
    """Supplementary Table 12a -> list of arrays, the VAFs of one mutation in one sample sequenced several times."""
    g = {}
    for d in table(p15, "Sheet1", "Sample ID"):
        if d["VAF"] != "":
            g.setdefault((d["Sample ID"], d["Study Phase"], d["Chromosome"], d["Position"], d["WT"], d["MT"]), []).append(float(d["VAF"]))
    return [np.array(v) for v in g.values() if len(v) >= 2]


def replicate_depth(groups):
    """depth of a binomial draw with the same spread as the replicates: sum (R-1) v(1-v) / sum (v_r - mean)^2."""
    num = sum((len(v) - 1) * v.mean() * (1 - v.mean()) for v in groups)
    den = sum(float(np.sum((v - v.mean()) ** 2)) for v in groups)
    return float(num / den) if den > 0 else float("inf")


# ---------------------------------------------------------------- measure
def slope(t, v):
    t = np.asarray(t, float)
    v = np.asarray(v, float)
    return float(np.sum((t - t.mean()) * (v - v.mean())) / np.sum((t - t.mean()) ** 2))


def twins(xa, xb):
    both = (xa > 0) & (xb > 0)
    if both.sum() < 3:
        return False
    r = xa[both] / xb[both]
    return bool(np.all((r >= TWIN[0]) & (r <= TWIN[1])))


def prepare(people, pool="units", floor=None):
    """Exclusions, fixed before any slope. -> (kept people as {pid, ages, X (clones x visits), unit, gene}, counts).
    pool "units": the summed fraction is made of the MOESM11 clones ; "all": of every non-synonymous mutation.
    floor: fraction that replaces a zero (sensitivity read-out)."""
    c = {"start": len(people), "single": 0, "cap": 0, "twin": 0, "kept": 0, "units": 0, "left_out": 0}
    kept = []
    for p in people:
        cl = [k for k in p["clones"] if k["unit"] or pool == "all"]
        c["left_out"] += sum(not k["unit"] for k in p["clones"]) if pool == "units" else 0
        if sum(k["unit"] for k in cl) < 1 or len(cl) < 2 or len(p["ages"]) < 2:
            c["single"] += 1
            continue
        X = np.array([k["x"] for k in cl], float)
        if floor is not None:
            X = np.where(X > 0, X, floor)
        if X.sum(0).max() > CAP:
            c["cap"] += 1
            continue
        if any(twins(X[i], X[j]) for i in range(len(cl)) for j in range(i)):
            c["twin"] += 1
            continue
        kept.append({"pid": p["pid"], "ages": np.asarray(p["ages"], float), "X": X,
                     "unit": np.array([k["unit"] for k in cl]), "gene": [k["gene"] for k in cl]})
        c["kept"] += 1
        c["units"] += int(sum(k["unit"] for k in cl))
    return kept, c


def measure(kept):
    """-> arrays, one entry per unit clone with at least two detected visits: person, gene, y, L, g, n_other, sum_other, age0, xmax, zero."""
    R = {k: [] for k in ("person", "gene", "y", "L", "g", "n_other", "sum_other", "age0", "xmax", "zero")}
    for p in kept:
        t, X = p["ages"], p["X"]
        tot = X.sum(0)
        mid = len(t) // 2
        for i in np.flatnonzero(p["unit"]):
            v = X[i] > 0
            if v.sum() < 2:
                continue
            rest = tot - X[i]
            R["y"].append(slope(t[v], np.log(X[i][v] * (1 - rest[v]) / (1 - tot[v]))))
            R["L"].append(-slope(t[v], np.log(1 - rest[v])))
            R["g"].append(slope(t[v], np.log(X[i][v])))
            R["person"].append(p["pid"])
            R["gene"].append(p["gene"][i])
            R["n_other"].append(float(len(X) - 1))
            R["sum_other"].append(float(rest[mid]))
            R["age0"].append(float(t[0]))
            R["xmax"].append(float(X[i].max()))
            R["zero"].append(bool((~v).any()))
    return {k: np.array(v) for k, v in R.items()}


def measure_draft(kept):
    """the regressor as written in the draft (growth times a ratio at the middle visit): for the self-test only."""
    y, L, gene = [], [], []
    for p in kept:
        t, X = p["ages"], p["X"]
        mid = len(t) // 2
        g = np.array([slope(t, np.log(x)) for x in X])
        x = X[:, mid]
        for i in range(len(X)):
            y.append(g[i] * (1 - (x.sum() - x[i])) / (1 - x.sum()))
            L.append((np.sum(g * x) - g[i] * x[i]) / (1 - x.sum()))
            gene.append(p["gene"][i])
    return {"y": np.array(y), "L": np.array(L), "gene": np.array(gene), "person": np.arange(len(y))}


# ---------------------------------------------------------------- regression
def groups_of(gene):
    """gene -> index of its group ; genes with fewer than MIN_GROUP clones share one group."""
    names, n = np.unique(gene, return_counts=True)
    big = {g for g, k in zip(names, n) if k >= MIN_GROUP}
    lab = np.array([g if g in big else "other" for g in gene])
    u, inv = np.unique(lab, return_inverse=True)
    return inv, list(u)


def person_stats(R, z):
    """sums by person and gene group, so that a resample of people is a product of matrices."""
    grp, names = groups_of(R["gene"])
    people, pi = np.unique(R["person"], return_inverse=True)
    S = np.zeros((5, len(people), len(names)))
    for a, v in enumerate((np.ones(len(z)), R["y"], z, R["y"] * z, z * z)):
        np.add.at(S[a], (pi, grp), v)
    return S


def b_from(S):
    """within-group slope from sums of shape (5, ..., groups)."""
    n, sy, sz, syz, szz = S
    ok = n > 0
    nn = np.where(ok, n, 1.0)
    num = np.sum(np.where(ok, syz - sy * sz / nn, 0.0), -1)
    den = np.sum(np.where(ok, szz - sz * sz / nn, 0.0), -1)
    return num / np.where(den > 0, den, np.nan)


def fit(R, z=None, nboot=NBOOT, seed=SEED):
    """slope of y on z (default the load) with one level per gene group ; interval from resampled people. -> (b, lo, hi)"""
    z = R["L"] if z is None else z
    S = person_stats(R, z)
    b = float(b_from(S.sum(1)))
    rng = np.random.default_rng(seed)
    P = S.shape[1]
    Wt = rng.multinomial(P, np.full(P, 1.0 / P), size=nboot).astype(float)
    bs = b_from(np.einsum("bp,apk->abk", Wt, S))
    bs = bs[np.isfinite(bs)]
    return b, float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))


def null_loops(R, n=N_NULL, seed=SEED):
    """the loads are dealt again at random among the clones of the same gene group. -> array of null slopes"""
    grp, names = groups_of(R["gene"])
    rng = np.random.default_rng(seed + 1)
    y, L = R["y"].copy(), R["L"].copy()
    for k in range(len(names)):
        m = grp == k
        y[m] -= y[m].mean()
        L[m] -= L[m].mean()
    den = float(np.sum(L * L))
    idx = [np.flatnonzero(grp == k) for k in range(len(names))]
    out = np.empty(n)
    for r in range(n):
        Lp = L.copy()
        for ii in idx:
            Lp[ii] = L[rng.permutation(ii)]
        out[r] = np.sum(y * Lp) / den
    return out


def cv_loglik(R, z, seed=SEED):
    """ten-fold cross-validation by person: out-of-fold Gaussian log-likelihood of y = level(gene group) + b z."""
    grp, names = groups_of(R["gene"])
    people, pi = np.unique(R["person"], return_inverse=True)
    fold = np.random.default_rng(seed + 2).permutation(len(people)) % CV_FOLDS
    y, ll = R["y"], 0.0
    for f in range(CV_FOLDS):
        te = fold[pi] == f
        tr = ~te
        if te.sum() == 0 or tr.sum() < 3:
            continue
        yc, zc = y[tr].copy(), z[tr].copy()
        my, mz = {}, {}
        for k in np.unique(grp[tr]):
            m = grp[tr] == k
            my[k], mz[k] = yc[m].mean(), zc[m].mean()
            yc[m] -= my[k]
            zc[m] -= mz[k]
        den = float(np.sum(zc * zc))
        b = float(np.sum(yc * zc) / den) if den > 0 else 0.0
        s2 = max(float(np.mean((yc - b * zc) ** 2)), 1e-12)
        a0 = float(np.mean(y[tr] - b * z[tr]))
        pred = np.array([(my[k] - b * mz[k]) if k in my else a0 for k in grp[te]]) + b * z[te]
        ll += float(np.sum(-0.5 * np.log(2 * np.pi * s2) - (y[te] - pred) ** 2 / (2 * s2)))
    return ll


COMPETITORS = (("n_other", "the number of other clones"), ("sum_other", "the summed fraction of the other clones"), ("age0", "age at entry"))


def gate_part_one(R):
    """-> (pass, [(label, log-likelihood of the load minus that of the competitor)])"""
    base = cv_loglik(R, R["L"])
    d = [(lab, base - cv_loglik(R, R[k])) for k, lab in COMPETITORS]
    return all(x > CV_MARGIN for _, x in d), d


def verdict_c2(lo, hi, band):
    """band: the slopes a competition world returns through the same defects (smallest, largest)."""
    if hi < band[0] or lo > band[1]:
        return "REFUTED"
    return "CONFIRMED" if hi < 0 else "UNINFORMATIVE"


# ---------------------------------------------------------------- simulated worlds
def make_design(rng, n_people=None):
    """people with the real numbers of clones and visits ; sizes log-normal. -> [{sex, ages, clones: [(gene, on_x, anchor)]}]"""
    nc = np.repeat(list(N_CLONES), list(N_CLONES.values()))
    nv = np.repeat(list(N_VISITS), list(N_VISITS.values()))
    if n_people is not None:
        nc, nv = rng.choice(nc, n_people), rng.choice(nv, n_people)
    nc, nv = rng.permutation(nc), rng.permutation(nv)
    genes = list(GENE_N)
    pg = np.array(list(GENE_N.values()), float)
    pg /= pg.sum()
    D = []
    for a, b in zip(nc, nv):
        ages = rng.uniform(55, 85) + np.concatenate([[0.0], np.cumsum(rng.uniform(2.6, 3.8, b - 1))])
        while True:
            x = np.exp(SIZE_MU + rng.normal(0, SIZE_PERSON_SD) + rng.normal(0, SIZE_SD, a))
            if x.sum() < 0.8:
                break
        g = rng.choice(genes, a, p=pg)
        D.append({"sex": "M" if rng.random() < 0.5 else "F", "ages": ages,
                  "clones": [(str(g[i]), g[i] == "BRCC3", float(x[i])) for i in range(a)]})
    return D


def design_from(kept):
    """the design of a prepared cohort: its people, visits, genes and middle-visit fractions (no growth is read)."""
    D = []
    for p in kept:
        mid = len(p["ages"]) // 2
        cl = [(p["gene"][i], False, float(max(p["X"][i, mid], DETECT))) for i in np.flatnonzero(p["unit"])]
        D.append({"sex": "F", "ages": p["ages"], "clones": cl})
    return D


def simulate(design, world, depth, rng, defects=True, s_sd=S_SD, s_mean=None):
    """world "pool": well-mixed competition (replicator) ; "own": each clone logistic on its own, blind to the others.
    depth None: fractions seen without error. defects: unlisted clones, one clone listed twice, detection limit."""
    s_mean = S_MEAN if s_mean is None else s_mean
    people = []
    for n, d in enumerate(design):
        t = d["ages"]
        dt = t - t[len(t) // 2]
        gene = [c[0] for c in d["clones"]]
        hemi = [c[1] and d["sex"] == "M" for c in d["clones"]]
        a = np.array([c[2] for c in d["clones"]])
        k = len(a)
        if defects:
            h = np.exp(rng.normal(np.log(0.01), 1.0, rng.poisson(HIDDEN)))
            if a.sum() + h.sum() < 0.95:
                a = np.concatenate([a, h])
                gene += ["hidden"] * len(h)
                hemi += [False] * len(h)
        if a.sum() >= 0.95:
            a = a * 0.9 / a.sum()
        s = np.array([s_mean.get(g, S_OTHER) for g in gene]) + rng.normal(0, 1, len(a)) * s_sd
        if world == "pool":
            num = (a / (1 - a.sum()))[:, None] * np.exp(s[:, None] * dt[None, :])
            x = num / (1 + num.sum(0))
        else:
            o = (a / (1 - a))[:, None] * np.exp(s[:, None] * dt[None, :])
            x = o / (1 + o)
        unit = [True] * k + [False] * (len(a) - k)
        if defects and rng.random() < DUP:
            j = int(rng.integers(k))
            x = np.vstack([x, x[j]])
            gene.append(gene[j])
            hemi.append(hemi[j])
            unit.append(True)
        if depth is not None:
            ploidy = np.where(np.array(hemi), 1.0, 2.0)[:, None]
            nread = np.maximum(50, np.round(depth * np.exp(rng.normal(0, 0.3, x.shape)))).astype(int)
            vaf = rng.binomial(nread, np.clip(x / ploidy, 0, 1)) / nread
            vaf[vaf < DETECT] = 0.0
            x = vaf * ploidy
        clones = [{"gene": gene[i], "site": "-", "unit": unit[i], "x": x[i]} for i in range(len(x)) if x[i].max() > 0]
        people.append({"pid": "S%04d" % n, "sex": d["sex"], "ages": t, "clones": clones})
    return people


def one_cohort(design, world, depth, rng, nboot, with_gate=True):
    R = measure(prepare(simulate(design, world, depth, rng))[0])
    b, lo, hi = fit(R, nboot=nboot, seed=int(rng.integers(1 << 30)))
    return b, lo, hi, (gate_part_one(R)[0] if with_gate else False), len(R["y"])


def scan(design, world, depths, n_coh, nboot, seed, with_gate=True):
    """-> {depth: (share of cohorts with the whole interval below 0, median b, share passing the Part I gate, median clones)}"""
    out = {}
    for depth in depths:
        rng = np.random.default_rng([seed, depth])
        r = np.array([one_cohort(design, world, depth, rng, nboot, with_gate) for _ in range(n_coh)], float)
        out[depth] = (float(np.mean(r[:, 2] < 0)), float(np.median(r[:, 0])), float(np.mean(r[:, 3])), float(np.median(r[:, 4])))
    return out


# ---------------------------------------------------------------- printed lines
def line_scan(label, res, n_coh):
    for depth, (pw, bm, gp, nc) in res.items():
        say("  %-46s depth %5d reads: interval wholly below 0 in %.3f of %d cohorts ; median b %+.3f ; Part I gate passed in %.3f ; median %d clones"
            % (label, depth, pw, n_coh, bm, gp, nc))


def line_counts(label, c):
    say("  %s: %d people at the start ; %d with fewer than two clones or visits ; %d with a summed fraction above %.2f at a visit ; "
        "%d with two mutations that may be one clone ; %d people kept with %d listed clones"
        % (label, c["start"], c["single"], c["cap"], CAP, c["twin"], c["kept"], c["units"]))


def line_fit(label, R, nboot, quiet=False):
    b, lo, hi = fit(R, nboot=nboot)
    if not quiet:
        say("  %-58s b = %+.3f [%+.3f, %+.3f] per unit of load ; %d clones in %d people ; %d gene groups"
            % (label, b, lo, hi, len(R["y"]), len(np.unique(R["person"])), len(groups_of(R["gene"])[1])))
    return b, lo, hi


def line_negative(R):
    grp, names = groups_of(R["gene"])
    parts = ["%s %.0f %% (%d)" % (names[k], 100 * np.mean(R["g"][grp == k] < 0), np.sum(grp == k)) for k in range(len(names))]
    say("      share of clones whose fraction falls (plain slope below 0), by gene group: %s" % " ; ".join(parts))
    say("      clones with a visit at zero: %d of %d ; load: median %+.4f, 90th centile %+.4f, largest %+.4f per year"
        % (R["zero"].sum(), len(R["y"]), np.median(R["L"]), np.percentile(R["L"], 90), R["L"].max()))


def power_gate(design_sim, design_real, n_coh, nboot, floor):
    """C1, read first. -> (pass, band of b*, power of the Part I gate at its worst depth)"""
    say("C1 — POWER, READ BEFORE ANY REAL SLOPE (competition world with the defects planted ; floor %.2f at %s reads)" % (floor, " and ".join(str(d) for d in GATE_DEPTHS)))
    a = scan(design_sim, "pool", DEPTHS, n_coh, nboot, SEED)
    line_scan("C1a simulated design (%d people)" % len(design_sim), a, n_coh)
    b = scan(design_real, "pool", DEPTHS, n_coh, nboot, SEED + 100)
    line_scan("C1b the design of the cohort itself (%d people)" % len(design_real), b, n_coh)
    pw = min(min(r[d][0] for d in GATE_DEPTHS) for r in (a, b))
    band = (min(v[1] for v in b.values()), max(v[1] for v in b.values()))
    gp = min(b[d][2] for d in GATE_DEPTHS)
    ok = pw >= floor
    w = scan(design_real, "own", (1000,), n_coh, nboot, SEED + 200, with_gate=False)
    line_scan("for reference, clones blind to each other", w, n_coh)
    say("  smallest power %.3f ; b* band on the design of the cohort: %+.3f to %+.3f ; smallest power of the Part I gate %.3f" % (pw, band[0], band[1], gp))
    say("C1 (the test can see a well-mixed pool through the planted defects, power at least %.2f): %s" % (floor, "CONFIRMED" if ok else "REFUTED"))
    return ok, band, gp


def report(people, replicates, n_coh=N_COH, nboot=NBOOT, n_null=N_NULL, floor=POWER_FLOOR, seed=SEED):
    """Everything that follows the reading of the files. Used by the real run and by the self-test."""
    nd = replicate_depth(replicates)
    k5 = nd >= min(DEPTHS)
    say("[%s] K5 samples sequenced three times: spread equal to a binomial draw of %.0f reads (at least %d, the smallest depth assumed) ; %d mutations"
        % ("PASS" if k5 else "FAIL", nd, min(DEPTHS), len(replicates)))
    if not k5:
        say("E28: UNINFORMATIVE")
        return None
    kept, c = prepare(people)
    line_counts("exclusions", c)
    say("  mutations of these people that are not listed clones and are left out of the summed fraction: %d" % c["left_out"])
    say()
    ok, band, gate_power = power_gate(make_design(np.random.default_rng(seed)), design_from(kept), n_coh, nboot, floor)
    if not ok:
        say("E28: UNINFORMATIVE")
        say("  the real slope was not computed.")
        return {"read": False}
    say()
    say("THE SLOPE (corrected growth on the load of the other clones, one level per gene group)")
    R = measure(kept)
    b, lo, hi = line_fit("main run, detected visits only", R, nboot)
    line_negative(R)
    nb = null_loops(R, n_null)
    se = float(nb.std() / np.sqrt(len(nb)))
    k4 = abs(nb.mean()) <= 3 * se
    share = float(np.mean(nb <= b))
    say("[%s] K4 null loops (%d, loads dealt again within gene group): mean slope %+.4f, within three standard errors (%.4f) of 0"
        % ("PASS" if k4 else "FAIL", len(nb), nb.mean(), se))
    if not k4:
        say("E28: UNINFORMATIVE")
        return {"read": True, "b": (b, lo, hi), "k4": False}
    say("  null loops with a slope at or below the observed one: %.4f ; 5th centile of the null slopes %+.3f" % (share, np.percentile(nb, 5)))
    c2 = verdict_c2(lo, hi, band)
    say("C2 (the slope is the one a well-mixed pool gives, b* between %+.3f and %+.3f, and is not 0): %s" % (band[0], band[1], c2))
    g_ok, d = gate_part_one(R)
    say("  out-of-fold log-likelihood of the load minus that of: %s" % " ; ".join("%s %+.2f" % x for x in d))
    c3 = "UNINFORMATIVE" if gate_power < floor else ("CONFIRMED" if g_ok else "REFUTED")
    say("C3 (the load says more than each plain competitor, by more than %.0f units out of fold): %s%s"
        % (CV_MARGIN, c3, " (in the competition world this gate passes in only %.3f of cohorts)" % gate_power if c3 == "UNINFORMATIVE" else ""))
    keep = c2 == "CONFIRMED" and c3 == "CONFIRMED" and share < 0.05
    say("  loop rule: the competition term is %s%s" % ("KEPT" if keep else "NOT KEPT",
                                                       " ; a pass on C2 without C3 is a re-description of the count" if c2 == "CONFIRMED" and c3 != "CONFIRMED" else ""))
    say()
    say("READ-OUTS WITHOUT VERDICT")
    say("  the same slope read on the growth against the wild type (slope of ln(x / (1 - X)) on the load): %+.3f ; this is b + 1, the same reading" % (b + 1))
    small = min((float(k["x"][k["x"] > 0].min()) for p in people for k in p["clones"] if (k["x"] > 0).any()), default=DETECT)
    kz, cz = prepare(people, floor=small / 2)
    line_counts("zeros replaced by half the smallest fraction (%.4f)" % (small / 2), cz)
    line_fit("zeros replaced", measure(kz), nboot)
    big = {p for p in np.unique(R["person"]) if R["xmax"][R["person"] == p].max() >= 0.10}
    m = np.isin(R["person"], list(big))
    if m.sum() >= 10 and np.ptp(R["L"][m]) > 0:
        line_fit("people whose largest clone reaches a fraction of 0.10", {k: v[m] for k, v in R.items()}, nboot)
    else:
        say("  people whose largest clone reaches a fraction of 0.10: %d clones, too few to fit" % m.sum())
    ka, ca = prepare(people, pool="all")
    line_counts("summed fraction made of every non-synonymous mutation", ca)
    Ra = measure(ka)
    if len(Ra["y"]) >= 10:
        line_fit("every non-synonymous mutation in the pool", Ra, nboot)
    return {"read": True, "b": (b, lo, hi), "band": band, "c2": c2, "c3": c3, "keep": keep, "k4": True, "share": share}


# ---------------------------------------------------------------- self-test
def sim_replicates(rng, depth, n=76):
    return [rng.binomial(depth, v, 3) / depth for v in np.exp(rng.uniform(np.log(0.005), np.log(0.4), n))]


def selftest():
    ok = []
    rng = np.random.default_rng(SEED)
    design = make_design(rng)
    peak = np.array([sum(c[2] for c in d["clones"]) for d in design])
    say("simulated design: %d people, %d clones ; summed fraction at the middle visit: median %.3f, 90th centile %.3f, largest %.3f"
        " (seen on the real table, largest fractions summed over all mutations: 0.109, 0.520, 1.899)"
        % (len(design), sum(len(d["clones"]) for d in design), np.median(peak), np.percentile(peak, 90), peak.max()))
    ok.append(len(design) == M11_COUNTS[2] and sum(len(d["clones"]) for d in design) == M11_COUNTS[3])

    say()
    say("W0 — a competition world seen without error, one advantage per gene group: the slope must be -1.000")
    flat = {"DNMT3A": 0.05, "TET2": 0.10}
    P0 = simulate(design, "pool", None, rng, defects=False, s_sd=0.0, s_mean={g: flat.get(g, 0.08) for g in GENE_N})
    k0, c0 = prepare(P0)
    line_counts("W0", c0)
    R0 = measure(k0)
    b0, lo0, hi0 = line_fit("W0, the registered regressor", R0, 300)
    resid = float(np.max(np.abs(R0["y"] + R0["L"] - np.array([flat.get(g, 0.08) for g in R0["gene"]]))))
    say("      largest |y + L - s| over the clones: %.2e" % resid)
    ok += [abs(b0 + 1) < 5e-7, resid < 1e-9, "%.3f" % b0 == "-1.000"]
    Rd = measure_draft(k0)
    bd = float(b_from(person_stats(Rd, Rd["L"]).sum(1)))
    say("  W0, the regressor as written in the draft (growth over all visits, fractions at the middle visit): b = %+.3f — not exact, replaced" % bd)
    ok.append(abs(bd + 1) > 5e-4)
    t = np.array([60.0, 63.0, 66.0, 69.0])
    ra, rb = 0.01 * np.exp(0.05 * (t - 60)), 0.03 * np.exp(0.15 * (t - 60))
    cor = float(np.corrcoef(np.log(ra), np.log(rb))[0, 1])
    say("  two distinct clones growing at 5 %% and 15 %% per year, seen without error: correlation of their log-fractions %.3f"
        " — the draft's rule (above 0.98 = one clone) would discard them ; replaced by the ratio rule" % cor)
    ok += [cor > 0.98, not twins(ra, rb), twins(ra, ra * 1.1), not twins(ra[:2], ra[:2])]

    say()
    say("W0b — no reading error, no defect, but a spread of advantages between clones of one gene (0.05 per year): 30 cohorts each")
    wb = {}
    for world, label in (("pool", "well-mixed pool"), ("own", "clones blind to each other")):
        bs = []
        for _ in range(30):
            Rw = measure(prepare(simulate(design, world, None, rng, defects=False))[0])
            bs.append(float(b_from(person_stats(Rw, Rw["L"]).sum(1))))
        wb[world] = float(np.median(bs))
        say("  %-28s median b %+.3f (quartiles %+.3f, %+.3f)" % (label, wb[world], np.percentile(bs, 25), np.percentile(bs, 75)))
    say("  so -1 is exact only without a spread: a fast clone slows the others and carries a smaller load ; blind clones give a positive slope")
    ok += [wb["pool"] < -0.8, wb["own"] > -0.1, wb["own"] - wb["pool"] > 0.8]
    say("W0c — the pool with the spread, read at 20,000 reads, one cohort: the planted effect is recovered")
    Rb = measure(prepare(simulate(design, "pool", 20000, rng, defects=False))[0])
    bb, lob, hib = line_fit("W0c", Rb, 500)
    ok += [hib < 0, -1.8 < bb < -0.7]

    say()
    say("W2 — competition world with the defects planted (reading noise, detection limit, unlisted clones, one clone listed twice)")
    n2 = 300
    w2 = scan(design, "pool", DEPTHS, n2, 1000, SEED)
    line_scan("W2", w2, n2)
    say("W1 — clones blind to each other (each logistic on its own), same defects: must not be flagged")
    w1 = scan(design, "own", DEPTHS, n2, 1000, SEED + 1)
    line_scan("W1", w1, n2)
    ok += [all(v[1] < 0 for v in w2.values()), all(v[0] <= 0.10 for v in w1.values()), all(v[1] > -0.25 for v in w1.values()),
           all(w2[d][1] < w1[d][1] - 0.3 for d in DEPTHS)]
    say("W3 — W1 with one clone listed twice in three people out of ten: must not give a negative slope")
    global DUP
    keep_dup, DUP = DUP, 0.30
    w3 = scan(design, "own", (1000,), 100, 1000, SEED + 2, with_gate=False)
    DUP = keep_dup
    line_scan("W3", w3, 100)
    ok += [w3[1000][0] <= 0.10, w3[1000][1] > -0.25]
    pw = min(w2[d][0] for d in GATE_DEPTHS)
    say("POWER of the registered test on the simulated design: %.3f at the worse of 500 and 1,000 reads (floor %.2f) ; b* on the simulated design %+.3f to %+.3f"
        % (pw, POWER_FLOOR, min(v[1] for v in w2.values()), max(v[1] for v in w2.values())))
    say("  the binding gate is recomputed in the real run, on the simulated design and on the design of the cohort itself.")

    say()
    say("THE REPORT OF THE REAL RUN, EXERCISED ON ONE SIMULATED COHORT (competition world, 1,000 reads ; 40 cohorts per depth, floor set to 0)")
    P = simulate(design, "pool", 1000, np.random.default_rng(SEED + 3))
    r = report(P, sim_replicates(rng, 1000), n_coh=40, nboot=500, n_null=500, floor=0.0)
    ok += [r is not None and r["read"], r["k4"], r["c2"] in ("CONFIRMED", "UNINFORMATIVE", "REFUTED"), r["band"][1] < 0]
    say()
    say("THE SAME REPORT WITH A FLOOR THAT CANNOT BE MET: the slope must not be read")
    n_before = len(OUT)
    r2 = report(P, sim_replicates(rng, 1000), n_coh=10, nboot=300, n_null=100, floor=1.01)
    tail = OUT[n_before:]
    ok += [r2 == {"read": False}, "E28: UNINFORMATIVE" in tail, not any(s.startswith(("C2", "C3", "THE SLOPE")) for s in tail)]
    say()
    say("THE SAME REPORT ON A BLIND WORLD (W1), floor set to 0: must not be confirmed nor kept")
    r3 = report(simulate(design, "own", 1000, np.random.default_rng(SEED + 4)), sim_replicates(rng, 1000), n_coh=40, nboot=500, n_null=500, floor=0.0)
    ok += [r3["c2"] != "CONFIRMED", not r3["keep"]]
    say()
    say("THE SAME REPORT WITH NOISY REPLICATES (100 reads): safeguard K5 must stop it")
    r4 = report(P, sim_replicates(rng, 100), n_coh=10, nboot=300, n_null=100)
    ok += [r4 is None, OUT[-1] == "E28: UNINFORMATIVE"]

    # small pieces by hand
    ok += [verdict_c2(-1.2, -0.4, (-0.8, -0.6)) == "CONFIRMED", verdict_c2(-0.9, 0.1, (-0.8, -0.6)) == "UNINFORMATIVE",
           verdict_c2(-0.3, 0.2, (-0.8, -0.6)) == "REFUTED", verdict_c2(-2.0, -1.2, (-0.8, -0.6)) == "REFUTED",
           verdict_c2(0.2, 0.9, (-0.8, -0.6)) == "REFUTED"]
    ok += [abs(slope([60, 67], np.log([0.01, 0.02])) - np.log(2) / 7) < 1e-12]
    ok += [match_site("TP53nt-C176F", [("a", "p.C137F"), ("b", "p.R248Q")]) == ["a"],
           match_site("TET2t-Q185fs", [("a", "p.Q185fs"), ("b", "p.Q185X")]) == ["a"],
           match_site("ASXL1-NM_015338:exon12:c.1720-2A>C", [("a", "c.1720-2A>C")]) == ["a"],
           match_site("TET2nt-TET2:NM_001127208:exon7:c.3852_3854del:p.1284_1285del", [("a", "p.H650fs"), ("b", "p.1284_1285del")]) == ["b"],
           match_site("DNMT3Ant-R882H", [("a", "p.R882C")]) == []]
    ok += [float(fraction(0.1, True, "M")) == 0.1, float(fraction(0.1, True, "F")) == 0.2, float(fraction(0.1, False, "M")) == 0.2]
    nd = replicate_depth(sim_replicates(np.random.default_rng(5), 1000, 400))
    ok.append(700 < nd < 1400)
    nb = null_loops(R0, 200)
    ok.append(abs(nb.mean()) < 0.2)
    print("SELFTEST", "PASS" if all(ok) else "FAIL", [int(x) for x in ok])
    return all(ok)


# ---------------------------------------------------------------- real run
def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def main():
    say("E28 — DO BLOOD CLONES IN ONE PERSON SLOW EACH OTHER DOWN BY THE AMOUNT A WELL-MIXED POOL PREDICTS?")
    say("  corrected growth y = slope of ln(x (1 - X_-i) / (1 - X)) on age, per year ; load L = minus the slope of ln(1 - X_-i) ; a well-mixed pool gives y = s - L")
    say()
    f = {k: os.path.join(DATA, k) for k in SHA}
    k1 = all(sha256(f[k]) == h for k, h in SHA.items())
    say("[%s] K1 the three files have the registered checksums" % ("PASS" if k1 else "FAIL"))
    if not k1:
        say("E28: UNINFORMATIVE")
        return finish()
    A = e22.select(e22.read_fabre(f["fabre/MOESM5.xlsx"]), min_visits=3, min_span=5.0)
    med = float(np.median(A["rate"]))
    k2 = len(A["rate"]) == E22_N and "%.3f" % med == "%.3f" % E22_MEDIAN
    say("[%s] K2 the growth of E22 is reproduced with the rule of E22: median %+.3f per year on %d clones (%.3f on %d)"
        % ("PASS" if k2 else "FAIL", med, len(A["rate"]), E22_MEDIAN, E22_N))
    people, c = read_people(f["fabre/MOESM5.xlsx"], f["fabre/MOESM11.xlsx"])
    k3 = (c["clones"], c["people"], c["multi"], c["multi_clones"]) == M11_COUNTS and c["matched_once"] == c["clones"]
    say("[%s] K3 the table of clones: %d clones in %d people, %d of them with at least two (%d clones) ; %d clones matched to exactly one mutation of the table of visits, %d to none, %d to several"
        % ("PASS" if k3 else "FAIL", c["clones"], c["people"], c["multi"], c["multi_clones"], c["matched_once"], c["unmatched"], c["ambiguous"]))
    say("  table of visits: %d observations, %d mutations ; people left out because their clones were not seen at the same visits: %d"
        % (c["observations"], c["mutations"], c["uneven"]))
    if not (k2 and k3):
        say("E28: UNINFORMATIVE")
        return finish()
    report(people, read_replicates(f["fabre/MOESM15.xlsx"]))
    return finish()


def finish():
    (HERE.parent / "results" / LOG).write_text("\n".join(OUT) + "\n")
    return 0


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    sys.exit(main())
