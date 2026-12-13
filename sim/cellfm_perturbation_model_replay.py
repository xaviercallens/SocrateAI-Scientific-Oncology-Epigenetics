#!/usr/bin/env python3
"""Replay of Zeng et al., Nat Commun 2025;16:4679 (CellFM, PMID 40393991, doi 10.1038/s41467-025-59926-5): does the published
perturbation-prediction score of the foundation model (CellFM + GEARS) exceed what the mean of the training perturbations gives on the
same public Perturb-seq data (Adamson, Norman; GEARS files on Harvard Dataverse), the same metric and the same kind of split?

Written 2026-12-13 by a language model (Claude). Not human-checked. Research only. Rule: protocol/CELLFM-PERTURBATION-MODEL-REPLAY-PREREG.md,
committed with this script before the run. One run, one analysis. numpy + scipy + h5py.
    python sim/cellfm_perturbation_model_replay.py --selftest
    python sim/cellfm_perturbation_model_replay.py --run DATA_DIR --out RESULT.json
DATA_DIR holds norman/perturb_processed.h5ad and adamson/perturb_processed.h5ad (unzipped Dataverse files 6154020 and 6154417).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys

import numpy as np

# Input files pinned before the run (sha256 of the unzipped h5ad files).
SHA = {"norman/perturb_processed.h5ad": "23ffb0fac6a847ff927cf7509d80d85052bfefbfb97610786a2dafaaefa0b6a0",
       "adamson/perturb_processed.h5ad": "a737244a4e4c7cc20c0265185417523af8295769b23af274ac23be61fed25f91"}
# Values published by the paper (Source Data file, sheets "fig 3b" and "fig 3c"), copied before the run.
PAPER = {"norman": {"pcc_de": {"CellFM+GEARS": 0.653, "GEARS": 0.616, "scGPT+GEARS": 0.646, "scFoundation+GEARS": 0.638},
                    "mse_de": {"CellFM+GEARS": 0.196, "GEARS": 0.274, "scGPT+GEARS": 0.221, "scFoundation+GEARS": 0.212}},
         "adamson": {"pcc_de": {"CellFM+GEARS": 0.786, "GEARS": 0.728, "scGPT+GEARS": 0.775, "scFoundation+GEARS": 0.781},
                     "mse_de": {"CellFM+GEARS": 0.158, "GEARS": 0.219, "scGPT+GEARS": 0.165, "scFoundation+GEARS": 0.171}}}
N_SPLITS = 1000            # GEARS "simulation" splits, seeds 1..N_SPLITS
TRAIN_GENE_FRAC, COMBO_SEEN2_TRAIN_FRAC, VAL_FRAC = 0.75, 0.75, 0.9
N_DE = 20
Q_BEATEN, Q_NOT_BEATEN = 0.05, 0.50


# ---------- split: port of the GEARS "simulation" split shipped with the paper's code (tutorials/Perturbation/gears/data_utils.py) ----------
def genes_of(perts):
    return np.unique([g for p in np.unique(perts) for g in p.split("+") if g != "ctrl"])


def perts_with(genes, pert_list, kind):
    gs = set(genes)
    cand = [p for p in pert_list if ("ctrl" in p.split("+")) == (kind == "single")]
    return [p for p in cand if any(g in gs for g in p.split("+") if g != "ctrl")]


def simulation_split(pert_list, gene_frac, combo_frac, seed):
    """Returns (train, test, subgroups). Same draws as the legacy numpy generator used by GEARS (seed reset before each draw)."""
    genes = genes_of(pert_list)
    train_genes = np.random.RandomState(seed).choice(genes, int(len(genes) * gene_frac), replace=False)
    tg = set(train_genes)
    ood = np.setdiff1d(genes, train_genes)
    train = list(perts_with(train_genes, pert_list, "single"))
    combo = perts_with(train_genes, pert_list, "combo")
    seen1 = [x for x in combo if sum(t in tg for t in x.split("+")) == 1]
    rest = np.setdiff1d(combo, seen1)
    if len(rest):
        combo_train = np.random.RandomState(seed).choice(rest, int(len(rest) * combo_frac), replace=False)
    else:
        combo_train = np.array([], dtype=str)
    seen2 = np.setdiff1d(rest, combo_train).tolist()
    train.extend(combo_train.tolist())
    unseen_single = perts_with(ood, pert_list, "single")
    seen0 = [x for x in perts_with(ood, pert_list, "combo") if sum(t in tg for t in x.split("+")) == 0]
    test = seen1 + seen2 + unseen_single + seen0
    assert len(train) + len(test) == len(pert_list), "split does not partition the perturbations"
    return train, test, {"combo_seen0": seen0, "combo_seen1": seen1, "combo_seen2": seen2, "unseen_single": unseen_single}


def gears_split(pert_list, seed):
    """Train / validation / test conditions as in GEARS split_data(split_type='simulation')."""
    train, test, sub = simulation_split(pert_list, TRAIN_GENE_FRAC, COMBO_SEEN2_TRAIN_FRAC, seed)
    train, val, _ = simulation_split(train, VAL_FRAC, VAL_FRAC, seed)
    return train, val, test, sub


# ---------- metric: as in the paper's code (compute_metrics, keys "pearson_de" and "mse_de") ----------
def pearson(a, b):
    a, b = a - a.mean(), b - b.mean()
    d = np.sqrt((a * a).sum() * (b * b).sum())
    return float((a * b).sum() / d) if d > 0 else 0.0   # the paper's code sets an undefined correlation to 0


def score_split(means, ctrl, de_idx, conds, train, test):
    """Mean-of-training-perturbations baseline: one prediction for every test condition = unweighted mean of the training conditions' mean
    profiles. Returns per-test-condition Pearson of the change on the 20 DE genes and MSE on the 20 DE genes."""
    pos = {c: i for i, c in enumerate(conds)}
    pred = means[[pos[c] for c in train]].mean(axis=0)
    pcc, mse = {}, {}
    for c in test:
        i = pos[c]
        idx = de_idx[c]
        pcc[c] = pearson(pred[idx] - ctrl[idx], means[i][idx] - ctrl[idx])
        mse[c] = float(((pred[idx] - means[i][idx]) ** 2).mean())
    return pcc, mse


def verdict(q):
    return "BASELINE_BEATEN" if q <= Q_BEATEN else ("BASELINE_NOT_BEATEN" if q >= Q_NOT_BEATEN else "UNDECIDED")


def overall(v):
    v = set(v)
    return "HOLDS" if v == {"BASELINE_BEATEN"} else ("DOES_NOT_HOLD" if v == {"BASELINE_NOT_BEATEN"} else "MIXED")


def summarise(x):
    x = np.asarray(x, float)
    return {"mean": float(x.mean()), "sd": float(x.std(ddof=1)), "p05": float(np.quantile(x, 0.05)), "median": float(np.median(x)),
            "p95": float(np.quantile(x, 0.95)), "min": float(x.min()), "max": float(x.max())}


def analyse(name, means, ctrl, de_idx, conds, n_splits=N_SPLITS, paper=None):
    paper = paper or PAPER[name]
    pcc, mse, ntr, nte = [], [], [], []
    sub_pcc = {}
    keep = {}
    for seed in range(1, n_splits + 1):
        train, val, test, sub = gears_split(conds, seed)
        p, m = score_split(means, ctrl, de_idx, conds, train, test)
        pcc.append(np.mean(list(p.values())))
        mse.append(np.mean(list(m.values())))
        ntr.append(len(train))
        nte.append(len(test))
        for k, lst in sub.items():
            if lst:
                sub_pcc.setdefault(k, []).append(np.mean([p[c] for c in lst]))
        if seed in (1, 3):
            keep[f"seed_{seed}"] = {"pcc_de": float(pcc[-1]), "mse_de": float(mse[-1]), "n_train": len(train), "n_val": len(val), "n_test": len(test)}
    pcc, mse = np.array(pcc), np.array(mse)
    out = {"n_conditions": len(conds), "n_splits": n_splits, "n_train_median": float(np.median(ntr)), "n_test_median": float(np.median(nte)),
           "baseline_pcc_de": summarise(pcc), "baseline_mse_de": summarise(mse),
           "baseline_pcc_de_by_test_subgroup_mean": {k: float(np.mean(v)) for k, v in sub_pcc.items()},
           "descriptive_seeds": keep, "paper": paper, "share_baseline_at_least_as_good": {}}
    for model in paper["pcc_de"]:
        out["share_baseline_at_least_as_good"][model] = {"pcc_de": float((pcc >= paper["pcc_de"][model]).mean()),
                                                         "mse_de": float((mse <= paper["mse_de"][model]).mean())}
    q = out["share_baseline_at_least_as_good"]["CellFM+GEARS"]
    out["E1_verdict_pcc_de"] = verdict(q["pcc_de"])
    out["E2_verdict_mse_de"] = verdict(q["mse_de"])
    return out


# ---------- data ----------
def load(path):
    import h5py
    from scipy import sparse
    with h5py.File(path, "r") as f:
        o = f["obs"]
        cats = o["__categories"]
        dec = lambda a: [x.decode() if isinstance(x, bytes) else str(x) for x in a]
        cond_cat, name_cat = dec(cats["condition"][:]), dec(cats["condition_name"][:])
        cc, nc = o["condition"][:].astype(int), o["condition_name"][:].astype(int)
        x = f["X"]
        shape = tuple(int(s) for s in x.attrs["shape"])
        X = sparse.csr_matrix((x["data"][:], x["indices"][:], x["indptr"][:]), shape=shape)
        var = dec(f["var"][f["var"].attrs["_index"]][:])
        gpos = {g: i for i, g in enumerate(var)}
        present = np.unique(cc)
        n_cells = np.bincount(cc, minlength=len(cond_cat))
        ind = sparse.csr_matrix((np.ones(len(cc), np.float64), (cc, np.arange(len(cc)))), shape=(len(cond_cat), len(cc)))
        sums = np.asarray((ind @ X.astype(np.float64)).todense())
        means_all = sums / np.maximum(n_cells, 1)[:, None]
        ctrl = means_all[cond_cat.index("ctrl")]
        conds = [cond_cat[i] for i in present if cond_cat[i] != "ctrl"]
        means = np.vstack([means_all[cond_cat.index(c)] for c in conds])
        de = f["uns"]["rank_genes_groups_cov_all"]
        de_idx = {}
        for c in conds:
            names = set(name_cat[j] for j in np.unique(nc[cc == cond_cat.index(c)]))
            if len(names) != 1:
                raise SystemExit(f"{c}: {len(names)} condition names")
            top = dec(de[names.pop()][:N_DE])
            # as in the paper's code: positions of the var names that are in the top-20 list
            idx = np.array(sorted(gpos[g] for g in top if g in gpos))
            if len(idx) != N_DE:
                raise SystemExit(f"{c}: {len(idx)} of {N_DE} DE genes found")
            de_idx[c] = idx
    return means, ctrl, de_idx, conds, {"cells": int(len(cc)), "control_cells": int(n_cells[cond_cat.index("ctrl")]), "genes": shape[1]}


def run(d, out):
    res = {"written_by": "a language model (Claude), not human-checked", "paper": "Zeng et al., Nat Commun 2025;16:4679, doi 10.1038/s41467-025-59926-5",
           "files_sha256": {}, "datasets": {}}
    for f, s in SHA.items():
        h = hashlib.sha256()
        with open(os.path.join(d, f), "rb") as fh:
            for blk in iter(lambda: fh.read(1 << 24), b""):
                h.update(blk)
        if h.hexdigest() != s:
            raise SystemExit(f"{f} differs from the pinned file")
        res["files_sha256"][f] = s
    # E0: the paper's own arithmetic, from its Source Data
    avg = lambda m, k: float(np.mean([PAPER[ds][k][m] for ds in PAPER]))
    res["E0_paper_arithmetic"] = {"pcc_de_average_gain_CellFM_minus_GEARS": avg("CellFM+GEARS", "pcc_de") - avg("GEARS", "pcc_de"),
                                  "mse_de_average_gain_GEARS_minus_CellFM": avg("GEARS", "mse_de") - avg("CellFM+GEARS", "mse_de"),
                                  "paper_text": "4.75% and 7% improvement regarding average PCC and MSE"}
    for name in ("adamson", "norman"):
        means, ctrl, de_idx, conds, info = load(os.path.join(d, name, "perturb_processed.h5ad"))
        r = analyse(name, means, ctrl, de_idx, conds)
        r.update(info)
        res["datasets"][name] = r
    res["E1_overall_pcc_de"] = overall([res["datasets"][n]["E1_verdict_pcc_de"] for n in res["datasets"]])
    res["E2_overall_mse_de"] = overall([res["datasets"][n]["E2_verdict_mse_de"] for n in res["datasets"]])
    res["rule"] = {"q": "share of the splits where the mean baseline is at least as good as the value published for CellFM+GEARS",
                   "BASELINE_BEATEN": f"q <= {Q_BEATEN}", "BASELINE_NOT_BEATEN": f"q >= {Q_NOT_BEATEN}", "overall": "HOLDS if beaten in both data sets, DOES_NOT_HOLD if not beaten in both, else MIXED"}
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != "files_sha256"}, indent=1))
    return 0


def selftest():
    rng = np.random.default_rng(5)
    ok = []
    genes = [f"G{i}" for i in range(40)]
    singles = [f"{g}+ctrl" for g in genes[:30]] + [f"ctrl+{g}" for g in genes[20:]]
    combos = sorted({"+".join(rng.choice(genes, 2, replace=False)) for _ in range(60)})
    perts = singles + combos
    tr, va, te, sub = gears_split(perts, 1)
    ok.append(("split partitions the conditions", sorted(tr + va + te) == sorted(perts) and not (set(tr) & set(te)) and not (set(tr) & set(va))))
    trg = set(genes_of([p for p in tr + va if "ctrl" in p.split("+")]))
    ok.append(("no unseen single shares a gene with the training singles", all(not (set(p.split("+")) - {"ctrl"}) & trg for p in sub["unseen_single"])))
    seen = set(genes_of(simulation_split(perts, TRAIN_GENE_FRAC, COMBO_SEEN2_TRAIN_FRAC, 1)[0]))
    ok.append(("combo subgroups: 0, 1 or 2 genes seen", all(sum(g in seen for g in p.split("+")) == k for k, key in ((0, "combo_seen0"), (2, "combo_seen2")) for p in sub[key])))
    ok.append(("same seed, same split; other seed, other split", gears_split(perts, 7)[2] == gears_split(perts, 7)[2] and gears_split(perts, 7)[2] != gears_split(perts, 8)[2]))
    only_single = [p for p in singles if p.endswith("+ctrl")]
    tr1, va1, te1, _ = gears_split(only_single, 2)
    ok.append(("single-only data: 25% of the genes in test", len(te1) == len(only_single) - int(len(only_single) * 0.75) and len(tr1) + len(va1) + len(te1) == len(only_single)))
    ok.append(("pearson: 1 for identical, 0 for constant", abs(pearson(np.arange(5.0), np.arange(5.0)) - 1) < 1e-12 and pearson(np.ones(5), np.arange(5.0)) == 0.0))
    # synthetic expression: (a) every perturbation shares one common shift -> the mean baseline scores high; (b) effects independent -> near 0
    ng = 300
    ctrl = rng.normal(2, 0.5, ng)
    common = rng.normal(0, 1, ng)
    de_idx = {p: np.sort(rng.choice(ng, N_DE, replace=False)) for p in perts}
    shared = np.vstack([ctrl + common + rng.normal(0, 0.3, ng) for _ in perts])
    indep = np.vstack([ctrl + rng.normal(0, 1, ng) for _ in perts])
    paper = {"pcc_de": {"CellFM+GEARS": 0.5}, "mse_de": {"CellFM+GEARS": 0.5}}
    a = analyse("syn", shared, ctrl, de_idx, perts, n_splits=40, paper=paper)
    b = analyse("syn", indep, ctrl, de_idx, perts, n_splits=40, paper=paper)
    ok.append(("shared shift: baseline PCC_de high, verdict BASELINE_NOT_BEATEN", a["baseline_pcc_de"]["median"] > 0.9 and a["E1_verdict_pcc_de"] == "BASELINE_NOT_BEATEN"))
    ok.append(("independent effects: baseline PCC_de near 0, verdict BASELINE_BEATEN", abs(b["baseline_pcc_de"]["median"]) < 0.1 and b["E1_verdict_pcc_de"] == "BASELINE_BEATEN"))
    ok.append(("verdict thresholds", verdict(0.05) == "BASELINE_BEATEN" and verdict(0.5) == "BASELINE_NOT_BEATEN" and verdict(0.2) == "UNDECIDED"
               and overall(["BASELINE_BEATEN", "BASELINE_NOT_BEATEN"]) == "MIXED" and overall(["BASELINE_NOT_BEATEN"] * 2) == "DOES_NOT_HOLD"))
    for n, c in ok:
        print("PASS" if c else "FAIL", n)
    print(f"\nCELLFM PERTURBATION MODEL REPLAY SELF-TEST: {sum(bool(c) for _, c in ok)}/{len(ok)} pass")
    return 0 if all(c for _, c in ok) else 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--run")
    ap.add_argument("--out")
    a = ap.parse_args()
    sys.exit(selftest() if a.selftest else run(a.run, a.out))
