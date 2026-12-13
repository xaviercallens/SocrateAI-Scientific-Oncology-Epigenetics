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

A **domain-agnostic** empirical benchmarking skill distilled from 65 research waves and 246+ peer-reviewed audit packages. Every rule below prevents a real, recurring statistical illusion observed in production ML and scientific evaluations — and transfers cleanly to any domain (computational biology, tabular ML, NLP, cybersecurity, quantitative finance, or systems benchmarking).

> **Core Principle:** *"A sophisticated model does not earn credit by beating shuffled labels; it earns credit only by beating a plain, well-tuned baseline on the same held-out units without circularity, transductive leaks, or biased nulls."*

---

## The 13 Universal Anti-Illusion Laws

| # | Law | What Breaks Without It | Mandatory Practice |
| :-: | :--- | :--- | :--- |
| **1** | **The plain baseline IS the null — and a below-chance baseline is NOT a reference (`LL-23`, `LL-40`)** | Complex models look impressive against shuffled labels while adding nothing over Ridge/logistic regression; conversely, subtracting a baseline that scored `< 0.50` AUROC (Half B or inner CV) inflates reported gains by `0.50 - baseline`. | Make `Delta = Complex_Model - max(0.50, Plain_Baseline)` the **primary test** (and majority-class chance for multiclass accuracy), including in Paragraph 1; report contrasts against a `< 0.50` arm only as secondary explicitly labeled `"baseline below chance"`. |
| **2** | **State the selection rule, then split 50/50** | Selecting high-leverage nodes/edges/features on a dataset and measuring their impact on the *same* dataset yields `100%` circular false passes even on pure noise. | State the exact selection rule in prose; select targets strictly on **Half A** and measure their downstream effect strictly on **Half B** against a plain baseline rule selected on Half A. |
| **3** | **Test named feature sets against matched random decoys (`LL-16`)** | Curated domain panels (genes, signals, indicators) often owe `50%`–`100%` of their predictive power to modality density rather than domain specificity. | Run `B >= 200` random feature sets of the **same size**, stratified on mean/frequency/variance. Report `matched_null_share_pct = 100 * (null - chance) / (obs - chance)`. Flag shares `>= 50.0%`; never describe `~40%`–`60%` as "passing" — state *"random sets reproduce about half of the gain"*. |
| **4** | **Never trust a noise-diluted permutation null** | Adding `k` permuted noise columns to a regularized model (Ridge/RBF/Lasso) lowers null performance below the smaller baseline (`null_mean < 0`), manufacturing fake `p = 1/(B+1)` hits. | Use **10,000-draw paired unit-level bootstrap (95% CI & two-sided `p_boot`)** as the primary test for comparing two models of different dimensions. Drop biased permutation p-values from headlines. |
| **5** | **Name and counterfactually decompose every transductive step (`LL-31`, `LL-39`)** | Normalizing test-set features with the test cohort's own mean/SD can either inflate transfer (`+0.0700` under assay shift) or degrade it (`-0.0202` under case-mix shift), and hand-waved explanations routinely misidentify whether centering or SD rescaling drove the shift. | Disclose any transductive step in Paragraph 1 beside the strictly inductive (source-only stats) baseline, AND save `center_only`, `scale_only`, and single-feature counterfactual ablations in JSON/PSV before explaining the mechanism. |
| **6** | **Circular / part-whole & synchronous-endpoint targets are not results (`LL-32`, `LL-39`)** | Predicting a composite target (`TMB`, total burden) using its own numerator features, or using synchronous metastatic stage (`Stage IV = M1`) inside a baseline for distant recurrence, manufactures circular gains. | Cross-tabulate every baseline covariate against the target before modeling; remove all overlapping predictors, restrict recurrence strictly to non-metastatic (`M0`) cases, or drop the circular target entirely. |
| **7** | **Separate literature recoveries from new claims & pull provenance live (`LL-33`, `LL-38`)** | Presenting a known domain property as a novel win exaggerates progress, and citing first authors/PMIDs or subgroup counts from memory introduces attribution errors. | Open Sentence 1 with *"recovers [known property]"*, pull `citation`, `pmid`, and unique-sample counts programmatically from the live source API into JSON/PSV, and reserve novelty claims strictly for gains above the baseline. |
| **8** | **Compare conformal intervals at exact matched coverage (`LL-28`)** | A model that under-covers (`87%` vs `91%`) looks artificially narrower at nominal `alpha = 0.10`, and clamping out-of-range `np.interp` silently fabricates matched widths under shift. | Sweep a wide `alpha` grid (`[0.01..0.48]`), linearly interpolate ONLY between consecutive bracketing points (`bracket_ok = 1`, zero clamping), compute `matched_W/Marg = matched_width(arm at 0.900) / matched_width(C0 at 0.900)`, assert monotonicity, and report `Coverage`, `Width`, `Winkler`, and `W/Marg` together. |
| **9** | **Proposals are not pre-registrations (`LL-30`)** | Writing a protocol draft inside a results artifact does not authorize peeking at locked held-out test cohorts. | Keep target test cohorts `0`-outcome-read until the protocol is formally promoted and locked; run power/Type-I preflights strictly on synthetic or training data. |
| **10** | **Generate prose and contrasts programmatically (`LL-29`)** | Hand-typing opening paragraphs introduces subtle errors (e.g., quoting one arm's gain over `H00` instead of the exact difference `A - B`, or misstating curve/gene-pool counts). | Build summary prose and counts strictly from the saved JSON artifact, programmatically assert exact `A - B` differences and `100%` table-to-PSV/JSON parity, and surface every negative diagnostic in an `Opposite findings` section. |
| **11** | **Commit reproduction-checked run scripts before held-out execution (`LL-37`)** | Reimplementing a registered model from prose risks evaluating a different estimator than the one whose power was measured. | Commit the standalone fitting script with offline `--selftest` AND an inline `--reproduce-only` gate on already-used data (failing closed outside registered tolerances) behind an explicit owner-authorization flag before touching any held-out outcome. |
| **12** | **Filter to assayed/sequenced units BEFORE deduplication (`LL-37`, `LL-38`)** | Fetching all clinical samples and coding unsequenced cases as all-zero alteration rows contaminates co-alteration graphs and regression targets. | Resolve the assayed/sequenced sample list from the source API and filter strictly BEFORE patient deduplication, failing closed if the list is missing or empty. |
| **13** | **Keep prerequisite code branches visible to review loops (`LL-41`)** | Pushing a standalone `feat/` script branch without an open PR or indexed receipt package leaves automated review bots unaware that prerequisites are satisfied. | Pair every prerequisite non-standard script branch with either an open PR or an indexed receipt package naming exact commit SHAs, script SHA-256s, and passing reproduction outputs before starting new cohorts. |

---

## Pre-Submission Execution Checklist

Consult the detailed verification formulas and code patterns in [Anti-Illusion Verification Checklist](./references/anti-illusion-checklist.md) before finalizing any benchmark report or PR:
1. Verify every arm-vs-arm contrast uses `10,000`-draw paired unit-level bootstrap (not variance-diluted permutations).
2. Verify every curated feature panel has `B >= 200` matched random-panel controls with honest `>= 50%` and `~50%` framing and zero duplicate sampled features.
3. Verify zero circular/part-whole or synchronous-endpoint targets, live API provenance (`citation`/`pmid`), and counterfactual `center_only` vs `scale_only` decomposition for any transductive shift.
4. Verify conformal width monotonicity (`width(a1) < width(a2) => W/Marg(a1) < W/Marg(a2)`) at exact bracketed matched coverage (`bracket_ok = 1`, zero clamping).
5. Verify a zero-context critic (`elephant-goldfish-critic`) inspects the final artifacts (and any registered run scripts) before pushing.
