#!/usr/bin/env python3
"""EXPLORATORY auto-research round (NOT registered; results are hypotheses, not verdicts).
Fixed metric: per knockdown, gain = r(blend, truth) - r(loo, truth); mean over knockdowns; 95 % bootstrap (seed 0, 4000 draws).
Fixed budget: the variants below only, run once. Hyperparameters (w) are chosen by 2-fold cross-validation over knockdowns
(seeded split) so that the reported gain is held out. Written 2026-12-12 by a language model (Claude)."""
import numpy as np, json, sys
rng = np.random.default_rng(0)

def prs(a, b):
    a = a - a.mean(1, keepdims=True); b = b - b.mean(1, keepdims=True)
    return (a * b).sum(1) / np.sqrt((a * a).sum(1) * (b * b).sum(1) + 1e-30)

def ci(x, B=4000):
    idx = np.random.default_rng(0).integers(0, len(x), (B, len(x)))
    m = x[idx].mean(1)
    return float(x.mean()), float(np.percentile(m, 2.5)), float(np.percentile(m, 97.5))

def center(a): return a - a.mean(1, keepdims=True)
def unit(a): a = center(a); return a / (np.linalg.norm(a, axis=1, keepdims=True) + 1e-30)

def variants(truth, loo, model, extra):
    """name -> function(w) -> blended array. All pure."""
    L, M = center(loo), center(model)
    Lu, Mu = unit(loo), unit(model)
    Mcal = Mu * np.linalg.norm(L, axis=1, keepdims=True)          # model rescaled to the loo amplitude
    Mperp = M - (M * Lu).sum(1, keepdims=True) * Lu               # model with its loo-aligned part removed
    Mperp_cal = unit(Mperp) * np.linalg.norm(L, axis=1, keepdims=True)
    v = {"raw_blend": lambda w: (1 - w) * L + w * M,
         "amplitude_calibrated": lambda w: (1 - w) * L + w * Mcal,
         "orthogonal_residual": lambda w: L + w * Mperp_cal}
    for k, A in extra.items():
        Ac = unit(A) * np.linalg.norm(L, axis=1, keepdims=True)
        v[f"calibrated[{k}]"] = (lambda Ac: lambda w: (1 - w) * L + w * Ac)(Ac)
    return v

GRID = [0.0, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7]

def cv(fn, truth, base_r):
    P = truth.shape[0]
    perm = np.random.default_rng(1).permutation(P); folds = [perm[: P // 2], perm[P // 2:]]
    held = np.zeros(P); chosen = []
    for a, b in ((0, 1), (1, 0)):
        tr, te = folds[a], folds[b]
        sc = {w: (prs(fn(w)[tr], truth[tr]) - base_r[tr]).mean() for w in GRID}
        wb = max(sc, key=sc.get); chosen.append(wb)
        held[te] = prs(fn(wb)[te], truth[te]) - base_r[te]
    return held, chosen

out = {}
for name, path, extras in (("hepg2", "hepg2_arrays.npz", {"1_decode": "arm_model_1_decode", "2_decodes": "arm_model_2_decodes"}),
                           ("jurkat_ctx", "jurkat_ctx_arrays.npz", {"1_context": "arm_model_1_context", "first_run": "arm_first_run_cell0_3_decodes"})):
    z = np.load(path); truth = z["truth"]; loo = z["arm_observed_mean_leave_one_out"]; model = z["arm_model"]
    ex = {k: z[v] for k, v in extras.items() if v in z.files}
    base = prs(loo, truth)
    res = {}
    for vn, fn in variants(truth, loo, model, ex).items():
        desc = {w: float((prs(fn(w), truth) - base).mean()) for w in GRID}          # descriptive, in-sample
        held, ch = cv(fn, truth, base)
        m, lo, hi = ci(held)
        res[vn] = {"in_sample_by_w": desc, "cv_heldout_gain": m, "cv_ci95": [lo, hi], "cv_chosen_w": ch, "cv_share_positive": float((held > 0).mean())}
    out[name] = {"n": int(truth.shape[0]), "mean_r_loo": float(base.mean()), "variants": res}
json.dump(out, open("explore_result.json", "w"), indent=1)
for d, o in out.items():
    print(f"== {d} (n={o['n']}, mean r of loo {o['mean_r_loo']:.3f})")
    for vn, r in o["variants"].items():
        print(f"  {vn:34s} held-out gain {r['cv_heldout_gain']:+.4f} [{r['cv_ci95'][0]:+.4f},{r['cv_ci95'][1]:+.4f}] w={r['cv_chosen_w']} pos={r['cv_share_positive']:.2f}")
