Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-09
Not reviewed by a human (not human-checked).
> **Feedback read:** REV-2026-12-09-10 (10-1..10-5) — changed: on preclinical ccle_broad_2025 cell lines (n=1385 deduplicated lines, ANEUPLOIDY & CIN, 0/48 CCLE drug overlap), RNA30_Mut30_Nonlinear_RBF_Kernel_Ridge vs Plain_RNA30_Linear_Ridge clears perm q_4<=0.05 on 2/2 targets (Delta_R2=+0.0205 & +0.0326, 95% boot >0 on 1/2, cov=0.900 W/Marg=0.8952 & 0.8274 vs 0.9304 & 0.8494) vs 2/2 perm / 0/2 boot for linear Mut30 (+0.0043 & +0.0095); Curated_30_CIN beats B=200 random panels on ANEUPLOIDY (+0.1017 vs +0.0505, q_bh=0.0100, share=49.7%) and beats on CIN (+0.1455 vs +0.0712, q_bh=0.0100, share=49.0%); not changed: zero GeoMx spatial-curvature package added (05-3/06-2), zero 3rd EPIC methylation cohort added (06-1; D226 AML passes the registered gate with a small margin: +0.0137 AUROC over random, the matched null keeps 96.7 %), zero Lean #66 module added (05-4/06-4; 65 modules on origin/main after D225), zero OrgaSim-Topo geometry added (10-3), all rankings/1-in-201 floor ties are labelled exploratory/unrankable (06-3), and the unrun #316 blend test is never cited as mechanistic support (06-4).

On preclinical ccle_broad_2025 (n=1385), RNA30_Mut30_Nonlinear_RBF_Kernel_Ridge vs Plain_RNA30_Linear_Ridge gives Delta_R2=+0.0205, +0.0326 (q_4<=0.05 on 2/2, boot >0 on 1/2, W/Marg=0.8952, 0.8274). Curated_30_CIN beats B=200 random panels on ANEUPLOIDY (+0.1017 vs +0.0505, share=49.7%) and beats them on CIN (+0.1455 vs +0.0712, share=49.0%).

# Loop D237 Facts -- Preclinical CCLE 2025 Chromosomal Instability Curated vs Random 30-Gene Panels (`10-4`), Nonlinear/Multi-Omic vs Plain Linear Baseline-as-Null (`10-1`), and Matched `cov = 0.900` Conformal Envelopes (`24-4`) on Live `ccle_broad_2025` (`n = 1385`, `ext/D237`)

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

### 1. Preclinical Scope Disclosure, `ccle_broad_2025` Provenance & Zero Drug Overlap (`15-3`, `23-3`, `10-3`)
- **Explicit Preclinical Cell-Line Boundary (`0/48` CCLE Drug Overlap):** `ccle_broad_2025` (*Cancer Cell Line Encyclopedia, Broad, Nat Rev Cancer 2025*, `0` prior mentions on `origin/main`) profiles immortalized cancer cell lines (`SAMPLE_CLASS = Cell Line`). Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero drug-response assays fetched (`0/48` overlap with `D107`–`D156` CCLE drugs); zero `OrgaSim-Topo` geometry (`10-3`).
- **Live cBioPortal API Pagination & Patient Deduplication (`15-3`):** Fetched with `User-Agent: Python-urllib/3.11`:
  - Study metadata: `allSampleCount=1981`, `sequencedSampleCount=1854`; sample lists `ccle_broad_2025_tpm` (`1600`), `ccle_broad_2025_sequenced` (`1854`), `ccle_broad_2025_log2CNA` (`1075`).
  - Clinical (`clinicalDataType=PATIENT`, `pageSize=10000`, `pageNumber=0`): `6188` rows across `1` page(s), completeness verified via short final page (`< 10000` rows, `truncated_false_verified=1`).
  - Clinical (`clinicalDataType=SAMPLE`, `pageSize=10000`, `pageNumber=0..3`): `38469` rows across `4` page(s), completeness verified via short final page (`< 10000` rows, `truncated_false_verified=1`).
  - Intersection & deduplication: `tpm & sequenced` yields `1567` samples; excluding `11` `ENGINEERED_MODEL` clones leaves `1556` samples deduplicated deterministically by unique `patientId` to `1494` cell lines. Of these, `n = 1385` cell lines across `29` `ONCOTREE_LINEAGE` tissues have complete `ANEUPLOIDY` and `CIN` (`LOH` also `n = 1385`, whereas `FRACTION_GENOME_ALTERED` has `n = 1020` and uncoupled signal `Lin R^2 = -0.0075`, `RNA30 R^2 = -0.0100`; `corr(ANEUPLOIDY, CIN) = 0.8602`).
  - Molecular & Model Spec: `30`-gene curated CIN/DDR `log1p(TPM)` matrix (`1385 x 30`), `30`-gene nonsynonymous binary `Mut30` matrix (`2131` positive cell-line-gene calls; `TP53` `883/1385`), and `1013` complete expressed protein-coding background genes (`>= 600` required; `mean log1p(TPM) > 0.1`, `std > 0.1`). Linear arms use `SVD Ridge GCV` (`25` log-spaced alphas in `[1e-1, 1e5]`, fold-standardized); `RNA30_Mut30_Nonlinear_RBF_Kernel_Ridge` uses `Eigendecomposed RBF Kernel Ridge GCV` (`4` median-heuristic gammas x `16` alphas in `[1e-2, 1e3]`, fold-standardized); conformal calibration uses `4`-fold stratified `75/25` proper-train/calibration inside each of `5` lineage-stratified CV folds.
