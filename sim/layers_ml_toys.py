#!/usr/bin/env python3
"""ML-method toys on SYNTHETIC data for layers/ML_METHODS.md (round 2).

Drafted 2026-11-28 by a language model, not reviewed by a human. Synthetic data only; no real person, no real cohort, no literature number.
Every planted value below is an illustrative setting chosen by the script, not a measurement. A toy shows that a failure mode CAN occur in a
controlled world and that the test in ML_METHODS.md detects it. It says nothing about how often the failure occurs in real data.

    python3 -P sim/layers_ml_toys.py --list
    python3 -P sim/layers_ml_toys.py --run conformal
    python3 -P sim/layers_ml_toys.py --run all
    python3 -P sim/layers_ml_toys.py --selftest

Numpy only. Each toy returns a dict and has a frozen pass rule written next to it (rule first, then the run; thresholds are not tuned after seeing output).
Toys: conformal, fm_shift, mced_spectrum, citation_audit, kg_link, bandit, transfer, synth_cohort, ood. Hybrid and calibration sketches live in
sim/layers_l1_hybrid_sketch.py and sim/layers_l5_calibration_sketch.py; the intake ranking in sim/layers_intake_voi.py.
"""
import sys
import numpy as np


def auc(score_pos, score_neg):
    """Mann-Whitney AUC with tie handling by average ranks."""
    s = np.concatenate([score_pos, score_neg])
    order = np.argsort(s, kind="mergesort")
    ranks = np.empty(len(s))
    ranks[order] = np.arange(1, len(s) + 1)
    # average ranks over ties
    _, inv, cnt = np.unique(s, return_inverse=True, return_counts=True)
    sums = np.bincount(inv, weights=ranks)
    ranks = (sums / cnt)[inv]
    n1, n0 = len(score_pos), len(score_neg)
    return float((ranks[:n1].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))


def expit(x):
    return 1.0 / (1.0 + np.exp(-x))


# ---------------------------------------------------------------- 1. conformal, subgroup coverage (ML_METHODS section 6)
# Rule frozen: marginal coverage within 0.02 of 0.90 for split conformal AND worst-subgroup coverage under split conformal below 0.85
# (the gap exists), AND group-conditional conformal brings both groups within 0.03 of 0.90.
def toy_conformal(seed=1, n=6000, alpha=0.1):
    r = np.random.default_rng(seed)

    def draw(m):
        g = (r.random(m) < 0.2).astype(int)          # group 1 is the minority with larger noise
        x = r.normal(size=m)
        y = x + r.normal(size=m) * np.where(g == 1, 3.0, 1.0)
        return g, np.abs(y - x)                      # predictor is y_hat = x; only residuals matter
    gc, rc = draw(n)
    gt, rt = draw(n)

    def q(res):
        k = int(np.ceil((len(res) + 1) * (1 - alpha)))
        return np.sort(res)[min(k, len(res)) - 1]
    qm = q(rc)
    cov_m = [float(np.mean(rt[gt == g] <= qm)) for g in (0, 1)]
    cov_g = [float(np.mean(rt[gt == g] <= q(rc[gc == g]))) for g in (0, 1)]
    marginal = float(np.mean(rt <= qm))
    ok = abs(marginal - (1 - alpha)) < 0.02 and min(cov_m) < 0.85 and all(abs(c - (1 - alpha)) < 0.03 for c in cov_g)
    return dict(marginal=marginal, split_by_group=cov_m, group_conditional=cov_g, passed=bool(ok))


# ---------------------------------------------------------------- 2. foundation-model embedding shift (section 7)
# A site shift along the classifier weight direction moves every logit by a constant: AUC is unchanged, calibration is not.
# Rule frozen: |AUC(shifted) - AUC(train site)| < 0.02 AND calibration-in-the-large gap at the shifted site > 0.05.
def _fit_logistic(X, y, iters=60, l2=1e-3):
    Xb = np.column_stack([np.ones(len(X)), X])
    b = np.zeros(Xb.shape[1])
    for _ in range(iters):
        mu = expit(Xb @ b)
        W = mu * (1 - mu) + 1e-9
        g = Xb.T @ (y - mu) - l2 * b
        H = Xb.T @ (Xb * W[:, None]) + l2 * np.eye(len(b))
        st = np.linalg.solve(H, g)
        b += st
        if np.max(np.abs(st)) < 1e-9:
            break
    return b


