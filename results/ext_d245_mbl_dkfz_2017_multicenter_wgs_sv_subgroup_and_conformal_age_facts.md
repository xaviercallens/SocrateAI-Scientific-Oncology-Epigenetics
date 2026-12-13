Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-10
Not reviewed by a human (not human-checked).
> **Feedback read:** REV-2026-12-10-04 (04-1..04-2, carrying REV-2026-12-10-03: 03-1..03-4) — changed: (03-1) `ICGC -> External` (`n=258->233`) and `WGS -> WES` (`n=390->101`) print strictly inductive (`0.7304`) beside explicitly labeled transductive (`0.8004`, `+0.0700`) in Paragraph 1 and tables; (03-2) strictly non-circular targets only (`SUBGROUP`, `GUESSED_PLOIDY >= 3`, `AGE`; `TMB_NONSYNONYMOUS` and `MUTATION_COUNT` excluded); (03-3) Sentence 1 opens with `recovers` citing Northcott et al. (2017); (04-2) zero touch/read of `bll_target_gdc`, `coadread_dfci_2016`, `ccrcc_sjuh_2023`, `msk_met_2021`, GeoMx, EPIC methylation, or CCLE 48 drugs; not changed: zero new Lean module (`65` on `origin/main`), zero `OrgaSim-Topo` geometry, zero clinical or therapeutic claims.

In `mbl_dkfz_2017`, Clin+Mut recovers Northcott (2017) subgroups over clinical baseline (0.7857 vs 0.6706, +0.1151, p=0.0008, Curated_21 random share 5.8%). On WGS-to-WES, transductive scaling lifts inductive AUROC (0.8004 vs 0.7304, +0.0700, p=0.0002), while matched AGE width ratio worsens (0.701 to 1.414).

# Loop D245 Facts -- Exploratory Multi-Center Medulloblastoma WGS/WES & SV Subgroup Recovery (`mbl_dkfz_2017`), Inductive vs Transductive Shift (`03-1`), Random 21-Gene Panels (`10-4`), and Conformal `AGE` (`24-4`, `ext/D245`)

## Rule commit seen: `b7dff773349def935a86c094d9ebf3a8ab08e233`
- Parent commit on `origin/main` (`b7dff77`, `65` Lean modules; zero new Lean modules added). Unmerged feedback rounds `REV-2026-12-10-04` and `REV-2026-12-10-03` were read from `origin/feedback/REV-*` and are cited in prose only, never listed under `Files opened`.

## Files opened
- `INSTRUCTIONS.md`
- `program/WRITER-INSTRUCTIONS.md`
- `protocol/AMENDMENTS.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`

## Search record