- **PSV Integrity (`21-3`, `24-1`, `24-2`):** `ext_d237_ccle_2025_chromosomal_instability_baseline_null_random_panels_summary.psv` stores `3085` rows (`285` primary `is_control == false`, `2800` control draws `is_control == true`, `0` duplicate keys, `0` NaN/nulls, `library_warnings_captured=0`). Filter `is_control == false` when aggregating primary rows.

### 2. Part A (`10-4` `LL-16`): Curated 30-Gene CIN/DDR Panel vs `B = 200` Expression-Matched Random 30-Gene Panels
- **Expression Mean/Variance Stratification:** Background `1013` genes stratified into `5` mean-expression quintiles x `2` SD halves (`10` strata; curated mean `log1p(TPM) = 1.7920` vs random draws `1.7479`, SD `0.2270` vs `0.2767`, minimum stratum donor-to-slot ratio `6.31x`).
- **5-Fold Lineage-Stratified CV (`Delta_R2` over `Lineage_Only`, `floor = 1/201 = 0.004975`, BH-FDR `q_bh` across `2` Part A targets, `1/2` on `1/201` exploratory floor):**

| Target (`n = 1385`) | `Lineage_Only R^2` | `Curated_30_CIN Delta_R2` | `B=200` Random Mean (SD) `Delta_R2` | Rank `/201` | `p_emp` (`q_bh`) | `matched_null_share_pct` (`#335` flag `>=50%`) |
|---|---|---|---|---|---|---|
| `ANEUPLOIDY` | `+0.1887` | `+0.1017` | `+0.0505` (`0.0161`) | `2/201` | `0.009950` (`0.009950`) | `49.68%` (`flag=0`) |
| `CIN` | `+0.2292` | `+0.1455` | `+0.0712` (`0.0206`) | `1/201` | `0.004975` (`0.009950`) | `48.97%` (`flag=0`) |

### 3. Part B (`10-1` + `24-4`): Multi-Omic & Nonlinear RBF Kernel Ridge vs `Plain_RNA30_Linear_Ridge` & Exact `cov = 0.900` Conformal Envelopes

