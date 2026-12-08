#!/usr/bin/env python3
"""OrgaGemma v4: one more piece of information per patient (the tumour subtype), tested on held-out patients.

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only.

Rules: protocol/ORGAGEMMA-V4-SUBTYPE-PREREG.md. Opened by the registered pass of v3.1.

Question: among patients with a recorded distant metastasis, does knowing the tumour subtype (column SUBTYPE
of MSK-MET, e.g. small-cell against adenocarcinoma of the lung) tell better WHICH patient has a metastasis at
a site than knowing the primary alone?

- Patients: MSK-MET patients of the 18 v3 primaries with at least one recorded distant metastasis in the six
  v3 sites. Split fixed by a hash of the patient identifier: 3 tenths are the test set, never fitted.
- "Primary alone": for a site, the share of TRAINING patients of the primary with a metastasis there.
- v4: the same share for the patient's subtype, pulled towards the primary's share:
  (patients of the subtype with the site + M x primary's share) / (patients of the subtype + M), M = 20.
- First design (preflight of 07:02 UTC: NOT REGISTRABLE, kept as a reported number): for each site, AUROC over
  the test patients, all primaries together, the primary's own organ left out, v4 minus primary alone; mean
  over the six sites; goal +0.01.
- Second design (the verdict): the same AUROC counted over pairs of test patients OF THE SAME PRIMARY only.
  Primary alone gives exactly 0.5 there. Gain = mean over the six sites of (AUROC of v4 within the primary
  minus 0.5). PASS if the gain is at least +0.01 and its 95 % percentile-bootstrap interval over test
  patients (10,000 draws, seed 0) is above 0.

    python3 -I -B sim/orgagemma_v4.py --selftest
    python3 -I -B sim/orgagemma_v4.py --run DATA_CLINICAL_SAMPLE.txt results/orgagemma_v4_subtype_20261208.json
    python3 -I -B sim/orgagemma_v4.py --write DATA_CLINICAL_SAMPLE.txt results/orgagemma_v4_subtype_rows.psv
"""
from __future__ import annotations

import hashlib
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import orgagemma_v3 as v3  # noqa: E402

FEATURE = "SUBTYPE"
SALT = "orgagemma-v4-split-20261208"
TEST_TENTHS = 3
M_PRIOR = 20.0
GOAL = 0.01
BOOT, SEED = 10000, 0
SITES = list(v3.S)


def is_test(pid):
    return int(hashlib.sha256((SALT + pid).encode()).hexdigest(), 16) % 10 < TEST_TENTHS


def table(patients, primaries):
    """Metastatic patients of the given primaries as arrays. A patient goes to the first primary whose rule
    it meets; `double` counts patients meeting more than one rule."""
    prim, sub, test, y, double = [], [], [], [], 0
    for d in patients:
        hits = [name for name, rule in primaries.items() if v3.belongs(d, rule)]
        if not hits or not any(d[c] == "Yes" for c in v3.SINKS.values()):
            continue
        double += len(hits) > 1
        prim.append(hits[0])
        sub.append(d[FEATURE])
        test.append(is_test(d["PATIENT_ID"]))
        y.append([d[v3.SINKS[s]] == "Yes" for s in SITES])
    names = sorted(set(prim), key=list(primaries).index)
    cells = sorted(set(zip(prim, sub)), key=lambda c: (names.index(c[0]), c[1]))
    index = {c: i for i, c in enumerate(cells)}
    return {"primaries": names, "cells": cells, "cell": np.array([index[c] for c in zip(prim, sub)]),
            "cell_primary": np.array([names.index(p) for p, _ in cells]),
            "test": np.array(test, bool), "y": np.array(y, bool), "double": double}


def fit(cell, y, cell_primary, m=M_PRIOR):
    """Scores per cell and site from the given (training) patients only: primary alone, and v4."""
    n_cells, n_prim = len(cell_primary), int(cell_primary.max()) + 1
    n_c = np.bincount(cell, minlength=n_cells).astype(float)
    k_c = np.array([np.bincount(cell, weights=y[:, j], minlength=n_cells) for j in range(y.shape[1])]).T
    n_p = np.bincount(cell_primary, weights=n_c, minlength=n_prim)
    k_p = np.array([np.bincount(cell_primary, weights=k_c[:, j], minlength=n_prim) for j in range(y.shape[1])]).T
    r = k_p / np.maximum(n_p, 1.0)[:, None]
    base = r[cell_primary]
    v4 = (k_c + m * base) / (n_c + m)[:, None]
    return base, v4


