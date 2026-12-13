Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-10
Not reviewed by a human (not human-checked).
> **Feedback read:** REV-2026-12-10-04 (04-1..04-2, carrying REV-2026-12-10-03: 03-1..03-4) — changed: (03-1) cross-background Cirrhosis->Fibrosis/Normal transfer explicitly names transductive target z-scoring right beside strictly inductive source z-scoring in Paragraph 1 and tables (MVI RNA 0.5407 transductive vs 0.5409 inductive, -0.0002, p_boot=0.9807; AGE shift R^2 -0.0761 vs -0.0749); (03-2) zero circular targets (only non-circular histopathologic MVI, clinical BCLC stage, and continuous AGE with AGE excluded from clinical covariates); (03-3) Sentence 1 opens with RNA-seq recovering HCC MVI/BCLC signal citing Chen L et al. Nature 2024 (PMID 38355797) before contrasting Fused_RNA_Mut vs Plain_RNA (-0.0171/-0.0171, 10,000-draw paired bootstrap) and B=200 matched random panels (random panels reproduce 89.0%/76.5% of RNA30 gain, flagged >=50%); (04-2) zero touch or read of bll_target_gdc, coadread_dfci_2016, ccrcc_sjuh_2023, msk_met_2021, D234/D235 cohorts/patients, GeoMx, EPIC methylation, or CCLE 48 drugs; not changed: zero OrgaSim-Topo geometry (10-3), zero GeoMx (05-3), zero EPIC methylation (06-1), zero Lean #66 module (65 modules on origin/main), zero mechanistic citation of running #316 blend test, and 0/48 CCLE drug overlap.

On hcc_clca_2024 (n=494/239), RNA-seq recovers HCC MVI/BCLC signal (Chen et al. Nature 2024) over clinical (+0.1754/+0.2933 AUROC), while Fused_RNA_Mut trails Plain_RNA (-0.0171/-0.0171, p_boot>=0.1420). Random panels reproduce 89.0%/76.5% of RNA30 MVI/BCLC gain, and transductive Cirrhosis->NonCirrhosis MVI transfer ties inductive (0.5407 vs 0.5409, -0.0002).

# Loop D242 Facts -- Exploratory HCC CLCA Nature 2024 (`hcc_clca_2024`, `n = 494`) Non-Circular MVI/BCLC Split-Half Baseline Null (`10-1`/`10-2`/`11-3`), Matched Random Panels (`10-4`), Inductive vs Transductive Background Transfer (`03-1`), and Exact `cov = 0.900` AGE Conformal (`24-4`, `ext/D242`)

## Rule commit seen: `b7dff773349def935a86c094d9ebf3a8ab08e233`
- Parent commit on `origin/main` (`b7dff77`). Off-main feedback rounds `REV-2026-12-10-04` and `REV-2026-12-10-03` were read via git show and are referenced in prose only (never listed under `Files opened`).

## Files opened
- `INSTRUCTIONS.md`
- `program/WRITER-INSTRUCTIONS.md`
- `protocol/AMENDMENTS.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`
- `results/ext_d238_pcawg_2020_wgs_mutational_signatures_vs_driver_genes_facts.md`
- `results/ext_d240_aml_cross_consortium_stjude_to_target_transfer_and_conformal_facts.md`
- `results/ext_d241_acc_2019_multistudy_sv_cna_baseline_null_and_random_panels_facts.md`

## Search record

### 1. Live `hcc_clca_2024` Provenance, API Pagination & Strict Isolation (`15-3`, `03-2`, `04-2`)
- **Fresh Cohort & Strict Isolation (`04-2`):** `hcc_clca_2024` (*Hepatocellular Carcinoma, CLCA, Nature 2024*; Chen L et al., PMID 38355797) has `0` prior mentions on `origin/main`. Zero touches or reads of `bll_target_gdc`, `coadread_dfci_2016`, `ccrcc_sjuh_2023`, `msk_met_2021`, `D234`/`D235` held-out patients, GeoMx, EPIC methylation, `OrgaSim-Topo` geometry, or CCLE 48 drugs (`restricted_cohort_reads=0`, `ccle_drug_overlap_count=0`). Exploratory research only (`0` clinical/diagnostic/prognostic/therapeutic claims).
- **Live cBioPortal API Pagination (`User-Agent: Python-urllib/3.11`, `truncated_false_verified = 1`):**
  - `hcc_clca_2024`: `allSampleCount=494` = `494` unique patients (`1:1`), `sequenced=494`, `tpm=239` (`100%` overlap with `sequenced`).
  - `clinicalDataType=PATIENT` (`pageSize=10000`): `3905` rows (`1` page). `clinicalDataType=SAMPLE` (`pageSize=10000`): `17134` rows (`2` pages).
  - `hcc_clca_2024_mutations`: `61138` functional somatic mutation rows across `488` samples and `14604` genes (including `170` `TERT` promoter `5'Flank` calls; `0` silent/intronic calls); `4139` protein-coding genes mutated in `>= 5` patients.
  - `hcc_clca_2024_mrna_seq_tpm`: transformed via `log1p(TPM)` across `2365` complete protein-coding genes (`1,965` deterministic uniform Entrez grid + `30` curated HCC genes + top mutated genes).