| Target (`n = 1385`) | Arm | `OOF R^2` (`d vs Lin`) | `d vs Plain_RNA30` | `Spearman` | `nom_010` (`cov`, `width`, `winkler`, `W/Marg`) | `matched cov=0.900` (`cov`, `width`, `winkler`, `W/Marg`, `dWink vs C0`) |
|---|---|---|---|---|---|---|
| `ANEUPLOIDY` | `C0_NoModel_Marginal` | `-0.0004` (`-0.1891`) | `-0.2908` | `-0.0201` | `0.9162`, `31.0000`, `34.3646`, `1.0000` | `0.9000`, `29.9433`, `34.4542`, `1.0000`, `+0.0000` |
| `ANEUPLOIDY` | `Lineage_Only` | `+0.1887` (`+0.0000`) | `-0.1017` | `+0.3903` | `0.9025`, `30.2591`, `35.8266`, `0.9761` | `0.9000`, `30.0232`, `35.8599`, `1.0027`, `+1.4057` |
| `ANEUPLOIDY` | `Plain_RNA30_Linear_Ridge` | `+0.2904` (`+0.1017`) | `+0.0000` | `+0.5038` | `0.9061`, `28.2915`, `33.8881`, `0.9126` | `0.9000`, `27.8597`, `33.9285`, `0.9304`, `-0.5257` |
| `ANEUPLOIDY` | `RNA30_Plus_Mut30_Linear_Ridge` | `+0.2947` (`+0.1060`) | `+0.0043` | `+0.5053` | `0.9061`, `27.5507`, `33.5885`, `0.8887` | `0.9000`, `27.1489`, `33.6045`, `0.9067`, `-0.8497` |
| `ANEUPLOIDY` | `RNA30_Mut30_Nonlinear_RBF_Kernel_Ridge` | `+0.3109` (`+0.1222`) | `+0.0205` | `+0.5170` | `0.9126`, `27.7881`, `33.5891`, `0.8964` | `0.9000`, `26.8060`, `33.5592`, `0.8952`, `-0.8950` |
| `CIN` | `C0_NoModel_Marginal` | `-0.0007` (`-0.2299`) | `-0.3754` | `-0.0181` | `0.8975`, `0.7354`, `0.7903`, `1.0000` | `0.9000`, `0.7381`, `0.7905`, `1.0000`, `+0.0000` |
| `CIN` | `Lineage_Only` | `+0.2292` (`+0.0000`) | `-0.1455` | `+0.4346` | `0.9083`, `0.7141`, `0.8550`, `0.9709` | `0.9000`, `0.6988`, `0.8570`, `0.9468`, `+0.0666` |
| `CIN` | `Plain_RNA30_Linear_Ridge` | `+0.3747` (`+0.1455`) | `+0.0000` | `+0.5839` | `0.9011`, `0.6294`, `0.7823`, `0.8558` | `0.9000`, `0.6269`, `0.7825`, `0.8494`, `-0.0080` |
| `CIN` | `RNA30_Plus_Mut30_Linear_Ridge` | `+0.3842` (`+0.1550`) | `+0.0095` | `+0.5837` | `0.9018`, `0.6213`, `0.7692`, `0.8448` | `0.9000`, `0.6173`, `0.7695`, `0.8364`, `-0.0210` |
| `CIN` | `RNA30_Mut30_Nonlinear_RBF_Kernel_Ridge` | `+0.4073` (`+0.1780`) | `+0.0326` | `+0.5943` | `0.9011`, `0.6132`, `0.7649`, `0.8338` | `0.9000`, `0.6107`, `0.7652`, `0.8274`, `-0.0252` |