def toy_fm_shift(seed=2, n=4000, d=16, shift=1.5):
    r = np.random.default_rng(seed)
    wtrue = r.normal(size=d) / np.sqrt(d) * 2

    def site(m, delta=0.0, w_for_shift=None):
        X = r.normal(size=(m, d))
        y = (r.random(m) < expit(X @ wtrue - 1.0)).astype(float)
        if delta and w_for_shift is not None:
            X = X + delta * w_for_shift / (w_for_shift @ w_for_shift)   # adds exactly +delta to the fitted logit
        return X, y
    Xtr, ytr = site(n)
    b = _fit_logistic(Xtr, ytr)
    w = b[1:]
    Xs, ys = site(n, shift, w)
    Xr, yr = site(n)

    def stats(X, y):
        p = expit(b[0] + X @ w)
        return auc(p[y == 1], p[y == 0]), float(p.mean() - y.mean())
    a0, c0 = stats(Xr, yr)
    a1, c1 = stats(Xs, ys)
    ok = abs(a1 - a0) < 0.02 and abs(c1) > 0.05 and abs(c0) < 0.03
    return dict(auc_same_site=a0, auc_shifted=a1, citl_same_site=c0, citl_shifted=c1, passed=bool(ok))


# ---------------------------------------------------------------- 3. MCED spectrum bias (section 8)
# Planted stage-dependent sensitivity, two case mixes. Not data from any test.
# Rule frozen: sensitivity measured on the late-enriched case-control mix exceeds the screening-mix sensitivity by more than 0.10,
# and PPV at the planted prevalence is reported with false positives per true positive.
def toy_mced_spectrum(prev=0.005, spec=0.995):
    sens_stage = np.array([0.15, 0.40, 0.70, 0.90])      # planted, stages I to IV
    mix_cc = np.array([0.10, 0.20, 0.30, 0.40])          # late-enriched case-control sample
    mix_scr = np.array([0.40, 0.30, 0.20, 0.10])         # screening-detected case mix
    s_cc, s_scr = float(sens_stage @ mix_cc), float(sens_stage @ mix_scr)

    def ppv(s):
        tp = prev * s
        fp = (1 - prev) * (1 - spec)
        return tp / (tp + fp), fp / tp
    p_cc, f_cc = ppv(s_cc)
    p_scr, f_scr = ppv(s_scr)
    return dict(sens_case_control=s_cc, sens_screening_mix=s_scr, gap=s_cc - s_scr, ppv_if_trusted=p_cc, ppv_screening_mix=p_scr,
                fp_per_tp_if_trusted=f_cc, fp_per_tp_screening_mix=f_scr, passed=bool(s_cc - s_scr > 0.10))