- **Strictly Non-Circular Targets & Clinical Covariates (`03-2`):** (1) Histopathologic microvascular invasion `MVI` (`M1/M2` vs `M0`: full WES `n=484` with `281` positives; matched RNA+WES `n=238` with `130` positives; `10` full / `1` TPM missing excluded); (2) Clinical `BCLC` stage (`C` vs `0/A/B`: full WES `n=494` with `283` positives; matched RNA+WES `n=239` with `130` positives); (3) Continuous `AGE` (`n=494` / `n=239`, excluded from all `AGE` predictors). Zero Mut->TMB or CNA->FGA circular targets. Exact clinical covariates: Part A `Plain_Clinical` (`4` encoded features: `AGE`, `CIRRHOSIS_OR_FIBROSIS == 'Cirrhosis'`, `CIRRHOSIS_OR_FIBROSIS == 'Fibrosis'` with `Normal` reference, `HBV == 'Yes'`); Part C `Plain_Clinical_Inductive` (`3` features since source is `100%` `Cirrhosis`: `AGE`, `HBV == 'Yes'`, `SEX == 'Male'`); Part D `Plain_Clinical_NoAge` (`4` features: `Cirrhosis`, `Fibrosis`, `HBV == 'Yes'`, `SEX == 'Male'`; `2` features in background shift: `HBV == 'Yes'`, `SEX == 'Male'`).
- **Split-Half Selection Rule (`10-2`):** Patients sorted by `patientId` and split `50/50` stratified on outcome (`SEED=20261210242`). Half A selects `top_k` (RNA variance rank in `[30,100,250,500]`; Mut count rank in `[15,30,60,120]`) and L2 penalty `C` in `[0.005,0.02,0.1,0.5,2.0,10.0]` via 5-fold stratified inner CV inside Half A; refit on Half A with strictly inductive Half-A feature standardization; evaluated once on untouched Half B via `B=10000` paired patient-level bootstrap (`11-3`; BH-FDR multiplicity correction `q_bh` per family; zero residual permutations).
- **PSV Integrity (`24-2`):** `ext_d242_hcc_clca_2024_multiomic_mvi_bclc_baseline_null_and_random_panels_summary.psv` stores `1704` rows (`904` primary `is_control == false`, `800` random-panel draws `is_control == true`, `0` duplicates, `0` NaN/nulls, `library_warnings_captured=0`). Note: 4-decimal table display differences (`round(A,4)-round(B,4)`) can differ from exact unrounded bootstrap deltas by at most `0.0001`.

### 2. Part A (`10-1` + `10-2` + `11-3`): Split-Half `50/50` Evaluation & `10,000`-Draw Paired Bootstrap on `MVI` & `BCLC`

| Endpoint (`Half A / Half B`) | Arm | Selected `(k, C)` | Half-A Inner CV AUROC | Half-B AUROC | Half-B Brier |
|---|---|---|---|---|---|
| `MVI_Matched_MultiOmic` (`119/119`) | `Plain_Clinical` | `(4, 0.1)` | `0.5520` | `0.4885` | `0.2582` |
| `MVI_Matched_MultiOmic` (`119/119`) | `Plain_Mut_TopK` | `(30, 0.005)` | `0.5640` | `0.4765` | `0.2527` |
| `MVI_Matched_MultiOmic` (`119/119`) | `Plain_RNA_TopK` | `(250, 0.005)` | `0.6128` | `0.6638` | `0.2268` |
| `MVI_Matched_MultiOmic` (`119/119`) | `Fused_RNA_Mut` | `(280, 0.005)` | `0.6031` | `0.6467` | `0.2318` |
| `MVI_Matched_MultiOmic` (`119/119`) | `Fused_Clin_RNA_Mut` | `(284, 0.005)` | `0.6197` | `0.6430` | `0.2326` |
| `MVI_Full_WES` (`243/241`) | `Plain_Clinical` | `(4, 0.005)` | `0.4894` | `0.5245` | `0.2431` |
| `MVI_Full_WES` (`243/241`) | `Plain_Mut_TopK` | `(15, 0.005)` | `0.5737` | `0.5258` | `0.2423` |
| `MVI_Full_WES` (`243/241`) | `Fused_Clin_Mut` | `(19, 0.005)` | `0.5707` | `0.5396` | `0.2421` |
| `BCLC_Matched_MultiOmic` (`120/119`) | `Plain_Clinical` | `(4, 0.5)` | `0.2523` | `0.4132` | `0.2493` |
| `BCLC_Matched_MultiOmic` (`120/119`) | `Plain_Mut_TopK` | `(30, 0.1)` | `0.6141` | `0.5231` | `0.2812` |
| `BCLC_Matched_MultiOmic` (`120/119`) | `Plain_RNA_TopK` | `(500, 0.005)` | `0.6176` | `0.7066` | `0.2181` |
| `BCLC_Matched_MultiOmic` (`120/119`) | `Fused_RNA_Mut` | `(530, 0.005)` | `0.6078` | `0.6895` | `0.2215` |
| `BCLC_Matched_MultiOmic` (`120/119`) | `Fused_Clin_RNA_Mut` | `(534, 0.005)` | `0.6445` | `0.6909` | `0.2216` |
| `BCLC_Full_WES` (`248/246`) | `Plain_Clinical` | `(4, 0.1)` | `0.5860` | `0.5125` | `0.2507` |
| `BCLC_Full_WES` (`248/246`) | `Plain_Mut_TopK` | `(30, 0.005)` | `0.5957` | `0.4917` | `0.2460` |
| `BCLC_Full_WES` (`248/246`) | `Fused_Clin_Mut` | `(34, 0.005)` | `0.6179` | `0.5023` | `0.2463` |

