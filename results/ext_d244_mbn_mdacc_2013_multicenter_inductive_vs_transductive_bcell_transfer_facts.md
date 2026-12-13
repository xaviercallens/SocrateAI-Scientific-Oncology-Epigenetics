Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-10
Not reviewed by a human (not human-checked).
> **Feedback read:** REV-2026-12-10-04 (04-1..04-2, carrying REV-2026-12-10-03: 03-1..03-4) — changed: (03-1) cross-institute `UNMC` (`n=341`) -> `External 5 Institutes` (`n=200`) prints strictly inductive (`0.9472`) beside explicitly labeled transductive (`0.9270`, `-0.0202`) in Paragraph 1 and tables; (03-2) strictly non-circular histology targets only (`FRACTION_GENOME_ALTERED`, `TMB_NONSYNONYMOUS`, `MUTATION_COUNT` excluded); (03-3) Sentence 1 opens with `recovers` citing mature B-cell hallmark genetics (Love et al. 2012, Reddy et al. 2017, Schmitz et al. 2018); (04-2) zero touch/read of `bll_target_gdc`, `coadread_dfci_2016`, `ccrcc_sjuh_2023`, `msk_met_2021`, GeoMx, EPIC methylation, or CCLE 48 drugs; not changed: zero new Lean module (`65` on `origin/main`), zero `OrgaSim-Topo` geometry, zero clinical or therapeutic claims.

In `mbn_mdacc_2013`, mutation modeling recovers mature B-cell genetics (Reddy 2017), yet fusion ties mutations (0.8958 vs 0.8936, +0.0022, p=0.8297). Across hospitals, transductive scaling hurts inductive mutations (0.9270 vs 0.9472, -0.0202, p=0.0040), while random panels reproduce about half (40.9%) of mutation gain (89.3% log2CNA).

# Loop D244 Facts -- Exploratory Multi-Center Mature B-Cell Lymphoma Transfer (`mbn_mdacc_2013`), Inductive vs Transductive Scaling (`03-1`), Matched 28-Gene Random Panels (`10-4`), and LAC Conformal (`24-4`, `ext/D244`)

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

### 1. Live Cohort Provenance, API Scope & Strict Non-Circularity (`15-3`, `03-2`, `04-2`)
- **Zero Prior Mentions & Strict Isolation (`04-2`):** `mbn_mdacc_2013` has `0` prior mentions on `origin/main`. Zero touch or read of `bll_target_gdc`, `coadread_dfci_2016`, `ccrcc_sjuh_2023`, `msk_met_2021`, GeoMx, EPIC methylation, or CCLE 48 drugs (`ccle_drug_overlap_count=0`). Exploratory research only (`0` clinical, diagnostic, prognostic, or dosing claims).
- **Live cBioPortal API Pagination (`User-Agent: Python-urllib/3.11`, `truncated_false_verified = 1`):**
  - `mbn_mdacc_2013`: `allSampleCount=760` (`760` unique patients, 1:1); `mbn_mdacc_2013_log2CNA=752` samples; `mbn_mdacc_2013_sequenced=755` samples; dual-modal intersection=`752` samples.
  - `clinicalDataType=PATIENT` (`pageSize=10000`, `pageNumber=0`): `1242` rows (`1` page); `clinicalDataType=SAMPLE` (`pageSize=10000`, `pageNumber=0`): `7557` rows (`1` page).
  - Somatic mutations (`mbn_mdacc_2013_mutations`): `10864` rows across `442` unique genes (`749/755` samples carry `>=1` mutation). Of those `442` genes, `349` exist in `mbn_mdacc_2013_log2CNA` with `100%` completeness (`752/752`, zero imputation).
  - **5 Major Dual-Modal Entities (`n=694`):** `Follicular Lymphoma` (`199`), `Mantle Cell Lymphoma` (`196`), `Diffuse Large B-Cell Lymphoma, NOS` (`146`), `Burkitt Lymphoma` (`108`), and `CLL/SLL` (`45`). Minor dual-modal entities (`MZL=24`, `HGBL_NOS=21`, `HGBL_DH=13`) are excluded from the 5-class primary split-half.
  - **Cross-Institute 3 Shared Entities (`DLBCL/FL/MCL`):** Source `UNMC` (`n=341`: `FL=135`, `DLBCL=122`, `MCL=84`; `0` FFPE / `341` fresh/cryopreserved) vs Target `External 5 Institutes` (`n=200`: `MCL=112` from `Calgary=71`, `MtSinai=23`, `PAH=18`; `FL=64` from `MDACC=64`; `DLBCL=24` from `BWH=24`; `129` FFPE / `71` fresh/cryopreserved).
  - **Strict Non-Circular Targets (`03-2`):** `FRACTION_GENOME_ALTERED`, `TMB_NONSYNONYMOUS`, and `MUTATION_COUNT` are explicitly excluded; all targets are histologic diagnosis (`CANCER_TYPE_DETAILED`) plus a non-circular `SPECIMEN_PRESERVATION_TYPE` QC audit.
  - **PSV Integrity (`24-2`):** `ext_d244_mbn_mdacc_2013_multicenter_inductive_vs_transductive_bcell_transfer_summary.psv` holds `1265` rows (`465` primary `is_control == false`, `800` control draws `is_control == true`, `0` duplicates, `0` NaN/nulls, `library_warnings_captured=0`).

