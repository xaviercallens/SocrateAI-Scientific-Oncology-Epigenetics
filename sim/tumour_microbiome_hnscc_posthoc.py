#!/usr/bin/env python3
"""POST HOC look at R1 of the Silver et al. replay (GSE307471), written AFTER the registered verdict was read. Not registered; changes no verdict.

Question: is the low split-control correlation of R1 a lack of shared response, or the noise of single mock replicates?
A. Ceiling: the same bacterium against itself on disjoint samples (rep 1 - mock a) vs (rep 2 - mock b), compared with
   Fusobacterium vs Prevotella on disjoint samples of the same kind (one treated replicate, one mock replicate each).
B. Genes in the top 1 % of the Fusobacterium change (against mock a): what is their Prevotella change (against mock b)?

Written 2026-12-13 by a language model (Claude). Not human-checked. Research only.
    python sim/tumour_microbiome_hnscc_posthoc.py DATA_DIR OUT.json
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tumour_microbiome_hnscc_replay as R  # noqa: E402


def main(d, out):
    genes, samples, X, _ = R.load_table(os.path.join(d, R.HUMAN))
    des, L = R.design(samples), np.log2(X + 1.0)
    mask = R.expressed(X, des)
    res = {"written_by": "a language model (Claude), not human-checked", "status": "POST HOC, not registered, changes no verdict", "by_line": {}}
    acc = {k: [] for k in ("FF", "PP", "FP")}
    avg = {}
    for a, b in ((1, 2), (2, 1)):
        for l, t in des.items():
            d1 = {x: L[:, t[x][1]] - L[:, t["C"][a]] for x in "FP"}   # treated rep 1 against mock a
            d2 = {x: L[:, t[x][2]] - L[:, t["C"][b]] for x in "FP"}   # treated rep 2 against mock b
            r = {"FF": R.pearson(d1["F"][mask], d2["F"][mask]), "PP": R.pearson(d1["P"][mask], d2["P"][mask]),
                 "FP": (R.pearson(d1["F"][mask], d2["P"][mask]) + R.pearson(d1["P"][mask], d2["F"][mask])) / 2}
            res["by_line"].setdefault(l, {k: [] for k in r})
            for k, v in r.items():
                res["by_line"][l][k].append(v)
                acc[k].append(v)
            for x in "FP":
                avg.setdefault((a, x, 1), []).append(d1[x])
                avg.setdefault((a, x, 2), []).append(d2[x])
    res["by_line"] = {l: {k: float(np.mean(v)) for k, v in r.items()} for l, r in res["by_line"].items()}
    res["mean_over_lines"] = {k: float(np.mean(v)) for k, v in acc.items()}
    # line-averaged changes, disjoint samples
    la = {}
    for a in (1, 2):
        m = {k: np.mean(avg[(a, k[0], k[1])], axis=0) for k in (("F", 1), ("F", 2), ("P", 1), ("P", 2))}
        la.setdefault("FF", []).append(R.pearson(m[("F", 1)][mask], m[("F", 2)][mask]))
        la.setdefault("PP", []).append(R.pearson(m[("P", 1)][mask], m[("P", 2)][mask]))
        la.setdefault("FP", []).append((R.pearson(m[("F", 1)][mask], m[("P", 2)][mask]) + R.pearson(m[("P", 1)][mask], m[("F", 2)][mask])) / 2)
    res["line_averaged"] = {k: float(np.mean(v)) for k, v in la.items()}
    g = res["line_averaged"]
    res["line_averaged"]["FP_over_ceiling_sqrt_FF_PP"] = float(g["FP"] / np.sqrt(g["FF"] * g["PP"])) if g["FF"] > 0 and g["PP"] > 0 else None
    # B: top 1 % by Fusobacterium (mock a), Prevotella measured against mock b
    tops = []
    for a, b in ((1, 2), (2, 1)):
        f = np.mean([L[:, list(t["F"].values())].mean(axis=1) - L[:, t["C"][a]] for t in des.values()], axis=0)
        p = np.mean([L[:, list(t["P"].values())].mean(axis=1) - L[:, t["C"][b]] for t in des.values()], axis=0)
        sel = mask & (f >= np.quantile(f[mask], 0.99))
        tops.append({"n": int(sel.sum()), "median_fuso_change": float(np.median(f[sel])), "median_prevotella_change": float(np.median(p[sel])),
                     "share_prevotella_positive": float((p[sel] > 0).mean()), "share_prevotella_positive_all_expressed": float((p[mask] > 0).mean()),
                     "share_also_top_1pct_prevotella": float((p[sel] >= np.quantile(p[mask], 0.99)).mean())})
    res["top_1pct_fuso_genes"] = tops
    json.dump(res, open(out, "w", encoding="utf-8"), indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