| Endpoint & Paired Bootstrap Contrast (`B = 10,000`, BH-FDR `q_bh`) | `Delta AUROC` (`95% CI`, `p_boot`, `q_bh`) | `Delta Brier` (`95% CI`, `p_boot`, `q_bh`) |
|---|---|---|
| `MVI_Matched_MultiOmic`: `Fused_RNA_Mut_minus_Plain_RNA_TopK` | `-0.0171` (`[-0.0512, +0.0151]`, `p=0.3034`, `q=0.3034`) | `+0.0050` (`[-0.0016, +0.0125]`, `p=0.1468`, `q=0.1468`) |
| `MVI_Matched_MultiOmic`: `Fused_RNA_Mut_minus_Plain_Mut_TopK` | `+0.1702` (`[+0.0518, +0.2902]`, `p=0.0066`, `q=0.0306`) | `-0.0209` (`[-0.0403, -0.0008]`, `p=0.0412`, `q=0.0657`) |
| `MVI_Matched_MultiOmic`: `Plain_RNA_TopK_minus_Plain_Clinical` | `+0.1754` (`[+0.0381, +0.3074]`, `p=0.0102`, `q=0.0306`) | `-0.0314` (`[-0.0555, -0.0061]`, `p=0.0104`, `q=0.0624`) |
| `MVI_Matched_MultiOmic`: `Fused_RNA_Mut_minus_Plain_Clinical` | `+0.1583` (`[+0.0219, +0.2887]`, `p=0.0244`, `q=0.0366`) | `-0.0264` (`[-0.0512, -0.0008]`, `p=0.0438`, `q=0.0657`) |
| `MVI_Matched_MultiOmic`: `Fused_Clin_RNA_Mut_minus_Plain_Clinical` | `+0.1546` (`[+0.0269, +0.2829]`, `p=0.0180`, `q=0.0360`) | `-0.0256` (`[-0.0493, -0.0017]`, `p=0.0364`, `q=0.0657`) |
| `MVI_Matched_MultiOmic`: `Fused_Clin_RNA_Mut_minus_Plain_RNA_TopK` | `-0.0208` (`[-0.0554, +0.0115]`, `p=0.2164`, `q=0.2597`) | `+0.0059` (`[-0.0009, +0.0136]`, `p=0.0936`, `q=0.1123`) |
| `MVI_Full_WES`: `Plain_Mut_TopK_minus_Plain_Clinical` | `+0.0012` (`[-0.1011, +0.1029]`, `p=0.9995`, `q=0.9995`) | `-0.0009` (`[-0.0055, +0.0037]`, `p=0.7189`, `q=0.8831`) |
| `MVI_Full_WES`: `Fused_Clin_Mut_minus_Plain_Clinical` | `+0.0150` (`[-0.0620, +0.0910]`, `p=0.7029`, `q=0.9995`) | `-0.0010` (`[-0.0053, +0.0032]`, `p=0.6515`, `q=0.8831`) |
| `MVI_Full_WES`: `Fused_Clin_Mut_minus_Plain_Mut_TopK` | `+0.0138` (`[-0.0210, +0.0486]`, `p=0.4372`, `q=0.9995`) | `-0.0001` (`[-0.0020, +0.0017]`, `p=0.8831`, `q=0.8831`) |
| `BCLC_Matched_MultiOmic`: `Fused_RNA_Mut_minus_Plain_RNA_TopK` | `-0.0171` (`[-0.0413, +0.0052]`, `p=0.1420`, `q=0.1704`) | `+0.0034` (`[-0.0013, +0.0086]`, `p=0.1622`, `q=0.1622`) |
| `BCLC_Matched_MultiOmic`: `Fused_RNA_Mut_minus_Plain_Mut_TopK` | `+0.1664` (`[+0.0524, +0.2811]`, `p=0.0050`, `q=0.0075`) | `-0.0597` (`[-0.0966, -0.0232]`, `p=0.0024`, `q=0.0144`) |
| `BCLC_Matched_MultiOmic`: `Plain_RNA_TopK_minus_Plain_Clinical` | `+0.2933` (`[+0.1562, +0.4336]`, `p=0.0002`, `q=0.0006`) | `-0.0312` (`[-0.0560, -0.0054]`, `p=0.0212`, `q=0.0636`) |
| `BCLC_Matched_MultiOmic`: `Fused_RNA_Mut_minus_Plain_Clinical` | `+0.2762` (`[+0.1368, +0.4144]`, `p=0.0004`, `q=0.0008`) | `-0.0278` (`[-0.0536, -0.0009]`, `p=0.0426`, `q=0.0669`) |
| `BCLC_Matched_MultiOmic`: `Fused_Clin_RNA_Mut_minus_Plain_Clinical` | `+0.2776` (`[+0.1412, +0.4136]`, `p=0.0002`, `q=0.0006`) | `-0.0277` (`[-0.0529, -0.0009]`, `p=0.0446`, `q=0.0669`) |
| `BCLC_Matched_MultiOmic`: `Fused_Clin_RNA_Mut_minus_Plain_RNA_TopK` | `-0.0157` (`[-0.0399, +0.0071]`, `p=0.1854`, `q=0.1854`) | `+0.0036` (`[-0.0012, +0.0086]`, `p=0.1528`, `q=0.1622`) |
| `BCLC_Full_WES`: `Plain_Mut_TopK_minus_Plain_Clinical` | `-0.0208` (`[-0.1158, +0.0723]`, `p=0.6667`, `q=0.7827`) | `-0.0047` (`[-0.0157, +0.0063]`, `p=0.4010`, `q=0.6014`) |
| `BCLC_Full_WES`: `Fused_Clin_Mut_minus_Plain_Clinical` | `-0.0102` (`[-0.0780, +0.0575]`, `p=0.7827`, `q=0.7827`) | `-0.0044` (`[-0.0132, +0.0044]`, `p=0.3386`, `q=0.6014`) |
| `BCLC_Full_WES`: `Fused_Clin_Mut_minus_Plain_Mut_TopK` | `+0.0107` (`[-0.0241, +0.0455]`, `p=0.5307`, `q=0.7827`) | `+0.0002` (`[-0.0023, +0.0028]`, `p=0.8635`, `q=0.8635`) |