def eligible(names, cell_primary):
    """cells x sites: False where the site is the own organ of the cell's primary."""
    return np.array([[v3.OWN.get(names[p]) != s for s in SITES] for p in cell_primary])


def pair_counts(pos, neg, score):
    """pos, neg: (..., cells) counts of patients with and without the site; score: (cells,).
    Returns the number of pairs (one with, one without) ranked the right way, ties counted half, and the
    number of pairs."""
    u, inv = np.unique(np.round(score, 12), return_inverse=True)
    g = np.zeros((len(score), len(u)))
    g[np.arange(len(score)), inv] = 1.0
    p, n = pos @ g, neg @ g
    below = np.cumsum(n, axis=-1) - n
    return (p * (below + 0.5 * n)).sum(-1), p.sum(-1) * n.sum(-1)


def auroc(pos, neg, score):
    num, den = pair_counts(pos, neg, score)
    return num / den


def within(pos, neg, score, ok, cell_primary):
    """(draws, sites): AUROC over pairs of patients of the SAME primary. A primary whose patients all have the
    same score (primary alone, or a single subtype) counts 0.5 for each of its pairs."""
    out = np.empty((pos.shape[0], len(SITES)))
    for j in range(len(SITES)):
        num, den = np.zeros(pos.shape[0]), np.zeros(pos.shape[0])
        for pi in range(int(cell_primary.max()) + 1):
            k = np.flatnonzero(ok[:, j] & (cell_primary == pi))
            if len(k):
                a, b = pair_counts(pos[:, k, j], neg[:, k, j], score[k, j])
                num += a
                den += b
        out[:, j] = num / den
    return out


def counts(cell, y, n_cells, idx=None):
    """(draws, cells, sites) counts of patients with the site, and without; idx: (draws, n) resampled rows."""
    if idx is None:
        idx = np.arange(len(cell))[None, :]
    b = idx.shape[0]
    c = cell[idx]
    off = (np.arange(b)[:, None] * n_cells)
    tot = np.bincount((off + c).ravel(), minlength=b * n_cells).reshape(b, n_cells).astype(float)
    pos = np.empty((b, n_cells, y.shape[1]))
    for j in range(y.shape[1]):
        pos[:, :, j] = np.bincount((off + c).ravel(), weights=y[:, j][idx].ravel().astype(float),
                                   minlength=b * n_cells).reshape(b, n_cells)
    return pos, tot[:, :, None] - pos


def deltas(pos, neg, base, v4, ok):
    """(draws, sites): AUROC of primary alone, AUROC of v4."""
    a0 = np.empty((pos.shape[0], len(SITES)))
    a1 = np.empty_like(a0)
    for j in range(len(SITES)):
        k = np.flatnonzero(ok[:, j])
        a0[:, j] = auroc(pos[:, k, j], neg[:, k, j], base[k, j])
        a1[:, j] = auroc(pos[:, k, j], neg[:, k, j], v4[k, j])
    return a0, a1


def evaluate(t, boot=BOOT, seed=SEED, chunk=200, m=M_PRIOR):
    """Fit on the training patients, score the test patients, bootstrap the test patients."""
    tr, te = ~t["test"], t["test"]
    n_cells = len(t["cells"])
    base, v4 = fit(t["cell"][tr], t["y"][tr], t["cell_primary"], m)
    ok = eligible(t["primaries"], t["cell_primary"])
    cell, y = t["cell"][te], t["y"][te]
    cp = t["cell_primary"]
    pos, neg = counts(cell, y, n_cells)
    a0, a1 = deltas(pos, neg, base, v4, ok)
    w = within(pos, neg, v4, ok, cp)[0] - 0.5
    rng = np.random.default_rng(seed)
    means, wmeans = [], []
    for start in range(0, boot, chunk):
        idx = rng.integers(0, len(cell), size=(min(chunk, boot - start), len(cell)))
        bp, bn = counts(cell, y, n_cells, idx)
        b0, b1 = deltas(bp, bn, base, v4, ok)
        means.append((b1 - b0).mean(1))
        wmeans.append((within(bp, bn, v4, ok, cp) - 0.5).mean(1))
    means = np.concatenate(means) if means else np.array([np.nan])
    wmeans = np.concatenate(wmeans) if wmeans else np.array([np.nan])
    d = (a1 - a0)[0]
    lo, hi = (float(np.quantile(means, 0.025)), float(np.quantile(means, 0.975))) if boot else (float("nan"), float("nan"))
    wlo, whi = (float(np.quantile(wmeans, 0.025)), float(np.quantile(wmeans, 0.975))) if boot else (float("nan"), float("nan"))
    return {"within": {"mean_gain": float(w.mean()), "ci95": [wlo, whi],
                       "verdict": "PASS" if (w.mean() >= GOAL and wlo > 0) else "FAIL",
                       "auroc_within_primary_per_site": {s: float(w[j] + 0.5) for j, s in enumerate(SITES)}},
            "mean_delta": float(d.mean()), "ci95": [lo, hi],
            "verdict": "PASS" if (d.mean() >= GOAL and lo > 0) else "FAIL",
            "per_site": {s: {"auroc_primary_alone": float(a0[0, j]), "auroc_v4": float(a1[0, j]), "delta": float(d[j]),
                             "test_patients_with_site": int(y[:, j][ok[cell, j]].sum()),
                             "test_patients_scored": int(ok[cell, j].sum())} for j, s in enumerate(SITES)},
            "n_train": int(tr.sum()), "n_test": int(te.sum()), "base": base, "v4": v4}


