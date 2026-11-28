#!/usr/bin/env python3
"""Layer 5 sketch: calibration slope, Brier score, per-stratum coverage and a competing-risk case on SYNTHETIC risk predictions.

Drafted 2026-11-28 by a language model, not reviewed by a human. Synthetic data only; no real person, no real cohort.
This is a specification fixture for layers/L5_risk_estimation/VALIDATION.md, not a risk model.

    python3 -P sim/layers_l5_calibration_sketch.py            # demo on synthetic data
    python3 -P sim/layers_l5_calibration_sketch.py --selftest

Numpy only. Binary outcome at a fixed horizon for the calibration parts; a separate simulated censored, competing-risk case shows why a naive
Kaplan-Meier risk overstates absolute risk (VALIDATION.md sections 3 and 6).

Repair round 1 (critics' finding): this is NOT a conformal demonstration. With outcome prevalence near 7 percent the label set {0} alone covers
about 93 percent of outcomes, so label coverage of 0.9 passes for a predictor that says "no cancer" for everyone. The split-conformal function is kept
only to show that effect (selftest 5). The tests that carry information are the calibration-slope tests and the per-stratum event-rate coverage test.
Repair round 2 adds one planted subgroup-miscalibration case (synth_groups, selftest) for gate G7, with a null that must not trigger. It shows the per-group intercept detects a planted shift that the pooled intercept dilutes; it is not a fairness analysis and a screening-detected-outcome case (lead time) is still open.
"""
import sys
import numpy as np


def logit(p):
    p = np.clip(p, 1e-9, 1 - 1e-9)
    return np.log(p / (1 - p))


def expit(x):
    return 1.0 / (1.0 + np.exp(-x))


def brier(p, y):
    return float(np.mean((p - y) ** 2))


def calibration_slope(p, y, iters=50):
    """Logistic regression of y on logit(p): returns (intercept, slope). Newton-Raphson, numpy only."""
    x = logit(p)
    X = np.column_stack([np.ones_like(x), x])
    b = np.zeros(2)
    for _ in range(iters):
        mu = expit(X @ b)
        W = mu * (1 - mu) + 1e-12
        g = X.T @ (y - mu)
        H = X.T @ (X * W[:, None])
        step = np.linalg.solve(H, g)
        b = b + step
        if np.max(np.abs(step)) < 1e-10:
            break
    return float(b[0]), float(b[1])


def split_conformal_interval(p_cal, y_cal, p_new, alpha=0.1):
    """Split-conformal prediction set for a binary outcome from a score model.

    Nonconformity score = 1 - probability assigned to the true class. Returns, for each new item, the set of labels
    kept ({0}, {1}, {0,1} or empty) with marginal coverage >= 1 - alpha under exchangeability (finite-sample).
    Also returns the quantile used. This is a coverage statement about label sets, not a personal risk interval.
    """
    s = np.where(y_cal == 1, 1 - p_cal, p_cal)
    n = len(s)
    k = int(np.ceil((n + 1) * (1 - alpha)))
    q = np.inf if k > n else float(np.sort(s)[k - 1])
    keep1 = (1 - p_new) <= q
    keep0 = p_new <= q
    return keep0, keep1, q


def stratum_rate_interval(p_cal, y_cal, bins=10, z=1.96):
    """Per stratum of predicted risk (equal-count bins on the calibration set): Wilson interval for the observed event rate.
    Returns (edges, lo, hi). Used to test whether held-out event rates fall inside, stratum by stratum."""
    edges = np.quantile(p_cal, np.linspace(0, 1, bins + 1))
    edges[0], edges[-1] = 0.0, 1.0
    lo, hi = np.zeros(bins), np.zeros(bins)
    for i in range(bins):
        m = (p_cal >= edges[i]) & (p_cal <= edges[i + 1])
        n = int(m.sum())
        ph = float(y_cal[m].mean()) if n else 0.0
        d = 1 + z * z / n
        c = (ph + z * z / (2 * n)) / d
        h = z * np.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)) / d
        lo[i], hi[i] = c - h, c + h
    return edges, lo, hi