### 3. Part B (`10-4` / `#335` / `11-4`): Curated HCC Panel vs `B = 200` Matched Random Panels (`is_control = true`)
- **RNA Stratification (`k = 30/30` present in TPM):** `2121` non-curated expressed donors (`sd > 0.1`), stratified on 5 expression-mean quintiles x SD median (`min_stratum_donor_ratio = 18.64x`; `curated_mean_expr = 3.4075` vs `random_mean_expr = 3.1486`; `curated_mean_sd = 0.8239` vs `random_mean_sd = 0.6692`).
- **Mutation Stratification (`k = 24/30` with `>= 5` functional mutations; excluded `< 5`: `CCND1, FGF19, MYC, VEGFA, EPCAM, AFP`):** `4115` non-curated donors out of `4139` protein-coding `>= 5`-mutated genes stratified on 5 alteration-count quintiles (`min_stratum_donor_ratio = 45.37x`; `curated_mean_cnt = 44.96` vs `random_mean_cnt = 14.99`). BH-FDR `q_bh` across `4` Part B tests; floor `1/201 = 0.004975` (`06-3`).

| Task (`Half A / Half B`, `k`) | `Curated_HCC` AUROC | `B=200` Random Mean (`SD`) | Rank `/201` (`beats%`) | `p_emp` (`q_bh`) | `matched_null_share_pct` (`#335` / `11-4`) |
|---|---|---|---|---|---|
| `MVI_RNA30_MatchedRandom` (`119/119`, `k=30`) | `0.6561` | `0.6389` (`0.0488`) | `68/201` (`33.5%`) | `0.338308` (`0.451078`) | `89.0%` (`#335` >=50% flagged; random panels reproduce 89.0% of the gain) |
| `BCLC_RNA30_MatchedRandom` (`120/119`, `k=30`) | `0.6607` | `0.6230` (`0.0379`) | `33/201` (`16.0%`) | `0.164179` (`0.328358`) | `76.5%` (`#335` >=50% flagged; random panels reproduce 76.5% of the gain) |
| `MVI_Mut24_MatchedRandom` (`243/241`, `k=24`) | `0.5483` | `0.5072` (`0.0373`) | `29/201` (`14.0%`) | `0.144279` (`0.328358`) | `14.9%` (`< 50%`, NS `p=0.1443`) |
| `BCLC_Mut24_MatchedRandom` (`248/246`, `k=24`) | `0.4895` | `0.5097` (`0.0311`) | `149/201` (`74.0%`) | `0.741294` (`0.741294`) | `100.0%` (`clamped: curated <= 0.50; #335 >=50% flagged`) |

### 4. Part C (`03-1`): Cross-Background Transfer (`Cirrhosis` -> `Fibrosis/Normal`) — Strictly Inductive vs Explicitly Named Transductive
- **Explicit Transductive Disclosure (`03-1`):** `*_Transductive_TargetZ` arms standardize target (`Fibrosis/Normal`) features using target-cohort unlabeled feature means and SDs before prediction; strictly inductive `*_Inductive_SourceZ` arms (using ONLY source `Cirrhosis` means and SDs) are printed directly beside them.