# ---------------------------------------------------------------- 4. citation audit (section 10 and the AI evidence-synthesis audit)
# A registry of "real" records (id -> title words). Claims: correct, nonexistent id, real id with a wrong paper's title, and a retracted id
# whose title matches. The verifier resolves the id, compares title words, and checks a retraction flag.
# Rule frozen: nonexistent-id catch rate 1.0; wrong-paper catch rate >= 0.9 at false alarm on correct claims <= 0.1; retracted claims all flagged.
def toy_citation_audit(seed=3, reps=200, vocab=400, words=8):
    r = np.random.default_rng(seed)
    caught_missing = caught_wrong = false_alarm = caught_retracted = 0
    n_missing = n_wrong = n_correct = n_retracted = 0
    for _ in range(reps):
        reg = {i: set(r.choice(vocab, words, replace=False)) for i in range(100)}
        retracted = set(r.choice(100, 5, replace=False))

        def verify(i, claim_words):
            if i not in reg:
                return "no_id"
            if i in retracted:
                return "retracted"
            ov = len(reg[i] & claim_words) / words
            return "ok" if ov >= 0.5 else "mismatch"

        def paraphrase(ws):                 # keep about 70 percent of the words, add noise words
            ws = list(ws)
            keep = set(r.choice(ws, int(0.7 * len(ws)), replace=False))
            return keep | set(r.choice(vocab, 2, replace=False))
        for i in r.choice([k for k in reg if k not in retracted], 10, replace=False):
            n_correct += 1
            false_alarm += verify(i, paraphrase(reg[i])) != "ok"
        for _k in range(10):
            n_missing += 1
            caught_missing += verify(1000 + int(r.integers(1000)), set(r.choice(vocab, words, replace=False))) == "no_id"
        for i in r.choice([k for k in reg if k not in retracted], 10, replace=False):
            j = int(r.choice([k for k in reg if k != i]))
            n_wrong += 1
            caught_wrong += verify(i, paraphrase(reg[j])) == "mismatch"
        for i in list(retracted)[:3]:
            n_retracted += 1
            caught_retracted += verify(i, paraphrase(reg[i])) == "retracted"
    res = dict(missing_catch=caught_missing / n_missing, wrong_paper_catch=caught_wrong / n_wrong, false_alarm=false_alarm / n_correct,
               retracted_flagged=caught_retracted / n_retracted)
    res["passed"] = bool(res["missing_catch"] == 1.0 and res["wrong_paper_catch"] >= 0.9 and res["false_alarm"] <= 0.1 and res["retracted_flagged"] == 1.0)
    return res


# ---------------------------------------------------------------- 5. knowledge-graph link prediction (L3 repurposing)
# Latent-factor drug-target graph with hub drugs. Popularity looks strong against random negatives and weak against degree-matched ones.
# Rule frozen: popularity AUC under random negatives exceeds its AUC under degree-matched negatives by more than 0.05; report the SVD score under both.
def toy_kg_link(seed=4, nd=300, nt=300, k=4):
    r = np.random.default_rng(seed)
    a = r.normal(size=nd) * 1.2
    b = r.normal(size=nt) * 1.2
    U, V = r.normal(size=(nd, k)), r.normal(size=(nt, k))
    P = expit(a[:, None] + b[None, :] + (U @ V.T) * 0.9 - 4.0)
    A = (r.random((nd, nt)) < P).astype(float)
    pos = np.argwhere(A == 1)
    r.shuffle(pos)
    nte = len(pos) // 5
    test, train_idx = pos[:nte], pos[nte:]
    Atr = np.zeros_like(A)
    Atr[train_idx[:, 0], train_idx[:, 1]] = 1
    dd, dt = Atr.sum(1), Atr.sum(0)
    pop = np.outer(dd, dt)
    u, s, vt = np.linalg.svd(Atr, full_matrices=False)
    svd = (u[:, :k] * s[:k]) @ vt[:k]
    nonedge = np.argwhere(A == 0)
    idx = r.choice(len(nonedge), nte, replace=False)
    neg_rand = nonedge[idx]
    w = pop[nonedge[:, 0], nonedge[:, 1]] + 1e-9
    idx2 = r.choice(len(nonedge), nte, replace=False, p=w / w.sum())
    neg_deg = nonedge[idx2]

    def sc(M, e):
        return M[e[:, 0], e[:, 1]]
    out = dict(pop_auc_random=auc(sc(pop, test), sc(pop, neg_rand)), pop_auc_degree_matched=auc(sc(pop, test), sc(pop, neg_deg)),
               svd_auc_random=auc(sc(svd, test), sc(svd, neg_rand)), svd_auc_degree_matched=auc(sc(svd, test), sc(svd, neg_deg)))
    out["passed"] = bool(out["pop_auc_random"] - out["pop_auc_degree_matched"] > 0.05)
    return out


