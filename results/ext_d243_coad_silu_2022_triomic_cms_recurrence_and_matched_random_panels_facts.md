Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-10
Not reviewed by a human (not human-checked).
> **Feedback read:** REV-2026-12-10-04 (04-1..04-2, carrying REV-2026-12-10-03: 03-1..03-4) — changed: (03-1) cross-stage transfer explicitly names transductive target z-scoring right beside strictly inductive source z-scoring in Paragraph 1 and tables (DNA CMS1 0.9364 transductive vs 0.9382 inductive, -0.0018; M0 Stage I-II->III recurrence 0.6016 vs 0.5996; AGE_AT_DX shift R^2 -0.0932 vs -0.1431); (03-2) zero circular targets (metachronous M0 Stage I-III distant recurrence excluding all 61 full / 45 tri-omic Stage IV M1 synchronous-metastasis patients, pathologic AJCC stage, continuous AGE_AT_DX without age predictors, and strictly cross-modal DNA-only Mut+CNA -> CMS1/CMS4 with zero RNA features); (03-3) Sentence 1 opens with DNA-only models recovering CMS1/CMS4 citing Guinney 2015 and Roelands 2023 before contrasting Fused_DNA vs Plain_Mut on CMS1 (-0.0135, p_boot=0.5549), Fused_TriOmic vs Plain_Clinical on M0 recurrence (-0.1620, p_boot=0.0602), and B=200 matched random panels (random panels reproduce 84.4%/90.6% of DNA30 CMS1/CMS4 gain, 4/4 tasks flagged >=50%); (04-2) zero touch or read of bll_target_gdc, coadread_dfci_2016, ccrcc_sjuh_2023, msk_met_2021, D234/D235 cohorts/patients, GeoMx, EPIC methylation, or CCLE 48 drugs; not changed: zero OrgaSim-Topo geometry (10-3), zero GeoMx (05-3), zero EPIC methylation (06-1), zero Lean #66 module (65 modules on origin/main), zero mechanistic citation of running #316 blend test, and 0/48 CCLE drug overlap.

On coad_silu_2022 (n=281), DNA-only models recover CMS1/CMS4 (Guinney 2015, Roelands 2023), yet Fused_DNA ties Plain_Mut on CMS1 (-0.0135) and Fused_TriOmic trails Plain_Clinical on M0 recurrence (-0.1620). Random panels reproduce 84.4% of DNA30 CMS1 gain, and transductive Stage1-2->3-4 CMS1 ties inductive (0.9364 vs 0.9382, -0.0018).

# Loop D243 Facts -- Exploratory Sidra-LUMC AC-ICAM Colon Cancer (`coad_silu_2022`, `n = 348` RNA / `281` Tri-Omic) Non-Circular M0 Recurrence & Stage, Cross-Modal DNA->CMS1/CMS4 (`03-2`/`03-3`), Matched Random Panels (`10-4`), Cross-Stage Inductive vs Transductive Transfer (`03-1`), and Exact `cov = 0.900` AGE Conformal (`24-4`, `ext/D243`)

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

### 1. Live `coad_silu_2022` Provenance, API Pagination & Strict Target Independence (`15-3`, `03-2`, `04-2`)
- **Fresh Cohort & Strict Isolation (`04-2`):** `coad_silu_2022` (*Colon Cancer, Sidra-LUMC AC-ICAM, Nature Medicine 2023*; Roelands et al.) has `0` prior mentions on `origin/main`. Zero touches or reads of `bll_target_gdc`, `coadread_dfci_2016`, `ccrcc_sjuh_2023`, `msk_met_2021`, `D234`/`D235` held-out patients, GeoMx, EPIC methylation, `OrgaSim-Topo` geometry, or CCLE 48 drugs (`restricted_cohort_reads=0`, `ccle_drug_overlap_count=0`). Exploratory research only (`0` clinical/diagnostic/prognostic/therapeutic claims).
- **Live cBioPortal API Pagination (`User-Agent: Python-urllib/3.11`, `truncated_false_verified = 1`):**
  - `coad_silu_2022`: `allSampleCount=348` = `348` unique patients (`1:1`, all `Primary Tumor` with RNA-seq); `cna=281` and `sequenced=281` overlap identically to yield `n=281` 3-way complete tri-omic (`RNA + GISTIC CNA + WES`) patients.
  - `clinicalDataType=PATIENT` (`pageSize=10000`): `11839` rows (`2` pages). `clinicalDataType=SAMPLE` (`pageSize=10000`): `2583` rows (`1` page).
  - `coad_silu_2022_mutations`: `137527` functional somatic calls across `281` samples and `17638` genes (`9673` protein-coding genes in pool). `coad_silu_2022_gistic`: signed discrete calls `{-2,-1,0,+1,+2}` across `2366` complete fetched protein-coding genes (`1421` shared with WES pool). `coad_silu_2022_rna_seq_mrna`: log2-scale expression across `2177` complete protein-coding genes (`29/30` curated genes present; `AMER1` absent in RNA profile).