def within_primary(t, base, v4):
    """Reported only: per primary with at least two subtypes among its test patients, AUROC of v4 inside the
    primary (primary alone is 0.5 there by construction), mean over the sites that can be scored."""
    te = t["test"]
    ok = eligible(t["primaries"], t["cell_primary"])
    out = {}
    for pi, name in enumerate(t["primaries"]):
        rows = te & (t["cell_primary"][t["cell"]] == pi)
        if len(set(t["cell"][rows])) < 2:
            continue
        pos, neg = counts(t["cell"][rows], t["y"][rows], len(t["cells"]))
        a = {}
        for j, s in enumerate(SITES):
            k = np.flatnonzero(ok[:, j] & (t["cell_primary"] == pi))
            if len(k) and pos[0, k, j].sum() >= 10 and neg[0, k, j].sum() >= 10:
                a[s] = round(float(auroc(pos[:, k, j], neg[:, k, j], v4[k, j])[0]), 4)
        out[name] = {"test_patients": int(rows.sum()), "auroc_v4_by_site": a,
                     "mean": round(float(np.mean(list(a.values()))), 4) if a else None}
    return out


def load(path):
    rows, _, _ = v3.load_frozen()
    return table(v3.read_patients(path), {k: r for k, r in v3.PRIMARIES.items() if k in rows})


def run(path, out_path):
    t = load(path)
    res = evaluate(t)
    base, v4 = res.pop("base"), res.pop("v4")
    te = t["test"]
    wi = res.pop("within")
    pooled = {"goal_reached": res.pop("verdict") == "PASS", "mean_gain": res.pop("mean_delta"), "ci95": res.pop("ci95"),
              "per_site": res.pop("per_site")}
    res = {"verdict": wi["verdict"], "verdict_arm_within_primary": wi, "earlier_goal_all_primaries_together": pooled, **res}
    out = {"label": "OrgaGemma v4 (subtype added to the primary) on held-out MSK-MET patients; pre-registered; internal "
                    "hold-out of one centre, not an external validation; written by a language model, not human-checked",
           "gate_file": "protocol/ORGAGEMMA-V4-SUBTYPE-PREREG.md", "sample_sha256": v3.sha256(path),
           "feature": FEATURE, "m_prior": M_PRIOR, "goal": GOAL, "boot": BOOT, "seed": SEED, "salt": SALT,
           "patients_meeting_two_primary_rules": t["double"], **res,
           "within_primary_reported": within_primary(t, base, v4),
           "cells": [{"primary": p, "subtype": s, "train": int(((t["cell"] == i) & ~te).sum()),
                      "test": int(((t["cell"] == i) & te).sum()),
                      "primary_alone": {x: round(float(base[i, j]), 4) for j, x in enumerate(SITES)},
                      "v4": {x: round(float(v4[i, j]), 4) for j, x in enumerate(SITES)}}
                     for i, (p, s) in enumerate(t["cells"])]}
    with open(out_path, "w") as fh:
        json.dump(out, fh, indent=1)
    print("train %d test %d | within the primary: mean AUROC gain %+.4f CI [%+.4f, %+.4f] | goal %+.2f | %s"
          % (res["n_train"], res["n_test"], wi["mean_gain"], wi["ci95"][0], wi["ci95"][1], GOAL, res["verdict"]))
    for s, a in wi["auroc_within_primary_per_site"].items():
        print("  %-16s AUROC of v4 within the primary %.4f (primary alone 0.5)" % (s, a))
    print("earlier goal, all primaries together: mean gain %+.4f CI [%+.4f, %+.4f] | %s"
          % (pooled["mean_gain"], pooled["ci95"][0], pooled["ci95"][1], "reached" if pooled["goal_reached"] else "not reached"))
    for s, d in pooled["per_site"].items():
        print("  %-16s primary alone %.4f  v4 %.4f  gain %+.4f" % (s, d["auroc_primary_alone"], d["auroc_v4"], d["delta"]))
    return 0


