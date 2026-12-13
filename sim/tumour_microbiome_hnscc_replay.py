#!/usr/bin/env python3
"""Replay of Silver et al., Nature Cancer 2026 (PMID 41482523, doi 10.1038/s43018-025-01067-1), in vitro part only:
HNSCC cell lines exposed for 4 h to Fusobacterium nucleatum or Prevotella scopos, authors' public table GEO GSE307471 (TPM).

R1  the changes induced by the two bacteria are "conserved" (Fig. 4j)                      -> split-control correlation
R2  nine neutrophil/myeloid chemoattractants are "among the most highly induced genes"       -> expression-matched random panels
R3  the same chemokines are induced in murine MOC1 cells by either bacterium, "strongly
    mirroring" the human lines (Extended Data Fig. 6k,l)                                   -> matched panels + ortholog correlation

Written 2026-12-13 by a language model (Claude). Not human-checked. Research only; no clinical claim.
Rule: protocol/TUMOUR-MICROBIOME-HNSCC-REPLAY-PREREG.md, committed with this script before the run. One run, one analysis.
Python standard library + numpy.
    python sim/tumour_microbiome_hnscc_replay.py --selftest
    python sim/tumour_microbiome_hnscc_replay.py --run DATA_DIR --out RESULT.json
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
import zipfile
import xml.etree.ElementTree as ET

import numpy as np

HUMAN = "GSE307471_Human_Bacteria_RNAseq.xlsx"
MOUSE = "GSE307471_Mouse_Bacteria_RNAseq.xlsx"
SHA = {HUMAN: "b0ec6db44b7d720fea180fdb2f4bcdcba7edb50a58c2e53f26d818866425039f",
       MOUSE: "881e711fc1ee5f56ba8b3b72fd8547643be115f27b72c184ee7a36a479cd30e2"}  # pinned before the run
PANEL_H = ["CSF2", "CSF3", "CXCL1", "CXCL2", "CXCL3", "CXCL8", "IL1A", "IL1B", "TNF"]   # the paper's list, Results, Fig. 4j-k paragraph
PANEL_M = ["Csf2", "Csf3", "Cxcl1", "Cxcl2", "Cxcl3", "Il1a", "Il1b", "Tnf"]             # mouse counterparts (CXCL8 has none)
B, SEED, ALPHA = 10000, 20261213, 0.05
TPM_MIN = 1.0            # a gene is "expressed" if the mean TPM of at least one condition (line x treatment) is >= 1
TOP_FRACTION = 0.01      # "among the most highly induced": top 1 % of the expressed genes
R1_CONF, R1_PART, R1_LINE = 0.50, 0.20, 0.20
R3_STRONG, R3_MOD = 0.50, 0.20
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


# ---------- reading a one-sheet .xlsx with the standard library ----------
def col_index(ref):
    n = 0
    for ch in re.match(r"[A-Z]+", ref).group(0):
        n = n * 26 + ord(ch) - 64
    return n - 1


def read_xlsx(path):
    """Return (header, rows); rows are lists of str/float/None. First sheet only."""
    with zipfile.ZipFile(path) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            for si in ET.fromstring(z.read("xl/sharedStrings.xml")).iter(NS + "si"):
                shared.append("".join(t.text or "" for t in si.iter(NS + "t")))
        rows = []
        with z.open("xl/worksheets/sheet1.xml") as fh:
            for _, el in ET.iterparse(fh):
                if el.tag != NS + "row":
                    continue
                cells = {}
                for c in el.iter(NS + "c"):
                    v = c.find(NS + "v")
                    t = c.get("t")
                    if t == "inlineStr":
                        val = "".join(x.text or "" for x in c.iter(NS + "t"))
                    elif v is None or v.text is None:
                        val = None
                    elif t == "s":
                        val = shared[int(v.text)]
                    elif t in ("str", "e", "b"):
                        val = v.text
                    else:
                        val = float(v.text)
                    cells[col_index(c.get("r"))] = val
                if cells:
                    rows.append([cells.get(i) for i in range(max(cells) + 1)])
                el.clear()
    return rows[0], rows[1:]


def load_table(path):
    """Genes x samples TPM matrix. Rows with a missing or non-numeric value, and repeated gene names, are dropped and counted."""
    header, rows = read_xlsx(path)
    samples = [str(h).strip() for h in header[1:]]
    genes, vals, seen, dropped_bad, dropped_dup = [], [], set(), 0, 0
    for r in rows:
        r = r + [None] * (len(header) - len(r))
        g, x = r[0], r[1:len(header)]
        if g is None or any(not isinstance(v, float) or not np.isfinite(v) or v < 0 for v in x):
            dropped_bad += 1
            continue
        g = str(g)
        if g in seen:
            dropped_dup += 1
            continue
        seen.add(g)
        genes.append(g)
        vals.append(x)
    return genes, samples, np.array(vals, dtype=float), {"rows": len(rows), "dropped_bad_value": dropped_bad, "dropped_repeated_name": dropped_dup}


def parse_sample(name):
    """'FaDu Fuso-1' -> ('FaDu', 'F', 1); treatment codes: C mock, F Fusobacterium, P Prevotella."""
    m = re.match(r"^(.*)\s+(Control|Fuso|Prevotella)-(\d+)$", name)
    if not m:
        raise SystemExit(f"sample label not understood: {name!r}")
    return m.group(1), {"Control": "C", "Fuso": "F", "Prevotella": "P"}[m.group(2)], int(m.group(3))


def design(samples):
    d = {}
    for j, s in enumerate(samples):
        line, trt, rep = parse_sample(s)
        d.setdefault(line, {}).setdefault(trt, {})[rep] = j
    return d


# ---------- statistics ----------
def pearson(a, b):
    a, b = a - a.mean(), b - b.mean()
    den = np.sqrt((a * a).sum() * (b * b).sum())
    return float((a * b).sum() / den) if den > 0 else float("nan")


def changes(L, des):
    """Per line: mean log2(TPM+1) of the treated replicates minus that of the mock replicates. Returns {line: {'F': v, 'P': v}}."""
    out = {}
    for line, t in des.items():
        c = L[:, list(t["C"].values())].mean(axis=1)
        out[line] = {b: L[:, list(t[b].values())].mean(axis=1) - c for b in ("F", "P")}
    return out


def expressed(X, des):
    """Mean TPM >= TPM_MIN in at least one condition (line x treatment)."""
    m = [X[:, list(reps.values())].mean(axis=1) for t in des.values() for reps in t.values()]
    return np.max(m, axis=0) >= TPM_MIN


def mock_mean(L, des):
    cols = [j for t in des.values() for j in t["C"].values()]
    return L[:, cols].mean(axis=1)


def split_control_r(L, des, mask):
    """Correlation of the two bacteria's changes when they do NOT share a mock sample.
    For each ordered pair (a, b) of distinct mock replicates: Fuso change against mock a, Prevotella change against mock b.
    Returns (r of the line-averaged changes, averaged over the pairs; per-line r averaged over the pairs)."""
    lines = list(des)
    reps = sorted(set.intersection(*[set(des[l]["C"]) for l in lines]))
    pairs = [(a, b) for a in reps for b in reps if a != b]
    pooled, per = [], {l: [] for l in lines}
    for a, b in pairs:
        f_all, p_all = [], []
        for l in lines:
            t = des[l]
            f = L[:, list(t["F"].values())].mean(axis=1) - L[:, t["C"][a]]
            p = L[:, list(t["P"].values())].mean(axis=1) - L[:, t["C"][b]]
            per[l].append(pearson(f[mask], p[mask]))
            f_all.append(f)
            p_all.append(p)
        pooled.append(pearson(np.mean(f_all, axis=0)[mask], np.mean(p_all, axis=0)[mask]))
    return float(np.mean(pooled)), {l: float(np.mean(v)) for l, v in per.items()}, len(pairs)


def matched_panels(stat, base, mask, panel_idx, rng, b=B):
    """Random panels matched gene by gene on the decile of mock expression, drawn among expressed genes outside the panel.
    stat: per-gene change; base: per-gene mock mean log2(TPM+1); mask: expressed genes; panel_idx: indices of the panel genes.
    Returns (observed panel mean, null means, share of null >= observed with the +1 correction)."""
    cuts = np.quantile(base[mask], np.linspace(0, 1, 11)[1:-1])
    dec = np.searchsorted(cuts, base)
    excl = np.zeros(len(stat), dtype=bool)
    excl[panel_idx] = True
    pools = {d: np.flatnonzero(mask & ~excl & (dec == d)) for d in range(10)}
    need = [int(dec[i]) for i in panel_idx]
    if any(len(pools[d]) == 0 for d in need):
        raise SystemExit("an expression decile has no candidate gene")
    obs = float(stat[panel_idx].mean())
    null = np.empty(b)
    for k in range(b):
        null[k] = np.mean([stat[pools[d][rng.integers(len(pools[d]))]] for d in need])
    return obs, null, float((1 + (null >= obs).sum()) / (b + 1))


def null_summary(obs, null, share):
    return {"observed_panel_mean_log2_change": obs, "b": int(len(null)), "null_mean": float(null.mean()), "null_sd": float(null.std(ddof=1)),
            "null_p95": float(np.quantile(null, 0.95)), "null_max": float(null.max()), "share_ge_observed": share}


def top_count(stat, mask, panel_idx):
    """How many panel genes lie in the top TOP_FRACTION of the expressed genes by change (panel genes not expressed count as out)."""
    thr = np.quantile(stat[mask], 1 - TOP_FRACTION)
    return int(sum(bool(mask[i]) and stat[i] >= thr for i in panel_idx)), float(thr)


def percentile_ranks(stat, mask, idx):
    ref = np.sort(stat[mask])
    return [float(np.searchsorted(ref, stat[i], side="right") / len(ref)) if mask[i] else None for i in idx]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run(d, out):
    for f, s in SHA.items():
        if sha256(os.path.join(d, f)) != s:
            raise SystemExit(f"{f} differs from the pinned file")
    rng = np.random.default_rng(SEED)
    res = {"written_by": "a language model (Claude), not human-checked", "files_sha256": SHA,
           "parameters": {"b": B, "seed": SEED, "alpha": ALPHA, "tpm_min": TPM_MIN, "top_fraction": TOP_FRACTION,
                          "r1_thresholds": [R1_CONF, R1_PART, R1_LINE], "r3_thresholds": [R3_STRONG, R3_MOD]}}

    # ----- human -----
    genes, samples, X, info = load_table(os.path.join(d, HUMAN))
    des = design(samples)
    L = np.log2(X + 1.0)
    mask = expressed(X, des)
    ch = changes(L, des)
    DF = np.mean([ch[l]["F"] for l in des], axis=0)
    DP = np.mean([ch[l]["P"] for l in des], axis=0)
    D = (DF + DP) / 2
    pos = {g: i for i, g in enumerate(genes)}
    missing = [g for g in PANEL_H if g not in pos]
    pidx = np.array([pos[g] for g in PANEL_H if g in pos])
    res["human"] = {"table": info, "genes_kept": len(genes), "genes_expressed": int(mask.sum()), "lines": {l: {t: len(r) for t, r in v.items()} for l, v in des.items()},
                    "panel_missing": missing}

    # R1
    r_split, r_split_line, n_pairs = split_control_r(L, des, mask)
    r_shared = pearson(DF[mask], DP[mask])
    n_ok = sum(v >= R1_LINE for v in r_split_line.values())
    v1 = "CONFIRMED" if (r_split >= R1_CONF and n_ok >= 3) else ("PARTIAL" if r_split >= R1_PART else "NOT_CONFIRMED")
    res["R1"] = {"r_shared_control_as_in_paper": r_shared, "r_shared_control_by_line": {l: pearson(ch[l]["F"][mask], ch[l]["P"][mask]) for l in des},
                 "r_split_control": r_split, "r_split_control_by_line": r_split_line, "mock_pairs": n_pairs, "lines_at_or_above_0.20": n_ok, "verdict": v1}

    # R2
    base = mock_mean(L, des)
    obs, null, share = matched_panels(D, base, mask, pidx, rng)
    ntop, thr = top_count(D, mask, pidx)
    spec, top = share <= ALPHA, ntop >= 5
    v2 = "CONFIRMED" if (spec and top and not missing) else ("PARTIAL" if (spec or top) else "NOT_CONFIRMED")
    res["R2"] = {"panel": [genes[i] for i in pidx], "per_gene_log2_change": {genes[i]: float(D[i]) for i in pidx},
                 "per_gene_expressed": {genes[i]: bool(mask[i]) for i in pidx},
                 "per_gene_percentile_among_expressed": dict(zip([genes[i] for i in pidx], percentile_ranks(D, mask, pidx))),
                 "matched_random_panels": null_summary(obs, null, share), "top_1pct_threshold_log2_change": thr, "panel_genes_in_top_1pct": ntop,
                 "panel_mean_by_line_and_bacterium": {l: {b: float(ch[l][b][pidx].mean()) for b in ("F", "P")} for l in des}, "verdict": v2}

    # ----- mouse -----
    mg, ms, MX, minfo = load_table(os.path.join(d, MOUSE))
    mdes = design(ms)
    if len(mdes) != 1:
        raise SystemExit("one mouse cell line expected")
    ML = np.log2(MX + 1.0)
    mmask = expressed(MX, mdes)
    mch = changes(ML, mdes)[next(iter(mdes))]
    mpos = {g: i for i, g in enumerate(mg)}
    mmissing = [g for g in PANEL_M if g not in mpos]
    midx = np.array([mpos[g] for g in PANEL_M if g in mpos])
    mbase = mock_mean(ML, mdes)
    r3 = {"table": minfo, "genes_kept": len(mg), "genes_expressed": int(mmask.sum()), "panel_missing": mmissing, "panel": [mg[i] for i in midx]}
    shares = {}
    for b in ("F", "P"):
        o, nl, sh = matched_panels(mch[b], mbase, mmask, midx, rng)
        nt, th = top_count(mch[b], mmask, midx)
        shares[b] = sh
        r3[f"matched_random_panels_{b}"] = {**null_summary(o, nl, sh), "panel_genes_in_top_1pct": nt, "per_gene_log2_change": {mg[i]: float(mch[b][i]) for i in midx}}
    MD = (mch["F"] + mch["P"]) / 2
    hmap = {g.upper(): i for i, g in enumerate(genes)}
    pairs = [(hmap[g.upper()], j) for j, g in enumerate(mg) if g.upper() in hmap and mmask[j] and mask[hmap[g.upper()]]]
    hi, mi = np.array([p[0] for p in pairs]), np.array([p[1] for p in pairs])
    r_orth = pearson(D[hi], MD[mi])
    induced = all(s <= ALPHA for s in shares.values()) and not mmissing
    v3a = "CONFIRMED" if induced else ("PARTIAL" if any(s <= ALPHA for s in shares.values()) else "NOT_CONFIRMED")
    v3b = "STRONG" if r_orth >= R3_STRONG else ("MODERATE" if r_orth >= R3_MOD else "WEAK")
    r3.update({"r_mouse_fuso_vs_prevotella_shared_control": pearson(mch["F"][mmask], mch["P"][mmask]), "ortholog_pairs_same_symbol_both_expressed": len(pairs),
               "r_human_vs_mouse_change": r_orth, "verdict_induced_by_either": v3a, "verdict_mirroring": v3b,
               "verdict": "CONFIRMED" if (v3a == "CONFIRMED" and v3b == "STRONG") else ("PARTIAL" if (v3a != "NOT_CONFIRMED" or v3b != "WEAK") else "NOT_CONFIRMED")})
    res["R3"] = r3
    res["verdicts"] = {"R1": v1, "R2": v2, "R3": r3["verdict"]}
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != "files_sha256"}, indent=1))
    return 0


# ---------- self-test on synthetic data ----------
def write_xlsx(path, header, rows):
    """Minimal one-sheet workbook: shared strings for text, plain numbers otherwise."""
    strings, sidx = [], {}

    def s(v):
        if v not in sidx:
            sidx[v] = len(strings)
            strings.append(v)
        return sidx[v]

    def ref(c, r):
        name, c = "", c + 1
        while c:
            c, rem = divmod(c - 1, 26)
            name = chr(65 + rem) + name
        return f"{name}{r}"
    body = []
    for r, row in enumerate([header] + rows, start=1):
        cells = "".join(f'<c r="{ref(c, r)}" t="s"><v>{s(v)}</v></c>' if isinstance(v, str) else f'<c r="{ref(c, r)}"><v>{v!r}</v></c>' for c, v in enumerate(row))
        body.append(f'<row r="{r}">{cells}</row>')
    ns = 'xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"'
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("xl/sharedStrings.xml", f"<sst {ns}>" + "".join(f"<si><t>{x}</t></si>" for x in strings) + "</sst>")
        z.writestr("xl/worksheets/sheet1.xml", f"<worksheet {ns}><sheetData>" + "".join(body) + "</sheetData></worksheet>")


def synthetic(rng, n=3000, lines=("A", "B", "C", "D"), shared=1.0, panel=9, panel_shift=4.0, noise=0.25):
    """TPM table: a true shared response to both bacteria on 300 genes (scaled by `shared`), a planted panel, replicate noise."""
    basel = rng.normal(3.0, 2.0, n).clip(0, None)
    eff = np.zeros(n)
    m = min(300, n)
    eff[:m] = rng.normal(0, 1.5, m) * shared
    eff[:panel] = panel_shift
    samples, cols = [], []
    for l in lines:
        off = rng.normal(0, 0.5, n)
        for t, k in (("Control", 0.0), ("Fuso", 1.0), ("Prevotella", 1.0)):
            for rep in (1, 2):
                samples.append(f"{l} {t}-{rep}")
                cols.append(np.clip(2 ** (basel + off + k * eff + rng.normal(0, noise, n)) - 1, 0, None))
    return [f"G{i}" for i in range(n)], samples, np.array(cols).T


def selftest():
    rng = np.random.default_rng(7)
    ok = []
    # xlsx round trip, with one bad row and one repeated name
    genes, samples, X = synthetic(rng, n=60)
    rows = [[g] + [float(v) for v in x] for g, x in zip(genes, X)]
    rows.append(["BAD"] + ["NA"] + [1.0] * (len(samples) - 1))
    rows.append(["G0"] + [1.0] * len(samples))
    with tempfile.TemporaryDirectory() as td:
        p = os.path.join(td, "t.xlsx")
        write_xlsx(p, ["Gene"] + samples, rows)
        g2, s2, X2, info = load_table(p)
    ok.append(("xlsx reader returns the written table", g2 == genes and s2 == samples and np.allclose(X2, X)))
    ok.append(("bad and repeated rows are dropped and counted", info["dropped_bad_value"] == 1 and info["dropped_repeated_name"] == 1))
    ok.append(("sample labels parsed", parse_sample("PCI-15B Prevotella-2") == ("PCI-15B", "P", 2) and parse_sample("OQO1 Control-1") == ("OQO1", "C", 1)))
    # R1: a true shared response gives a high split-control r; no shared response gives ~0 while the shared-control r is inflated
    for shared, name in ((1.0, "shared response"), (0.0, "no shared response")):
        genes, samples, X = synthetic(rng, shared=shared, panel=0, noise=0.5)
        des, L = design(samples), np.log2(X + 1.0)
        mask = expressed(X, des)
        ch = changes(L, des)
        r_sh = pearson(np.mean([ch[l]["F"] for l in des], axis=0)[mask], np.mean([ch[l]["P"] for l in des], axis=0)[mask])
        r_sp, per, npairs = split_control_r(L, des, mask)
        if shared:
            ok.append((f"R1 {name}: split-control r >= 0.5", r_sp >= 0.5 and npairs == 2))
        else:
            ok.append((f"R1 {name}: split-control r near 0 (|r| < 0.05) while shared-control r is inflated (> 0.2)", abs(r_sp) < 0.05 and r_sh > 0.2))
    # R2: a planted panel is found; a random panel is not; false-positive rate of the matched test on null panels
    genes, samples, X = synthetic(rng, panel=9)
    des, L = design(samples), np.log2(X + 1.0)
    mask, ch = expressed(X, des), changes(L, des)
    D = np.mean([(ch[l]["F"] + ch[l]["P"]) / 2 for l in des], axis=0)
    base = mock_mean(L, des)
    obs, null, share = matched_panels(D, base, mask, np.arange(9), rng, b=2000)
    ok.append(("R2 planted panel: share <= 0.05 and >= 5 genes in the top 1 %", share <= 0.05 and top_count(D, mask, np.arange(9))[0] >= 5))
    cand = np.flatnonzero(mask)[300:]
    hits = sum(matched_panels(D, base, mask, rng.choice(cand, 9, replace=False), rng, b=200)[2] <= 0.05 for _ in range(200))
    ok.append((f"R2 null panels: false-positive rate {hits / 200:.3f} <= 0.10", hits / 200 <= 0.10))
    ok.append(("pearson of a vector with itself is 1", abs(pearson(D, D) - 1) < 1e-12))
    for n, c in ok:
        print("PASS" if c else "FAIL", n)
    print(f"\nTUMOUR MICROBIOME HNSCC REPLAY SELF-TEST: {sum(bool(c) for _, c in ok)}/{len(ok)} pass")
    return 0 if all(c for _, c in ok) else 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--run")
    ap.add_argument("--out")
    a = ap.parse_args()
    sys.exit(selftest() if a.selftest else run(a.run, a.out))
