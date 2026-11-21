#!/usr/bin/env python3
"""E22 — the growth of clones measured directly in public longitudinal data,
against the growth g that the cell model infers from ages at death.

Pre-registration: protocol/PREREG-E22-clone-growth-measured.md

Data (not redistributed; downloaded anonymously into DATA):
  fabre/MOESM5.xlsx          Fabre et al., Nature 2022, Supplementary Table 2
  mtp/Mack_Pershad_s01.txt   Mack, Pershad et al., Haematologica 2025 (bicklab/mtp)

Usage:  python3 -P sim/clone_growth_measured.py --selftest
        python3 -P sim/clone_growth_measured.py            (one run)
"""
import hashlib
import os
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

import numpy as np
from scipy import stats

DATA = os.environ.get("ELENCHUS_CLONES", "/mnt/data/xdev-cache/elenchus-geo/clones")
SHA = {"fabre/MOESM5.xlsx": "302e01e3fee1abc42de8af66bf2230b1460d20b3b9962797293b31604e84e1ba",
       "mtp/Mack_Pershad_s01.txt": "e1cc15bcf0b5bfbc27a2e85ef5a318954267165e31e4d535800a09fdf56654b9"}
G_MODEL = 0.088          # cell model, death from any cancer, corrected run (E21)
G_PROSTATE = 0.221       # cell model, prostate, corrected run (E20 in E21)
BAND = (G_MODEL / 2, G_MODEL * 2)
NBOOT = 2000
SEED = 22
OUT = []


def say(s=""):
    print(s)
    OUT.append(s)


# ---------------------------------------------------------------- reading
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}


def read_xlsx(path):
    """Minimal .xlsx reader (standard library): {sheet name: rows of strings}."""
    z = zipfile.ZipFile(path)
    shared = []
    if "xl/sharedStrings.xml" in z.namelist():
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", NS):
            shared.append("".join(t.text or "" for t in si.iter("{%s}t" % NS["m"])))
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
    out = {}
    for sh in wb.find("m:sheets", NS):
        target = rels[sh.get("{%s}id" % NS["r"])].lstrip("/")
        if not target.startswith("xl/"):
            target = "xl/" + target
        rows = []
        for row in ET.fromstring(z.read(target)).iter("{%s}row" % NS["m"]):
            cells = []
            for c in row.findall("m:c", NS):
                letters = re.match(r"[A-Z]+", c.get("r")).group(0)
                i = 0
                for ch in letters:
                    i = i * 26 + ord(ch) - 64
                i -= 1
                v = c.find("m:v", NS)
                t = c.get("t")
                if t == "inlineStr":
                    val = "".join(x.text or "" for x in c.iter("{%s}t" % NS["m"]))
                elif v is None:
                    val = ""
                elif t == "s":
                    val = shared[int(v.text)]
                else:
                    val = v.text
                while len(cells) < i:
                    cells.append("")
                cells.append(val)
            rows.append(cells)
        out[sh.get("name")] = rows
    return out


def read_fabre(path):
    """-> list of clones {person, gene, sex, pts: [(age, vaf), ...]}."""
    rows = [r for r in read_xlsx(path)["Sheet 1"] if any(c != "" for c in r)]
    hi = next(i for i, r in enumerate(rows) if "Sample ID" in r)
    off = rows[hi].index("Sample ID")
    h = [c for c in rows[hi] if c != ""]
    clones = {}
    for r in rows[hi + 1:]:
        d = dict(zip(h, (r + [""] * 40)[off:off + len(h)]))
        if d["Age"] == "" or d["VAF"] == "":
            continue
        key = (d["Sample ID"], d["Chromosome"], d["Start"], d["WT"], d["MT"])
        c = clones.setdefault(key, {"person": d["Sample ID"], "gene": d["Gene"], "sex": d["Sex"], "pts": []})
        c["pts"].append((float(d["Age"]), float(d["VAF"])))
    return list(clones.values())


def read_mack(path):
    """-> list of clones {gene, pts: [(age, vaf1), (age + dt, vaf2)], file_growth}."""
    L = [l.rstrip("\n").split("\t") for l in open(path)]
    H = L[0]
    out = []
    for l in L[1:]:
        if len(l) != len(H):
            continue
        d = dict(zip(H, l))
        a, dt = float(d["BaselineAge"]), float(d["deltaT(years)"])
        out.append({"person": str(len(out)), "gene": d["Gene"], "sex": "",
                    "pts": [(a, float(d["VAF1"])), (a + dt, float(d["VAF2"]))],
                    "file_growth": float(d["Growth_Rate"])})
    return out