| Scope (`n_src -> n_tgt`) | Arm | Mode | Selected `(k, C)` | Target AUROC | Target Brier |
|---|---|---|---|---|---|
| `MVI_Cirrhosis_to_NonCirrhosis_MultiOmic` (`103->135`) | `Plain_Clinical_Inductive` | inductive | `(3, 0.02)` | `0.5264` | `0.2533` |
| `MVI_Cirrhosis_to_NonCirrhosis_MultiOmic` (`103->135`) | `RNA_Inductive_SourceZ` | inductive | `(100, 10.0)` | `0.5409` | `0.4072` |
| `MVI_Cirrhosis_to_NonCirrhosis_MultiOmic` (`103->135`) | `RNA_Transductive_TargetZ` | **transductive** | `(100, 10.0)` | `0.5407` | `0.3988` |
| `MVI_Cirrhosis_to_NonCirrhosis_MultiOmic` (`103->135`) | `Mut_Inductive_SourceZ` | inductive | `(30, 0.5)` | `0.4899` | `0.3294` |
| `MVI_Cirrhosis_to_NonCirrhosis_MultiOmic` (`103->135`) | `Mut_Transductive_TargetZ` | **transductive** | `(30, 0.5)` | `0.4960` | `0.3296` |
| `MVI_Cirrhosis_to_NonCirrhosis_MultiOmic` (`103->135`) | `Fused_RNA_Mut_Inductive_SourceZ` | inductive | `(130, 0.005)` | `0.5876` | `0.2443` |
| `MVI_Cirrhosis_to_NonCirrhosis_MultiOmic` (`103->135`) | `Fused_RNA_Mut_Transductive_TargetZ` | **transductive** | `(130, 0.005)` | `0.5764` | `0.2465` |
| `MVI_Cirrhosis_to_NonCirrhosis_FullWES` (`225->259`) | `Plain_Clinical_Inductive` | inductive | `(3, 0.005)` | `0.5235` | `0.2501` |
| `MVI_Cirrhosis_to_NonCirrhosis_FullWES` (`225->259`) | `Mut_Inductive_SourceZ` | inductive | `(15, 0.005)` | `0.5647` | `0.2490` |
| `MVI_Cirrhosis_to_NonCirrhosis_FullWES` (`225->259`) | `Mut_Transductive_TargetZ` | **transductive** | `(15, 0.005)` | `0.5645` | `0.2487` |

| Cross-Background Paired Bootstrap Contrast (`B = 10,000`, BH-FDR `q_bh`) | `Delta AUROC` (`95% CI`, `p_boot`, `q_bh`) | `Delta Brier` (`95% CI`, `p_boot`, `q_bh`) |
|---|---|---|
| `MVI_Cirrhosis_to_NonCirrhosis_MultiOmic`: `RNA_Transductive_TargetZ_minus_RNA_Inductive_SourceZ` | `-0.0002` (`[-0.0212, +0.0215]`, `p=0.9807`, `q=0.9807`) | `-0.0085` (`[-0.0409, +0.0236]`, `p=0.6003`, `q=0.6003`) |
| `MVI_Cirrhosis_to_NonCirrhosis_MultiOmic`: `Fused_RNA_Mut_Transductive_TargetZ_minus_Fused_RNA_Mut_Inductive_SourceZ` | `-0.0112` (`[-0.0230, -0.0011]`, `p=0.0328`, `q=0.1640`) | `+0.0022` (`[+0.0011, +0.0034]`, `p=0.0002`, `q=0.0003`) |
| `MVI_Cirrhosis_to_NonCirrhosis_MultiOmic`: `Fused_RNA_Mut_Inductive_SourceZ_minus_RNA_Inductive_SourceZ` | `+0.0467` (`[-0.0492, +0.1455]`, `p=0.3546`, `q=0.5909`) | `-0.1629` (`[-0.2301, -0.0983]`, `p=0.0002`, `q=0.0003`) |
| `MVI_Cirrhosis_to_NonCirrhosis_MultiOmic`: `RNA_Inductive_SourceZ_minus_Plain_Clinical_Inductive` | `+0.0145` (`[-0.1103, +0.1396]`, `p=0.8357`, `q=0.9807`) | `+0.1539` (`[+0.0845, +0.2240]`, `p=0.0002`, `q=0.0003`) |
| `MVI_Cirrhosis_to_NonCirrhosis_MultiOmic`: `Fused_RNA_Mut_Inductive_SourceZ_minus_Plain_Clinical_Inductive` | `+0.0612` (`[-0.0542, +0.1776]`, `p=0.2894`, `q=0.5909`) | `-0.0090` (`[-0.0251, +0.0071]`, `p=0.2678`, `q=0.3347`) |
| `MVI_Cirrhosis_to_NonCirrhosis_FullWES`: `Mut_Transductive_TargetZ_minus_Mut_Inductive_SourceZ` | `-0.0002` (`[-0.0035, +0.0029]`, `p=0.9049`, `q=0.9049`) | `-0.0003` (`[-0.0007, +0.0001]`, `p=0.1114`, `q=0.2228`) |
| `MVI_Cirrhosis_to_NonCirrhosis_FullWES`: `Mut_Inductive_SourceZ_minus_Plain_Clinical_Inductive` | `+0.0412` (`[-0.0432, +0.1255]`, `p=0.3342`, `q=0.6683`) | `-0.0011` (`[-0.0069, +0.0046]`, `p=0.6953`, `q=0.6953`) |

### 5. Part D (`24-4` + `03-1`): Exact Matched `cov = 0.900` Split-Conformal on `AGE` (18-Point `ALPHA_GRID` `[0.01..0.48]`)
- All `15/15` curves satisfy strict pairwise non-increasing width monotonicity (`grid_monotone_ok = 1`) and `15/15` satisfy strict `cov = 0.900` bracketing (`bracket_ok = 1`, zero extrapolation). `matched_w_over_marg = matched_width(arm at 0.900) / matched_width(C0 at 0.900)`.