def write(path, out_path):
    """The v4 rows, fitted on ALL patients with the same rule. To be called only after a registered pass."""
    t = load(path)
    base, v4 = fit(t["cell"], t["y"], t["cell_primary"])
    sha = v3.sha256(path)
    with open(out_path, "w") as fh:
        fh.write("primary|subtype|n_metastatic|" + "|".join(SITES) + "|" + "|".join("primary_alone_" + s for s in SITES)
                 + "|provenance|version\n")
        for i, (p, s) in enumerate(t["cells"]):
            fh.write("|".join([p, s, str(int((t["cell"] == i).sum()))] + ["%.4f" % x for x in v4[i]] + ["%.4f" % x for x in base[i]]
                              + [f"msk_met_2021:data_clinical_sample.txt:sha256:{sha[:16]}", "v4"]) + "\n")
    print("rows", len(t["cells"]), "->", out_path)
    return 0


def selftest() -> int:
    ok = []

    def ck(name, cond, info=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}  {'' if cond else info}")

    rng = np.random.default_rng(0)
    ids = ["P-%07d" % i for i in range(20000)]
    share = np.mean([is_test(i) for i in ids])
    ck("the split is fixed by the patient identifier and holds out about 3 tenths",
       0.28 < share < 0.32 and [is_test(i) for i in ids[:50]] == [is_test(i) for i in ids[:50]], share)

    score = np.array([0.2, 0.5, 0.5, 0.9])
    pos, neg = np.array([[1.0, 3.0, 2.0, 6.0]]), np.array([[7.0, 2.0, 4.0, 1.0]])
    brute = sum(pos[0, i] * neg[0, j] * (1.0 if score[i] > score[j] else 0.5 if score[i] == score[j] else 0.0)
                for i in range(4) for j in range(4)) / (pos.sum() * neg.sum())
    ck("AUROC from counts equals the pairwise definition, ties counted half", abs(auroc(pos, neg, score)[0] - brute) < 1e-12,
       (auroc(pos, neg, score), brute))

    def fake(effect, n=9000, seed=1):
        r = np.random.default_rng(seed)
        prims = {"Lung": {"type": ["L"]}, "Liver": {"type": ["H"]}, "Breast": {"type": ["B"]}, "Prostate": {"type": ["P"]}}
        subs = {"Lung": ["a", "b", "c"], "Liver": ["a", "b"], "Breast": ["a", "b", "c", "d"], "Prostate": ["a"]}
        rate = {p: r.uniform(0.1, 0.6, size=len(SITES)) for p in prims}
        shift = {(p, s): effect * r.normal(size=len(SITES)) for p in prims for s in subs[p]}
        pats = []
        for i in range(n):
            p = list(prims)[r.integers(0, 4)]
            s = subs[p][r.integers(0, len(subs[p]))]
            lo = np.log(rate[p] / (1 - rate[p])) + shift[(p, s)]
            yy = r.random(len(SITES)) < 1 / (1 + np.exp(-lo))
            if not yy.any():                               # every patient is metastatic somewhere
                yy[r.integers(0, len(SITES))] = True
            d = {"PATIENT_ID": "S-%06d" % i, "CANCER_TYPE": prims[p]["type"][0], FEATURE: s}
            d.update({v3.SINKS[x]: ("Yes" if yy[j] else "No") for j, x in enumerate(SITES)})
            pats.append(d)
        return table(pats, prims)

    old = dict(v3.COLUMN)
    v3.COLUMN.clear()
    v3.COLUMN.update({"type": "CANCER_TYPE"})
    try:
        strong, none = fake(1.0), fake(0.0)
    finally:
        v3.COLUMN.clear()
        v3.COLUMN.update(old)
    rs, rn = evaluate(strong, boot=400), evaluate(none, boot=400)
    ck("subtypes that matter: the gain is above the goal and the verdict is PASS",
       rs["verdict"] == "PASS" and rs["mean_delta"] > 0.02, (rs["mean_delta"], rs["ci95"]))
    ck("subtypes that do not matter: no gain, FAIL", rn["verdict"] == "FAIL" and rn["mean_delta"] < 0.005, (rn["mean_delta"], rn["ci95"]))
    names = strong["primaries"]
    okm = eligible(names, strong["cell_primary"])
    ck("own organ left out: liver primaries are not scored for liver, lung primaries not for lung",
       not okm[strong["cell_primary"] == names.index("Liver"), SITES.index("Liver_Met")].any()
       and not okm[strong["cell_primary"] == names.index("Lung"), SITES.index("Lung_Met")].any()
       and okm[strong["cell_primary"] == names.index("Breast")].all())
    t2 = {k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in strong.items()}
    t2["y"][t2["test"]] = rng.random(t2["y"][t2["test"]].shape) < 0.5
    ck("the fit never sees the test patients: changing their outcomes changes no score",
       np.array_equal(evaluate(t2, boot=0)["v4"], rs["v4"]) and np.array_equal(evaluate(t2, boot=0)["base"], rs["base"]))
    cell = np.array([0, 0, 0, 0, 1, 1])
    y = np.array([[1], [1], [0], [0], [1], [1]], bool)
    b, v = fit(cell, y, np.array([0, 0, 0]), m=20.0)
    ck("a subtype is pulled towards its primary; a subtype unseen in training gets the primary's share",
       abs(b[0, 0] - 4 / 6) < 1e-12 and abs(v[1, 0] - (2 + 20 * 4 / 6) / 22) < 1e-12 and abs(v[2, 0] - 4 / 6) < 1e-12, (b, v))
    p1, n1 = counts(cell, y, 3)
    p2, n2 = counts(cell, y, 3, np.array([[0, 1, 2, 3, 4, 5], [4, 4, 4, 4, 4, 4]]))
    ck("resampled counts: the identity draw gives the original counts; a draw of one patient six times counts it six times",
       np.array_equal(p1[0], p2[0]) and np.array_equal(n1[0], n2[0]) and p2[1, 1, 0] == 6 and n2[1].sum() == 0)
    one = evaluate({**strong, "cell": strong["cell_primary"][strong["cell"]],
                    "cells": [(p, "all") for p in names], "cell_primary": np.arange(len(names))}, boot=0)
    ck("a model with a single subtype per primary has a gain of exactly 0, pooled and within the primary",
       abs(one["mean_delta"]) < 1e-12 and abs(one["within"]["mean_gain"]) < 1e-12)
    ck("within the primary: subtypes that matter pass, subtypes that do not matter fail",
       rs["within"]["verdict"] == "PASS" and rs["within"]["mean_gain"] > 0.05
       and rn["within"]["verdict"] == "FAIL" and abs(rn["within"]["mean_gain"]) < 0.02, (rs["within"], rn["within"]))
    te_ = strong["test"]
    cp_, j_ = strong["cell_primary"], SITES.index("Bone_Met")
    num = den = 0.0
    for pi in range(len(names)):
        rows = np.flatnonzero(te_ & (cp_[strong["cell"]] == pi))
        sc, yy = rs["v4"][strong["cell"][rows], j_], strong["y"][rows, j_]
        a, b = sc[yy], sc[~yy]
        num += (a[:, None] > b[None, :]).sum() + 0.5 * (np.abs(a[:, None] - b[None, :]) < 1e-12).sum()
        den += len(a) * len(b)
    ck("the within-primary AUROC equals a direct count over pairs of patients of the same primary",
       abs(rs["within"]["auroc_within_primary_per_site"]["Bone_Met"] - num / den) < 1e-9,
       (rs["within"]["auroc_within_primary_per_site"]["Bone_Met"], num / den))
    print(f"\nORGAGEMMA V4 SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    if "--run" in sys.argv:
        i = sys.argv.index("--run")
        sys.exit(run(sys.argv[i + 1], sys.argv[i + 2]))
    if "--write" in sys.argv:
        i = sys.argv.index("--write")
        sys.exit(write(sys.argv[i + 1], sys.argv[i + 2]))
    print(__doc__)