### 1. Live Cohort Provenance, SV Sparsity & Strict Non-Circularity (`15-3`, `03-2`, `04-2`)
- **Zero Prior Mentions & Strict Isolation (`04-2`):** `mbl_dkfz_2017` (Northcott et al., *Nature* 2017, PMID `28726821`) has `0` prior mentions on `origin/main`. Zero touch or read of `bll_target_gdc`, `coadread_dfci_2016`, `ccrcc_sjuh_2023`, `msk_met_2021`, GeoMx, EPIC methylation, or CCLE 48 drugs (`ccle_drug_overlap_count=0`). Exploratory research only (`0` clinical, diagnostic, prognostic, or therapeutic claims).
- **Live cBioPortal API Pagination (`User-Agent: Python-urllib/3.11`, `truncated_false_verified = 1`):**
  - `mbl_dkfz_2017`: `allSampleCount=491` (`491` unique patients, 1:1); `mbl_dkfz_2017_sequenced=491` samples (`2123` mutation rows across `490` unique genes; `438/491` carry `>=1` mutation).
  - `clinicalDataType=PATIENT` (`pageSize=10000`, `pageNumber=0`): `1946` rows (`1` page); `clinicalDataType=SAMPLE` (`pageSize=10000`, `pageNumber=0`): `5231` rows (`1` page).
  - **Transparent SV Sparsity Disclosure:** Although `mbl_dkfz_2017_sv` lists `170` samples, `mbl_dkfz_2017_structural_variants` returns only `19` SV rows (`10` Group 3, `6` SHH, `3` Group 4, `0` WNT) across `17` unique samples (`9` Group 3, `5` SHH, `3` Group 4, `0` WNT; `ICGC_MB165, ICGC_MB250` carry 2 rows each; all confined to `ICGC` `WGS`).
  - **Multi-Center & Cross-Platform Composition:** 4 subgroups (`Group 4=193`, `SHH=131`, `Group 3=131`, `WNT=36`); 4 international centers (`ICGC=258`, `MAGIC=112`, `Broad Institute=84`, `PCGP=37`; External 3 centers combined=`233`); 2 sequencing platforms (`WGS=390`, `WES=101`).
  - **Canonical Biological Mechanisms Observed (`03-3`):** Non-coding `TERT` promoter mutations appear in `50/390` (`12.8%`) of `WGS` tumors vs `0/101` (`0.0%`) of `WES` tumors, and within `SHH`, `TERT+` patients are adult-enriched (`mean AGE = 25.88` yrs) vs `TERT-` pediatric patients (`mean AGE = 7.30` yrs), recovering Northcott et al. (2017).
  - **Strict Non-Circular Targets (`03-2`):** `TMB_NONSYNONYMOUS` and `MUTATION_COUNT` are excluded. All 3 targets are strictly non-circular: `SUBGROUP` (`n=491`), whole-genome `GUESSED_PLOIDY >= 3` vs `2` (`n=374`: `175` polyploid vs `199` diploid), and continuous `AGE` (`n=476`).
  - **PSV Integrity (`24-2`):** `ext_d245_mbl_dkfz_2017_multicenter_wgs_sv_subgroup_and_conformal_age_summary.psv` holds `1534` rows (`934` primary `is_control == false`, `600` control draws `is_control == true`, `0` duplicates, `0` NaN/nulls, `library_warnings_captured=0`).

### 2. Part A (`03-3`, `10-1`, `10-2`, `11-3`): Within-Cohort `50/50` Split-Half Across 3 Non-Circular Targets
- **Explicit Split-Half Selection Rule (`10-2`):** Patients are split `50/50` deterministically (stratified by target/subgroup, `seed=20261210`). Half A selects L2 regularization (`C` for logistic regression, `alpha` for Ridge) via 5-fold CV strictly inside Half A. `Plain_Clinical_Baseline` uses 4 clinical features (`AGE`, `age_miss`, `SEX`, `sex_miss`) with median/mode imputation fitted strictly inside Half A; Half B is evaluated once via `B=10000` paired patient-level bootstrap draws with BH-FDR multiplicity correction per task family (zero residual permutations).

#### Task A1: 4-Class `SUBGROUP` (`n_train=244`, `n_test=247`)
| Arm | Selected `C` | 4-Class Macro-AUROC | Accuracy | Multiclass Brier |
|---|---|---|---|---|
| `Plain_Clinical_Baseline` | `3.0` | `0.6706` | `0.4372` | `0.6604` |
| `Mutations_Only` | `0.03` | `0.7702` | `0.5344` | `0.5994` |
| `Clinical_Plus_Mutations` | `0.1` | `0.7857` | `0.5547` | `0.6063` |
| `Clinical_Plus_Mutations_Plus_SV` | `0.1` | `0.7939` | `0.5587` | `0.5976` |

| Paired Bootstrap Contrast (`B=10,000`, `q_bh4` family=4) | `Delta` Macro-AUROC (`95% CI`, `p_boot`, `q_bh4`) | `Delta` Accuracy (`p_boot`) | `Delta` Brier (`p_boot`) |
|---|---|---|---|
| `Mutations_vs_PlainClinical` | `+0.0996` (`[+0.0381, +0.1601]`, `p=0.0018`, `q=0.0036`) | `+0.0972` (`p=0.0076`) | `-0.0610` (`p=0.0326`) |
| `ClinPlusMut_vs_PlainClinical` | `+0.1151` (`[+0.0562, +0.1736]`, `p=0.0008`, `q=0.0032`) | `+0.1174` (`p=0.0014`) | `-0.0540` (`p=0.1164`) |
| `ClinPlusMut_vs_MutationsOnly` | `+0.0155` (`[+0.0042, +0.0271]`, `p=0.0068`, `q=0.0091`) | `+0.0202` (`p=0.2404`) | `+0.0070` (`p=0.5213`) |
| `ClinPlusMutPlusSV_vs_ClinPlusMut` | `+0.0082` (`[+0.0010, +0.0166]`, `p=0.0196`, `q=0.0196`) | `+0.0040` (`p=0.8347`) | `-0.0088` (`p=0.1270`) |

