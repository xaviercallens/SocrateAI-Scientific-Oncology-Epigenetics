# Anti-Illusion Verification Checklist & Reference Formulas

Use this checklist during design, implementation, and pre-push Goldfish review on any empirical benchmark.

---

## 1. Exact Formulas

### A. Matched Random-Panel Share (`LL-16` / `#335` / `11-4`)
For an evaluation metric $M$ with chance baseline $M_0$ ($M_0 = 0.5$ for AUROC; $M_0 = 0.0$ for $R^2$ or $\Delta R^2$):
$$\text{matched\_null\_share\_pct} = 100 \times \frac{\bar{M}_{\text{random}, B} - M_0}{M_{\text{curated}} - M_0}$$
- If $M_{\text{curated}} \le M_0$: clamp to `100.0%` and explicitly label `clamped (obs <= chance)`.
- **Flagging rule (`#335`):** Flag whenever `matched_null_share_pct >= 50.0%`.
- **Honest prose rule (`11-4`):**
  - `>= 50.0%`: state `"flagged (>=50%); random panels reproduce XX.X% of the gain"` (if `~60–75%`, say `"nearly two-thirds"` or `"over half"`, never `"about half"`).
  - `35.0%` to `49.9%`: **never** call this `"below the flag"` or `"passing"`; explicitly write `"random panels reproduce about half (XX.X%) of the gain"`.
  - `< 35.0%` with `p_emp <= 0.05` and positive effect: genuine panel-specific signal above matched random decoys.

### B. Exact Matched-Coverage Conformal Ratio (`24-4`)
1. Sweep `ALPHA_GRID = [0.01, 0.02, 0.04, 0.06, 0.08, 0.10, 0.12, 0.14, 0.16, 0.18, 0.20, 0.24, 0.28, 0.34, 0.40, 0.48]`.
2. For each arm independently, verify `min(cov_curve) <= 0.900 <= max(cov_curve)` (`bracket_ok == True`); if a domain-shifted arm fails to bracket `0.900`, report `bracket_ok = 0` and **do not extrapolate** `matched_width` or `matched_W/Marg`.
3. Interpolate `matched_width(arm)` and `matched_winkler(arm)` at exact `cov = 0.900`.
4. Compute:
   $$\text{matched\_w\_over\_marg}(\text{arm}) = \frac{\text{matched\_width}(\text{arm at cov}=0.900)}{\text{matched\_width}(C_0\text{ at cov}=0.900)}$$
5. Programmatically assert strict pairwise monotonicity across all arms:
   `if matched_width(a1) < matched_width(a2) - 1e-12: assert matched_w_over_marg(a1) < matched_w_over_marg(a2) - 1e-12`.
6. Always check asymmetric target floors (e.g., left-censored or right-skewed distributions): `C0`'s asymmetric `[alpha/2, 1-alpha/2]` quantiles can beat symmetric `y_hat +/- q_hat` intervals on `matched_winkler` or `W/Marg` even when `OOF R^2 > 0`. Disclose this prominently whenever `matched_winkler(arm) > matched_winkler(C0)` or `matched_W/Marg >= 0.90`.

### C. Paired Unit-Level Bootstrap (`11-3`)
For two models $A$ and $B$ evaluated on the exact same $N$ independent units (patients, samples, subjects):
- Draw `B = 10,000` bootstrap resamples of unit indices $\{1, \dots, N\}$ with fixed seed.
- Compute $\Delta^{(b)} = M(y^{(b)}, \hat{y}_A^{(b)}) - M(y^{(b)}, \hat{y}_B^{(b)})$.
- Report point estimate $\Delta = M_A - M_B$, `95%` percentile CI `[q_0.025, q_0.975]`, and two-sided empirical bootstrap p-value:
  $$p_{\text{boot}} = \frac{2 \cdot \min\left(1 + \#\{\Delta^{(b)} \le 0\},\; 1 + \#\{\Delta^{(b)} \ge 0\}\right)}{B + 1}$$
- When evaluating a multi-fold cross-validation metric with tied baselines (such as within-stratum AUROC), compute pairs **strictly within `(fold, stratum)`** to avoid leave-fold-out anti-correlation bias.

---

## 2. Five Instant Red-Flag Traps to Reject Before Pushing

1. **Unsplit Selection-and-Test Circularity (`10-2`):** Selecting top-$k$ features/edges on the full graph/dataset and evaluating connectivity drop or lift on the same graph yields up to `100%` false-positive rates on pure null graphs. Always split `50/50` (`Half A` selects, `Half B` evaluates).
2. **Noise-Column Regularization Dilution (`11-3`):** Comparing a `(p + q)`-feature model with `q` permuted columns against a `p`-feature baseline penalizes the null via higher effective variance/regularization shrinkage (`null_mean < 0`). Use paired bootstrap instead.
3. **Unlabeled Target Batch Leakage (`03-1`):** Standardizing test features using test-cohort means/SDs is **transductive batch alignment**, not single-sample zero-shot inference. Always name it in Paragraph 1 alongside the inductive (train-only scaling) result.
4. **Part-Whole Target Overlap (`03-2`):** Using gene mutation counts to predict TMB, or using an index component to predict the index, is circular. Exclude overlapping features or drop the target.
5. **Averaging Stochastic Models (`LL-17`):** For any generative/stochastic model sampled at nonzero temperature, a single decode is not the model's prediction; average $k \ge 3$ decodes and run a separating arm to prove whether gains come from variance reduction vs context.