# ---------------------------------------------------------------- 6. bandit allocation in a small simulated protocol (RL and bandits)
# Simulation of an adaptive allocation rule, NOT a design for any real study. Rule frozen: in the planted-difference world Thompson sampling puts more than
# equal-randomisation share on the best arm; in the null world its share on arm 0 stays within 0.05 of 1/3 (no spurious preference on average).
def toy_bandit(seed=5, n=120, reps=1500):
    r = np.random.default_rng(seed)

    def run(p, thompson):
        succ = np.ones(3)
        fail = np.ones(3)
        counts = np.zeros(3)
        for _ in range(n):
            a = int(np.argmax(r.beta(succ, fail))) if thompson else int(r.integers(3))
            y = r.random() < p[a]
            succ[a] += y
            fail[a] += 1 - y
            counts[a] += 1
        return counts / n
    alt = np.array([0.30, 0.35, 0.55])
    null = np.array([0.40, 0.40, 0.40])
    ts_alt = np.mean([run(alt, True)[2] for _ in range(reps)])
    eq_alt = np.mean([run(alt, False)[2] for _ in range(reps)])
    ts_null = np.mean([run(null, True)[0] for _ in range(reps)])
    ok = ts_alt > eq_alt + 0.1 and abs(ts_null - 1 / 3) < 0.05
    return dict(best_arm_share_thompson=float(ts_alt), best_arm_share_equal=float(eq_alt), arm0_share_null_thompson=float(ts_null), passed=bool(ok))


# ---------------------------------------------------------------- 7. transfer and multi-task across cancers
# Small target task, larger source tasks. Related world: sources share the target coefficients up to a deviation. Unrelated world: sources are independent.
# Rule frozen: related world, warm-start ridge toward source coefficients beats target-only ridge on test MSE; unrelated world, naive pooling is WORSE than
# target-only (negative transfer exists and the test detects it).
def toy_transfer(seed=6, d=30, n_target=25, n_src=300, n_sources=3, reps=30):
    r = np.random.default_rng(seed)

    def ridge(X, y, lam, w0=None):
        w0 = np.zeros(X.shape[1]) if w0 is None else w0
        return w0 + np.linalg.solve(X.T @ X + lam * np.eye(X.shape[1]), X.T @ (y - X @ w0))

    def world(related):
        res = {"target_only": [], "pooled": [], "warm_start": []}
        for _ in range(reps):
            wt = r.normal(size=d)
            Xt, Xte = r.normal(size=(n_target, d)), r.normal(size=(2000, d))
            yt = Xt @ wt + r.normal(size=n_target)
            yte = Xte @ wt + r.normal(size=2000)
            XS, YS = [], []
            for _s in range(n_sources):
                ws = wt + 0.3 * r.normal(size=d) if related else r.normal(size=d)
                X = r.normal(size=(n_src, d))
                XS.append(X)
                YS.append(X @ ws + r.normal(size=n_src))
            Xs, Ys = np.vstack(XS), np.concatenate(YS)
            w_src = ridge(Xs, Ys, 1.0)
            fits = {"target_only": ridge(Xt, yt, 5.0), "pooled": ridge(np.vstack([Xs, Xt]), np.concatenate([Ys, yt]), 1.0),
                    "warm_start": ridge(Xt, yt, 15.0, w0=w_src)}
            for k, w in fits.items():
                res[k].append(float(np.mean((Xte @ w - yte) ** 2)))
        return {k: float(np.mean(v)) for k, v in res.items()}
    rel, unrel = world(True), world(False)
    ok = rel["warm_start"] < rel["target_only"] and unrel["pooled"] > unrel["target_only"]
    return dict(related=rel, unrelated=unrel, passed=bool(ok))