def stratum_coverage(edges, lo, hi, p_new, y_new):
    """Fraction of strata whose held-out event rate lies inside the calibration-set interval."""
    k = len(lo)
    hit = 0
    for i in range(k):
        m = (p_new >= edges[i]) & (p_new <= edges[i + 1])
        if m.sum():
            r = float(y_new[m].mean())
            hit += int(lo[i] <= r <= hi[i])
    return hit / k


def competing_risk_case(n=200000, h1=0.02, h2=0.08, cens=0.02, T=5.0, seed=7):
    """Simulated censored data with two competing causes (cancer, other death) and independent censoring.
    Returns (truth, naive 1 - KM treating other death as censoring, cumulative incidence estimator)."""
    r = np.random.default_rng(seed)
    t1, t2, tc = r.exponential(1 / h1, n), r.exponential(1 / h2, n), r.exponential(1 / cens, n)
    t = np.minimum(np.minimum(t1, t2), tc)
    cause = np.where(t == t1, 1, np.where(t == t2, 2, 0))
    order = np.argsort(t)
    t, cause = t[order], cause[order]
    keep = t <= T
    at_risk = n - np.arange(n)
    s_all, cif, km1 = 1.0, 0.0, 1.0
    for ti, c, nr in zip(t[keep], cause[keep], at_risk[keep]):
        if c == 1:
            cif += s_all / nr
            km1 *= 1 - 1 / nr
        if c != 0:
            s_all *= 1 - 1 / nr
    truth = h1 / (h1 + h2) * (1 - np.exp(-(h1 + h2) * T))
    return truth, 1 - km1, cif


def synth(n, rng, overfit=0.0, shift=0.0):
    """True risk from a latent score; the 'model' predicts with optional overfitting (slope < 1) and a drift shift."""
    z = rng.normal(size=n)
    true_p = expit(-3.0 + 1.0 * z)
    y = (rng.random(n) < true_p).astype(float)
    model_logit = (-3.0 + shift) + (1.0 + overfit) * z
    return expit(model_logit), y, true_p


def synth_groups(n, rng, group_shift=0.0, frac_b=0.2):
    """Two groups with the same score distribution. The model predicts the same logit for everyone; in group B the TRUE risk is shifted by
    group_shift on the logit scale (a score miscalibrated in one group only). Returns (p_model, y, group) with group 1 = B."""
    g = (rng.random(n) < frac_b).astype(int)
    z = rng.normal(size=n)
    true_p = expit(-3.0 + z + group_shift * g)
    y = (rng.random(n) < true_p).astype(float)
    return expit(-3.0 + z), y, g


def demo():
    rng = np.random.default_rng(20261128)
    p, y, _ = synth(20000, rng)
    print("well-specified model:       Brier %.4f  slope %.2f  intercept %.2f" % ((brier(p, y),) + calibration_slope(p, y)[::-1]))
    p2, y2, _ = synth(20000, rng, overfit=0.8)
    print("over-confident model:       Brier %.4f  slope %.2f  intercept %.2f" % ((brier(p2, y2),) + calibration_slope(p2, y2)[::-1]))
    p3, y3, _ = synth(20000, rng, shift=1.0)
    print("shifted (drifted) baseline: Brier %.4f  slope %.2f  intercept %.2f" % ((brier(p3, y3),) + calibration_slope(p3, y3)[::-1]))
    n = len(p) // 2
    k0, k1, q = split_conformal_interval(p[:n], y[:n], p[n:], 0.1)
    cover = np.mean(np.where(y[n:] == 1, k1, k0))
    print("split conformal alpha=0.1: quantile %.3f, label coverage %.3f, mean set size %.2f, trivial always-{0} coverage %.3f (not informative at this prevalence)" % (q, cover, np.mean(k0.astype(int) + k1.astype(int)), 1 - y[n:].mean()))
    e, lo, hi = stratum_rate_interval(p[:n], y[:n])
    print("per-stratum event-rate coverage on held-out half: %.2f" % stratum_coverage(e, lo, hi, p[n:], y[n:]))
    tr, naive, cif = competing_risk_case()
    print("competing risk, 5-year cancer risk: truth %.4f, naive 1-KM %.4f, cumulative incidence %.4f" % (tr, naive, cif))