#### Task A2: Genome-Wide Polyploidy (`GUESSED_PLOIDY >= 3` vs `2`, `n_train=186`, `n_test=188`)
| Arm | Selected `C` | Binary AUROC | Accuracy | Brier |
|---|---|---|---|---|
| `Plain_Subgroup_Clinical_Baseline` | `0.01` | `0.5938` | `0.5691` | `0.4852` |
| `Mutations_Only` | `0.01` | `0.5183` | `0.5266` | `0.5284` |
| `Subgroup_Clinical_Plus_Mutations` | `10.0` | `0.5489` | `0.5372` | `0.7540` |

| Paired Bootstrap Contrast (`B=10,000`, `q_bh2` family=2) | `Delta` AUROC (`95% CI`, `p_boot`, `q_bh2`) | `Delta` Brier (`p_boot`) |
|---|---|---|
| `Mutations_vs_PlainSubgroupClin` | `-0.0755` (`[-0.1776, +0.0327]`, `p=0.1594`, `q=0.3188`) | `+0.0431` (`p=0.0160`) |
| `SubgroupClinPlusMut_vs_PlainSubgroupClin` | `-0.0448` (`[-0.1421, +0.0531]`, `p=0.3762`, `q=0.3762`) | `+0.2688` (`p=0.0002`) |

#### Task A3: Continuous `AGE` (`n_train=236`, `n_test=240`)
| Arm | Selected `alpha` | Test `R^2` | Spearman `rho` | MAE (yrs) |
|---|---|---|---|---|
| `Plain_Subgroup_Sex_Baseline` | `30.0` | `+0.0976` | `+0.1962` | `5.6048` |
| `Mutations_Only` | `300.0` | `+0.3669` | `+0.3341` | `4.7850` |
| `Subgroup_Sex_Plus_Mutations` | `300.0` | `+0.3838` | `+0.3849` | `4.7146` |

| Paired Bootstrap Contrast (`B=10,000`, `q_bh2` family=2) | `Delta R^2` (`95% CI`, `p_boot`, `q_bh2`) | `Delta` MAE (`p_boot`, `q_bh2`) |
|---|---|---|
| `Mutations_vs_PlainSubgroupSex` | `+0.2693` (`[+0.1046, +0.4271]`, `p=0.0014`, `q=0.0014`) | `-0.8198` (`p=0.0018`, `q=0.0018`) |
| `SubgroupSexPlusMut_vs_PlainSubgroupSex` | `+0.2862` (`[+0.1309, +0.4414]`, `p=0.0004`, `q=0.0008`) | `-0.8902` (`p=0.0004`, `q=0.0008`) |

### 3. Part B (`03-1`, `10-1`, `11-3`): Cross-Center (`ICGC -> External 3 Centers`) & Cross-Platform (`WGS -> WES`) Subgroup Transfer
- **Inductive vs Transductive Definition (`03-1`):** `C` is selected strictly inside the source cohort (`ICGC` or `WGS`). **Strictly inductive** arms standardize target features using source mean/SD only; **transductive** arms standardize target features using target-cohort mean/SD before prediction (explicitly labeled transductive). BH-FDR `q_bh5` covers all 5 contrasts per transfer scope.