### 2. Part A (`03-3`, `10-1`, `10-2`, `11-3`): Within-Cohort `50/50` Split-Half (`n_train=346`, `n_test=348`, 5 Major Entities)
- **Explicit Split-Half Selection Rule (`10-2`):** Patients (`n=694`) are split `50/50` deterministically (stratified by histology, `seed=20261210`). Half A (`n=346`) selects L2 regularization `C` over `[0.01, 0.03, 0.1, 0.3, 1.0, 3.0, 10.0]` via 5-fold stratified CV macro-AUROC strictly inside Half A; Half B (`n=348`) is evaluated once. Primary inference uses `B=10000` paired patient-level bootstrap draws with BH-FDR across the 5 comparisons (`q_bh5`; zero residual permutations).

| Arm | Selected `C` | 5-Class Macro-AUROC | Accuracy | Multiclass Brier |
|---|---|---|---|---|
| `C0_ClassPrior_Baseline` | `0.0` | `0.5000` | `0.2874` | `0.7657` |
| `Log2CNA_Only_Inductive` | `0.03` | `0.7629` | `0.4971` | `0.6413` |
| `Mutations_Only_Inductive` | `0.01` | `0.8936` | `0.7328` | `0.4305` |
| `Fusion_Log2CNA_Plus_Mut_Inductive` | `0.03` | `0.8958` | `0.7126` | `0.4242` |

| Paired Bootstrap Contrast (`B=10,000`, `q_bh5` family=5) | `Delta` Macro-AUROC (`95% CI`, `p_boot`, `q_bh5`) | `Delta` Accuracy (`p_boot`) | `Delta` Brier (`p_boot`) |
|---|---|---|---|
| `Mutations_vs_C0` | `+0.3936` (`[+0.3682, +0.4173]`, `p=0.0002`, `q=0.0002`) | `+0.4454` (`p=0.0002`) | `-0.3352` (`p=0.0002`) |
| `Log2CNA_vs_C0` | `+0.2629` (`[+0.2289, +0.2960]`, `p=0.0002`, `q=0.0002`) | `+0.2098` (`p=0.0002`) | `-0.1244` (`p=0.0002`) |
| `Fusion_vs_Mutations_PlainNull` | `+0.0022` (`[-0.0193, +0.0234]`, `p=0.8297`, `q=0.8297`) | `-0.0201` (`p=0.3858`) | `-0.0063` (`p=0.7141`) |
| `Fusion_vs_Log2CNA` | `+0.1329` (`[+0.1056, +0.1612]`, `p=0.0002`, `q=0.0002`) | `+0.2155` (`p=0.0002`) | `-0.2171` (`p=0.0002`) |
| `Mutations_vs_Log2CNA` | `+0.1306` (`[+0.0924, +0.1697]`, `p=0.0002`, `q=0.0002`) | `+0.2356` (`p=0.0002`) | `-0.2108` (`p=0.0002`) |