| Scope (`tr/cal/te`) | Arm | Ext `R^2` (`Spearman`) | `nom_010` (`cov`, `w`, `wink`, `W/Marg`) | `cov=0.900` (`matched_w`, `matched_wink`, `W/Marg`, `dWink_vs_C0`, `brk`) |
|---|---|---|---|---|
| `AGE_Within_SplitHalf_MultiOmic` (`81/39/119`) | `C0_NoModel_Marginal` | `-0.0094` (`+0.0000`) | `0.8992, 37.0617, 41.8942, 1.0000` | `37.1909, 46.6369, 1.0000, +0.0000, 1` |
| `AGE_Within_SplitHalf_MultiOmic` (`81/39/119`) | `Plain_Clinical_NoAge` | `+0.0394` (`+0.2110`) | `0.8571, 30.6002, 44.3991, 0.8257` | `34.7192, 47.4200, 0.9335, +0.7831, 1` |
| `AGE_Within_SplitHalf_MultiOmic` (`81/39/119`) | `Plain_Mut60` | `+0.0622` (`+0.2970`) | `0.9076, 35.6047, 41.7710, 0.9607` | `35.0867, 40.3761, 0.9434, -6.2608, 1` |
| `AGE_Within_SplitHalf_MultiOmic` (`81/39/119`) | `Plain_RNA250` | `-0.2445` (`+0.1566`) | `0.8992, 40.0401, 49.6744, 1.0804` | `40.2665, 49.8609, 1.0827, +3.2240, 1` |
| `AGE_Within_SplitHalf_MultiOmic` (`81/39/119`) | `Fused_RNA250_Mut60` | `-0.3342` (`+0.2063`) | `0.8824, 39.2499, 53.9231, 1.0590` | `44.9446, 62.5506, 1.2085, +15.9137, 1` |
| `AGE_Within_SplitHalf_FullWES` (`168/79/247`) | `C0_NoModel_Marginal` | `-0.0000` (`+0.0000`) | `0.8381, 33.3571, 49.4300, 1.0000` | `39.1156, 55.8008, 1.0000, +0.0000, 1` |
| `AGE_Within_SplitHalf_FullWES` (`168/79/247`) | `Plain_Clinical_NoAge` | `-0.0036` (`+0.1439`) | `0.8340, 32.3843, 50.0672, 0.9708` | `37.9823, 61.7718, 0.9710, +5.9710, 1` |
| `AGE_Within_SplitHalf_FullWES` (`168/79/247`) | `Plain_Mut60` | `+0.0427` (`+0.2560`) | `0.8057, 31.5196, 47.5285, 0.9449` | `37.2206, 53.7985, 0.9516, -2.0023, 1` |
| `AGE_Within_SplitHalf_FullWES` (`168/79/247`) | `Fused_Clin_Mut60` | `+0.0701` (`+0.3009`) | `0.8138, 30.7973, 47.5756, 0.9233` | `36.8986, 49.5993, 0.9433, -6.2015, 1` |
| `AGE_Shift_Cirrhosis_to_NonCirrhosis_MultiOmic` (`69/35/135`) | `C0_NoModel_Marginal` | `-0.0895` (`+0.0000`) | `0.8815, 38.8116, 43.7391, 1.0000` | `39.8063, 44.1953, 1.0000, +0.0000, 1` |
| `AGE_Shift_Cirrhosis_to_NonCirrhosis_MultiOmic` (`69/35/135`) | `Plain_Clinical_NoAge_Inductive` | `-0.0588` (`+0.2034`) | `0.8889, 36.6310, 44.0472, 0.9438` | `37.8225, 44.4959, 0.9502, +0.3006, 1` |
| `AGE_Shift_Cirrhosis_to_NonCirrhosis_MultiOmic` (`69/35/135`) | `RNA250_Inductive_SourceZ` | `-0.0749` (`+0.4170`) | `0.9037, 38.9022, 43.3668, 1.0023` | `38.6409, 43.3425, 0.9707, -0.8527, 1` |
| `AGE_Shift_Cirrhosis_to_NonCirrhosis_MultiOmic` (`69/35/135`) | `RNA250_Transductive_TargetZ` | `-0.0761` (`+0.4125`) | `0.8963, 38.9022, 43.3901, 1.0023` | `39.1633, 43.5263, 0.9838, -0.6690, 1` |
| `AGE_Shift_Cirrhosis_to_NonCirrhosis_MultiOmic` (`69/35/135`) | `Fused_RNA250_Mut60_Inductive_SourceZ` | `-0.0462` (`+0.4682`) | `0.9185, 38.9827, 42.8344, 1.0044` | `38.0699, 42.6043, 0.9564, -1.5909, 1` |
| `AGE_Shift_Cirrhosis_to_NonCirrhosis_MultiOmic` (`69/35/135`) | `Fused_RNA250_Mut60_Transductive_TargetZ` | `-0.0484` (`+0.4659`) | `0.9185, 38.9827, 42.8614, 1.0044` | `38.0699, 42.6391, 0.9564, -1.5562, 1` |