| Transfer Scope | Arm | Scaling Mode (`03-1`) | 4-Class Macro-AUROC | Accuracy | Multiclass Brier |
|---|---|---|---|---|---|
| `ICGC_to_External3Centers_Subgroup` | `Plain_Clinical_Baseline_Inductive` | `inductive` | `0.6289` | `0.4635` | `0.6694` |
| `ICGC_to_External3Centers_Subgroup` | `Plain_Clinical_Baseline_Transductive` | `transductive` | `0.6364` | `0.4335` | `0.6883` |
| `ICGC_to_External3Centers_Subgroup` | `Mutations_Only_Inductive` | `inductive` | `0.7907` | `0.5923` | `0.6462` |
| `ICGC_to_External3Centers_Subgroup` | `Mutations_Only_Transductive` | `transductive` | `0.7949` | `0.5837` | `0.6365` |
| `ICGC_to_External3Centers_Subgroup` | `Clinical_Plus_Mutations_Inductive` | `inductive` | `0.8235` | `0.6266` | `0.5469` |
| `ICGC_to_External3Centers_Subgroup` | `Clinical_Plus_Mutations_Transductive` | `transductive` | `0.8226` | `0.6223` | `0.5556` |
| `WGS_to_WES_Subgroup` | `Plain_Clinical_Baseline_Inductive` | `inductive` | `0.5897` | `0.3564` | `0.7122` |
| `WGS_to_WES_Subgroup` | `Plain_Clinical_Baseline_Transductive` | `transductive` | `0.5850` | `0.3267` | `0.7674` |
| `WGS_to_WES_Subgroup` | `Mutations_Only_Inductive` | `inductive` | `0.7138` | `0.4257` | `0.7077` |
| `WGS_to_WES_Subgroup` | `Mutations_Only_Transductive` | `transductive` | `0.7768` | `0.4653` | `0.6298` |
| `WGS_to_WES_Subgroup` | `Clinical_Plus_Mutations_Inductive` | `inductive` | `0.7304` | `0.4356` | `0.6918` |
| `WGS_to_WES_Subgroup` | `Clinical_Plus_Mutations_Transductive` | `transductive` | `0.8004` | `0.4851` | `0.6154` |

| Transfer Scope | Paired Bootstrap Contrast (`B=10,000`, `q_bh5` family=5) | `Delta` Macro-AUROC (`95% CI`, `p_boot`, `q_bh5`) | `Delta` Brier (`p_boot`, `q_bh5`) |
|---|---|---|---|
| `ICGC_to_External3Centers_Subgroup` | `PlainClin_Transductive_vs_Inductive` | `+0.0075` (`[-0.0041, +0.0187]`, `p=0.1894`, `q=0.3156`) | `+0.0189` (`p=0.0050`, `q=0.0107`) |
| `ICGC_to_External3Centers_Subgroup` | `Mutations_Transductive_vs_Inductive` | `+0.0042` (`[-0.0093, +0.0168]`, `p=0.5085`, `q=0.6357`) | `-0.0097` (`p=0.4878`, `q=0.5467`) |
| `ICGC_to_External3Centers_Subgroup` | `ClinPlusMut_Transductive_vs_Inductive` | `-0.0010` (`[-0.0164, +0.0120]`, `p=0.9259`, `q=0.9259`) | `+0.0086` (`p=0.5467`, `q=0.5467`) |
| `ICGC_to_External3Centers_Subgroup` | `ClinPlusMut_Inductive_vs_PlainClin_Inductive` | `+0.1946` (`[+0.1414, +0.2490]`, `p=0.0002`, `q=0.0005`) | `-0.1224` (`p=0.0064`, `q=0.0107`) |
| `ICGC_to_External3Centers_Subgroup` | `ClinPlusMut_Transductive_vs_PlainClin_Transductive` | `+0.1862` (`[+0.1301, +0.2416]`, `p=0.0002`, `q=0.0005`) | `-0.1328` (`p=0.0022`, `q=0.0107`) |
| `WGS_to_WES_Subgroup` | `PlainClin_Transductive_vs_Inductive` | `-0.0047` (`[-0.0331, +0.0248]`, `p=0.7447`, `q=0.7447`) | `+0.0552` (`p=0.0004`, `q=0.0007`) |
| `WGS_to_WES_Subgroup` | `Mutations_Transductive_vs_Inductive` | `+0.0630` (`[+0.0371, +0.0916]`, `p=0.0002`, `q=0.0003`) | `-0.0779` (`p=0.0002`, `q=0.0007`) |
| `WGS_to_WES_Subgroup` | `ClinPlusMut_Transductive_vs_Inductive` | `+0.0700` (`[+0.0426, +0.1007]`, `p=0.0002`, `q=0.0003`) | `-0.0764` (`p=0.0004`, `q=0.0007`) |
| `WGS_to_WES_Subgroup` | `ClinPlusMut_Inductive_vs_PlainClin_Inductive` | `+0.1407` (`[+0.0464, +0.2359]`, `p=0.0038`, `q=0.0047`) | `-0.0204` (`p=0.6561`, `q=0.6561`) |
| `WGS_to_WES_Subgroup` | `ClinPlusMut_Transductive_vs_PlainClin_Transductive` | `+0.2154` (`[+0.1206, +0.3067]`, `p=0.0002`, `q=0.0003`) | `-0.1520` (`p=0.0010`, `q=0.0012`) |