- **Primary `10-1` Contrasts vs `Plain_RNA30_Linear_Ridge` (`10,000`-draw paired cell-line bootstrap 95% CI + `B = 200` within-lineage Freedman-Lane residual-block permutations holding `Plain_RNA30_Linear_Ridge` intact; joint `q_4` & per-arm `q_2`, `4/4` on `1/201` exploratory floor):**
  - `ANEUPLOIDY`:
    - `RNA30_Plus_Mut30_Linear_Ridge` vs `Plain_RNA30_Linear_Ridge`: `Delta_R2 = +0.0043` (`95%` boot `[-0.0159, +0.0240]`; `1/200` = `0.5%` of Part A random RNA-only panels exceed `+0.1060`), `Delta_matched_winkler = -0.3240` (`95%` boot `[-0.9701, +0.3394]`), `matched W/Marg = 0.9067` vs `0.9304` (perm `p_emp_W/Marg = 0.885572`, `p_emp_Winkler = 0.019900`, `null_mean W/Marg = 0.8894`), perm `null_mean Delta_R2 = -0.0164` (`SD=0.0065`), rank `1/201`, `p_emp = 0.004975`, `q_2 = 0.004975`, `q_4 = 0.004975`.
    - `RNA30_Mut30_Nonlinear_RBF_Kernel_Ridge` vs `Plain_RNA30_Linear_Ridge`: `Delta_R2 = +0.0205` (`95%` boot `[-0.0010, +0.0423]`; `0/200` = `0.0%` of Part A random RNA-only panels exceed `+0.1222`), `Delta_matched_winkler = -0.3693` (`95%` boot `[-1.0280, +0.3152]`), `matched W/Marg = 0.8952` vs `0.9304` (perm `p_emp_W/Marg = 0.631841`, `p_emp_Winkler = 0.029851`, `null_mean W/Marg = 0.8908`), perm `null_mean Delta_R2 = -0.0199` (`SD=0.0064`), rank `1/201`, `p_emp = 0.004975`, `q_2 = 0.004975`, `q_4 = 0.004975`.
  - `CIN`:
    - `RNA30_Plus_Mut30_Linear_Ridge` vs `Plain_RNA30_Linear_Ridge`: `Delta_R2 = +0.0095` (`95%` boot `[-0.0109, +0.0288]`; `0/200` = `0.0%` of Part A random RNA-only panels exceed `+0.1550`), `Delta_matched_winkler = -0.0130` (`95%` boot `[-0.0306, +0.0058]`), `matched W/Marg = 0.8364` vs `0.8494` (perm `p_emp_W/Marg = 0.119403`, `p_emp_Winkler = 0.004975`, `null_mean W/Marg = 0.8543`), perm `null_mean Delta_R2 = -0.0161` (`SD=0.0064`), rank `1/201`, `p_emp = 0.004975`, `q_2 = 0.004975`, `q_4 = 0.004975`.
    - `RNA30_Mut30_Nonlinear_RBF_Kernel_Ridge` vs `Plain_RNA30_Linear_Ridge`: `Delta_R2 = +0.0326` (`95%` boot `[+0.0078, +0.0572]`; `0/200` = `0.0%` of Part A random RNA-only panels exceed `+0.1780`), `Delta_matched_winkler = -0.0173` (`95%` boot `[-0.0368, +0.0027]`), `matched W/Marg = 0.8274` vs `0.8494` (perm `p_emp_W/Marg = 0.014925`, `p_emp_Winkler = 0.004975`, `null_mean W/Marg = 0.8570`), perm `null_mean Delta_R2 = -0.0214` (`SD=0.0064`), rank `1/201`, `p_emp = 0.004975`, `q_2 = 0.004975`, `q_4 = 0.004975`.
- **Conformal Monotonicity & Bracket Audit (`24-4`):** All `10` primary `16`-point `ALPHA_GRID` curves (`cov_curve`, `width_curve`, `winkler_curve`) and all `800` (`4 x 200`) permutation conformal curves satisfy `bracket_ok = true` (`200/200` on every contrast, `sweep_cov` spanning `[0.4592, 0.9986]`), non-increasing `width` and `cov` across `ALPHA_GRID` (`200/200`), and exact pairwise `matched_width` to `matched_w_over_marg` ordering (`200/200`, `ratio == width / C0_width` verified in `verifier_script`).

## Opposite findings