- **Strictly Non-Circular Targets & Stage IV (`M1`) Exclusion (`03-2`):** (1) **Metachronous M0 Distant Recurrence (`DISTANT_RECURRENCE_STATUS` `Yes` vs `No` restricted strictly to non-metastatic `AJCC_PATH_STAGE in {1, 2, 3}`):** all `61` full (`39/61 = 63.9%` coded `Yes`) and `45` tri-omic (`29/45 = 64.4%` coded `Yes`) Stage IV (`M1` at diagnosis) patients were excluded from every distant-recurrence endpoint (Part A, Part B, and Part C) specifically to eliminate `03-2` synchronous-metastasis circularity. Resulting strictly `M0` cohorts: full RNA `n=287` (`49` Yes) and tri-omic `n=236` (`42` Yes); (2) `AJCC_PATH_STAGE` (`3-4` vs `1-2`: full `n=348` with `171` Stage 3-4; tri-omic `n=281` with `133` Stage 3-4); (3) Strictly cross-modal DNA-only (`WES Mut` + signed `GISTIC CNA`, **ZERO RNA features**) predicting transcriptomic `CMS1` (`38/281`) and `CMS4` (`61/281`); (4) Continuous `AGE_AT_DX` (`n=281`, excluded from predictors). Exact clinical covariates: M0 Recurrence `Plain_Clinical` (`3` features: `AGE_AT_DX`, `AJCC_PATH_STAGE == '2'`, `AJCC_PATH_STAGE == '3'` with `Stage 1` ref, zero Stage IV); `AJCC_Stage34` `Plain_Clinical` (`1` feature: `AGE_AT_DX`); Part C M0 Recurrence `Plain_Age_Inductive` (`1` feature: `AGE_AT_DX`); Part D `Plain_Clinical_NoAge` (`4` features: `Stage 2`, `Stage 3`, `Stage 4`, `SEX == 'Male'`); Part D shift `Plain_Sex_Inductive` (`1` feature: `SEX == 'Male'`).
- **Split-Half Selection Rule (`10-2`):** Patients sorted by `patientId` and split `50/50` stratified on outcome (`SEED=20261210243`). Half A selects `top_k` (RNA variance rank `[30,100,250,500]`; CNA variance & Mut count rank `[15,30,60,120]`) and L2 penalty `C` in `[0.005..10.0]` via 5-fold stratified inner CV strictly inside Half A; refit on Half A with strictly inductive Half-A standardization; evaluated once on untouched Half B via `B=10000` paired patient-level bootstrap (`11-3`; BH-FDR multiplicity correction `q_bh` per family; zero residual permutations).
- **PSV Integrity (`24-2`):** `ext_d243_coad_silu_2022_triomic_cms_recurrence_and_matched_random_panels_summary.psv` stores `1772` rows (`972` primary `is_control == false`, `800` random-panel draws `is_control == true`, `0` duplicates, `0` NaN/nulls, `library_warnings_captured=0`). Note: 4-decimal table display differences (`round(A,4)-round(B,4)`) can differ from exact unrounded bootstrap deltas by at most `0.0001`.

### 2. Part A (`10-1` + `10-2` + `11-3` + `03-2` + `03-3`): Split-Half `50/50` Evaluation & `10,000`-Draw Paired Bootstrap

| Endpoint (`Half A / Half B`) | Arm | Selected `(k, C)` | Half-A Inner CV AUROC | Half-B AUROC | Half-B Brier |
|---|---|---|---|---|---|
| `DistantRecurrence_M0_TriOmic` (`118/118`) | `Plain_Clinical` | `(3, 2.0)` | `0.6357` | `0.6765` | `0.1397` |
| `DistantRecurrence_M0_TriOmic` (`118/118`) | `Plain_RNA_TopK` | `(500, 0.005)` | `0.6254` | `0.4880` | `0.1508` |
| `DistantRecurrence_M0_TriOmic` (`118/118`) | `Plain_CNA_TopK` | `(30, 10.0)` | `0.5704` | `0.6117` | `0.1662` |
| `DistantRecurrence_M0_TriOmic` (`118/118`) | `Plain_Mut_TopK` | `(120, 10.0)` | `0.5641` | `0.5788` | `0.2417` |
| `DistantRecurrence_M0_TriOmic` (`118/118`) | `Fused_TriOmic` | `(650, 0.005)` | `0.6097` | `0.5145` | `0.1475` |
| `DistantRecurrence_M0_TriOmic` (`118/118`) | `Fused_Clin_TriOmic` | `(653, 0.005)` | `0.5999` | `0.5174` | `0.1471` |
| `DistantRecurrence_M0_FullRNA` (`144/143`) | `Plain_Clinical` | `(3, 2.0)` | `0.6597` | `0.6950` | `0.1323` |
| `DistantRecurrence_M0_FullRNA` (`144/143`) | `Plain_RNA_TopK` | `(250, 0.5)` | `0.5983` | `0.4408` | `0.1878` |
| `DistantRecurrence_M0_FullRNA` (`144/143`) | `Fused_Clin_RNA` | `(253, 0.02)` | `0.5886` | `0.5231` | `0.1447` |
| `AJCC_Stage34_TriOmic` (`141/140`) | `Plain_Clinical` | `(1, 10.0)` | `0.6125` | `0.5227` | `0.2536` |
| `AJCC_Stage34_TriOmic` (`141/140`) | `Plain_RNA_TopK` | `(250, 10.0)` | `0.7031` | `0.5629` | `0.3756` |
| `AJCC_Stage34_TriOmic` (`141/140`) | `Plain_CNA_TopK` | `(120, 0.02)` | `0.5801` | `0.6165` | `0.2424` |
| `AJCC_Stage34_TriOmic` (`141/140`) | `Plain_Mut_TopK` | `(15, 0.005)` | `0.5945` | `0.5703` | `0.2467` |
| `AJCC_Stage34_TriOmic` (`141/140`) | `Fused_TriOmic` | `(385, 0.02)` | `0.6866` | `0.6446` | `0.2405` |
| `AJCC_Stage34_TriOmic` (`141/140`) | `Fused_Clin_TriOmic` | `(386, 0.5)` | `0.6876` | `0.5954` | `0.3137` |
| `AJCC_Stage34_FullRNA` (`175/173`) | `Plain_Clinical` | `(1, 2.0)` | `0.5778` | `0.5537` | `0.2489` |
| `AJCC_Stage34_FullRNA` (`175/173`) | `Plain_RNA_TopK` | `(100, 0.02)` | `0.7315` | `0.6151` | `0.2455` |
| `AJCC_Stage34_FullRNA` (`175/173`) | `Fused_Clin_RNA` | `(101, 0.02)` | `0.6996` | `0.6246` | `0.2433` |
| `CMS1_CrossModal_DNAOnly` (`141/140`) | `Plain_Mut_TopK_DNAOnly` | `(15, 0.02)` | `0.9374` | `0.9269` | `0.0781` |
| `CMS1_CrossModal_DNAOnly` (`141/140`) | `Plain_CNA_TopK_DNAOnly` | `(120, 0.02)` | `0.8443` | `0.8401` | `0.1024` |
| `CMS1_CrossModal_DNAOnly` (`141/140`) | `Fused_DNA_Mut_CNA` | `(135, 0.02)` | `0.9461` | `0.9134` | `0.0753` |
| `CMS4_CrossModal_DNAOnly` (`141/140`) | `Plain_Mut_TopK_DNAOnly` | `(15, 0.005)` | `0.6327` | `0.5708` | `0.1664` |
| `CMS4_CrossModal_DNAOnly` (`141/140`) | `Plain_CNA_TopK_DNAOnly` | `(120, 0.02)` | `0.7323` | `0.7324` | `0.1502` |
| `CMS4_CrossModal_DNAOnly` (`141/140`) | `Fused_DNA_Mut_CNA` | `(135, 0.02)` | `0.6865` | `0.7124` | `0.1506` |