- **Empirical Counterfactual Decomposition of the `WGS -> WES` Transductive Lift (`03-1`):** Holding the source-fitted `WGS` classifier fixed, isolating target centering (`center_only`: `(X_te - mu_te) / sd_tr`), target SD rescaling (`scale_only`: `(X_te - mu_tr) / sd_te`), `TERT`-only centering (`tert_centered_only`), and full transductive except `TERT` (`transductive_except_tert`) shows that virtually the entire `+0.0700` (`Clin+Mut`) / `+0.0630` (`Mut`) lift comes from target SD rescaling (`1 / sd_te`) across shared mutated genes rather than centering `0%` `TERT` promoter coverage:

| Base Arm (`WGS -> WES`) | Counterfactual Mode | 4-Class Macro-AUROC | `Delta` AUROC vs Inductive | Accuracy | Multiclass Brier |
|---|---|---|---|---|---|
| `Clinical_Plus_Mutations` | `center_only` | `0.7276` | `-0.0029` | `0.4455` | `0.6948` |
| `Clinical_Plus_Mutations` | `scale_only` | `0.7997` | `+0.0692` | `0.4851` | `0.6035` |
| `Clinical_Plus_Mutations` | `tert_centered_only` | `0.7305` | `+0.0001` | `0.4554` | `0.6918` |
| `Clinical_Plus_Mutations` | `transductive_except_tert` | `0.8003` | `+0.0699` | `0.4752` | `0.6144` |
| `Mutations_Only` | `center_only` | `0.7125` | `-0.0014` | `0.4158` | `0.7082` |
| `Mutations_Only` | `scale_only` | `0.7792` | `+0.0654` | `0.4653` | `0.6280` |
| `Mutations_Only` | `tert_centered_only` | `0.7148` | `+0.0010` | `0.4257` | `0.7078` |
| `Mutations_Only` | `transductive_except_tert` | `0.7764` | `+0.0626` | `0.4653` | `0.6286` |

### 4. Part C (`10-4`, `#335`, `11-4`): Curated `21`-Gene Northcott-2017 Driver Panel vs `B = 200` Frequency-Matched Random Panels (`is_control = true`)
- **Curated Panel (`k=21` present in `mbl_dkfz_2017_mutations`):** `CTNNB1, DDX3X, SMARCA4, PTCH1, SMO, SUFU, TP53, GLI2, KMT2D, KMT2C, CREBBP, KDM6A, ZMYM3, KBTBD4, TBR1, BCOR, LDB1, PIK3CA, APC, TERT, GSE1` (8 CNA/SV/non-SNV drivers absent from this MAF: `MYCN, PRDM6, GFI1, GFI1B, MYC, OTX2, DDX31, ELP1`).
- **Stratified Frequency Matching & Honest Residual Gap Disclosure:** `B=200` random 21-gene panels drawn without replacement from `469` non-curated mutated genes across 5 rank-ordered training-frequency quintiles (`min_stratum_donor_ratio=5.53`). Because the 7 most-mutated genes in `mbl_dkfz_2017` are all canonical Northcott-2017 drivers, `curated_match_freq` (`0.0420`) exceeds `random_match_freq` (`0.0132`). Each random panel tunes its own `C` strictly inside the training set via 5-fold CV. Empirical floor `1/201 = 0.004975`; BH-FDR `q_bh` across 3 tasks.

