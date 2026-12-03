# Loop D44 Facts — Live Real-Human TCGA Descriptive Analysis of Three Breakthrough Axes (`ext/D44`)

> **Status:** `not human-checked` — pure descriptive retrieval across `8` real human TCGA cohorts (`CXCL9:SPP1` `n = 3297`, `BRCA1/2-POLQ` `n = 1875`, `IDH1/2-LGG` `n = 530`) with zero model fitting on retrieved data. Research-only observational genomics; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 7ab9bd2f8a2b5637c47db963a4019a12fd0219a0`

## Files opened

- Live public cBioPortal REST API (`https://www.cbioportal.org/api`) studies: `skcm_tcga_pan_can_atlas_2018`, `luad_tcga_pan_can_atlas_2018`, `coadread_tcga_pan_can_atlas_2018`, `brca_tcga_pan_can_atlas_2018`, `prad_tcga_pan_can_atlas_2018`, `paad_tcga_pan_can_atlas_2018`, `ov_tcga_pan_can_atlas_2018`, `lgg_tcga`, `lgg_tcga_pan_can_atlas_2018`
- `results/ext_d42_autoresearch_wave2_breakthroughs.json` (Wave-2 breakthrough screening funnel)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Axis A — `CXCL9 : SPP1` Macrophage Polarity (`log2(CXCL9+1) - log2(SPP1+1)`, `n = 3297` across `6` organs):**
  - `Pancreas` (`n = 177`) exhibits the most negative polarity (`-5.22911`, median `SPP1 = 13.69601`), cleanly separated from `Melanoma` (`n = 443`, polarity `-2.67433`; pairwise `AUROC = 0.71533`, `p = 5.2172e-17`).
  - Unadjusted observational death-event rate (`Q1` lowest vs `Q4` highest polarity): `Melanoma` `0.6636` vs `0.2991` (difference `0.3645`, Fisher `p = 1.4848e-07`); same direction in `Lung` (`0.4524` vs `0.3254`), `Colon` (`0.2585` vs `0.1633`), `Breast` (`0.1734` vs `0.1218`), and `Prostate` (`0.0242` vs `0.0161`).
- **Axis B — `POLQ` Microhomology Repair in `BRCA1/2`-Mutated Tumors (`n = 1875` across `3` organs):**
  - `Prostate` (`n = 493`, `BRCA1/2` mut `n = 9`): `POLQ` median `5.04847` vs WT `3.95244` (`delta = 1.09603`, `AUROC = 0.79913`, `p = 0.0020992` vs `TBP` control `AUROC = 0.40634`).
  - `Breast` (`n = 1082`, `BRCA1/2` mut `n = 54`): `POLQ` median `7.63713` vs WT `7.00863` (`delta = 0.6285`, `AUROC = 0.62226`, `p = 0.0024294` vs `TBP` control `AUROC = 0.46972`).
- **Axis C — `IDH1/2` Mutation vs Methylation in `TCGA-LGG` Glioma (`n = 530`, `IDH1/2` mut `n = 232` vs non-called `n = 298`):**
  - `RASSF1` mean β `0.63053` vs `0.55458` (`delta = 0.07595`, `AUROC = 0.62797`, `p = 4.1861e-07`); `MGMT` mean β `0.42772` vs `0.35173` (`delta = 0.076`, `AUROC = 0.59019`, `p = 0.00036218`); observational OS event rate `0.1853` vs `0.3051`.
- **Reproducibility:** Complete standalone Python script (`run_d44_real_tcga_breakthroughs.py`, `sha256 = a78fa5af6af5040cbc76d389e0d611a8bbdb3dff870b52088e97bafbe60dfa23`) is embedded verbatim in `results/ext_d44_real_tcga_breakthroughs.json`.

## Opposite findings

- **`Ovarian` (`TCGA-OV`, `n = 300`, somatic `BRCA1/2` mut `n = 16`) shows NO somatic `POLQ` separation:** `POLQ` median is already elevated in somatic-WT tumors (`7.52755` vs mut `7.3259`, `AUROC = 0.4342`, `p = 0.37661`), consistent with high prevalence of germline `BRCA1/2` mutations and `BRCA1` promoter-methylation HRD among somatic-WT high-grade serous ovarian cancers.
- **`Pancreas` (`PAAD`, `n = 177`) shows no Q4 vs Q1 polarity event-rate benefit:** `Q1 = 0.5111` vs `Q4 = 0.5778` (`p = 0.67233`); `SPP1` is constitutively extreme (`13.69601`) across the cohort.
- **`TCGA-LGG` mutation-call completeness caveat & `SFRP1` null:** In Firehose `lgg_tcga`, only sequenced samples carry `IDH1/2` calls (non-called includes unsequenced tumors, attenuating apparent effect size), and `SFRP1` showed no `IDH1/2` elevation (`delta = -0.03544`, `p = 0.79485`).
- **Small `BRCA1/2` somatic count in `Prostate` (`n = 9`):** Although `POLQ` `AUROC = 0.79913` (`p = 0.0020992`), `n = 9` mutated tumors requires external replication in larger HRD prostate cohorts.
- **Unadjusted descriptive OS event rates only:** Raw event-rate comparisons do not adjust for follow-up censoring, stage, age, or treatment and are not prognostic or clinical claims.

## Exploratory

- All outputs in `results/ext_d44_*` are `not human-checked` pure descriptive retrieval outputs; none are verdicts or clinical statements.