# ---------------------------------------------------------------- measure
def transform(v, scale):
    v = np.asarray(v, float)
    if scale == "log":
        return np.log(v)
    f = np.clip(2 * v, 1e-6, 0.98)          # fraction of cells, capped
    return np.log(f / (1 - f))


def clone_rate(pts, scale="log"):
    """slope of the transformed VAF on age over detected visits -> (rate, age0, n, span, vmax) or None."""
    p = sorted((a, v) for a, v in pts if v > 0)
    if len(p) < 2:
        return None
    a = np.array([x[0] for x in p])
    v = np.array([x[1] for x in p])
    span = a[-1] - a[0]
    if span <= 0:
        return None
    y = transform(v, scale)
    rate = float(np.sum((a - a.mean()) * (y - y.mean())) / np.sum((a - a.mean()) ** 2))
    return rate, float(a[0]), len(p), float(span), float(v.max())


def select(clones, min_visits=2, min_span=0.0, min_vmax=0.0, min_first=0.0, min_last=0.0, scale="log"):
    """-> dict of arrays (rate, age0, person, gene, sex) for the clones that pass the filters."""
    R = {"rate": [], "age0": [], "person": [], "gene": [], "sex": []}
    for c in clones:
        m = clone_rate(c["pts"], scale)
        if m is None:
            continue
        rate, age0, n, span, vmax = m
        p = sorted((a, v) for a, v in c["pts"] if v > 0)
        if n < min_visits or span < min_span or vmax < min_vmax or p[0][1] < min_first or p[-1][1] < min_last:
            continue
        R["rate"].append(rate)
        R["age0"].append(age0)
        R["person"].append(c["person"])
        R["gene"].append(c["gene"])
        R["sex"].append(c["sex"])
    return {k: np.array(v) for k, v in R.items()}


def boot(R, stat, nboot=NBOOT, seed=SEED):
    """bootstrap of people (clusters): 2.5 and 97.5 percentiles of stat(indices)."""
    rng = np.random.default_rng(seed)
    people, inv = np.unique(R["person"], return_inverse=True)
    idx = [np.flatnonzero(inv == i) for i in range(len(people))]
    vals = []
    for _ in range(nboot):
        pick = rng.integers(0, len(people), len(people))
        ii = np.concatenate([idx[i] for i in pick])
        vals.append(stat(ii))
    return float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))


def median_ci(R, nboot=NBOOT):
    med = float(np.median(R["rate"]))
    lo, hi = boot(R, lambda ii: np.median(R["rate"][ii]), nboot)
    return med, lo, hi


def age_slope(R, nboot=NBOOT):
    """slope of the rate on the age at first detected visit, per ten years."""
    def s(ii):
        a, y = R["age0"][ii], R["rate"][ii]
        return 10 * np.sum((a - a.mean()) * (y - y.mean())) / np.sum((a - a.mean()) ** 2)
    est = float(s(np.arange(len(R["rate"]))))
    lo, hi = boot(R, s, nboot)
    return est, lo, hi


def genes_with(R, n_min=20):
    g, n = np.unique(R["gene"], return_counts=True)
    return [x for x, k in sorted(zip(g, n), key=lambda t: -t[1]) if k >= n_min]


def kruskal(R, n_min=20):
    gs = genes_with(R, n_min)
    H, p = stats.kruskal(*[R["rate"][R["gene"] == g] for g in gs])
    return float(H), float(p), len(gs)


def dbl(rate):
    return "no doubling" if rate <= 0 else "doubling %.1f years" % (np.log(2) / rate)


# ---------------------------------------------------------------- printed lines
def line_median(label, R, nboot=NBOOT):
    med, lo, hi = median_ci(R, nboot)
    who = "%4d people" % len(np.unique(R["person"])) if any(R["sex"] != "") else "people not identified"
    say("  %-58s %4d clones, %s : median %+.3f per year [%+.3f, %+.3f] (%s) ; shrinking %2.0f %% ; faster than %.3f: %2.0f %%"
        % (label, len(R["rate"]), who, med, lo, hi, dbl(med),
           100 * np.mean(R["rate"] < 0), G_PROSTATE, 100 * np.mean(R["rate"] > G_PROSTATE)))
    return med, lo, hi