| Subgroup Task | `n_tr / n_te` | `Curated_21` AUROC | `B=200` Random Mean (`SD`) | Rank `/201` | `p_emp` (`q_bh`) | `random_share_pct` (`#335` / beats `%`) |
|---|---|---|---|---|---|---|
| `Subgroup_SplitHalf_50_50` | `244/247` | `0.8327` | `0.5193` (`0.0202`) | `1/201` | `0.004975` (`0.004975`) | `5.8%` (`<35%`, beats `0.0%`) |
| `Subgroup_ICGC_to_External_Inductive` | `258/233` | `0.8239` | `0.5175` (`0.0149`) | `1/201` | `0.004975` (`0.004975`) | `5.4%` (`<35%`, beats `0.0%`) |
| `Subgroup_WGS_to_WES_Inductive` | `390/101` | `0.8228` | `0.5060` (`0.0206`) | `1/201` | `0.004975` (`0.004975`) | `1.9%` (`<35%`, beats `0.0%`) |

### 5. Part D (`24-4`): Exact Matched-Coverage Split-Conformal on Continuous `AGE` (`cov = 0.900`, 18-Point `ALPHA_GRID`)
- Proper-Train/Calibration 70/30 stratified split strictly inside each source cohort (`50/50`: `pt=165, cal=71, test=240`; `ICGC->Ext`: `pt=173, cal=74, test=229`; `WGS->WES`: `pt=263, cal=114, test=99`). Every curve satisfies strict pairwise non-increasing monotonicity (`grid_monotone_ok = 1`) and strictly brackets `cov = 0.900` (`bracket_ok = 1`, zero extrapolation). Ratio is exact `matched_width(arm at 0.900) / matched_width(C0 at 0.900)`.

| Scope | Arm | Test `R^2` | `nom_010` (`cov`, `w`, `wink`) | `cov=0.900` (`matched_w`, `matched_wink`, `W/C0`) | Sweep Cov `[min, max]` | `br` / `mono` |
|---|---|---|---|---|---|---|
| `Age_WithinCohort_50_50` | `C0_NoModel_Marginal` | `-0.0511` | `0.9125`, `28.00`, `45.83` | `25.0000`, `43.1042`, `1.000` | `[0.592, 0.992]` | `1` / `1` |
| `Age_WithinCohort_50_50` | `Plain_Subgroup_Sex_Baseline` | `+0.0788` | `0.8792`, `21.80`, `38.91` | `23.2787`, `40.4909`, `0.931` | `[0.588, 0.992]` | `1` / `1` |
| `Age_WithinCohort_50_50` | `Mutations_Only_Inductive` | `+0.3579` | `0.9208`, `22.48`, `33.27` | `18.2535`, `28.0236`, `0.730` | `[0.558, 0.996]` | `1` / `1` |
| `Age_WithinCohort_50_50` | `Subgroup_Sex_Plus_Mutations_Inductive` | `+0.3808` | `0.9208`, `22.25`, `32.80` | `17.5259`, `26.9888`, `0.701` | `[0.517, 0.996]` | `1` / `1` |
| `Age_ICGC_to_External` | `C0_NoModel_Marginal` | `-0.0040` | `0.9738`, `36.00`, `42.69` | `13.8800`, `20.1166`, `1.000` | `[0.734, 1.000]` | `1` / `1` |
| `Age_ICGC_to_External` | `Plain_Subgroup_Sex_Baseline` | `-0.3046` | `0.8777`, `25.51`, `35.72` | `28.2369`, `38.5428`, `2.034` | `[0.638, 0.996]` | `1` / `1` |
| `Age_ICGC_to_External` | `Mutations_Only_Inductive` | `+0.1951` | `0.9520`, `21.77`, `28.38` | `16.8448`, `22.5684`, `1.214` | `[0.559, 0.996]` | `1` / `1` |
| `Age_ICGC_to_External` | `Subgroup_Sex_Plus_Mutations_Inductive` | `+0.2106` | `0.9432`, `21.39`, `28.08` | `16.3872`, `21.9763`, `1.181` | `[0.585, 0.996]` | `1` / `1` |
| `Age_ICGC_to_External` | `Mutations_Only_Transductive` | `-0.0136` | `0.9127`, `21.77`, `29.10` | `21.1734`, `28.7009`, `1.525` | `[0.454, 1.000]` | `1` / `1` |
| `Age_ICGC_to_External` | `Subgroup_Sex_Plus_Mutations_Transductive` | `-0.0004` | `0.8996`, `21.39`, `28.67` | `21.3967`, `28.7301`, `1.542` | `[0.437, 0.996]` | `1` / `1` |
| `Age_WGS_to_WES` | `C0_NoModel_Marginal` | `-0.0455` | `1.0000`, `34.00`, `34.00` | `13.3314`, `14.0844`, `1.000` | `[0.556, 1.000]` | `1` / `1` |
| `Age_WGS_to_WES` | `Plain_Subgroup_Sex_Baseline` | `-1.0954` | `0.9394`, `26.25`, `27.30` | `24.1268`, `26.0356`, `1.810` | `[0.586, 1.000]` | `1` / `1` |
| `Age_WGS_to_WES` | `Mutations_Only_Inductive` | `-0.8991` | `0.9697`, `25.08`, `27.25` | `18.3420`, `21.9283`, `1.376` | `[0.455, 1.000]` | `1` / `1` |
| `Age_WGS_to_WES` | `Subgroup_Sex_Plus_Mutations_Inductive` | `-0.8138` | `0.9798`, `24.80`, `26.31` | `18.8467`, `21.6542`, `1.414` | `[0.404, 1.000]` | `1` / `1` |
| `Age_WGS_to_WES` | `Mutations_Only_Transductive` | `-0.7757` | `0.9899`, `25.08`, `25.43` | `17.2010`, `19.0772`, `1.290` | `[0.394, 1.000]` | `1` / `1` |
| `Age_WGS_to_WES` | `Subgroup_Sex_Plus_Mutations_Transductive` | `-0.7725` | `0.9899`, `24.80`, `25.03` | `17.1533`, `19.1352`, `1.287` | `[0.364, 1.000]` | `1` / `1` |