### 3. Part B (`03-1`, `10-1`, `11-3`): Cross-Institute Transfer (`UNMC n=341` -> `External 5 Institutes n=200`, 3 Shared Entities)
- **Inductive vs Transductive Definition (`03-1`):** `C` is selected strictly inside `UNMC` via 5-fold CV. **Strictly inductive** arms standardize target features using `UNMC` training mean/SD only; **transductive** arms standardize target features using the target `External 5 Institutes` feature mean/SD before prediction (explicitly labeled transductive). BH-FDR `q_bh6` covers all 6 primary contrasts.

| Arm | Scaling Mode (`03-1`) | Selected `C` | 3-Class Macro-AUROC | Accuracy | Multiclass Brier |
|---|---|---|---|---|---|
| `C0_ClassPrior_Baseline` | `inductive` | `0.0` | `0.5000` | `0.3200` | `0.7303` |
| `Mutations_Only_Inductive` | `inductive` | `0.01` | `0.9472` | `0.7650` | `0.3612` |
| `Mutations_Only_Transductive` | `transductive` | `0.01` | `0.9270` | `0.6400` | `0.4707` |
| `Log2CNA_Only_Inductive` | `inductive` | `0.01` | `0.8487` | `0.6100` | `0.4581` |
| `Log2CNA_Only_Transductive` | `transductive` | `0.01` | `0.8272` | `0.4800` | `0.6111` |
| `Fusion_Log2CNA_Plus_Mut_Inductive` | `inductive` | `0.01` | `0.9535` | `0.8100` | `0.2902` |
| `Fusion_Log2CNA_Plus_Mut_Transductive` | `transductive` | `0.01` | `0.9353` | `0.6500` | `0.4555` |

| Paired Bootstrap Contrast (`B=10,000`, `q_bh6` family=6) | `Delta` Macro-AUROC (`95% CI`, `p_boot`, `q_bh6`) | `Delta` Accuracy (`p_boot`, `q_bh6`) | `Delta` Brier (`p_boot`, `q_bh6`) |
|---|---|---|---|
| `Mutations_Transductive_vs_Inductive` | `-0.0202` (`[-0.0379, -0.0055]`, `p=0.0040`, `q=0.0060`) | `-0.1250` (`p=0.0002`, `q=0.0003`) | `+0.1095` (`p=0.0002`, `q=0.0004`) |
| `Log2CNA_Transductive_vs_Inductive` | `-0.0216` (`[-0.0344, -0.0096]`, `p=0.0002`, `q=0.0012`) | `-0.1300` (`p=0.0002`, `q=0.0003`) | `+0.1530` (`p=0.0002`, `q=0.0004`) |
| `Fusion_Transductive_vs_Inductive` | `-0.0183` (`[-0.0339, -0.0054]`, `p=0.0022`, `q=0.0044`) | `-0.1600` (`p=0.0002`, `q=0.0003`) | `+0.1653` (`p=0.0002`, `q=0.0004`) |
| `Fusion_Inductive_vs_Mutations_Inductive` | `+0.0063` (`[-0.0319, +0.0438]`, `p=0.7431`, `q=0.7431`) | `+0.0450` (`p=0.1068`, `q=0.1281`) | `-0.0710` (`p=0.0010`, `q=0.0015`) |
| `Fusion_Transductive_vs_Mutations_Transductive` | `+0.0083` (`[-0.0358, +0.0517]`, `p=0.7057`, `q=0.7431`) | `+0.0100` (`p=0.8225`, `q=0.8225`) | `-0.0152` (`p=0.5275`, `q=0.5275`) |
| `Mutations_Inductive_vs_Log2CNA_Inductive` | `+0.0985` (`[+0.0371, +0.1607]`, `p=0.0014`, `q=0.0042`) | `+0.1550` (`p=0.0002`, `q=0.0003`) | `-0.0969` (`p=0.0066`, `q=0.0079`) |

