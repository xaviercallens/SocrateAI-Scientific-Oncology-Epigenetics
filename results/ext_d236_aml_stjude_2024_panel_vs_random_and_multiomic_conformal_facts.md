Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-09
Not reviewed by a human (not human-checked).
> **Feedback read:** REV-2026-12-09-10 (10-1..10-5) — changed: on live aml_stjude_2024 (n=887 unique patients, BLASTS n=797), MultiOmic_RNA_Plus_MutSV_Ridge vs Plain_RNA30_Ridge gives OOF Delta_R2=+0.0316 (p_emp=0.0050, q_bh=0.0050, cov=0.900 matched W/Marg=0.9457 vs 0.9813); Curated_30 vs B=200 matched random panels gives ICC_CATEGORY macro-AUROC 0.9442 vs 0.8914 (p_emp=0.0050, q_bh=0.0100, share=88.1%) and BLASTS R^2 +0.1766 vs +0.2036 (p_emp=0.8159, share=115.3%, both #335 >=50% flagged); not changed: zero GeoMx spatial-curvature package added (05-3/06-2), zero 3rd EPIC methylation cohort added (06-1; D226 AML passes the registered gate with a small margin: +0.0137 AUROC over random, the matched null keeps 96.7 %), zero Lean #66 module added (05-4/06-4; 65 modules on origin/main after D225), zero OrgaSim-Topo geometry added (10-3), all rankings/1-in-201 floor ties are labelled exploratory/unrankable (06-3), and the unrun #316 blend test is never cited as mechanistic support (06-4).

On aml_stjude_2024 BLASTS (n=797), MultiOmic_RNA_Plus_MutSV_Ridge beats Plain_RNA30_Ridge (Delta_R2=+0.0316, p_emp=0.0050, cov=0.900 W/Marg=0.9457 vs 0.9813). Curated_30 beats B=200 random panels on ICC_CATEGORY macro-AUROC (0.9442 vs 0.8914, p_emp=0.0050, share=88.1%) and trails them on BLASTS (+0.1766 vs +0.2036, share=115.3%).

# Loop D236 Facts -- Exploratory AML Multi-Omic Fusion (`10-1`), Curated vs Expression-Matched Random 30-Gene Panels (`10-4`), and Matched `cov = 0.900` Conformal Prediction (`24-4`) on Live `aml_stjude_2024` (`n = 887`, `ext/D236`)

## Rule commit seen: `f188cb07fba13641f8293075f5fe76c0cf240fb4`
- `origin/main` merge commit `f188cb0` (`65` Lean modules on `origin/main` after `D225`; zero new Lean modules added here).

## Files opened
- `INSTRUCTIONS.md`
- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`
- `results/ext_d226_geo_epic_enhancer_methylation_registered_run.json`
- `results/ext_d233_orgasim_topo_metmap500_fgw_ot_conformal_xenograft.json`
- `results/review-feedback/FEEDBACK-REV-2026-12-06-01.md`
- `results/review-feedback/FEEDBACK-REV-2026-12-06-02.md`

## Search record

### 1. Live `aml_stjude_2024` Cohort Provenance, API Scope & Non-`OrgaSim-Topo` Disclosure (`15-3`, `10-3`)
- **Explicit Scope & Non-`OrgaSim-Topo` Boundary:** `aml_stjude_2024` (*Pediatric Acute Myeloid Leukemia, St. Jude, Nat Genet 2024*) has `0` prior mentions on `origin/main`. This package contains **zero** Ricci curvature, Hodge, Sheaf, FGW-OT, GeoMx, or EPIC methylation analyses (`10-3`).
- **Live cBioPortal API Pagination (`15-3`):** Fetched with `User-Agent: Python-urllib/3.11`:
  - Samples (`pageSize=10000`, `pageNumber=0`): `887` samples = `887` unique `patientId`s (`0` duplicate patients dropped); sample lists `aml_stjude_2024_all`, `aml_stjude_2024_rna_seq_mrna`, `aml_stjude_2024_sequenced`, `aml_stjude_2024_sv` all have `887` samples.
  - Clinical (`clinicalDataType=PATIENT`, `pageSize=10000`, `pageNumber=0`): `8835` rows across `1` page(s), completeness verified via short final page (`< 10000` rows, `truncated_false_verified=1`).
  - Clinical (`clinicalDataType=SAMPLE`, `pageSize=10000`, `pageNumber=0..1`): `18800` rows across `2` page(s), completeness verified via short final page (`< 10000` rows, `truncated_false_verified=1`).
  - Molecular & Model Spec: `30`-gene curated AML RNA-seq `log1p(CPM)` matrix (`887 x 30`), background expressed gene pool of `906` complete protein-coding genes (`>= 600` required; `mean log1p(CPM) > 0.1`, `std > 0.1`), `26` recurrent nonsynonymous mutated genes (`>= 15` patients), and `17` recurrent structural-variant partner genes (`>= 15` patients; `43` DNA features total). Classification uses `Multinomial L2 LogisticRegression (C=1.0)` inside 5-fold stratified CV; regression uses `SVD Ridge GCV (alphas=10^-1..10^5)` inside 5-fold stratified CV; `MultiOmic_Nonlinear_Interaction_Ridge` expands `30 RNA + 43 DNA + 30 RNA^2 + 36 top-6 RNA-PC x DNA-PC` (`139` features fitted strictly inside each training/proper-train fold).
- **Target Cohorts (`n >= 500`):**
  1. `ICC_CATEGORY` multi-class (`>= 30` patients per class): `9` classes totaling `n = 802` unique patients (`AML NOS:129, AML with In-frame bZIP CEBPA Mutations:46, AML with Inv(16)(p13.1q22) or t(16;16)(p13.1;q22)/CBFB::MYH11:96, AML with Mutated NPM1:66, AML with Myelodysplasia-related Cytogenetic Abnormalities:57, AML with Other KMT2A Rearrangements:125, AML with Other rare recurring translocations:119, AML with t(8;21)(q22;q22.1)/RUNX1::RUNX1T1:110, AML with t(9;11)(p21.3;q23.3)/MLLT3::KMT2A:54`).
  2. `BLASTS` continuous percentage: `n = 797` unique patients with exact numeric values (`min=2.0`, `max=100.0`, `mean=66.29`, `std=24.62`, `median=73.0`; `1` censored `">80"` and `89` missing excluded).
- **PSV Integrity (`21-3`, `24-1`, `24-2`):** `ext_d236_aml_stjude_2024_panel_vs_random_and_multiomic_conformal_summary.psv` holds `1755` rows (`155` primary `is_control == false`, `1600` control draws `is_control == true`, `0` duplicate keys, `0` NaN/nulls, `library_warnings_captured=0`). Filter `is_control == false` when aggregating primary rows.

### 2. Part A (`10-4` `LL-16`): Curated 30-Gene AML Panel vs `B = 200` Expression-Matched Random 30-Gene Panels
- **Expression Mean/Variance Stratification:** Background `906` genes stratified into `5` mean-expression quintiles x `2` SD halves (`10` strata; curated mean `log1p(CPM) = 1.6515` vs random draws mean `1.5848`, SD `0.4654` vs `0.3362`, minimum stratum donor-to-slot ratio `10.11x`).
- **5-Fold Stratified CV Results (`floor = 1/201 = 0.004975`; BH-FDR `q_bh` across `2` Part A tests; `flag_matched_null_share_ge_50pct = 1` per `#335` when `>= 50.0%`):**

| Task (5-Fold Stratified CV) | `n` | Metric | `Curated_30` Obs | `B=200` Random Mean (SD) | Rank `/201` | `p_emp` (`q_bh`) | `matched_null_share_pct` (`#335` flag) |
|---|---|---|---|---|---|---|---|
| `ICC_CATEGORY` (`9` classes `>=30`) | `802` | `macro_auroc` | `0.9442` | `0.8914` (`0.0109`) | `1/201` | `0.004975` (`0.009950`) | `88.11%` (`flag=1`) |
| `BLASTS` (`%` blasts) | `797` | `oof_r2` | `+0.1766` | `+0.2036` (`0.0301`) | `164/201` | `0.815920` (`0.815920`) | `115.31%` (`flag=1`) |

- **Exploratory Floor Disclosure (`06-3`):** `1` of `2` Part A tests sit on the `1/201 = 0.004975` floor (unrankable among floor-tied draws). Both tasks trigger the `#335` `>= 50.0%` matched-null-share flag (`88.11%` on `ICC_CATEGORY` over `0.50` chance; `115.31%` on `BLASTS` where random panels outperform `Curated_30` on average).

### 3. Part B (`10-1` + `24-4`): Multi-Omic Fusion vs `Plain_RNA30_Ridge` Null & Exact `cov = 0.900` Conformal Envelopes on `BLASTS` (`n = 797`)

| Arm (`BLASTS`, `n = 797`) | `OOF R^2` | `Delta vs Plain_RNA30` | `Spearman` | `nom_010` (`cov`, `width`, `winkler`, `W/Marg`) | `matched cov=0.900` (`cov`, `width`, `winkler`, `W/Marg`, `dWink vs C0`) |
|---|---|---|---|---|---|
| `C0_NoModel_Marginal` | `-0.0002` | `-0.1768` | `-0.0135` | `0.9122`, `74.8637`, `84.3932`, `1.0000` | `0.9000`, `73.6824`, `84.5761`, `1.0000`, `+0.0000` |
| `Plain_RNA30_Ridge` | `+0.1766` | `+0.0000` | `+0.4420` | `0.8971`, `71.5666`, `90.0437`, `0.9560` | `0.9000`, `72.3046`, `90.1017`, `0.9813`, `+5.5256` |
| `Plain_DNA_MutSV_Binary` | `+0.0461` | `-0.1305` | `+0.2282` | `0.9072`, `76.9925`, `93.7683`, `1.0284` | `0.9000`, `75.4148`, `93.7270`, `1.0235`, `+9.1508` |
| `MultiOmic_RNA_Plus_MutSV_Ridge` | `+0.2082` | `+0.0316` | `+0.4825` | `0.9097`, `72.8602`, `88.6383`, `0.9732` | `0.9000`, `69.6778`, `88.5760`, `0.9457`, `+3.9999` |
| `MultiOmic_Nonlinear_Interaction_Ridge` | `+0.2395` | `+0.0629` | `+0.5048` | `0.8971`, `72.5594`, `87.3034`, `0.9692` | `0.9000`, `73.0666`, `87.3578`, `0.9916`, `+2.7817` |

- **Primary `10-1` Paired Comparisons vs `Plain_RNA30_Ridge` (`10,000`-draw paired patient bootstrap 95% CI + `B = 200` within-fold DNA-modality permutation nulls, BH-FDR `q_bh` across `2` Part B contrasts, `2/2` on `1/201` exploratory floor):**
  - `MultiOmic_RNA_Plus_MutSV_Ridge` minus `Plain_RNA30_Ridge`: `Delta_R2 = +0.0316` (`95%` boot CI `[+0.0044, +0.0584]`; `88/200` = `44.0%` of Part A `MatchedRandom_30` RNA-only panels exceed `+0.2082`), `Delta_matched_winkler = -1.5257` (`95%` boot CI `[-3.5996, +0.5467]`), `matched_w_over_marg = 0.9457` (vs `Plain_RNA30_Ridge` `0.9813`, DNA-perm `p_emp_W/Marg = 0.0050`, `p_emp_Winkler = 0.0100`), DNA-perm `null_mean = -0.0274` (`SD = 0.0125`), `null_mean_matched_W/Marg = 0.9930`, rank `1/201`, `p_emp = 0.004975`, `q_bh = 0.004975`.
  - `MultiOmic_Nonlinear_Interaction_Ridge` minus `Plain_RNA30_Ridge`: `Delta_R2 = +0.0629` (`95%` boot CI `[+0.0259, +0.0995]`; `23/200` = `11.5%` of Part A `MatchedRandom_30` RNA-only panels exceed `+0.2395`), `Delta_matched_winkler = -2.7440` (`95%` boot CI `[-5.6249, -0.0651]`), `matched_w_over_marg = 0.9916` (vs `Plain_RNA30_Ridge` `0.9813`, DNA-perm `p_emp_W/Marg = 0.4378`, `p_emp_Winkler = 0.0050`), DNA-perm `null_mean = -0.0200` (`SD = 0.0140`), `null_mean_matched_W/Marg = 0.9941`, rank `1/201`, `p_emp = 0.004975`, `q_bh = 0.004975`.
- **Conformal Monotonicity & Bracket Proportionality Audit (`24-4`):** All `5` primary `16`-point `ALPHA_GRID` curves (`cov_curve`, `width_curve`, `winkler_curve`) and all `400` (`2 x 200`) permutation conformal curves satisfy `bracket_ok = true` (`200/200` and `200/200`, `sweep_cov` spanning `[0.4918, 1.0000]`), non-increasing `width` and `cov` across `ALPHA_GRID` (`200/200` and `200/200`), and exact pairwise `matched_width` to `matched_w_over_marg` ordering (`200/200`, `ratio == width / C0_width` verified in `verifier_script`).

## Opposite findings

1. **Curated 30-Gene AML Panel Fails to Beat Random 30-Gene Panels on `BLASTS`, Triggers `#335` on Both Tasks, and Leaves Residual SD Gap:** On `BLASTS`, `Curated_30` (`R^2 = +0.1766`) falls below the `B = 200` expression-matched random 30-gene panel mean (`null_mean = +0.2036`, `p_emp = 0.815920`, `q_bh = 0.815920`, `matched_null_share_pct = 115.31%`, `#335` flagged). Worse, `88/200` (`44.0%`) of random RNA-only panels beat `MultiOmic_RNA_Plus_MutSV_Ridge` (`+0.2082`) and `23/200` (`11.5%`) beat `MultiOmic_Nonlinear_Interaction_Ridge` (`+0.2395`) without DNA features. Even on `ICC_CATEGORY` (`rank 1/201`), random panels retain `88.11%` of gain over `0.50` (`#335` flagged), and `random_mean_sd = 0.3362` remains below `curated_mean_sd = 0.4654` despite `5 x 2` mean/SD matching.
2. **All `4/4` Parametric Conformal Arms Lose to `C0_NoModel_Marginal` on `matched_winkler` and Stay Near-Marginal (`matched_w_over_marg >= 0.90`):** At exact `cov = 0.900`, `C0_NoModel_Marginal` achieves `matched_winkler = 84.5761` (`nom_010_winkler = 84.3932`), whereas ALL `4/4` parametric arms score worse (`87.3578` to `93.7270`, `+2.7817` to `+9.1508` higher penalty than `C0`) and keep `matched_w_over_marg` between `0.9457` and `1.0235` (`>= 0.90`, `near_marginal_uninformative`). Because `BLASTS` is bounded `[2, 100]` and left-skewed, `C0_NoModel_Marginal`'s asymmetric quantiles hug the upper mode while symmetric `y_hat +/- q_hat` split conformal overflows `[2, 100]` and misses low-blast outliers.
3. **Nonlinear/Interaction Conformal Width Is Indistinguishable from DNA-Permuted Nulls (`p_emp = 0.4378`):** Although `MultiOmic_Nonlinear_Interaction_Ridge` reaches `OOF R^2 = +0.2395` (`+0.0312` vs linear `MultiOmic_RNA_Plus_MutSV_Ridge`), its `matched_w_over_marg = 0.9916` is wider than both `MultiOmic_RNA_Plus_MutSV_Ridge` (`0.9457`) and `Plain_RNA30_Ridge` (`0.9813`), so its Winkler drop (`-2.7440`) is a tail-error trade-off rather than interval narrowing (`21-4`), with `87/200` (`p_emp = 0.4378`) DNA-permuted nulls achieving equal or narrower `matched_w_over_marg`. Also note isotropic Ridge GCV over `30` signal + `43` noisy permuted DNA features pulls permutation `null_mean_delta_r2` negative (`-0.0274` / `-0.0200`), complementing paired bootstrap CIs (`[+0.0044, +0.0584]` and `[+0.0259, +0.0995]`).
4. **Standalone DNA Mutations/SVs Predict `BLASTS` Weakly:** `Plain_DNA_MutSV_Binary` alone achieves only `OOF R^2 = +0.0461` (`matched W/Marg = 1.0235`, `matched_winkler = 93.7270`), and `MultiOmic_RNA_Plus_MutSV_Ridge`'s paired Winkler delta vs `Plain_RNA30_Ridge` (`-1.5257`, `95%` boot CI `[-3.5996, +0.5467]`) straddles zero.

## Exploratory

All outputs in `ext_d236_aml_stjude_2024_panel_vs_random_and_multiomic_conformal.json`, `ext_d236_aml_stjude_2024_panel_vs_random_and_multiomic_conformal_summary.psv`, and `ext_d236_aml_stjude_2024_panel_vs_random_and_multiomic_conformal_facts.md` (under `results/`) are `not human-checked` exploratory research artifacts on `aml_stjude_2024` (`cpu_only`, runtime `219.78s`). Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero NHANES; zero GeoMx (`05-3`); zero 3rd EPIC methylation cohort (`06-1`); zero Lean #66 modules (`05-4/06-4`); zero `OrgaSim-Topo` geometry (`10-3`); zero mechanistic citation of unrun `#316` blend test (`06-4`); and zero edits outside `ext_d236_aml_stjude_2024_panel_vs_random_and_multiomic_conformal_*`. Verifier receipts: live `VERIFIER: PASS (live_aml_stjude_2024; n=887; blasts_n=797; icc_n=802; psv=1755; prim_checked=155; ctrl_series=8; max_diff=4.96e-11)`; offline `VERIFIER: PASS (offline_verified; n=887; blasts_n=797; icc_n=802; psv=1755; prim_checked=155; ctrl_series=8; max_diff=4.96e-11)`.

## Corrections after review

Round `REV-2026-12-09-11`, written by a language model (Claude), not human-checked.

- **Checked at source, correct.** Live cBioPortal: `aml_stjude_2024` has `887` samples, and all `887` are in the RNA list. `BLASTS` has `798` sample values, one of which is `">80"`, so `797` are numeric, as written.
- **Honest reading.** The curated panel beats random panels on the classification task, but random panels keep `88.1 %` of its gain, so it is flagged: most of the gain comes from any expression panel of matched level. On blast percentage it does worse than random panels (share `115 %`). The multi-omic gain over RNA alone (`+0.0316` in `R^2`) is the one positive contrast. Its Winkler difference straddles zero, and all four conformal arms lose to the no-model interval. The p-values are at the floor of 200 draws.
- **Not re-run:** the fits, the 200 panels and the conformal intervals.