## Opposite findings

1. **Structural Variant Addition Yields Only a Marginal, ICGC-Restricted AUROC Lift Without Accuracy or Brier Gain:** On `50/50` split-half `SUBGROUP`, `Clinical + Mutations + SV - Clinical + Mutations` yields a small macro-AUROC bump (`+0.0082`, `95% CI [+0.0010, +0.0166]`, `p_boot = 0.0196`, `q_bh4 = 0.0196`) that fails to improve accuracy (`+0.0040`, `p_boot = 0.8347`) or Brier error (`-0.0088`, `p_boot = 0.1270`); because all `19` SV rows (`17/491` samples) occur solely inside `ICGC` `WGS`, SV features provide zero signal across external centers or `WES`.
2. **Somatic Point Mutations Fail to Improve Genome-Wide Polyploidy Prediction Over Plain Baseline:** On `GUESSED_PLOIDY >= 3` vs `2` (`n=374`), `Mutations_Only` scores near chance (`0.5183`), and adding `490` mutations to `Plain_Subgroup_Clinical_Baseline` (`0.5938`) degrades AUROC (`-0.0448`, `p_boot = 0.3762`) and inflates Brier error (`+0.2688`, `p_boot = 0.0002`).
3. **Transductive Lift on `WGS -> WES` Comes from Target SD Rescaling Across Shared Genes, Not `TERT` Centering, and Ties or Hurts Elsewhere (`03-1`):** Counterfactual ablation on `WGS -> WES` `Clinical_Plus_Mutations` (inductive `0.7304`, full transductive `0.8004`, `+0.0700`, `p_boot = 0.0002`) shows `center_only` (`0.7276`, `-0.0029`) and `tert_centered_only` (`0.7305`, `+0.0001`) fail to lift AUROC, whereas `scale_only` (`0.7997`, `+0.0692`) and `transductive_except_tert` (`0.8003`, `+0.0699`) reproduce the lift (`Mutations_Only`: `center_only = 0.7125`, `tert_centered_only = 0.7148`, `scale_only = 0.7792`, `transductive_except_tert = 0.7764`). Meanwhile, on `ICGC -> External` `SUBGROUP`, transductive scaling ties inductive (`-0.0010`, `p_boot = 0.9259`), and on `ICGC -> External` `AGE`, transductive scaling degrades `R^2` (`+0.2106` inductive -> `-0.0004` transductive).
4. **Conformal `AGE` Gain Collapses Under Multi-Center & Cross-Platform Shift (`24-4`):** While `Subgroup + Sex + Mutations` shrinks `matched_width` at `cov = 0.900` within-cohort (`W/C0 = 0.701`, driven by adult `TERT+` SHH tumors), under BOTH `ICGC -> External` (`W/C0 = 1.181`) and `WGS -> WES` (`W/C0 = 1.414`, `R^2 = -0.8138`) EVERY regression model is wider at `cov = 0.900` than `C0_NoModel_Marginal` because source-trained adult-SHH age predictions misalign with younger external/WES cohorts (`WES` mean `7.06` yrs, `SD 4.39` vs `WGS` mean `10.76` yrs, `SD 9.18`).
5. **Residual Frequency Gap in Random 21-Gene Panels:** Although `Curated_21` strongly outperforms frequency-matched random 21-gene panels (`random_share_pct = 5.8%` split-half, `5.4%` `ICGC->Ext`, `1.9%` `WGS->WES`), canonical drivers dominate the top mutation-rate tail of this `490`-gene MAF (`curated_match_freq = 0.0420` vs `random_match_freq = 0.0132`), so the separation reflects both driver specificity and higher mutation prevalence.

