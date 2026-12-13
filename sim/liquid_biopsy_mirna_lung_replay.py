#!/usr/bin/env python3
"""Replay of Dama et al., Biomark Res 2025;13:74 (PMID 40380218): plasma 9-microRNA signature for lung cancer early detection.
Authors' public data: GEO GSE279209 (normalised Crt values, 49 miRNAs, 333 plasma samples, two screening centres MUG and HUM).

Written 2026-12-13 by a language model (Claude). Not human-checked. Rules: protocol/LIQUID-BIOPSY-MIRNA-LUNG-REPLAY-PREREG.md, committed
with this script before the run. One run, one analysis. numpy only (+ the standard library).
    python3 -I -B sim/liquid_biopsy_mirna_lung_replay.py --selftest
    python3 -I -B sim/liquid_biopsy_mirna_lung_replay.py --run DATA_DIR --out RESULT.json
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
import re
import sys

import numpy as np

SHA = {"GSE279209_normalized_Crt_values.txt.gz": "0ac2a2ecd996fe226b52f0cd5db3227364a9a0723cd7b45392dd982bb533a029",
       "GSE279209_series_matrix.txt.gz": "cda1cb308cd4c3916790bd072998d0ee3969b320f0d5b16c4534f75bcd1990f8"}  # pinned before the run
SEED, B_RANDOM, B_PERM, B_BOOT, ALPHA = 20261213, 10000, 1000, 2000, 0.05
# The nine miRNAs of the paper's signature (Table S12 of the paper), written as in the GEO row names (ids, not display names).
SIG = ["hsa_miR_29a_3p", "hsa_miR_30c_5p", "hsa_miR_184", "hsa_miR_190b", "hsa_miR_200c_3p", "hsa_miR_218_5p", "hsa_miR_328_3p",
       "hsa_miR_450b_5p", "hsa_miR_1233_3p"]
# Published coefficients of the MUG model (Table S12), same order as SIG; used only for the descriptive sign check and one secondary line.
SIG_COEF_MUG = [-0.3578, 1.5194, 0.1151, -0.0335, -0.2769, -0.0265, -0.9112, 0.0709, 0.0622]
SIG_INTERCEPT_MUG = -2.7465
# Claimed numbers (paper abstract, Table S6, Table S8, Fig 2) and accepted windows (rule file)
CLAIM = {"R1_auc_mug": 0.78, "R2_auc_hum": 0.75, "R3_stage1_mug": 0.76, "R3_stage1_hum": 0.69, "R4_benign_hum": 0.71,
         "R5_optadj_mug": 0.73, "R5_optadj_hum": 0.64}
WIN = {"R1": (0.75, 0.81), "R2a": (0.72, 0.78), "R3_mug": (0.73, 0.79), "R3_hum": (0.64, 0.74), "R4": (0.67, 0.75),
       "R5_mug": (0.70, 0.76), "R5_hum": (0.61, 0.67)}


# ---------------------------------------------------------------- statistics
def auc(s, y):
    """P(score of a case > score of a control), ties 1/2, rank based."""
    s, y = np.asarray(s, float), np.asarray(y)
    n1, n0 = int((y == 1).sum()), int((y == 0).sum())
    if n1 == 0 or n0 == 0:
        return float("nan")
    order = np.argsort(s, kind="mergesort")
    ss = s[order]
    ranks = np.empty(len(s))
    i = 0
    while i < len(ss):
        j = i
        while j + 1 < len(ss) and ss[j + 1] == ss[i]:
            j += 1
        ranks[order[i:j + 1]] = (i + j) / 2.0 + 1.0
        i = j + 1
    return float((ranks[y == 1].sum() - n1 * (n1 + 1) / 2.0) / (n1 * n0))


def logit_fit(X, y, ridge=1e-6, iters=60):
    """Logistic regression with intercept by damped Newton; tiny ridge on slopes only for numerical safety. Returns (b0, b)."""
    n, p = X.shape
    mu, sd = X.mean(0), X.std(0)
    sd = np.where(sd > 0, sd, 1.0)
    Z = np.hstack([np.ones((n, 1)), (X - mu) / sd])
    w = np.zeros(p + 1)
    pen = np.r_[0.0, np.full(p, ridge)]
    for _ in range(iters):
        eta = np.clip(Z @ w, -30, 30)
        pr = 1 / (1 + np.exp(-eta))
        g = Z.T @ (y - pr) - pen * w
        H = (Z * (pr * (1 - pr))[:, None]).T @ Z + np.diag(pen) + 1e-10 * np.eye(p + 1)
        step = np.linalg.solve(H, g)
        w = w + step
        if np.abs(step).max() < 1e-8:
            break
    b = w[1:] / sd
    return float(w[0] - (b * mu).sum()), b


def lin(X, fit):
    return X @ fit[1] + fit[0]


def forward_select(X, y, k):
    """Forward selection of k columns by the efficient-score statistic (vectorised); one refit per step."""
    n, m = X.shape
    chosen = []
    for _ in range(k):
        if chosen:
            b0, b = logit_fit(X[:, chosen], y)
            pr = 1 / (1 + np.exp(-np.clip(X[:, chosen] @ b + b0, -30, 30)))
        else:
            pr = np.full(n, y.mean())
        W = pr * (1 - pr)
        A = np.hstack([np.ones((n, 1)), X[:, chosen]]) if chosen else np.ones((n, 1))
        r = y - pr
        Xc = X - X.mean(0)
        U = Xc.T @ r
        IAA = (A * W[:, None]).T @ A + 1e-9 * np.eye(A.shape[1])
        IjA = (Xc * W[:, None]).T @ A
        Ijj = ((Xc ** 2) * W[:, None]).sum(0)
        resid = Ijj - np.einsum("ij,jk,ik->i", IjA, np.linalg.inv(IAA), IjA)
        stat = np.where(resid > 1e-12, U ** 2 / np.maximum(resid, 1e-12), -1.0)
        stat[chosen] = -1.0
        chosen.append(int(np.argmax(stat)))
    return chosen


def boot_auc_ci(s, y, rng, b=B_BOOT):
    i1, i0 = np.where(y == 1)[0], np.where(y == 0)[0]
    out = np.empty(b)
    for k in range(b):
        idx = np.r_[rng.choice(i1, len(i1)), rng.choice(i0, len(i0))]
        out[k] = auc(s[idx], y[idx])
    return float(np.quantile(out, 0.025)), float(np.quantile(out, 0.975))


def optimism_adjusted(X, y, rng, b=200):
    """Harrell optimism correction by bootstrap, as the authors did (200 resamples)."""
    app = auc(lin(X, logit_fit(X, y)), y)
    opt = []
    for _ in range(b):
        idx = rng.integers(0, len(y), len(y))
        if y[idx].sum() in (0, len(idx)):
            continue
        f = logit_fit(X[idx], y[idx])
        opt.append(auc(lin(X[idx], f), y[idx]) - auc(lin(X, f), y))
    return app - float(np.mean(opt)), app


def youden(s, y):
    best = (-1, None)
    for t in np.unique(s):
        se, sp = float((s[y == 1] >= t).mean()), float((s[y == 0] < t).mean())
        if se + sp - 1 > best[0]:
            best = (se + sp - 1, (se, sp))
    return best[1]


# ---------------------------------------------------------------- data
def open_text(p):
    return gzip.open(p, "rt", encoding="utf-8")


def load(d):
    with open_text(os.path.join(d, "GSE279209_normalized_Crt_values.txt.gz")) as fh:
        rows = [ln.rstrip("\n").split("\t") for ln in fh if ln.strip()]
    samples = rows[0][1:]
    mirs = [r[0] for r in rows[1:]]
    X = np.array([[float(v) for v in r[1:]] for r in rows[1:]]).T          # samples x miRNAs
    titles, chars = None, []
    with open_text(os.path.join(d, "GSE279209_series_matrix.txt.gz")) as fh:
        for ln in fh:
            if ln.startswith("!Sample_title"):
                titles = [t.strip('"') for t in ln.rstrip("\n").split("\t")[1:]]
            elif ln.startswith("!Sample_characteristics_ch1"):
                chars.append([t.strip('"') for t in ln.rstrip("\n").split("\t")[1:]])
    meta = {}
    for j, t in enumerate(titles):
        grp, sid = t.split("_", 1)
        kv = {}
        for row in chars:
            if j < len(row) and ": " in row[j]:
                k, v = row[j].split(": ", 1)
                kv[k.strip()] = v.strip()
        meta[sid] = {"group": grp, "center": kv.get("center"), "stage": kv.get("Stage")}
    idx = {s: i for i, s in enumerate(samples)}
    ids = [s for s in meta if s in idx]
    if len(ids) != len(meta) or len(ids) != len(samples):
        raise SystemExit(f"sample ids differ: {len(ids)} matched, {len(meta)} in series matrix, {len(samples)} in table")
    order = [idx[s] for s in ids]
    return {"X": X[order], "mirs": mirs, "group": np.array([meta[s]["group"] for s in ids]),
            "center": np.array([meta[s]["center"] for s in ids]), "stage": np.array([meta[s]["stage"] or "" for s in ids])}


def subset(D, center, groups):
    m = (D["center"] == center) & np.isin(D["group"], groups)
    return D["X"][m], (D["group"][m] == "TUMOR").astype(int), D["stage"][m]


def detection_tertile(X):
    det = (X < 35).mean(0)
    return np.searchsorted(np.quantile(det, [1 / 3, 2 / 3]), det)


# ---------------------------------------------------------------- analysis
def analyse(D, rng, b_random=B_RANDOM, b_perm=B_PERM, b_boot=B_BOOT):
    pos = {m: i for i, m in enumerate(D["mirs"])}
    miss = [m for m in SIG if m not in pos]
    if miss:
        raise SystemExit(f"signature miRNAs not found in the table: {miss}")
    sig = [pos[m] for m in SIG]
    Xm, ym, sm = subset(D, "MUG", ["TUMOR", "CONTROL"])
    Xh, yh, sh = subset(D, "HUM", ["TUMOR", "CONTROL"])
    Xhb, yhb, _ = subset(D, "HUM", ["TUMOR", "BENIGN"])
    counts = {"MUG": {"LC": int(ym.sum()), "N": int((1 - ym).sum())}, "HUM": {"LC": int(yh.sum()), "N": int((1 - yh).sum())},
              "HUM_benign": int((yhb == 0).sum())}
    res = {"E0_counts": counts}
    fm = logit_fit(Xm[:, sig], ym)
    fh = logit_fit(Xh[:, sig], yh)
    sm_lin, sh_lin_own, sh_lin_transfer = lin(Xm[:, sig], fm), lin(Xh[:, sig], fh), lin(Xh[:, sig], fm)
    # R1
    se, sp = youden(sm_lin, ym)
    res["R1"] = {"auc_mug_apparent": auc(sm_lin, ym), "youden_se": se, "youden_sp": sp,
                 "coef_sign_agreement_with_TableS12": int((np.sign(fm[1]) == np.sign(SIG_COEF_MUG)).sum()), "n_coef": len(SIG)}
    res["R1"]["verdict"] = "CONFIRMED" if WIN["R1"][0] <= res["R1"]["auc_mug_apparent"] <= WIN["R1"][1] else "NOT CONFIRMED"
    # R2: (a) as in Table S6 (refit in HUM); (b) as validation (MUG model applied to HUM)
    a_own, a_tr = auc(sh_lin_own, yh), auc(sh_lin_transfer, yh)
    lo, hi = boot_auc_ci(sh_lin_transfer, yh, rng, b_boot)
    pub_tr = auc(lin_pub(Xh[:, sig]), yh)
    perm_p = float((1 + sum(auc(sh_lin_transfer, rng.permutation(yh)) >= a_tr for _ in range(2000))) / 2001)
    v_b = "CONFIRMED" if (a_tr >= 0.70 and lo > 0.5) else ("REFUTED" if a_tr < 0.60 else "NOT CONFIRMED")
    res["R2"] = {"a_auc_hum_refit_in_hum": a_own, "a_verdict": "CONFIRMED" if WIN["R2a"][0] <= a_own <= WIN["R2a"][1] else "NOT CONFIRMED",
                 "b_auc_hum_mug_model": a_tr, "b_boot_ci95": [lo, hi], "b_perm_p_one_sided": perm_p, "b_auc_hum_published_coefficients": pub_tr,
                 "b_verdict": v_b}
    # R3: stage I against all controls, own-cohort fits as in the paper
    m1 = (sm == "") | np.isin(sm, ["IA", "IB"])
    h1 = (sh == "") | np.isin(sh, ["IA", "IB"])
    a3m, a3h = auc(sm_lin[m1], ym[m1]), auc(sh_lin_own[h1], yh[h1])
    a3h_tr = auc(sh_lin_transfer[h1], yh[h1])
    res["R3"] = {"n_stage1_mug": int(((ym == 1) & m1).sum()), "n_stage1_hum": int(((yh == 1) & h1).sum()), "auc_stage1_mug": a3m,
                 "auc_stage1_hum_refit": a3h, "auc_stage1_hum_mug_model": a3h_tr,
                 "verdict": "CONFIRMED" if (WIN["R3_mug"][0] <= a3m <= WIN["R3_mug"][1] and WIN["R3_hum"][0] <= a3h <= WIN["R3_hum"][1]) else "NOT CONFIRMED"}
    # R4: lung cancer against benign nodules in HUM, HUM-refit model (primary) and MUG model (secondary)
    s_b_own, s_b_mug = lin(Xhb[:, sig], fh), lin(Xhb[:, sig], fm)
    a4, a4m = auc(s_b_own, yhb), auc(s_b_mug, yhb)
    res["R4"] = {"auc_lc_vs_benign_hum_refit": a4, "auc_lc_vs_benign_mug_model": a4m, "n_lc": int(yhb.sum()), "n_benign": int((1 - yhb).sum()),
                 "verdict": "CONFIRMED" if WIN["R4"][0] <= a4 <= WIN["R4"][1] else "NOT CONFIRMED"}
    # R5: the authors' optimism-adjusted AUC
    o_m, _ = optimism_adjusted(Xm[:, sig], ym, rng)
    o_h, _ = optimism_adjusted(Xh[:, sig], yh, rng)
    res["R5"] = {"optimism_adjusted_auc_mug": o_m, "optimism_adjusted_auc_hum": o_h,
                 "verdict": "CONFIRMED" if (WIN["R5_mug"][0] <= o_m <= WIN["R5_mug"][1] and WIN["R5_hum"][0] <= o_h <= WIN["R5_hum"][1]) else "NOT CONFIRMED"}
    # R6a: matched random 9-miRNA panels (same detection tertile miRNA by miRNA), fitted on MUG, applied to HUM
    tert = detection_tertile(D["X"])
    pools = {t: [i for i in range(len(D["mirs"])) if tert[i] == t and i not in sig] for t in range(3)}
    need = [tert[i] for i in sig]
    null_tr, null_app = np.empty(b_random), np.empty(b_random)
    for b in range(b_random):
        panel, used = [], set()
        for t in need:
            c = [i for i in pools[t] if i not in used]
            j = c[rng.integers(len(c))]
            used.add(j)
            panel.append(j)
        f = logit_fit(Xm[:, panel], ym)
        null_tr[b] = auc(lin(Xh[:, panel], f), yh)
        null_app[b] = auc(lin(Xm[:, panel], f), ym)
    share_tr = float((1 + (null_tr >= a_tr).sum()) / (b_random + 1))
    share_app = float((1 + (null_app >= res["R1"]["auc_mug_apparent"]).sum()) / (b_random + 1))
    res["R6a_random_panels"] = {"b": b_random, "transfer_auc_mean": float(null_tr.mean()), "transfer_auc_p95": float(np.quantile(null_tr, 0.95)),
                                "share_ge_signature_transfer": share_tr, "apparent_auc_mean": float(null_app.mean()),
                                "apparent_auc_p95": float(np.quantile(null_app, 0.95)), "share_ge_signature_apparent": share_app,
                                "verdict": "SPECIFIC" if share_tr <= ALPHA else "NOT_SPECIFIC"}
    # R6b: is an apparent AUC of this size reachable by selecting 9 of 49 miRNAs on permuted labels (same selection depth)?
    sel_real = forward_select(Xm, ym, 9)
    app_real = auc(lin(Xm[:, sel_real], logit_fit(Xm[:, sel_real], ym)), ym)
    nullp = np.empty(b_perm)
    for b in range(b_perm):
        yp = rng.permutation(ym)
        s = forward_select(Xm, yp, 9)
        nullp[b] = auc(lin(Xm[:, s], logit_fit(Xm[:, s], yp)), yp)
    res["R6b_selection_null"] = {"b": b_perm, "reselected_panel_in_mug": [D["mirs"][i] for i in sel_real],
                                 "overlap_with_published_9": int(len(set(sel_real) & set(sig))), "reselected_apparent_auc": app_real,
                                 "null_mean": float(nullp.mean()), "null_p95": float(np.quantile(nullp, 0.95)),
                                 "p_published_apparent_ge_null": float((1 + (nullp >= res["R1"]["auc_mug_apparent"]).sum()) / (b_perm + 1)),
                                 "p_reselected_apparent_ge_null": float((1 + (nullp >= app_real).sum()) / (b_perm + 1))}
    res["R6b_selection_null"]["verdict"] = "ABOVE_SELECTION_NOISE" if res["R6b_selection_null"]["p_published_apparent_ge_null"] <= ALPHA else "WITHIN_SELECTION_NOISE"
    return res


def lin_pub(X9):
    return X9 @ np.array(SIG_COEF_MUG) + SIG_INTERCEPT_MUG


def run(d, out):
    for f, s in SHA.items():
        h = hashlib.sha256(open(os.path.join(d, f), "rb").read()).hexdigest()
        if h != s:
            raise SystemExit(f"{f} differs from the pinned sha256")
    D = load(d)
    rng = np.random.default_rng(SEED)
    res = analyse(D, rng)
    res = {"written_by": "a language model (Claude), not human-checked", "files_sha256": SHA, "seed": SEED, "n_samples": int(len(D["group"])),
           "n_mirnas": len(D["mirs"]), **res}
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != "files_sha256"}, indent=1))
    return 0


# ---------------------------------------------------------------- self-test and feasibility (synthetic data only)
def synth(rng, n_case, n_ctrl, m=49, k_true=9, shift=0.45):
    y = np.r_[np.ones(n_case), np.zeros(n_ctrl)].astype(int)
    X = rng.normal(25, 2, (len(y), m))
    X[y == 1, :k_true] += shift * 2          # planted shift, in units of sd 2
    return X, y


def selftest():
    rng = np.random.default_rng(3)
    ok = []
    y = np.array([1] * 10 + [0] * 30)
    ok.append(("auc = 1 for perfect, 0.5 for constant", auc(np.r_[np.ones(10), np.zeros(30)], y) == 1.0 and auc(np.zeros(40), y) == 0.5))
    s = np.r_[rng.normal(1, 1, 10), rng.normal(0, 1, 30)]
    from itertools import product
    brute = np.mean([(a > b) + 0.5 * (a == b) for a, b in product(s[:10], s[10:])])
    ok.append(("rank AUC equals brute force", abs(auc(s, y) - brute) < 1e-12))
    X, yy = synth(rng, 300, 300, m=5, k_true=2, shift=0.5)
    f = logit_fit(X, yy)
    ok.append(("logit recovers planted signs, null columns near 0", f[1][0] > 0.15 and f[1][1] > 0.15 and np.abs(f[1][2:]).max() < 0.15))
    Xs, ys = synth(rng, 60, 180, k_true=9, shift=0.5)
    sel = forward_select(Xs, ys, 9)
    ok.append(("forward selection finds >= 7 of 9 planted miRNAs", len(set(sel) & set(range(9))) >= 7))
    Xn = rng.normal(25, 2, (240, 49))
    yn = (rng.random(240) < 0.25).astype(int)
    sn = forward_select(Xn, yn, 9)
    ok.append(("selection on noise finds an apparent AUC above 0.5 (optimism exists)", auc(lin(Xn[:, sn], logit_fit(Xn[:, sn], yn)), yn) > 0.6))
    # label permutation of an unpermuted-ids check: tertile pools are disjoint from signature and each non-empty
    Xt = rng.normal(30, 4, (100, 49)) + np.linspace(0, 14, 49)
    t = detection_tertile(Xt)
    ok.append(("detection tertiles all populated", set(t) == {0, 1, 2}))
    # feasibility: planted signal of the claimed size must be reachable by the rules (see rule file)
    f_rng = np.random.default_rng(11)
    reach = feasibility(f_rng, reps=60)
    print("feasibility (60 synthetic replicates each):", json.dumps(reach))
    ok.append(("R1 window reachable: planted apparent AUC ~0.78 lands in [0.75,0.81] in >= 50 % of replicates", reach["r1_in_window"] >= 0.5))
    ok.append(("R2b reachable: planted transfer AUC ~0.75 meets (>=0.70 and CI low > 0.5) in >= 50 % of replicates", reach["r2b_pass_planted"] >= 0.5))
    ok.append(("R2b false-positive rate under no signal below 5 %", reach["r2b_pass_null"] <= 0.05))
    ok.append(("R6b reachable: planted AUC ~0.78 exceeds the selection-noise 95th centile in >= 50 % of replicates", reach["r6b_above_null_planted"] >= 0.5))
    ok.append(("R6b noise ceiling: apparent AUC of 9 of 49 selected on noise has mean below the planted 0.78", reach["r6b_null_mean"] < 0.78))
    for n, c in ok:
        print("PASS" if c else "FAIL", n)
    print(f"\nLIQUID-BIOPSY MIRNA LUNG REPLAY SELF-TEST: {sum(c for _, c in ok)}/{len(ok)} pass")
    return 0 if all(c for _, c in ok) else 1


def feasibility(rng, reps=60):
    """Synthetic data with the real design (MUG 50/150, HUM 22/71; 49 miRNAs; 9 planted). Scenario B (shift 0.24): selected panel has apparent AUC about 0.79 in MUG; scenario A (shift 0.36): true transfer AUC about 0.75. The
    same shift is used in HUM."""
    r1 = r2 = r2n = r6 = 0
    app, nullm, tr_true = [], [], []
    for _ in range(reps):
        Xm, ym = synth(rng, 50, 150, shift=0.24)
        Xh, yh = synth(rng, 22, 71, shift=0.24)
        f = logit_fit(Xm[:, :9], ym)
        a = auc(lin(Xm[:, :9], f), ym)
        sel = forward_select(Xm, ym, 9)          # the authors selected their panel from 49: planted data are selected the same way
        a_sel = auc(lin(Xm[:, sel], logit_fit(Xm[:, sel], ym)), ym)
        app.append(a_sel)
        r1 += 0.75 <= a_sel <= 0.81
        XmA, ymA = synth(rng, 50, 150, shift=0.36)       # scenario A: fixed true 9, true transfer AUC about 0.75, as claimed
        XhA, yhA = synth(rng, 22, 71, shift=0.36)
        fA = logit_fit(XmA[:, :9], ymA)
        tA = auc(lin(XhA[:, :9], fA), yhA)
        tr_true.append(tA)
        lo, _ = boot_auc_ci(lin(XhA[:, :9], fA), yhA, rng, 300)
        r2 += (tA >= 0.70 and lo > 0.5)
        Xh0, yh0 = synth(rng, 22, 71, shift=0.0)
        t0 = auc(lin(Xh0[:, :9], fA), yh0)
        lo0, _ = boot_auc_ci(lin(Xh0[:, :9], fA), yh0, rng, 300)
        r2n += (t0 >= 0.70 and lo0 > 0.5)
        nl = []
        for _ in range(60):
            yp = rng.permutation(ym)
            s = forward_select(Xm, yp, 9)
            nl.append(auc(lin(Xm[:, s], logit_fit(Xm[:, s], yp)), yp))
        nullm.append(np.mean(nl))
        r6 += a_sel > np.quantile(nl, 0.95)
    return {"planted_selected_apparent_auc_mean": float(np.mean(app)), "r1_in_window": r1 / reps, "r2b_pass_planted": r2 / reps, "r2b_planted_true_transfer_auc_mean": float(np.mean(tr_true)), "r2b_pass_null": r2n / reps,
            "r6b_above_null_planted": r6 / reps, "r6b_null_mean": float(np.mean(nullm))}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--run")
    ap.add_argument("--out")
    a = ap.parse_args()
    sys.exit(selftest() if a.selftest else run(a.run, a.out))