| Endpoint & Paired Bootstrap Contrast (`B = 10,000`, BH-FDR `q_bh`) | `Delta AUROC` (`95% CI`, `p_boot`, `q_bh`) | `Delta Brier` (`95% CI`, `p_boot`, `q_bh`) |
|---|---|---|
| `DistantRecurrence_M0_TriOmic`: `Fused_TriOmic_minus_Plain_Clinical` | `-0.1620` (`[-0.3336, +0.0055]`, `p=0.0602`, `q=0.1236`) | `+0.0078` (`[-0.0092, +0.0253]`, `p=0.3786`, `q=0.3840`) |
| `DistantRecurrence_M0_TriOmic`: `Fused_Clin_TriOmic_minus_Plain_Clinical` | `-0.1591` (`[-0.3275, +0.0064]`, `p=0.0618`, `q=0.1236`) | `+0.0074` (`[-0.0095, +0.0247]`, `p=0.3840`, `q=0.3840`) |
| `DistantRecurrence_M0_TriOmic`: `Fused_TriOmic_minus_Plain_RNA_TopK` | `+0.0265` (`[-0.0105, +0.0645]`, `p=0.1642`, `q=0.2463`) | `-0.0033` (`[-0.0072, +0.0003]`, `p=0.0740`, `q=0.2220`) |
| `DistantRecurrence_M0_TriOmic`: `Fused_TriOmic_minus_Plain_CNA_TopK` | `-0.0972` (`[-0.2940, +0.1061]`, `p=0.3520`, `q=0.4224`) | `-0.0188` (`[-0.0583, +0.0200]`, `p=0.3470`, `q=0.3840`) |
| `DistantRecurrence_M0_TriOmic`: `Fused_TriOmic_minus_Plain_Mut_TopK` | `-0.0643` (`[-0.2708, +0.1437]`, `p=0.5271`, `q=0.5271`) | `-0.0942` (`[-0.1531, -0.0379]`, `p=0.0010`, `q=0.0060`) |
| `DistantRecurrence_M0_TriOmic`: `Plain_RNA_TopK_minus_Plain_Clinical` | `-0.1885` (`[-0.3464, -0.0284]`, `p=0.0188`, `q=0.1128`) | `+0.0111` (`[-0.0059, +0.0286]`, `p=0.2046`, `q=0.3840`) |
| `DistantRecurrence_M0_FullRNA`: `Plain_RNA_TopK_minus_Plain_Clinical` | `-0.2542` (`[-0.4075, -0.1041]`, `p=0.0010`, `q=0.0030`) | `+0.0555` (`[+0.0289, +0.0839]`, `p=0.0002`, `q=0.0003`) |
| `DistantRecurrence_M0_FullRNA`: `Fused_Clin_RNA_minus_Plain_Clinical` | `-0.1719` (`[-0.3168, -0.0274]`, `p=0.0222`, `q=0.0333`) | `+0.0124` (`[-0.0017, +0.0267]`, `p=0.0882`, `q=0.0882`) |
| `DistantRecurrence_M0_FullRNA`: `Fused_Clin_RNA_minus_Plain_RNA_TopK` | `+0.0823` (`[+0.0075, +0.1580]`, `p=0.0336`, `q=0.0336`) | `-0.0431` (`[-0.0632, -0.0252]`, `p=0.0002`, `q=0.0003`) |
| `AJCC_Stage34_TriOmic`: `Fused_TriOmic_minus_Plain_Clinical` | `+0.1218` (`[-0.0048, +0.2500]`, `p=0.0612`, `q=0.1836`) | `-0.0131` (`[-0.0478, +0.0217]`, `p=0.4420`, `q=0.6629`) |
| `AJCC_Stage34_TriOmic`: `Fused_Clin_TriOmic_minus_Plain_Clinical` | `+0.0727` (`[-0.0479, +0.1938]`, `p=0.2328`, `q=0.3492`) | `+0.0601` (`[+0.0028, +0.1180]`, `p=0.0404`, `q=0.0808`) |
| `AJCC_Stage34_TriOmic`: `Fused_TriOmic_minus_Plain_RNA_TopK` | `+0.0817` (`[+0.0016, +0.1600]`, `p=0.0448`, `q=0.1836`) | `-0.1351` (`[-0.1869, -0.0825]`, `p=0.0002`, `q=0.0012`) |
| `AJCC_Stage34_TriOmic`: `Fused_TriOmic_minus_Plain_CNA_TopK` | `+0.0281` (`[-0.0518, +0.1071]`, `p=0.4812`, `q=0.5647`) | `-0.0020` (`[-0.0254, +0.0217]`, `p=0.8591`, `q=0.8591`) |
| `AJCC_Stage34_TriOmic`: `Fused_TriOmic_minus_Plain_Mut_TopK` | `+0.0742` (`[-0.0416, +0.1900]`, `p=0.2132`, `q=0.3492`) | `-0.0063` (`[-0.0362, +0.0257]`, `p=0.6897`, `q=0.8277`) |
| `AJCC_Stage34_TriOmic`: `Plain_RNA_TopK_minus_Plain_Clinical` | `+0.0401` (`[-0.0905, +0.1708]`, `p=0.5647`, `q=0.5647`) | `+0.1220` (`[+0.0555, +0.1878]`, `p=0.0004`, `q=0.0012`) |
| `AJCC_Stage34_FullRNA`: `Plain_RNA_TopK_minus_Plain_Clinical` | `+0.0614` (`[-0.0577, +0.1780]`, `p=0.3126`, `q=0.3126`) | `-0.0034` (`[-0.0306, +0.0239]`, `p=0.8139`, `q=0.8139`) |
| `AJCC_Stage34_FullRNA`: `Fused_Clin_RNA_minus_Plain_Clinical` | `+0.0709` (`[-0.0400, +0.1836]`, `p=0.2122`, `q=0.3126`) | `-0.0057` (`[-0.0319, +0.0204]`, `p=0.6749`, `q=0.8139`) |
| `AJCC_Stage34_FullRNA`: `Fused_Clin_RNA_minus_Plain_RNA_TopK` | `+0.0095` (`[-0.0037, +0.0240]`, `p=0.1710`, `q=0.3126`) | `-0.0023` (`[-0.0057, +0.0013]`, `p=0.2006`, `q=0.6017`) |
| `CMS1_CrossModal_DNAOnly`: `Fused_DNA_Mut_CNA_minus_Plain_Mut_TopK_DNAOnly` | `-0.0135` (`[-0.0584, +0.0225]`, `p=0.5549`, `q=0.5549`) | `-0.0028` (`[-0.0101, +0.0050]`, `p=0.4578`, `q=0.4578`) |
| `CMS1_CrossModal_DNAOnly`: `Fused_DNA_Mut_CNA_minus_Plain_CNA_TopK_DNAOnly` | `+0.0733` (`[+0.0164, +0.1356]`, `p=0.0110`, `q=0.0330`) | `-0.0270` (`[-0.0458, -0.0097]`, `p=0.0014`, `q=0.0042`) |
| `CMS1_CrossModal_DNAOnly`: `Plain_Mut_TopK_DNAOnly_minus_Plain_CNA_TopK_DNAOnly` | `+0.0868` (`[+0.0005, +0.1892]`, `p=0.0492`, `q=0.0738`) | `-0.0243` (`[-0.0440, -0.0056]`, `p=0.0106`, `q=0.0159`) |
| `CMS4_CrossModal_DNAOnly`: `Fused_DNA_Mut_CNA_minus_Plain_Mut_TopK_DNAOnly` | `+0.1417` (`[+0.0582, +0.2302]`, `p=0.0012`, `q=0.0018`) | `-0.0159` (`[-0.0336, +0.0020]`, `p=0.0810`, `q=0.1215`) |
| `CMS4_CrossModal_DNAOnly`: `Fused_DNA_Mut_CNA_minus_Plain_CNA_TopK_DNAOnly` | `-0.0200` (`[-0.0473, +0.0046]`, `p=0.1122`, `q=0.1122`) | `+0.0004` (`[-0.0036, +0.0045]`, `p=0.8405`, `q=0.8405`) |
| `CMS4_CrossModal_DNAOnly`: `Plain_Mut_TopK_DNAOnly_minus_Plain_CNA_TopK_DNAOnly` | `-0.1617` (`[-0.2571, -0.0671]`, `p=0.0006`, `q=0.0018`) | `+0.0163` (`[-0.0007, +0.0335]`, `p=0.0600`, `q=0.1215`) |