def selftest():
    rng = np.random.default_rng(1)
    ok = []
    p, y, _ = synth(40000, rng)
    a, b = calibration_slope(p, y)
    ok.append(abs(b - 1.0) < 0.08 and abs(a) < 0.15)          # well specified: slope near 1
    p2, y2, _ = synth(40000, rng, overfit=0.8)
    ok.append(calibration_slope(p2, y2)[1] < 0.7)             # over-confident: slope clearly below 1
    p3, y3, _ = synth(40000, rng, shift=1.0)
    ok.append(calibration_slope(p3, y3)[0] < -0.5)            # baseline drift shows in intercept
    ok.append(abs(brier(np.full(1000, 0.5), np.r_[np.ones(500), np.zeros(500)]) - 0.25) < 1e-12)
    cov = []
    for s in range(20):                                        # coverage averaged over repeats, 1 - alpha = 0.9
        r = np.random.default_rng(100 + s)
        pc, yc, _ = synth(2000, r)
        pn, yn, _ = synth(2000, r)
        k0, k1, q = split_conformal_interval(pc, yc, pn, 0.1)
        cov.append(np.mean(np.where(yn == 1, k1, k0)))
    ok.append(np.mean(cov) >= 0.88)
    # informative coverage: per-stratum event rate, averaged over repeats; and the trivial predictor passes label coverage but fails the top stratum
    sc, triv_top = [], []
    for s in range(20):
        r = np.random.default_rng(300 + s)
        pc, yc, _ = synth(20000, r)
        pn, yn, _ = synth(20000, r)
        e, lo, hi = stratum_rate_interval(pc, yc)
        sc.append(stratum_coverage(e, lo, hi, pn, yn))
        top = pn >= np.quantile(pn, 0.9)
        triv_top.append(1 - yn[top].mean())                       # label coverage of "always {0}" in the top-risk decile
    ok.append(np.mean(sc) >= 0.8)
    ok.append(np.mean(triv_top) < 0.85 and 1 - y.mean() > 0.9)   # overall the trivial predictor looks fine, in the top decile it does not
    tr, naive, cif = competing_risk_case()
    ok.append(abs(cif - tr) < 0.01 and naive - tr > 0.01)        # naive 1-KM overstates; cumulative incidence recovers the truth
    ok.append(split_conformal_interval(np.array([0.2, 0.8]), np.array([0, 1]), np.array([0.5]), 0.01)[2] == np.inf)  # too few points: vacuous
    # planted subgroup miscalibration (gate G7 of VALIDATION.md): pooled intercept hides it, the per-group intercept shows it; the null must not trigger
    rg = np.random.default_rng(55)
    pg, yg, gg = synth_groups(200000, rg, group_shift=-0.8)
    a_all = calibration_slope(pg, yg)[0]
    a_b = calibration_slope(pg[gg == 1], yg[gg == 1])[0]
    a_a = calibration_slope(pg[gg == 0], yg[gg == 0])[0]
    ok.append(a_b < -0.6 and abs(a_a) < 0.15 and abs(a_all) < abs(a_b))    # group B intercept clearly off; group A fine; pooled diluted
    pn, yn, gn = synth_groups(200000, np.random.default_rng(56), group_shift=0.0)
    ok.append(abs(calibration_slope(pn[gn == 1], yn[gn == 1])[0]) < 0.15)  # null world: no group flagged
    print("selftest:", ok)
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    demo()