| `AGE` Paired Bootstrap Contrast (`B = 10,000`, BH-FDR `q_bh`) | `Delta R^2` (`95% CI`, `p_boot`, `q_bh`) | `Delta nom_010 Winkler` (`95% CI`, `p_boot`, `q_bh`) | `Delta matched W/Marg` |
|---|---|---|---|
| `AGE_Within_SplitHalf_MultiOmic`: `Plain_RNA250_minus_Plain_Clinical_NoAge` | `-0.2839` (`[-0.6417, +0.0211]`, `p=0.0694`, `q=0.1173`) | `+5.2754` (`[-4.6749, +15.1312]`, `p=0.2924`, `q=0.2924`) | `+0.1492` |
| `AGE_Within_SplitHalf_MultiOmic`: `Fused_RNA250_Mut60_minus_Plain_RNA250` | `-0.0897` (`[-0.2537, +0.0534]`, `p=0.2300`, `q=0.2300`) | `+4.2487` (`[-0.1054, +9.4639]`, `p=0.0608`, `q=0.1115`) | `+0.1258` |
| `AGE_Within_SplitHalf_MultiOmic`: `Fused_RNA250_Mut60_minus_Plain_Clinical_NoAge` | `-0.3736` (`[-0.7711, -0.0306]`, `p=0.0324`, `q=0.1173`) | `+9.5240` (`[-1.3352, +20.5422]`, `p=0.0836`, `q=0.1115`) | `+0.2749` |
| `AGE_Within_SplitHalf_MultiOmic`: `Plain_RNA250_minus_C0_NoModel_Marginal` | `-0.2350` (`[-0.5526, +0.0296]`, `p=0.0880`, `q=0.1173`) | `+7.7803` (`[+1.3210, +15.4890]`, `p=0.0142`, `q=0.0568`) | `+0.0827` |
| `AGE_Within_SplitHalf_FullWES`: `Plain_Mut60_minus_Plain_Clinical_NoAge` | `+0.0463` (`[-0.0686, +0.1715]`, `p=0.4542`, `q=0.4542`) | `-2.5387` (`[-7.2861, +1.8771]`, `p=0.2614`, `q=0.2614`) | `-0.0195` |
| `AGE_Within_SplitHalf_FullWES`: `Fused_Clin_Mut60_minus_Plain_Clinical_NoAge` | `+0.0737` (`[-0.0226, +0.1731]`, `p=0.1344`, `q=0.3549`) | `-2.4915` (`[-6.1677, +1.0797]`, `p=0.1802`, `q=0.2614`) | `-0.0277` |
| `AGE_Within_SplitHalf_FullWES`: `Plain_Mut60_minus_C0_NoModel_Marginal` | `+0.0427` (`[-0.0318, +0.1075]`, `p=0.2366`, `q=0.3549`) | `-1.9015` (`[-4.5876, +0.9082]`, `p=0.1834`, `q=0.2614`) | `-0.0484` |
| `AGE_Shift_Cirrhosis_to_NonCirrhosis_MultiOmic`: `RNA250_Transductive_TargetZ_minus_RNA250_Inductive_SourceZ` | `-0.0012` (`[-0.0022, -0.0005]`, `p=0.0014`, `q=0.0021`) | `+0.0233` (`[-0.0032, +0.0517]`, `p=0.0812`, `q=0.1218`) | `+0.0131` |
| `AGE_Shift_Cirrhosis_to_NonCirrhosis_MultiOmic`: `Fused_RNA250_Mut60_Transductive_TargetZ_minus_Fused_RNA250_Mut60_Inductive_SourceZ` | `-0.0022` (`[-0.0041, -0.0007]`, `p=0.0032`, `q=0.0032`) | `+0.0270` (`[-0.0194, +0.0788]`, `p=0.2698`, `q=0.2698`) | `+0.0000` |
| `AGE_Shift_Cirrhosis_to_NonCirrhosis_MultiOmic`: `RNA250_Inductive_SourceZ_minus_C0_NoModel_Marginal` | `+0.0147` (`[+0.0108, +0.0189]`, `p=0.0002`, `q=0.0006`) | `-0.3723` (`[-0.6239, -0.1507]`, `p=0.0008`, `q=0.0024`) | `-0.0293` |

## Opposite findings