### 3. Part B (`10-4` / `#335` / `11-4`): Curated CRC Panel vs `B = 200` Matched Random Panels (`is_control = true`)
- **DNA Stratification (`k = 30/30` `Mut + CNA`, ZERO RNA):** `1391` non-curated shared DNA donors stratified on 5 mutation-count quintiles x `|CNA|>=1` count median (`min_stratum_donor_ratio = 15.78x`; `curated_mean_mut = 37.23` vs `random_mean_mut = 24.44`; `curated_mean_cna = 102.23` vs `random_mean_cna = 105.51`).
- **RNA Stratification (`k = 29/30`, `AMER1` absent in RNA profile):** `2106` non-curated expressed donors (`sd > 0.1`) stratified on 5 expression-mean quintiles x SD median (`min_stratum_donor_ratio = 20.30x`; `curated_mean_expr = 9.9975` vs `random_mean_expr = 9.7897`; `curated_mean_sd = 0.7534` vs `random_mean_sd = 0.7034`). BH-FDR `q_bh` across `4` Part B tests; floor `1/201 = 0.004975` (`06-3`).

| Task (`Half A / Half B`, `k`) | `Curated_CRC` AUROC | `B=200` Random Mean (`SD`) | Rank `/201` (`beats%`) | `p_emp` (`q_bh`) | `matched_null_share_pct` (`#335` / `11-4`) |
|---|---|---|---|---|---|
| `CMS1_DNA30_MatchedRandom` (`141/140`, `k=30`) | `0.9065` | `0.8429` (`0.0343`) | `2/201` (`0.5%`) | `0.009950` (`0.039801`) | `84.4%` (`#335` >=50% flagged; random panels reproduce 84.4% of the gain) |
| `CMS4_DNA30_MatchedRandom` (`141/140`, `k=30`) | `0.6255` | `0.6137` (`0.0533`) | `91/201` (`45.0%`) | `0.452736` (`0.711443`) | `90.6%` (`#335` >=50% flagged; random panels reproduce 90.6% of the gain) |
| `DistantRecurrence_M0_RNA29_MatchedRandom` (`144/143`, `k=29`) | `0.5249` | `0.5527` (`0.0575`) | `143/201` (`71.0%`) | `0.711443` (`0.711443`) | `211.9%` (`#335` >=50% flagged; random panels reproduce 211.9% of the gain) |
| `AJCC_Stage34_RNA29_MatchedRandom` (`175/173`, `k=29`) | `0.5421` | `0.5540` (`0.0289`) | `138/201` (`68.5%`) | `0.686567` (`0.711443`) | `128.3%` (`#335` >=50% flagged; random panels reproduce 128.3% of the gain) |