def line_genes(R, n_min=20):
    parts = []
    for g in genes_with(R, n_min):
        x = R["rate"][R["gene"] == g]
        parts.append("%s %+.3f (%d)" % (g, np.median(x), len(x)))
    say("      median by gene (at least %d clones): %s" % (n_min, " ; ".join(parts)))
    return parts


def line_sex(R):
    parts = []
    for s in sorted(set(R["sex"])):
        if s:
            x = R["rate"][R["sex"] == s]
            parts.append("%s %+.3f (%d)" % (s, np.median(x), len(x)))
    say("      median by sex: %s" % (" ; ".join(parts) if parts else "not given in this file"))


def line_kw(R, n_min=20):
    H, p, k = kruskal(R, n_min)
    say("  Kruskal-Wallis across %d genes: H = %.1f, p = %.2g" % (k, H, p))
    return p


def line_slope(label, R, nboot=NBOOT):
    est, lo, hi = age_slope(R, nboot)
    say("  %s: slope of the growth rate on the age at first detection %+.4f per year per ten years [%+.4f, %+.4f]" % (label, est, lo, hi))
    return est, lo, hi


def verdict(tag, text, ok):
    say("%s (%s): %s" % (tag, text, "CONFIRMED" if ok else "REFUTED"))
    return ok


def in_band(x):
    return BAND[0] <= x <= BAND[1]


def compound_check(clones):
    """K2: exp(rate) - 1 against the file's own growth column, all clones with two positive values."""
    d = []
    for c in clones:
        m = clone_rate(c["pts"])
        if m is not None and "file_growth" in c:
            d.append(abs(np.exp(m[0]) - 1 - c["file_growth"]))
    return float(np.median(d)), len(d)


# ---------------------------------------------------------------- analysis
def analyse(F, M, nboot=NBOOT):
    say("PART A — file 1 (several visits per clone, SardiNIA cohort)")
    A = select(F, min_visits=3, min_span=5.0)
    medA, loA, hiA = line_median("primary: at least 3 detected visits over 5 years or more", A, nboot)
    line_genes(A)
    line_sex(A)
    d1 = verdict("D1", "median of file 1 inside %.3f to %.3f per year, half to twice the model's g = %.3f" % (BAND[0], BAND[1], G_MODEL), in_band(medA))
    p = line_kw(A)
    d3 = verdict("D3", "clones differ by gene, p < 0.01: the single g is a simplification", p < 0.01)
    est, lo, hi = line_slope("file 1, primary set", A, nboot)
    d4 = verdict("D4", "no change of the growth rate with age: interval contains 0", lo <= 0 <= hi)
    say("  sensitivity, no verdict:")
    line_median("  at least 2 detected visits", select(F, min_visits=2), nboot)
    line_median("  primary set, largest VAF at least 0.01", select(F, min_visits=3, min_span=5.0, min_vmax=0.01), nboot)
    line_median("  primary set, growth of logit(2 VAF)", select(F, min_visits=3, min_span=5.0, scale="logit"), nboot)
    say()
    say("PART B — file 2 (two measurements per clone, hospital biobank)")
    B = select(M, min_span=1.0, min_first=0.02)
    medB, loB, hiB = line_median("primary: first VAF at least 0.02, interval of 1 year or more", B, nboot)
    line_genes(B)
    d2 = verdict("D2", "median of file 2 inside %.3f to %.3f per year" % BAND, in_band(medB))
    line_slope("file 2, primary set (no verdict)", B, nboot)
    say("  sensitivity, no verdict:")
    line_median("  all clones with two positive values", select(M), nboot)
    line_median("  both measurements at least 0.02", select(M, min_span=1.0, min_first=0.02, min_last=0.02), nboot)
    line_median("  primary set, growth of logit(2 VAF)", select(M, min_span=1.0, min_first=0.02, scale="logit"), nboot)
    return {"A": (medA, loA, hiA), "B": (medB, loB, hiB), "D": (d1, d2, d3, d4), "p": p, "slope": (est, lo, hi)}