## Exploratory

All outputs in `ext_d245_mbl_dkfz_2017_multicenter_wgs_sv_subgroup_and_conformal_age_results.json`, `ext_d245_mbl_dkfz_2017_multicenter_wgs_sv_subgroup_and_conformal_age_summary.psv`, and `ext_d245_mbl_dkfz_2017_multicenter_wgs_sv_subgroup_and_conformal_age_facts.md` (under `results/`) are `not human-checked` exploratory research artifacts on `mbl_dkfz_2017` (`cpu_only`, runtime `170.31s`). Multiplicity corrections (`BH-FDR`) are applied within each explicit test family (`q_bh4`/`q_bh2` in Part A, `q_bh5` per scope in Part B, `q_bh` across 3 tasks in Part C, `q_bh` per scope in Part D), and uncorrected `p_boot`/`p_emp` values are reported beside them. Zero clinical, diagnostic, prognostic, or therapeutic claims; zero NHANES; `0/48` CCLE drugs; zero GeoMx, EPIC methylation, `OrgaSim-Topo` geometry, or `04-2` excluded cohorts; zero new Lean modules (`65` on `origin/main`). Verifier receipts: live `VERIFIER: PASS (live_mbl_dkfz_2017; n=491; sv_rows=19; age_n=476; psv=1534; prim_checked=934; ctrl_series=3; max_diff=2.22e-16)`; offline `VERIFIER: PASS (offline_verified; n=491; sv_rows=19; age_n=476; psv=1534; prim_checked=934; ctrl_series=3; max_diff=2.22e-16)`.

## Corrections after review

*Review round REV-2026-12-10-06, 2026-12-10, by a language model (Claude) in the main session. Not human-checked.*

- **Checked at source (live cBioPortal, 2026-12-10), all correct:**
  - `allSampleCount = 491`;
  - subgroups: Group 4 193, SHH 131, Group 3 131, WNT 36;
  - centres: ICGC 258, MAGIC 112, Broad 84, PCGP 37; WGS 390, WES 101;
  - `GUESSED_PLOIDY`: `2 = 199` and `>= 3 = 175` (120 + 24 + 16 + 14 + 1); `AGE` present for `476`.
- **Recomputed from the PSV draws, all correct:** null means `0.5193`, `0.5175` and `0.5060`; shares `5.8 %`, `5.4 %` and `1.9 %`.
- **Correction: below-chance baselines in the transfer tasks.** On the transfer tasks the clinical baseline scores below chance (`0.4635` ICGC to external, `0.3564` WGS to WES). Gains "over clinical" there should be read against `0.5`.
- **Honest reading:**
  - the curated 21-gene panel beats frequency-matched random panels clearly (`1/201` in all three settings). The writer notes that canonical drivers fill the top of the mutation-rate tail, so the match is imperfect;
  - the WGS-to-WES transductive lift (`+0.070`) comes from target SD rescaling. It is a platform-coverage effect (`TERT` promoter `0/101` on WES), not biology.
- **Not re-run:** the model fits, the bootstrap and the conformal part.