### 4. Part C (`03-1`): Cross-Stage Transfer — Strictly Inductive vs Explicitly Named Transductive
- **Explicit Transductive Disclosure (`03-1`):** `*_Transductive_TargetZ` arms standardize target-stage features with target-stage unlabeled feature means and SDs before prediction (`Stage I-II -> Stage III-IV` for DNA->`CMS1`; strictly `M0` `Stage I-II -> Stage III` excluding Stage IV for recurrence); strictly inductive `*_Inductive_SourceZ` arms (using ONLY `Stage I-II` means and SDs) are printed directly beside them.

| Scope (`n_src -> n_tgt`) | Arm | Mode | Selected `(k, C)` | Target AUROC | Target Brier |
|---|---|---|---|---|---|
| `CMS1_DNAOnly_Stage12_to_Stage34` (`148->133`) | `Mut_DNAOnly_Inductive_SourceZ` | inductive | `(15, 0.005)` | `0.9334` | `0.0770` |
| `CMS1_DNAOnly_Stage12_to_Stage34` (`148->133`) | `Mut_DNAOnly_Transductive_TargetZ` | **transductive** | `(15, 0.005)` | `0.9328` | `0.0763` |
| `CMS1_DNAOnly_Stage12_to_Stage34` (`148->133`) | `CNA_DNAOnly_Inductive_SourceZ` | inductive | `(120, 0.5)` | `0.7845` | `0.0957` |
| `CMS1_DNAOnly_Stage12_to_Stage34` (`148->133`) | `CNA_DNAOnly_Transductive_TargetZ` | **transductive** | `(120, 0.5)` | `0.7977` | `0.0949` |
| `CMS1_DNAOnly_Stage12_to_Stage34` (`148->133`) | `Fused_DNA_Inductive_SourceZ` | inductive | `(135, 0.02)` | `0.9382` | `0.0610` |
| `CMS1_DNAOnly_Stage12_to_Stage34` (`148->133`) | `Fused_DNA_Transductive_TargetZ` | **transductive** | `(135, 0.02)` | `0.9364` | `0.0637` |
| `DistantRecurrence_M0_Stage12_to_Stage3` (`148->88`) | `Plain_Age_Inductive` | inductive | `(1, 0.5)` | `0.5068` | `0.2190` |
| `DistantRecurrence_M0_Stage12_to_Stage3` (`148->88`) | `RNA_Inductive_SourceZ` | inductive | `(30, 0.02)` | `0.5365` | `0.2192` |
| `DistantRecurrence_M0_Stage12_to_Stage3` (`148->88`) | `RNA_Transductive_TargetZ` | **transductive** | `(30, 0.02)` | `0.5345` | `0.2216` |
| `DistantRecurrence_M0_Stage12_to_Stage3` (`148->88`) | `Fused_TriOmic_Inductive_SourceZ` | inductive | `(210, 0.005)` | `0.5996` | `0.2086` |
| `DistantRecurrence_M0_Stage12_to_Stage3` (`148->88`) | `Fused_TriOmic_Transductive_TargetZ` | **transductive** | `(210, 0.005)` | `0.6016` | `0.2174` |