1. **Multi-Omic Fusion (`Fused_RNA_Mut`) Fails to Beat `Plain_RNA_TopK` on Both `MVI` and `BCLC` (`10-1`):** On matched `MVI` (`n=238`), `Fused_RNA_Mut` (`0.6467`) trails `Plain_RNA_TopK` (`0.6638`, `Delta = -0.0171`, `95% CI [-0.0512, +0.0151]`, `p_boot = 0.3034`), and on `BCLC` (`n=239`), `Fused_RNA_Mut` (`0.6895`) trails `Plain_RNA_TopK` (`0.7066`, `Delta = -0.0171`, `95% CI [-0.0413, +0.0052]`, `p_boot = 0.1420`). Adding somatic mutations adds noise rather than signal over RNA-seq alone.
2. **Somatic Mutations Alone Are Null on Full WES (`n=484`/`n=494`):** On Full WES `MVI`, `Plain_Mut_TopK` (`0.5258`) ties `Plain_Clinical` (`0.5245`, `Delta = +0.0012`, `p_boot = 0.9995`); on Full WES `BCLC`, `Plain_Mut_TopK` (`0.4917`) trails `Plain_Clinical` (`0.5125`, `Delta = -0.0208`, `p_boot = 0.6667`).
3. **Curated HCC Pathway Panel Fails Random-Panel Specificity on 3 of 4 Tasks (`#335` Flagged) and Reaches Significance on 0 of 4:** On RNA-seq, random panels reproduce 89.0% of the gain on `MVI` (`0.6561` vs `0.6389`, `rank=68/201`, `p_emp=0.338308`, `33.5%` random panels beat curated) and random panels reproduce 76.5% of the gain on `BCLC` (`0.6607` vs `0.6230`, `rank=33/201`, `p_emp=0.164179`, `16.0%` beat curated). On Mutations, `BCLC_Mut24` (`0.4895`) trails random panels (`0.5097`, `74.0%` beat curated, `100.0%` clamped: `curated <= 0.50`) and `MVI_Mut24` (`0.5483` vs `0.5072`, `14.9%` share) remains non-significant (`p_emp=0.144279`, `q_bh=0.328358`).
4. **RNA `MVI` Signal Attenuates Across Liver-Background Shift (`Cirrhosis -> Fibrosis/Normal`), and Transductive Target Standardization Adds Zero Benefit (`03-1`):** Within-cohort split-half RNA `MVI` AUROC (`0.6638`) drops to `0.5409` (`RNA_Inductive_SourceZ`) and `0.5407` (`RNA_Transductive_TargetZ`, `Delta = -0.0002`, `p_boot = 0.9807`), tying `Plain_Clinical_Inductive` (`0.5264`, `p_boot = 0.8357`). On `Fused_RNA_Mut`, transductive standardization lowers target AUROC (`0.5764` vs `0.5876` inductive, `Delta = -0.0112`, `p_boot = 0.0328`, `q_bh = 0.1640`).
5. **Continuous `AGE` Is Poorly Predictable From HCC Omics and High-Dimensional RNA Widens Conformal Intervals (`24-4`):** Within-cohort RNA+WES (`n=239`), `Plain_RNA250` (`R^2 = -0.2445`, `W/Marg = 1.0827`) and `Fused_RNA250_Mut60` (`R^2 = -0.3342`, `W/Marg = 1.2085`) perform worse than `C0_NoModel_Marginal` (`1.0000`) and `Plain_Clinical_NoAge` (`R^2 = +0.0394`, `W/Marg = 0.9335`). Across `Cirrhosis -> Fibrosis/Normal`, every arm has negative `R^2` (`-0.0895` to `-0.0462`), and transductive standardization slightly worsens `R^2` (`-0.0012` / `-0.0022`) relative to strictly inductive.

## Exploratory

All outputs in `ext_d242_hcc_clca_2024_multiomic_mvi_bclc_baseline_null_and_random_panels_results.json`, `ext_d242_hcc_clca_2024_multiomic_mvi_bclc_baseline_null_and_random_panels_summary.psv`, and `ext_d242_hcc_clca_2024_multiomic_mvi_bclc_baseline_null_and_random_panels_facts.md` (under `results/`) are `not human-checked` exploratory research artifacts on live `hcc_clca_2024` (`cpu_only`, runtime `47.7s`). Zero clinical, diagnostic, prognostic, or therapeutic claims; zero NHANES; `0/48` CCLE drugs; zero touch of `bll_target_gdc`, `coadread_dfci_2016`, `ccrcc_sjuh_2023`, `msk_met_2021`, `D234`/`D235` cohorts, GeoMx, or EPIC methylation (`04-2`); zero `OrgaSim-Topo` geometry (`10-3`); zero new Lean module (`65` modules on `origin/main`). Embedded verifier (`102` lines `<= 115`, sha256 `589563435b4e1690...`) receipts: live `VERIFIER: PASS (live_hcc_clca_2024; n=494; tpm=239; psv=1704; prim_checked=904; ctrl_series=4; max_diff=3.33e-16)`; offline `VERIFIER: PASS (offline_verified; n=494; tpm=239; psv=1704; prim_checked=904; ctrl_series=4; max_diff=3.33e-16)`.

## Corrections after review

*Review round REV-2026-12-10-06, 2026-12-10, by a language model (Claude) in the main session. Not human-checked.*

- **Checked at source (live cBioPortal, 2026-12-10), all correct:**
  - `allSampleCount = 494`, `tpm` list `239`;
  - `MVI`: `M1 154 + M2 127 = 281` of `484` (10 missing), and `130` of `238` among the TPM samples;
  - `BCLC`: `C = 283` of `494`, and `130` of `239` among the TPM samples;
  - `CIRRHOSIS_OR_FIBROSIS`: 230 / 207 / 57.
- **Recomputed from the PSV draws, all correct:** random-panel null means `0.6389` (MVI) and `0.6230` (BCLC); ranks `68/201` and `33/201`; shares `89.0 %` and `76.5 %`.
- **Correction: the gain "over clinical" is inflated by a below-chance baseline.**
  - `Plain_Clinical` scores below 0.5 on half B: `0.4885` (MVI) and `0.4132` (BCLC), with a half-A inner-CV AUROC of `0.2523` for BCLC. That is anti-learning in a small sample, not information.
  - The gain over chance is `+0.164` (MVI, `0.6638`) and `+0.207` (BCLC, `0.7066`), not `+0.175` and `+0.293`.
- **Honest reading:** expression carries MVI and BCLC information. The curated HCC genes do not beat matched random genes (`p = 0.34` and `0.16`; random panels reproduce 89 % and 77 % of the gain). So the signal is broad, not specific to the curated genes. Fusion with mutations adds nothing.
- **Not re-run:** the model fits, the bootstrap and the conformal part.