# ---------------------------------------------------------------- 8. synthetic cohorts and counterfactuals (generative models)
# Covariate structure is reproduced perfectly (bootstrap of covariates) while the outcome is drawn from its marginal. Structural fidelity looks excellent,
# outcome concordance fails. Rule frozen: covariate correlation distance < 0.05 AND the log odds ratio of event by exposure in the synthetic cohort
# differs from the real one by more than 0.3.
def toy_synth_cohort(seed=7, n=20000):
    r = np.random.default_rng(seed)
    x1 = (r.random(n) < 0.5).astype(float)
    x2 = r.normal(size=n) + 0.5 * x1
    event = (r.random(n) < expit(-1.0 + 0.8 * x1 + 0.3 * x2)).astype(float)
    real = np.column_stack([x1, x2, event])
    idx = r.integers(0, n, n)
    syn = real.copy()
    syn[:, :2] = real[idx, :2]                      # covariate joint kept
    syn[:, 2] = real[r.permutation(n), 2]           # outcome from its marginal, detached from covariates
    dist = float(np.abs(np.corrcoef(real[:, :2].T) - np.corrcoef(syn[:, :2].T)).max())

    def lor(M):
        a, b = M[M[:, 0] == 1, 2].mean(), M[M[:, 0] == 0, 2].mean()
        return float(np.log(a / (1 - a)) - np.log(b / (1 - b)))
    lr, ls = lor(real), lor(syn)
    return dict(cov_corr_distance=dist, real_log_or=lr, synthetic_log_or=ls, passed=bool(dist < 0.05 and abs(lr - ls) > 0.3))


# ---------------------------------------------------------------- 9. out-of-distribution score versus ensemble spread
# Bootstrapped k-nearest-neighbour ensembles saturate far from the data (members agree), so their spread under-detects a far shift; a distance score does not.
# Rule frozen: distance score AUC > 0.95 for far versus in-distribution AND ensemble spread AUC lower than the distance score AUC by more than 0.1.
def toy_ood(seed=8, n=400, m=300, members=15, k=5):
    r = np.random.default_rng(seed)
    X = r.uniform(-1, 1, size=(n, 2))
    y = np.sin(2 * X[:, 0]) + 0.3 * X[:, 1] + 0.1 * r.normal(size=n)
    Xid = r.uniform(-1, 1, size=(m, 2))
    ang = r.uniform(0, 2 * np.pi, m)
    Xfar = np.column_stack([4 * np.cos(ang), 4 * np.sin(ang)])

    def knn_pred(Xtr, ytr, Xq):
        d = ((Xq[:, None, :] - Xtr[None, :, :]) ** 2).sum(-1)
        nn = np.argpartition(d, k, axis=1)[:, :k]
        return ytr[nn].mean(1)

    def spread(Xq):
        preds = []
        for _ in range(members):
            b = r.integers(0, n, n)
            preds.append(knn_pred(X[b], y[b], Xq))
        return np.std(preds, axis=0)

    def dist(Xq):
        return np.sqrt(((Xq[:, None, :] - X[None, :, :]) ** 2).sum(-1).min(1))
    a_dist = auc(dist(Xfar), dist(Xid))
    a_ens = auc(spread(Xfar), spread(Xid))
    return dict(auc_distance=a_dist, auc_ensemble_spread=a_ens, passed=bool(a_dist > 0.95 and a_dist - a_ens > 0.1))


TOYS = dict(conformal=toy_conformal, fm_shift=toy_fm_shift, mced_spectrum=toy_mced_spectrum, citation_audit=toy_citation_audit,
            kg_link=toy_kg_link, bandit=toy_bandit, transfer=toy_transfer, synth_cohort=toy_synth_cohort, ood=toy_ood)


def selftest():
    # sanity of the helper, then every toy must report passed=True in its planted world (determinism fixed by seeds)
    assert abs(auc(np.array([2.0, 3.0]), np.array([0.0, 1.0])) - 1.0) < 1e-12
    assert abs(auc(np.array([1.0]), np.array([1.0])) - 0.5) < 1e-12
    bad = []
    for name, f in TOYS.items():
        res = f()
        print(name, "OK" if res["passed"] else "FAIL", res)
        if not res["passed"]:
            bad.append(name)
    if bad:
        print("SELFTEST FAIL:", bad)
        return 1
    print("SELFTEST OK")
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--selftest" in a:
        sys.exit(selftest())
    if "--list" in a:
        print("\n".join(TOYS))
    elif "--run" in a:
        name = a[a.index("--run") + 1]
        for n_ in (TOYS if name == "all" else [name]):
            print(n_, TOYS[n_]())
    else:
        print(__doc__)