| Cross-Stage Paired Bootstrap Contrast (`B = 10,000`, BH-FDR `q_bh`) | `Delta AUROC` (`95% CI`, `p_boot`, `q_bh`) | `Delta Brier` (`95% CI`, `p_boot`, `q_bh`) |
|---|---|---|
| `CMS1_DNAOnly_Stage12_to_Stage34`: `Fused_DNA_Transductive_TargetZ_minus_Fused_DNA_Inductive_SourceZ` | `-0.0018` (`[-0.0115, +0.0060]`, `p=0.7701`, `q=0.9859`) | `+0.0027` (`[-0.0036, +0.0094]`, `p=0.4156`, `q=0.6926`) |
| `CMS1_DNAOnly_Stage12_to_Stage34`: `Mut_DNAOnly_Transductive_TargetZ_minus_Mut_DNAOnly_Inductive_SourceZ` | `-0.0006` (`[-0.0048, +0.0030]`, `p=0.9929`, `q=0.9929`) | `-0.0006` (`[-0.0042, +0.0027]`, `p=0.7359`, `q=0.7359`) |
| `CMS1_DNAOnly_Stage12_to_Stage34`: `CNA_DNAOnly_Transductive_TargetZ_minus_CNA_DNAOnly_Inductive_SourceZ` | `+0.0132` (`[-0.0034, +0.0314]`, `p=0.1266`, `q=0.3165`) | `-0.0008` (`[-0.0049, +0.0036]`, `p=0.7063`, `q=0.7359`) |
| `CMS1_DNAOnly_Stage12_to_Stage34`: `Fused_DNA_Inductive_SourceZ_minus_Mut_DNAOnly_Inductive_SourceZ` | `+0.0048` (`[-0.0260, +0.0380]`, `p=0.7887`, `q=0.9859`) | `-0.0160` (`[-0.0319, -0.0017]`, `p=0.0256`, `q=0.0640`) |
| `CMS1_DNAOnly_Stage12_to_Stage34`: `Fused_DNA_Inductive_SourceZ_minus_CNA_DNAOnly_Inductive_SourceZ` | `+0.1537` (`[+0.0462, +0.2832]`, `p=0.0010`, `q=0.0050`) | `-0.0347` (`[-0.0605, -0.0128]`, `p=0.0010`, `q=0.0050`) |
| `DistantRecurrence_M0_Stage12_to_Stage3`: `RNA_Transductive_TargetZ_minus_RNA_Inductive_SourceZ` | `-0.0020` (`[-0.0140, +0.0096]`, `p=0.7939`, `q=0.7999`) | `+0.0024` (`[+0.0006, +0.0044]`, `p=0.0088`, `q=0.0220`) |
| `DistantRecurrence_M0_Stage12_to_Stage3`: `Fused_TriOmic_Transductive_TargetZ_minus_Fused_TriOmic_Inductive_SourceZ` | `+0.0020` (`[-0.0107, +0.0137]`, `p=0.7681`, `q=0.7999`) | `+0.0088` (`[+0.0026, +0.0153]`, `p=0.0046`, `q=0.0220`) |
| `DistantRecurrence_M0_Stage12_to_Stage3`: `Fused_TriOmic_Inductive_SourceZ_minus_RNA_Inductive_SourceZ` | `+0.0632` (`[-0.0953, +0.2214]`, `p=0.4322`, `q=0.7999`) | `-0.0106` (`[-0.0242, +0.0021]`, `p=0.1038`, `q=0.1730`) |
| `DistantRecurrence_M0_Stage12_to_Stage3`: `RNA_Inductive_SourceZ_minus_Plain_Age_Inductive` | `+0.0296` (`[-0.1945, +0.2466]`, `p=0.7999`, `q=0.7999`) | `+0.0001` (`[-0.0147, +0.0159]`, `p=0.9947`, `q=0.9947`) |
| `DistantRecurrence_M0_Stage12_to_Stage3`: `Fused_TriOmic_Inductive_SourceZ_minus_Plain_Age_Inductive` | `+0.0928` (`[-0.0720, +0.2611]`, `p=0.2728`, `q=0.7999`) | `-0.0105` (`[-0.0254, +0.0035]`, `p=0.1506`, `q=0.1882`) |

### 5. Part D (`24-4` + `03-1`): Exact Matched `cov = 0.900` Split-Conformal on `AGE_AT_DX` (18-Point `ALPHA_GRID` `[0.01..0.48]`)
- All `12/12` curves satisfy strict pairwise non-increasing width monotonicity (`grid_monotone_ok = 1`) and `12/12` satisfy strict `cov = 0.900` bracketing (`bracket_ok = 1`, zero extrapolation). `matched_w_over_marg = matched_width(arm at 0.900) / matched_width(C0 at 0.900)`.

| Scope (`tr/cal/te`) | Arm | Ext `R^2` (`Spearman`) | `nom_010` (`cov`, `w`, `wink`, `W/Marg`) | `cov=0.900` (`matched_w`, `matched_wink`, `W/Marg`, `dWink_vs_C0`, `brk`) |
|---|---|---|---|---|
| `AGE_Within_SplitHalf_TriOmic` (`95/46/140`) | `C0_NoModel_Marginal` | `-0.0000` (`+0.0000`) | `0.9500, 40.3158, 49.8872, 1.0000` | `33.6842, 41.9507, 1.0000, +0.0000, 1` |
| `AGE_Within_SplitHalf_TriOmic` (`95/46/140`) | `Plain_Clinical_NoAge` | `-0.0000` (`+0.0863`) | `0.9500, 40.3183, 49.8884, 1.0001` | `35.6816, 44.2692, 1.0593, +2.3185, 1` |
| `AGE_Within_SplitHalf_TriOmic` (`95/46/140`) | `Plain_Mut60` | `-0.0000` (`-0.0511`) | `0.9500, 40.3186, 49.8870, 1.0001` | `35.6847, 44.2688, 1.0594, +2.3180, 1` |
| `AGE_Within_SplitHalf_TriOmic` (`95/46/140`) | `Plain_CNA60` | `-0.1582` (`-0.1251`) | `0.9500, 47.1266, 55.0741, 1.1689` | `38.3879, 47.8674, 1.1396, +5.9166, 1` |
| `AGE_Within_SplitHalf_TriOmic` (`95/46/140`) | `Plain_RNA250` | `-0.0710` (`-0.0451`) | `0.9286, 40.7820, 51.2288, 1.0116` | `36.9568, 46.1522, 1.0972, +4.2015, 1` |
| `AGE_Within_SplitHalf_TriOmic` (`95/46/140`) | `Fused_TriOmic` | `-0.1512` (`-0.1019`) | `0.9357, 46.4457, 55.0101, 1.1520` | `38.2500, 50.2805, 1.1355, +8.3298, 1` |
| `AGE_Shift_Stage12_to_Stage34_TriOmic` (`100/48/133`) | `C0_NoModel_Marginal` | `-0.0653` (`+0.0000`) | `0.7970, 29.7000, 59.8955, 1.0000` | `50.3090, 69.7864, 1.0000, +0.0000, 1` |
| `AGE_Shift_Stage12_to_Stage34_TriOmic` (`100/48/133`) | `Plain_Sex_Inductive` | `-0.0653` (`-0.0465`) | `0.7970, 29.7004, 59.8952, 1.0000` | `50.3094, 69.7865, 1.0000, +0.0001, 1` |
| `AGE_Shift_Stage12_to_Stage34_TriOmic` (`100/48/133`) | `RNA250_Inductive_SourceZ` | `-0.0652` (`+0.0801`) | `0.7895, 29.8044, 59.7918, 1.0035` | `51.4169, 70.1536, 1.0220, +0.3672, 1` |
| `AGE_Shift_Stage12_to_Stage34_TriOmic` (`100/48/133`) | `RNA250_Transductive_TargetZ` | `-0.0649` (`+0.0741`) | `0.7970, 29.8044, 59.7700, 1.0035` | `51.4169, 70.1352, 1.0220, +0.3487, 1` |
| `AGE_Shift_Stage12_to_Stage34_TriOmic` (`100/48/133`) | `Fused_TriOmic_Inductive_SourceZ` | `-0.1431` (`+0.0998`) | `0.8797, 36.9123, 59.0028, 1.2428` | `39.7747, 61.0298, 0.7906, -8.7566, 1` |
| `AGE_Shift_Stage12_to_Stage34_TriOmic` (`100/48/133`) | `Fused_TriOmic_Transductive_TargetZ` | `-0.0932` (`+0.0880`) | `0.8872, 36.9123, 56.7401, 1.2428` | `39.1651, 58.3476, 0.7785, -11.4389, 1` |