# ---------------------------------------------------------------- self-test
def simulate(seed=1):
    rng = np.random.default_rng(seed)
    planted = {"GA": 0.05, "GB": 0.15, "GC": 0.10}
    F, depth = [], 5000
    for person in range(450):
        age = rng.uniform(55, 85)
        visits = age + np.array([0.0, 3.2, 6.5, 9.9, 13.1])
        for gene, g in planted.items():
            rate = g + rng.normal(0, 0.03)
            v0 = np.exp(rng.normal(np.log(0.006), 0.8))
            true = np.minimum(v0 * np.exp(rate * (visits - age)), 0.45)
            obs = rng.binomial(depth, true) / depth
            obs[obs < 0.001] = 0.0                      # detection limit
            F.append({"person": "P%d" % person, "gene": gene, "sex": "F" if person % 2 else "M",
                      "pts": list(zip(visits.tolist(), obs.tolist()))})
    M = []
    for k in range(900):
        age, dt = rng.uniform(40, 90), rng.uniform(1.5, 9.0)
        rate = 0.10 + rng.normal(0, 0.05)
        v0 = np.exp(rng.normal(np.log(0.03), 0.6))
        v1 = max(rng.binomial(800, min(v0, 0.45)) / 800, 0.001)
        v2 = max(rng.binomial(800, min(v0 * np.exp(rate * dt), 0.45)) / 800, 0.001)
        M.append({"person": str(k), "gene": ["GA", "GB", "GC"][k % 3], "sex": "",
                  "pts": [(age, v1), (age + dt, v2)], "file_growth": (v2 / v1) ** (1 / dt) - 1})
    return F, M, planted


def selftest():
    F, M, planted = simulate()
    res = analyse(F, M, nboot=300)
    A = select(F, min_visits=3, min_span=5.0)
    ok = True
    for g, target in planted.items():
        got = float(np.median(A["rate"][A["gene"] == g]))
        ok &= abs(got - target) < 0.03
    ok &= abs(res["A"][0] - 0.10) < 0.03 and res["A"][1] <= res["A"][0] <= res["A"][2]
    ok &= abs(res["B"][0] - 0.10) < 0.04
    ok &= res["p"] < 0.01                                 # planted difference between genes is seen
    ok &= res["slope"][1] <= 0 <= res["slope"][2]          # no planted age slope
    ok &= res["D"] == (True, True, True, True)
    dev, n = compound_check(M)
    ok &= dev < 1e-9 and n == len(M)
    # one clone by hand: 0.01 -> 0.02 in 7 years is ln 2 / 7
    ok &= abs(clone_rate([(60, 0.01), (67, 0.02)])[0] - np.log(2) / 7) < 1e-12
    ok &= clone_rate([(60, 0.0), (67, 0.02)]) is None
    ok &= not in_band(0.2) and in_band(0.1) and dbl(-0.1) == "no doubling"
    print("SELFTEST PASS" if ok else "SELFTEST FAIL")
    return ok


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def main():
    say("E22 — THE GROWTH OF CLONES MEASURED DIRECTLY (blood clones followed over years), AGAINST THE GROWTH INFERRED BY THE CELL MODEL")
    say("  growth rate of a clone: slope of ln(VAF) on age, per year ; model: g = %.3f per year (death from any cancer), %.3f (prostate)" % (G_MODEL, G_PROSTATE))
    say()
    k1 = all(sha256(os.path.join(DATA, f)) == h for f, h in SHA.items())
    say("[%s] K1 the two files have the registered checksums" % ("PASS" if k1 else "FAIL"))
    F = read_fabre(os.path.join(DATA, "fabre/MOESM5.xlsx"))
    M = read_mack(os.path.join(DATA, "mtp/Mack_Pershad_s01.txt"))
    dev, n = compound_check(M)
    k2 = dev < 0.005
    say("[%s] K2 file 2: exp(rate) - 1 reproduces the file's own growth column (median absolute difference %.4f over %d clones)" % ("PASS" if k2 else "FAIL", dev, n))
    say("  file 1: %d mutations in %d people ; file 2: %d clones" % (len(F), len({c["person"] for c in F}), len(M)))
    say()
    if not (k1 and k2):
        say("STOP: a safeguard failed; no result is read.")
    else:
        analyse(F, M)
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "..", "results", "clone_growth_measured_log.txt"), "w") as f:
        f.write("\n".join(OUT) + "\n")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    main()
