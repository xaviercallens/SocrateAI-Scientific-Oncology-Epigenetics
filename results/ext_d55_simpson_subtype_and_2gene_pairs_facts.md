# Loop D55 Facts — Subtype-Stratified Simpson Mixing Test & 2-Gene Combinatorial Interactions (`ext/D55`)

> **Status:** `not human-checked` — pure descriptive retrieval across distinct public cohorts (`METABRIC n = 1980`, `TCGA-BRCA n = 1082`, `TCGA-LUAD n = 510`, `CPTAC-LUAD n = 110`, `MSK-MET 5 organs distinct n = 14354`). Zero model fitting on retrieved data; strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 15c92524cdeea301c5250e92504bfcd2e7664045`

## Files opened

- Live public cBioPortal REST API (`https://www.cbioportal.org/api`): `brca_metabric`, `brca_tcga_pan_can_atlas_2018`, `luad_tcga_pan_can_atlas_2018`, `luad_cptac_2020`, `prad_tcga_pan_can_atlas_2018`, `msk_met_2021`
- `results/ext_d51_non_tcga_external_replication.json` (Wave-16 crude `METABRIC` 5-yr OS null motivating subtype stratification)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Part 1 — Real-Cohort Subtype Stratification & Simpson Weight-Shift Test (`CXCL9 : SPP1` 5-yr OS):**
  - **`brca_metabric` (non-TCGA, `n = 1980`):**
    - Crude pooled quartile 5-yr OS gap: `-1.107 pp` (Fisher `OR = 0.93882`, `p = 0.70059`); median split `-1.473 pp`.
    - **Subtype weight-shift diagnostic:** `ER-Negative` fraction in top `CXCL9 - SPP1` quartile is `0.37576` vs `0.15354` in bottom quartile (`ER-Neg vs ER-Pos polarity AUROC = 0.61726`, `p = 1.2487e-14`).
    - **Within `ER_Negative` (`n = 474`):** quartile 5-yr OS gap `15.556 pp` (`OR = 1.95737`, `p = 0.015256`), median split `6.471 pp` (`p = 0.1762`).
    - **Within `ER_Positive` (`n = 1506`):** quartile 5-yr OS gap `0.599 pp` (`OR = 1.04075`, `p = 0.84885`), median split `-0.411 pp` (`p = 0.89037`).
    - **Mantel-Haenszel ER-stratified OR:** quartile split `1.27996`, median split `1.07674`.
    - **PAM50 / Claudin subtypes (`brca_metabric`):**
    - `Basal` (`n = 209`): quartile 5-yr OS gap `23.984 pp` (`p = 0.017137`), median split `13.592 pp` (`p = 0.062793`).
    - `Her2` (`n = 224`): quartile 5-yr OS gap `14.087 pp` (`p = 0.1676`), median split `0.379 pp` (`p = 1.0`).
    - `LumA` (`n = 700`): quartile 5-yr OS gap `2.976 pp` (`p = 0.53672`), median split `3.733 pp` (`p = 0.16615`).
    - `LumB` (`n = 475`): quartile 5-yr OS gap `-3.322 pp` (`p = 0.63612`), median split `-6.208 pp` (`p = 0.13148`).
    - `Normal` (`n = 148`): quartile 5-yr OS gap `-2.703 pp` (`p = 1.0`), median split `-1.37 pp` (`p = 1.0`).
    - `claudin-low` (`n = 218`): quartile 5-yr OS gap `-2.496 pp` (`p = 0.7996`), median split `4.287 pp` (`p = 0.47501`).
  - **`brca_tcga_pan_can_atlas_2018` (`n = 1082`):** crude pooled quartile gap `15.761 pp` (`p = 0.022777`); `BRCA_Basal` quartile gap `20.915` pp (`p = 0.28899`); `BRCA_LumA` `8.721` pp.