| `AGE_AT_DX` Paired Bootstrap Contrast (`B = 10,000`, BH-FDR `q_bh`) | `Delta R^2` (`95% CI`, `p_boot`, `q_bh`) | `Delta nom_010 Winkler` (`95% CI`, `p_boot`, `q_bh`) | `Delta matched W/Marg` |
|---|---|---|---|
| `AGE_Within_SplitHalf_TriOmic`: `Plain_RNA250_minus_Plain_Clinical_NoAge` | `-0.0710` (`[-0.1636, +0.0104]`, `p=0.0914`, `q=0.0914`) | `+1.3404` (`[-0.8073, +3.4078]`, `p=0.2054`, `q=0.2054`) | `+0.0379` |
| `AGE_Within_SplitHalf_TriOmic`: `Fused_TriOmic_minus_Plain_RNA250` | `-0.0801` (`[-0.1623, -0.0063]`, `p=0.0360`, `q=0.0480`) | `+3.7814` (`[+1.3557, +5.5974]`, `p=0.0054`, `q=0.0072`) | `+0.0384` |
| `AGE_Within_SplitHalf_TriOmic`: `Fused_TriOmic_minus_Plain_Clinical_NoAge` | `-0.1511` (`[-0.2745, -0.0487]`, `p=0.0028`, `q=0.0056`) | `+5.1218` (`[+2.8695, +7.0603]`, `p=0.0002`, `q=0.0004`) | `+0.0763` |
| `AGE_Within_SplitHalf_TriOmic`: `Fused_TriOmic_minus_C0_NoModel_Marginal` | `-0.1511` (`[-0.2750, -0.0491]`, `p=0.0020`, `q=0.0056`) | `+5.1229` (`[+2.9491, +7.0681]`, `p=0.0002`, `q=0.0004`) | `+0.1355` |
| `AGE_Shift_Stage12_to_Stage34_TriOmic`: `RNA250_Transductive_TargetZ_minus_RNA250_Inductive_SourceZ` | `+0.0004` (`[+0.0001, +0.0006]`, `p=0.0074`, `q=0.0111`) | `-0.0218` (`[-0.0381, -0.0059]`, `p=0.0064`, `q=0.0096`) | `+0.0000` |
| `AGE_Shift_Stage12_to_Stage34_TriOmic`: `Fused_TriOmic_Transductive_TargetZ_minus_Fused_TriOmic_Inductive_SourceZ` | `+0.0499` (`[+0.0203, +0.0822]`, `p=0.0024`, `q=0.0072`) | `-2.2626` (`[-3.4723, -1.1463]`, `p=0.0002`, `q=0.0006`) | `-0.0121` |
| `AGE_Shift_Stage12_to_Stage34_TriOmic`: `Fused_TriOmic_Inductive_SourceZ_minus_C0_NoModel_Marginal` | `-0.0778` (`[-0.1884, +0.0106]`, `p=0.0874`, `q=0.0874`) | `-0.8927` (`[-6.0317, +3.9621]`, `p=0.7345`, `q=0.7345`) | `-0.2094` |

## Opposite findings