### 4. Part C (`10-4`, `#335`, `11-4`): Curated `28`-Gene Hallmark Panel vs `B = 200` Matched Random Panels (`is_control = true`)
- **Curated Panel (`k=28` present in BOTH `mutations` and `log2CNA`):** `BCL2, CREBBP, KMT2D, EZH2, TNFRSF14, CCND1, ATM, TP53, MYC, ID3, TCF3, MYD88, CD79B, CARD11, PIM1, BCL6, PRDM1, NOTCH1, NOTCH2, SF3B1, BIRC3, ARID1A, EP300, GNA13, FOXO1, B2M, SOCS1, RB1` (`MEF2B, CDKN2A` absent from the 442-gene MAF).
- **Stratified Matching:** `B=200` random 28-gene panels drawn without replacement from non-curated donors stratified into 5 equal-size rank quintiles by training alteration frequency (`Mutations`, donor pool `414`, `min_stratum_donor_ratio=3.77`, `curated_mean_freq=0.0834` vs `random_mean_freq=0.0497`) or training SD (`log2CNA`, donor pool `321`, `min_stratum_donor_ratio=7.11`, `curated_mean_sd=0.1958` vs `random_mean_sd=0.1911`). Each random panel selects its own `C` inside the training split via 5-fold CV. Empirical floor `1/201 = 0.004975`; BH-FDR `q_bh` across 4 tasks.
- **Explicit Share Wording (`11-4`):** Within-cohort on `Mutations`, random panels reproduce about half (`40.9%`) of the curated gain over chance (`0.5000`); on `log2CNA`, random panels reproduce `89.3%` of the gain (`#335` flagged `>=50.0%`). Across institutes (`UNMC -> External`), random panels reproduce about half (`35.4%`) on `Mutations` and `95.6%` on `log2CNA` (`#335` flagged `>=50.0%`).

| Task | `n_tr / n_te` | `Curated_28` AUROC | `B=200` Random Mean (`SD`) | Rank `/201` | `p_emp` (`q_bh`) | `random_share_pct` (`#335` / beats `%`) |
|---|---|---|---|---|---|---|
| `Within5Class_Mutations` | `346/348` | `0.8977` | `0.6627` (`0.0345`) | `1/201` | `0.004975` (`0.009950`) | `40.9%` (`about half (35-55%)`, beats `0.0%`) |
| `Within5Class_Log2CNA` | `346/348` | `0.7304` | `0.7057` (`0.0166`) | `12/201` | `0.059701` (`0.079602`) | `89.3%` (`#335 >=50% flagged`, beats `5.5%`) |
| `UNMC_to_Ext3Class_Mutations_Inductive` | `341/200` | `0.9366` | `0.6545` (`0.0618`) | `1/201` | `0.004975` (`0.009950`) | `35.4%` (`about half (35-55%)`, beats `0.0%`) |
| `UNMC_to_Ext3Class_Log2CNA_Inductive` | `341/200` | `0.7845` | `0.7719` (`0.0259`) | `66/201` | `0.328358` (`0.328358`) | `95.6%` (`#335 >=50% flagged`, beats `32.5%`) |

### 5. Part D (`24-4`): Exact Matched-Coverage Multiclass Split-Conformal (`LAC`, `cov = 0.900`, 18-Point `ALPHA_GRID`)
- Proper-Train/Calibration 70/30 stratified split strictly inside the training cohort (`WithinCohort`: `pt=242, cal=104, test=348`; `UNMC->External`: `pt=238, cal=103, test=200`). Every curve satisfies strict pairwise non-increasing monotonicity (`grid_monotone_ok = 1`) and strictly brackets `cov = 0.900` (`bracket_ok = 1`, zero extrapolation). Ratio is exact `matched_set_size(arm at 0.900) / matched_set_size(C0 at 0.900)`.