- **Part 2 — Combinatorial 2-Gene Co-Mutation Interactions:**
  - **`TCGA_LUAD` (`n = 510`):**
    - `KRAS+KEAP1` (`n = 35`) vs `KRAS`-only (`n = 98`) ferroptosis shield `AUROC = 0.96822` (`p = 2.334e-16`) vs `TBP` `0.53061`; meanwhile `KRAS`-only vs `Triple-WT` ferroptosis shield decoy is near null (`AUROC = 0.45318`, `p = 0.16698`).
    - `KRAS`-only vs `KRAS+STK11` immune coldness (`CD8A/CXCL9`): `AUROC = 0.62415` (`p = 0.02809`).
  - **`CPTAC_LUAD_nonTCGA` (`n = 110`):** `KRAS+KEAP1` vs `KRAS`-only ferroptosis shield `AUROC = None` (`n_pos = 2`, `n_neg = 20`); `KRAS`-only vs `KRAS+STK11` immune `AUROC = 0.84583`.
  - **`MSK_MET` 2-gene combinatorial enrichment (distinct organ cohorts):**
    - NSCLC (`n = 4710`): `KRAS+STK11` `OR = 3.42315` (`p = 5.9689e-47`, `n_both = 364`), `KRAS+KEAP1` `OR = 1.87708` (`p = 8.9111e-13`), `STK11+KEAP1` `OR = 12.54298` (`p = 1.6306e-149`, `n_both = 347`).
    - Prostate (`n = 2172`): `TP53+RB1` `OR = 3.01702` (`p = 5.9256e-05`, `n_both = 30`), `TP53+PTEN` `OR = 1.43945` (`p = 0.032425`, `n_both = 59`).
    - `ARID1A+PIK3CA` co-mutation enrichment: Endometrial (`n = 1315`) `OR = 2.40913` (`p = 1.4873e-14`), CRC (`n = 3548`) `OR = 2.77163` (`p = 3.2598e-17`), Breast (`n = 2609`) `OR = 1.14532` (`p = 0.4298`).
  - **`TCGA_PRAD` `TP53+(PTEN/RB1)` -> `EZH2`:** `n_pos = 1`, `AUROC = None` (`p = None`).
- **Reproducibility:** Complete standalone Python script (`run_d55_simpson_subtype_unmasking_and_2gene_pairs.py`, `sha256 = a0b2a0bdaa99c3940a954acc340935c0f035a58c4731123ee1c2373f268c1778`) embedded verbatim in JSON.

## Opposite findings

- **Observational OS stratification remains unadjusted for stage, age, and era:** Even after ER/PAM50 stratification removes primary subtype mixing, 5-year OS gaps are descriptive cohort observations and cannot isolate treatment or causal effects.
- **Single-gene `KRAS` mutation alone does NOT elevate the ferroptosis shield:** `KRAS`-only vs `Triple-WT` ferroptosis shield AUROC in `TCGA-LUAD` is `0.45318` (`p = 0.16698`), confirming that `KEAP1/NFE2L2` co-mutation — not `KRAS` alone — drives the ferroptosis shield, while `STK11` co-mutation drives the orthogonal immune-cold axis.
- **Small double-mutant sample counts in `CPTAC-LUAD` (`n_pos = 2`) and primary `TCGA-PRAD` (`n_pos = 1`):** Limit single-cohort statistical power for rare 2-gene combinations in smaller primary-tumor studies compared to metastatic `MSK-MET`.

## Exploratory

- All outputs in `results/ext_d55_*` are `not human-checked` pure descriptive retrieval outputs; none are verdicts or clinical statements.

## Corrections after review (2026-12-03)

Re-checked by an independent read-only reviewer and the main session; none of this is a verdict.
- All headline values recompute (METABRIC crude and ER-stratified quartile gaps, Mantel-Haenszel ORs, TCGA-BRCA rows, TCGA-LUAD shield and immune AUROCs, CPTAC-LUAD, MSK-MET odds ratios, 14,354 MSK-MET patients). Script sha256 recomputes.
- The analysis is post-hoc subgroup stratification, not a demonstrated Simpson reversal ('unmasking' is the writer's word): the crude gap is -1.1 pp, ER-negative +15.6 pp (p 0.015), ER-positive +0.6 pp, and no heterogeneity or interaction test between strata was run. The weight shift is real (ER-negative 37.6% of the top polarity quartile vs 15.4% of the bottom).
- About 47 uncorrected p-values. The 12 METABRIC subtype-split tests would need p < 0.004 after Bonferroni; ER-negative (0.015) and Basal (0.017) do not meet it. Patients censored before 60 months are excluded from the 5-year rate; the outcome is all-cause OS.
- Omitted TCGA-BRCA rows: Basal median split 30.159 pp (p 0.0109); LumB quartile 39.496 pp (p 0.0309, 14 vs 6 events); crude median split 3.69 pp (p 0.477). The TCGA Basal quartile gap (p 0.289) does not reach nominal significance.
- The shield score is the mean of NRF2-target genes (SLC7A11, NQO1, GCLC), so a KEAP1/NFE2L2-mutant difference is expected by construction. KRAS-wild-type KEAP1-mutant vs triple-wild-type gives AUROC 0.879 (recomputed), so no KRAS-by-KEAP1 interaction is shown; wording that KEAP1/NFE2L2 co-mutation 'drives' the shield is not supported. 'KRAS+KEAP1' means KRAS plus KEAP1 or NFE2L2, any non-silent call (includes STK11 triple, n = 35). MSK-MET odds ratios are co-occurrence in a panel cohort, not mechanism.