1. **Plain Clinical M0 Stage + Age Beats Omic and Tri-Omic Fusion Models on Strictly Non-Metastatic (`M0` Stage I-III) Distant Recurrence (`10-1`, `03-2`):** After excluding all Stage IV `M1` patients, on `DistantRecurrence_M0_TriOmic` (`n=236`), `Plain_Clinical` (`AGE_AT_DX`, `Stage 2`, `Stage 3`) reaches Half-B `AUROC = 0.6765` (`Brier = 0.1397`), whereas `Fused_TriOmic` drops to `0.5145` (`Delta = -0.1620`, `95% CI [-0.3336, +0.0055]`, `p_boot = 0.0602`, `q_bh = 0.1236`) and `Plain_RNA_TopK` drops to `0.4880` (`Delta = -0.1885`, `p_boot = 0.0188`). On Full RNA M0 (`n=287`), `Plain_Clinical` (`0.6950`) beats BOTH `Plain_RNA_TopK` (`0.4408`, `Delta = -0.2542`, `p_boot = 0.0010`, `q_bh = 0.0030`) and `Fused_Clin_RNA` (`0.5231`, `Delta = -0.1719`, `p_boot = 0.0222`). On `AJCC_Stage34`, `Fused_TriOmic - Plain_Clinical` (`+0.1218`, `p_boot = 0.0612`, `q_bh = 0.1836`) straddles zero.
2. **DNA Fusion (`Mut + CNA`) Fails to Beat the Stronger Single DNA Modality on Both `CMS1` and `CMS4` (`10-1`):** Although DNA-only models cleanly recover `CMS1` and `CMS4` without RNA features (Guinney et al. 2015; Roelands et al. 2023), `Fused_DNA_Mut_CNA` ties `Plain_Mut_TopK_DNAOnly` on `CMS1` (`0.9134` vs `0.9269`, `Delta = -0.0135`, `p_boot = 0.5549`) and ties/trails `Plain_CNA_TopK_DNAOnly` on `CMS4` (`0.7124` vs `0.7324`, `Delta = -0.0200`, `p_boot = 0.1122`, while beating `Plain_Mut` on `CMS4` by `+0.1417`, `p_boot = 0.0012`).
3. **Matched Random Panels Trigger `#335` (`>= 50%`) Across All 4 of 4 Tasks (`10-4` / `11-4`):** Even where `Curated_CRC` (`DNA30`) ranks `2/201` on `CMS1` (`0.9065` vs random mean `0.8429`, `p_emp = 0.009950`, `q_bh = 0.039801`, `0.5%` beat curated), random panels reproduce 84.4% of the gain because genome-wide MSI hypermutation and diploidy permeate random exome sets. On `CMS4_DNA30`, random panels reproduce 90.6% of the gain (`0.6255` vs `0.6137`, `p_emp = 0.452736`, `45.0%` beat curated). On RNA (`k=29`, `AMER1` absent), `Curated_CRC` trails random panels on BOTH strictly M0 `DistantRecurrence` (`0.5249` vs `0.5527`, `71.0%` beat curated, `211.9%` share) and `AJCC_Stage34` (`0.5421` vs `0.5540`, `68.5%` beat curated, `128.3%` share).
4. **Cross-Stage Transfer: Transductive Target Standardization Adds Zero Benefit on Classification (`03-1`):** On `Stage I-II -> Stage III-IV` DNA->`CMS1`, `Fused_DNA_Transductive_TargetZ` (`0.9364`) ties strictly inductive `Fused_DNA_Inductive_SourceZ` (`0.9382`, `Delta = -0.0018`, `p_boot = 0.7701`). On strictly M0 `Stage I-II -> Stage III` recurrence (`148 -> 88`), `Fused_TriOmic` (`0.6016` transductive vs `0.5996` inductive, `Delta = +0.0020`, `p_boot = 0.7681`) and `RNA` (`0.5345` vs `0.5365`, `p_boot = 0.7939`) both fail to beat `Plain_Age_Inductive` (`0.5068`, `p_boot = 0.2728`).
5. **Within-Cohort `AGE_AT_DX` Conformal Envelopes Widen Under Omic Predictors (`W/Marg > 1.05`), and Cross-Stage `W/Marg < 1.0` Is a Calibration-Tail Artifact (`24-4`):** Within-cohort (`n=281`), all omic arms have `R^2 <= 0.0000` and widen matched `cov=0.900` intervals (`W/Marg = 1.0593..1.1396`; `Fused_TriOmic` vs `C0`: `Delta_R2 = -0.1511`, `p_boot = 0.0020`, `Delta_nom010_Winkler = +5.1229`, `p_boot = 0.0002`). Under `Stage I-II -> Stage III-IV` shift, every arm remains negative-`R^2` (`-0.1431` inductive / `-0.0932` transductive vs `C0` `-0.0653`); apparent `Fused_TriOmic` `matched_w_over_marg` narrowing (`0.7906` inductive / `0.7785` transductive) reflects `C0_NoModel_Marginal`'s sharp finite-sample tail jump from `nom_010` (`cov=0.7970`, `width=29.7000`) to `cov=0.900` (`matched_width=50.3090`), whereas `Fused_TriOmic`'s noisier calibration residuals already started wider (`nom_010_width=36.9123`, `nom_010_w_over_marg=1.2428`).

## Exploratory

All outputs in `ext_d243_coad_silu_2022_triomic_cms_recurrence_and_matched_random_panels_results.json`, `ext_d243_coad_silu_2022_triomic_cms_recurrence_and_matched_random_panels_summary.psv`, and `ext_d243_coad_silu_2022_triomic_cms_recurrence_and_matched_random_panels_facts.md` (under `results/`) are `not human-checked` exploratory research artifacts on live `coad_silu_2022` (`cpu_only`, runtime `158.57s`). Zero clinical, diagnostic, prognostic, or therapeutic claims; zero NHANES; `0/48` CCLE drugs; zero touch of `bll_target_gdc`, `coadread_dfci_2016`, `ccrcc_sjuh_2023`, `msk_met_2021`, `D234`/`D235` cohorts, GeoMx, or EPIC methylation (`04-2`); zero `OrgaSim-Topo` geometry (`10-3`); zero new Lean module (`65` modules on `origin/main`). Embedded verifier (`102` lines `<= 115`, sha256 `d58d99f89d35a966...`) receipts: live `VERIFIER: PASS (live_coad_silu_2022; n=348; triomic=281; m0_tri=236; psv=1772; prim_checked=972; ctrl_series=4; max_diff=4.44e-16)`; offline `VERIFIER: PASS (offline_verified; n=348; triomic=281; m0_tri=236; psv=1772; prim_checked=972; ctrl_series=4; max_diff=4.44e-16)`.

## Corrections after review

*Review round REV-2026-12-10-06, 2026-12-10, by a language model (Claude) in the main session. Not human-checked.*

- **Checked at source (live cBioPortal, 2026-12-10), all correct:**
  - `allSampleCount = 348`; `cna` and `sequenced` lists `281`;
  - AJCC stage IV `61`, of which `39` have distant recurrence `Yes` (both excluded as stated);
  - `CMS1 = 43` of 348.
- **Recomputed from the PSV draws:**
  - null means `0.8429` (CMS1) and `0.6137` (CMS4), correct;
  - CMS1 rank `2/201`, correct;
  - CMS4 rank `91/201` is also correct: one random draw ties the curated value exactly (`0.625454…`). With the rounded `0.6255` it looks like `90`.
- **Honest reading:**
  - the curated DNA panel beats matched random panels for CMS1 (`p = 0.010`), but random panels still reproduce `84 %` of the gain;
  - for CMS4 the curated panel is not distinguishable from random (`p = 0.45`);
  - for M0 distant recurrence, omics do not beat clinical stage.
- **Not re-run:** the model fits, the bootstrap and the conformal part.