| Scope | Arm | `nom_010` Cov | `nom_010` Set Size | `matched_set_size` (`cov=0.900`) | Ratio vs `C0` | Sweep Cov `[min, max]` | `bracket_ok` / `mono_ok` |
|---|---|---|---|---|---|---|---|
| `WithinCohort_5Class_LAC` | `C0_ClassPrior_Baseline` | `0.9339` | `4.0000` | `3.7815` | `1.0000` | `[0.569, 1.000]` | `1` / `1` |
| `WithinCohort_5Class_LAC` | `Mutations_Only_Inductive` | `0.9167` | `2.6552` | `2.2352` | `0.5911` | `[0.592, 1.000]` | `1` / `1` |
| `WithinCohort_5Class_LAC` | `Log2CNA_Only_Inductive` | `0.9397` | `3.5805` | `3.2166` | `0.8506` | `[0.491, 1.000]` | `1` / `1` |
| `WithinCohort_5Class_LAC` | `Fusion_Log2CNA_Plus_Mut_Inductive` | `0.9310` | `2.4828` | `2.0057` | `0.5304` | `[0.534, 1.000]` | `1` / `1` |
| `UNMC_to_External_3Class_LAC` | `C0_ClassPrior_Baseline` | `1.0000` | `3.0000` | `2.8214` | `1.0000` | `[0.440, 1.000]` | `1` / `1` |
| `UNMC_to_External_3Class_LAC` | `Mutations_Only_Inductive` | `0.9000` | `1.5250` | `1.5250` | `0.5405` | `[0.545, 0.985]` | `1` / `1` |
| `UNMC_to_External_3Class_LAC` | `Mutations_Only_Transductive` | `0.8100` | `1.6450` | `1.9925` | `0.7062` | `[0.410, 0.955]` | `1` / `1` |
| `UNMC_to_External_3Class_LAC` | `Log2CNA_Only_Inductive` | `0.9450` | `2.2650` | `1.9700` | `0.6982` | `[0.500, 0.990]` | `1` / `1` |
| `UNMC_to_External_3Class_LAC` | `Log2CNA_Only_Transductive` | `0.9100` | `2.2650` | `2.2414` | `0.7944` | `[0.360, 0.990]` | `1` / `1` |
| `UNMC_to_External_3Class_LAC` | `Fusion_Log2CNA_Plus_Mut_Inductive` | `0.9450` | `1.7150` | `1.4917` | `0.5287` | `[0.565, 0.985]` | `1` / `1` |
| `UNMC_to_External_3Class_LAC` | `Fusion_Log2CNA_Plus_Mut_Transductive` | `0.8750` | `1.8950` | `1.9700` | `0.6982` | `[0.425, 0.980]` | `1` / `1` |

### 6. Non-Circular Preservation QC Audit (`SPECIMEN_PRESERVATION_TYPE`)
- Across dual-modal samples (`fresh/cryopreserved=574`, `FFPE=178`), mean per-gene `log2CNA` SD rises in `FFPE` (`0.1816` vs `0.1774`), and a `50/50` split-half classifier separates `FFPE` from fresh/cryopreserved specimens at AUROC `0.6789` (`log2CNA`) and `0.7039` (`Mutations`), reflecting severe institute-preservation-entity coupling across the external sites.

## Opposite findings