1. **Paired 10,000-Draw Cell-Line Bootstrap CIs Straddle Zero on `3/4` `Delta_R2` and `4/4` `Delta_Winkler` Contrasts, and `3/4` Contrasts Fail Conformal `W/Marg` Permutation Nulls:** Adding `30` permuted noise `Mut30` columns dilutes Ridge/RBF regularization relative to `Plain_RNA30_Linear_Ridge`, pulling Freedman-Lane `null_mean_delta_r2` negative (`-0.0161` to `-0.0214`) so all `4/4` contrasts clear residual-permutation `q_4 <= 0.05` (`1/201` exploratory floor) even while resampling cell lines (`10,000`-draw paired bootstrap) leaves `3/4` `Delta_R2` 95% CIs (only `CIN` `RNA30_Mut30_Nonlinear_RBF_Kernel_Ridge` `[+0.0078, +0.0572]` excludes zero) and `4/4` `Delta_matched_winkler` 95% CIs straddling zero. Moreover, `3/4` contrasts fail `p_emp_matched_w_over_marg <= 0.05` (`0.885572`, `0.631841`, `0.119403`), on `ANEUPLOIDY` both multi-omic arms have wider `W/Marg` (`0.9067`, `0.8952`) than their own permutation null means (`0.8894`, `0.8908`), and no `RNA30`-only RBF ablation arm was run to separate RNA nonlinearity from `Mut30`.
2. **Random Expression-Matched 30-Gene Panels Border `#335`'s 50% Threshold (`49.68%` and `48.97%`):** Although `Curated_30_CIN` ranks `2/201` on `ANEUPLOIDY` (`p_emp=0.009950`) and `1/201` on `CIN` (`p_emp=0.004975`), random 30-gene panels of matched expression retain `49.68%` and `48.97%` (just under `#335`'s `50.0%` threshold) (`null_mean=+0.0505` and `+0.0712` over `Lineage_Only`) because cell-line chromosomal instability co-varies broadly across proliferation transcripts; moreover, matched random panels retain mean expression `1.7479` vs `1.7920` with residual SD `0.2767` vs curated `0.2270` across the 5x2 strata. Meanwhile `1/200` (`0.5%`) / `0/200` (`0.0%`) on `ANEUPLOIDY` and `0/200` (`0.0%`) / `0/200` (`0.0%`) on `CIN` of random RNA-only 30-gene panels reach or beat those multi-omic `Delta_R2` totals.
3. **`Lineage_Only` Loses to `C0_NoModel_Marginal` on `matched_winkler` and Conformal Envelopes Stay Wide on `ANEUPLOIDY`:** At exact `cov = 0.900`, `Lineage_Only` scores worse than `C0_NoModel_Marginal` on `matched_winkler` on both targets (`35.8599` vs `C0 34.4542`, `+1.4057`; `0.8570` vs `C0 0.7905`, `+0.0666`). Furthermore, on `ANEUPLOIDY`, `Plain_RNA30_Linear_Ridge` (`W/Marg=0.9304`) and `RNA30_Plus_Mut30_Linear_Ridge` (`W/Marg=0.9067`) stay near-marginal (`>= 0.90`), and adding `Mut30` linearly raises `Delta_R2` by only `+0.0043` (`95%` boot `[-0.0159, +0.0240]`, straddling zero).
4. **Target Selection & Excluded `FRACTION_GENOME_ALTERED`:** `ANEUPLOIDY` and `CIN` correlate strongly at `r = 0.8602` (`n = 1385`), whereas `FRACTION_GENOME_ALTERED` (`n = 1020`) exhibits near-zero predictability (`Lineage_Only R^2 = -0.0075`, `Plain_RNA30_Linear_Ridge R^2 = -0.0100`). Preclinical cell lines lack tumor immune/stromal microenvironments.

## Exploratory

All outputs in `ext_d237_ccle_2025_chromosomal_instability_baseline_null_random_panels.json`, `ext_d237_ccle_2025_chromosomal_instability_baseline_null_random_panels_summary.psv`, and `ext_d237_ccle_2025_chromosomal_instability_baseline_null_random_panels_facts.md` (under `results/`) are `not human-checked` exploratory research artifacts on preclinical `ccle_broad_2025` cell lines (`cpu_only`, runtime `316.74s`). Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero NHANES; zero CCLE drug assays (`0/48` overlap); zero GeoMx (`05-3`); zero 3rd EPIC methylation cohort (`06-1`); zero Lean #66 modules (`05-4/06-4`); zero `OrgaSim-Topo` geometry (`10-3`); zero mechanistic citation of unrun `#316` blend test (`06-4`); and zero edits outside `ext_d237_ccle_2025_chromosomal_instability_baseline_null_random_panels_*`. Verifier receipts: live `VERIFIER: PASS (live_ccle_broad_2025; n_unique=1494; target_n=1385; psv=3085; prim_checked=285; ctrl_series=14; max_diff=4.99e-11)`; offline `VERIFIER: PASS (offline_verified; n_unique=1494; target_n=1385; psv=3085; prim_checked=285; ctrl_series=14; max_diff=4.99e-11)`.

## Corrections after review

Round `REV-2026-12-09-11`, written by a language model (Claude), not human-checked.

- **Checked at source, correct.** Live cBioPortal: `ccle_broad_2025` has `1981` samples, `1854` of them sequenced. The TPM list holds `1600` samples and the log2 CNA list `1075`.
- **Honest reading.** These are cell lines, not patients. The package says that its residual-permutation null is biased downward, because adding noise columns lowers the null mean; so the `4/4` permutation passes are not evidence. The paired bootstrap is the fair measure: `1/4` contrasts exclude zero (the RBF kernel on one target). The curated panel's shares of `49.7 %` and `49.0 %` sit just under the `50 %` flag. In plain words, random panels of matched expression reproduce about half of its gain.
- **Not re-run:** the fits, the bootstrap and the 200 panels.
