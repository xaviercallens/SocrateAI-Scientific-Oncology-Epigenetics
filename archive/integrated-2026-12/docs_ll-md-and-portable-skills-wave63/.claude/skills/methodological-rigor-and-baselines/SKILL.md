---
name: methodological-rigor-and-baselines
description: >-
  Domain-agnostic empirical ML and scientific benchmarking rigor skill transferable
  to any repository or agent. Enforces plain-baseline-as-null testing, split-half
  selection rules, matched random feature/decoy controls, unbiased paired bootstrap
  inference, exact matched-coverage conformal evaluation, transductive disclosure,
  zero circular targets, and programmatic claim-to-table parity.
---

# Methodological Rigor & Anti-Illusion Baselines (Universal Skill)

A **domain-agnostic** empirical benchmarking skill distilled from 63 research waves and 240+ peer-reviewed audit packages. Every rule below prevents a real, recurring statistical illusion observed in production ML and scientific evaluations — and transfers cleanly to any domain (computational biology, tabular ML, NLP, cybersecurity, quantitative finance, or systems benchmarking).

> **Core Principle:** *"A sophisticated model does not earn credit by beating shuffled labels; it earns credit only by beating a plain, well-tuned baseline on the same held-out units without circularity, transductive leaks, or biased nulls."*

---

## The 10 Universal Anti-Illusion Laws

| # | Law | What Breaks Without It | Mandatory Practice |
| :-: | :--- | :--- | :--- |
| **1** | **The plain baseline IS the null** | Complex models (geometry, graph neural nets, multi-omic fusion, deep kernels) look impressive against shuffled labels while adding nothing over Ridge, logistic regression, or binary indicators. | Make `Delta = Complex_Model - Plain_Baseline` on the **exact same data** the **primary test**, and report it in the opening paragraph. |
| **2** | **State the selection rule, then split 50/50** | Selecting high-leverage nodes/edges/features on a dataset and measuring their impact on the *same* dataset yields `100%` circular false passes even on pure noise. | State the exact selection rule in prose; select targets strictly on **Half A** and measure their downstream effect strictly on **Half B** against a plain baseline rule selected on Half A. |
| **3** | **Test named feature sets against matched random decoys (`LL-16`)** | Curated domain panels (genes, signals, indicators) often owe `50%`–`100%` of their predictive power to modality density rather than domain specificity. | Run `B >= 200` random feature sets of the **same size**, stratified on mean/frequency/variance. Report `matched_null_share_pct = 100 * (null - chance) / (obs - chance)`. Flag shares `>= 50.0%`; never describe `~40%`–`60%` as "passing" — state *"random sets reproduce about half of the gain"*. |
| **4** | **Never trust a noise-diluted permutation null** | Adding `k` permuted noise columns to a regularized model (Ridge/RBF/Lasso) lowers null performance below the smaller baseline (`null_mean < 0`), manufacturing fake `p = 1/(B+1)` hits. | Use **10,000-draw paired unit-level bootstrap (95% CI & two-sided `p_boot`)** as the primary test for comparing two models of different dimensions. Drop biased permutation p-values from headlines. |
| **5** | **Name every transductive step** | Normalizing test-set features with the test cohort's own mean/SD (unsupervised batch alignment) dramatically inflates transfer metrics compared with single-sample zero-shot inference. | Disclose any transductive step in Paragraph 1 AND report the strictly inductive (source-only stats) baseline side by side. |
| **6** | **Circular / part-whole targets are not results** | Predicting a composite target (`TMB`, total burden, index score) using features that appear in its own numerator creates apparent gains that vanish once overlapping features are removed. | Remove all overlapping predictors from the feature matrix, or drop the circular target entirely. |
| **7** | **Separate literature recoveries from new claims** | Presenting a well-known domain property (e.g., mutational signatures predicting tissue of origin) as a novel benchmark win exaggerates progress. | Open Sentence 1 with *"recovers [known property]"*, cite the foundational source, and reserve novelty claims strictly for gains above the known baseline. |
| **8** | **Compare conformal intervals at exact matched coverage** | A model that under-covers (`87%` vs `91%`) looks artificially narrower at nominal `alpha = 0.10`, and interpolating `width(arm)/width(C0)` at a shared grid `alpha` violates width monotonicity. | Sweep a wide `alpha` grid (`[0.01..0.48]`), interpolate each arm separately to exact `cov = 0.900`, compute `matched_W/Marg = matched_width(arm at 0.900) / matched_width(C0 at 0.900)`, assert monotonicity, and always report `Coverage`, `Width`, `Winkler`, and `W/Marg` together. |
| **9** | **Proposals are not pre-registrations** | Writing a protocol draft inside a results artifact does not authorize peeking at locked held-out test cohorts. | Keep target test cohorts `0`-outcome-read until the protocol is formally promoted and locked; run power/Type-I preflights strictly on synthetic or training data. |
| **10** | **Generate prose and contrasts programmatically** | Hand-typing opening paragraphs introduces subtle errors (e.g., quoting one arm's gain over `H00` instead of the exact difference `A - B`). | Build summary prose from the saved JSON artifact, programmatically assert exact `A - B` differences and `100%` table-to-PSV/JSON parity, and surface every negative diagnostic in an `Opposite findings` section. |

---

## Pre-Submission Execution Checklist

Consult the detailed verification formulas and code patterns in [Anti-Illusion Verification Checklist](./references/anti-illusion-checklist.md) before finalizing any benchmark report or PR:
1. Verify every arm-vs-arm contrast uses paired unit-level bootstrap (not variance-diluted permutations).
2. Verify every curated feature panel has `B >= 200` matched random-panel controls with honest `>= 50%` and `~50%` framing.
3. Verify zero circular/part-whole targets and explicit transductive-vs-inductive disclosure.
4. Verify conformal width monotonicity (`width(a1) < width(a2) => W/Marg(a1) < W/Marg(a2)`) at exact matched coverage.
5. Verify a zero-context critic (`elephant-goldfish-critic`) inspects the final artifacts before pushing.