1. **Multi-Omic `Fusion` Does Not Beat Plain `Mutations_Only` Within-Cohort (`50/50` Split-Half):** Adding `349` `log2CNA` features to `442` mutations yields `Delta_AUROC = +0.0022` (`95% CI [-0.0193, +0.0234]`, `p_boot = 0.8297`, `q_bh5 = 0.8297`) and lowers accuracy (`-0.0201`, `p_boot = 0.3858`).
2. **Transductive Target Scaling Actively Degrades Cross-Institute Transfer Across All Three Modalities (`03-1`):** Unlike platform-shift expression tasks where target alignment helps, class-prior shift (`MCL` `24.6%` in `UNMC` -> `56.0%` in `External`) causes transductive target-cohort z-scoring to distort class means, hurting `Mutations` (`-0.0202` AUROC, `-0.1250` Acc, `+0.1095` Brier), `log2CNA` (`-0.0216` AUROC, `-0.1300` Acc), and `Fusion` (`-0.0183` AUROC, `-0.1600` Acc, `p_boot = 0.0022`), while inflating 90%-coverage LAC conformal sets (`1.4917` inductive -> `1.9700` transductive).
3. **Random 28-Gene Panels Trigger `#335` (`>=50%`) on Both `log2CNA` Tasks (`89.3%` / `95.6%`) and Reproduce About Half on `Mutations` (`40.9%` / `35.4%`):** Copy-number alterations span chromosome arms, so variance-matched random 28-gene panels reproduce `89.3%` (within-cohort) and `95.6%` (cross-institute) of curated `log2CNA` gain (`random_beats_curated = 32.5%` cross-institute). On `Mutations`, frequency-matched random panels still reproduce about half (`40.9%`) within-cohort and about half (`35.4%`) cross-institute, despite `curated_mean_freq` (`0.0834`) exceeding `random_mean_freq` (`0.0497`) because canonical drivers occupy the top mutation-rate tail.
4. **Severe External Institute-Entity-Preservation Coupling Limits Causal Interpretation:** Each external center contributed a single entity among the 3 shared classes (`MDACC`: 64 FL, 100% fresh/cryopreserved; `Calgary/MtSinai/PAH`: 112 MCL, 100% FFPE; `BWH`: 24 DLBCL, 71% FFPE), so external cross-hospital metrics reflect combined biological and batch/FFPE shifts rather than pure biological generalization.

## Exploratory

All outputs in `ext_d244_mbn_mdacc_2013_multicenter_inductive_vs_transductive_bcell_transfer_results.json`, `ext_d244_mbn_mdacc_2013_multicenter_inductive_vs_transductive_bcell_transfer_summary.psv`, and `ext_d244_mbn_mdacc_2013_multicenter_inductive_vs_transductive_bcell_transfer_facts.md` (under `results/`) are `not human-checked` exploratory research artifacts on `mbn_mdacc_2013` (`cpu_only`, runtime `242.00s`). Multiplicity corrections (`BH-FDR`) are applied within each explicit test family (`q_bh5` in Part A, `q_bh6` in Part B, `q_bh` across 4 tasks in Part C), and uncorrected `p_boot`/`p_emp` values are reported beside them. Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero NHANES; `0/48` CCLE drugs; zero GeoMx, EPIC methylation, `OrgaSim-Topo` geometry, or `04-2` excluded cohorts; zero new Lean modules (`65` on `origin/main`). Verifier receipts: live `VERIFIER: PASS (live_mbn_mdacc_2013; dual=752; unmc=341; ext=200; psv=1265; prim_checked=465; ctrl_series=4; max_diff=3.33e-16)`; offline `VERIFIER: PASS (offline_verified; dual=752; unmc=341; ext=200; psv=1265; prim_checked=465; ctrl_series=4; max_diff=3.33e-16)`.

## Corrections after review

*Review round REV-2026-12-10-06, 2026-12-10, by a language model (Claude) in the main session. Not human-checked.*

- **Checked at source (live cBioPortal, 2026-12-10), all correct:**
  - `allSampleCount = 760`; `log2CNA` `752`; `sequenced` `755`; intersection `752`;
  - entities among them: FL 199, MCL 196, DLBCL 146, Burkitt 108, CLL/SLL 45, MZL 24, HGBL NOS 21, HGBL-DH 13;
  - institutes: UNMC 522, Calgary 71, MDACC 64, BWH 54, MtSinai 23, PAH 18.
- **Recomputed from the PSV draws, all correct:**
  - null means `0.6627`, `0.7057`, `0.6545` and `0.7719`;
  - shares `40.9 %` (mutations) and `89.3 %` (log2CNA), recomputed from `0.8977` and `0.7304`.
- **Honest reading:**
  - entity recovery from mutations is real and beats random panels (`1/201`); copy number is mostly generic (`89 %` and `96 %` of the gain reproduced by random panels);
  - the cross-institute part cannot separate institute from entity or preservation: each external centre gave one entity. The writer says so; `-0.0202` for transductive scaling is a statement about this split only.
- **Not re-run:** the model fits, the bootstrap and the conformal part.
