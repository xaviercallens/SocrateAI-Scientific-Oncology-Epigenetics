Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-10
Not reviewed by a human (not human-checked).
> **Feedback read:** REV-2026-12-10-02 (02-1, carrying REV-2026-12-10-01: 01-1; REV-2026-12-09-12: 12-1; REV-2026-12-09-11: 11-1..11-5) — changed: on live `acc_2019` (`n=924` deduplicated patients, `n=896` TMB, `0/4,675` D235 v3 held-out overlap), `Curated_30` (excluding `MYB/MYBL1/NFIB`) trails `B=200` random panels on `MYB/MYBL1` SV (`0.5789` vs `0.6076`, `p_emp=0.885572`, share `136.3%`) and non-tautological `CNA30_Only` TMB (`+0.0332` vs `+0.0818`, share `246.7%`), while beating on `log1p(TMB)` over `Study_Only` (`+0.1863` vs `+0.0534`, share `28.7%`, partial `Mut30`-in-TMB numerator overlap); 10,000-draw paired bootstrap vs `Study_Only` ties on SV (`+0.0349`, `p_boot=0.2092`) and beats it on CV TMB (`+0.1905`, `W/Marg=0.5389` vs `0.6404`, partial `Mut30`-in-TMB overlap) while LOSO TMB coverage collapses (`bracket_ok=0` in `3/5` DATA_SOURCE and `4/5` STUDY arms); not changed: zero OrgaSim-Topo geometry (10-3), zero GeoMx (05-3), zero 3rd EPIC methylation cohort (06-1; D226 AML passes the registered gate with a small margin: +0.0137 AUROC over random, the matched null keeps 96.7 %), zero Lean #66 module (65 modules on origin/main after D225), zero touch of D234's 3 cohorts or D235's 4,675 held-out patients (11-2), zero mechanistic citation of the running #316 blend test (06-4), and 0/48 CCLE drugs (23-3).

On `acc_2019` (`n=924`/`n=896`), `Curated_30` trails random panels on `MYB/MYBL1` SV (`0.5789` vs `0.6076`, `136.3%`) and beats them over `Study_Only` on TMB (`+0.1863` vs `+0.0534`, `28.7%`, partial `Mut30`-in-TMB overlap). Fusion ties `Study_Only` on SV (`+0.0349`, `p_boot=0.2092`) and beats it on TMB (`+0.1905`, `W/Marg=0.5389` vs `0.6404`).

# Loop D241 Facts -- Exploratory ACC 2019 Multi-Study Non-Circular `MYB/MYBL1` SV & Genomic Instability (`log1p(TMB)` / `FGA`), Random 30-Gene Panels (`10-4`), 10,000-Draw Paired Bootstrap (`10-1`/`11-3`), and CV + LOSO Conformal Audit (`24-4`, `ext/D241`)

## Rule commit seen: `45edd94dce85da07b06a0a296df59922ceab9835`
- Parent commit on `origin/main` (`45edd94`, `65` Lean modules after `D225`; zero new Lean modules added here). Unmerged feedback rounds `REV-2026-12-10-02`, `REV-2026-12-10-01`, `REV-2026-12-09-12`, and `REV-2026-12-09-11` were read from `origin/feedback/REV-*` and are cited in prose only.

## Files opened
- `INSTRUCTIONS.md`
- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`
- `results/ext_d235_orgagemma_v5_prereg_and_random_panel_null_audit.json`
- `results/ext_d236_aml_stjude_2024_panel_vs_random_and_multiomic_conformal.json`
- `results/ext_d237_ccle_2025_chromosomal_instability_baseline_null_random_panels.json`
- `results/review-feedback/FEEDBACK-REV-2026-12-06-02.md`

## Search record

### 1. Live `acc_2019` Multi-Study Provenance, API Scope & Zero `D235` Overlap (`15-3`, `10-3`, `11-2`)
- **Non-`OrgaSim-Topo` & Fresh Cohort Boundary:** `acc_2019` (*Adenoid Cystic Carcinoma, Multi-study 2019*) has `0` prior mentions on `origin/main`. Zero Ricci curvature, Hodge, Sheaf, FGW-OT, GeoMx, or EPIC methylation (`10-3`). `0/48` CCLE drugs (`23-3`). Exploratory research only (`0` clinical/diagnostic/prognostic/dosing claims).
- **Zero `D235` Held-Out MSK-MET Overlap (`11-2`):** Of `94` `P-*` patients in `acc_2019`, `88` appear in `msk_met_2021`, all `88` annotated as `Salivary Gland Cancer` (`Adenoid Cystic Carcinoma`), so `0` fall in `D235`'s 18 primary cancer types (`0` overlap with `D235`'s `4,675` held-out MSK-MET patients; `0` DMETS outcomes read).
- **Live cBioPortal API Pagination (`User-Agent: Python-urllib/3.11`, `truncated_false_verified = 1`):**
  - `acc_2019`: `allSampleCount=1049` (`1045` unique patients; `1049` sequenced, `928` CNA, `1049` SV). `clinicalDataType=PATIENT` (`pageSize=10000`, `pageNumber=0`): `4682` rows (`1` page); `clinicalDataType=SAMPLE` (`pageSize=10000`, `pageNumber=0`): `6716` rows (`1` page).
  - **Deterministic Deduplication (`cna & seq & sv`, prefer `Primary`, sorted `sampleId`):** `n=924` unique patients (`MYB/MYBL1` SV positives `n=168`; non-`MYB/MYBL1` SV indicator `n=69`). Continuous targets: `log1p(TMB_NONSYNONYMOUS)` `n=896` (`Foundation Medicine=730`, `MSK=72`, `MSK-IMPACT=94` across `4` `STUDY`s) and `FRACTION_GENOME_ALTERED` (`FGA`) `n=154` (`MSK=60`, `MSK-IMPACT=94`, missing in Foundation Medicine).
  - **Strict Non-Circularity:** `MYB`, `MYBL1`, and `NFIB` are excluded from all predictors and from the `398`-gene `>=5`-alteration universe (`368` non-curated donors).
  - **PSV Integrity (`21-3`, `24-1`, `24-2`):** `ext_d241_acc_2019_multistudy_sv_cna_baseline_null_and_random_panels_summary.psv` stores `1623` rows (`623` primary `is_control == false`, `1000` control draws `is_control == true`, `0` duplicates, `0` NaN/nulls, `library_warnings_captured=0`).

### 2. Part A (`10-4` `LL-16`): `Curated_30` vs `B = 200` Frequency-Matched Random 30-Gene Panels
- **Frequency Stratification:** `398` non-`MYB/MYBL1/NFIB` genes (`>=5` Mut or `+/-2` CNA alterations across `n=924`) stratified into `5` alteration-frequency quintiles (`min_stratum_donor_ratio=2.24x` in Q5; `curated_mean_alts=63.77` vs `random_mean_alts=27.49`). Floor = `1/201 = 0.004975` (unrankable ties, `06-3`); BH-FDR multiplicity correction `q_bh` across `5` Part A tests.

| Task (5-Fold Stratified CV) | `n` | Metric | `Curated_30` Obs | `B=200` Random Mean (SD) | Rank `/201` | `p_emp` (`q_bh`) | `matched_null_share_pct` (`11-4` / `#335`) |
|---|---|---|---|---|---|---|---|
| `MYB_MYBL1_SV_AUROC` | `924` | `auroc` | `0.5789` | `0.6076` (`0.0245`) | `178/201` | `0.885572` (`0.970149`) | `136.3%` (`#335` >=50% flagged) |
| `log1p_TMB_R2_Mut30_CNA30` | `896` | `r2` | `+0.4021` | `+0.2577` (`0.0198`) | `1/201` | `0.004975` (`0.012438`) | `64.1%` (`#335` >=50% flagged; nearly two-thirds of gain) |
| `log1p_TMB_R2_CNA30_Only` | `896` | `r2` | `+0.0332` | `+0.0818` (`0.0205`) | `195/201` | `0.970149` (`0.970149`) | `246.7%` (`#335` >=50% flagged) |
| `log1p_TMB_DeltaR2_Over_Study` | `896` | `delta_r2` | `+0.1863` | `+0.0534` (`0.0099`) | `1/201` | `0.004975` (`0.012438`) | `28.7%` (`< 35%`) |
| `FGA_R2_Mut30_CNA30` | `154` | `r2` | `-0.0199` | `-0.0311` (`0.0209`) | `58/201` | `0.288557` (`0.480929`) | `100.0%` (clamped: `obs <= 0`, `#335` >=50% flagged) |

### 3. Part B (`10-1` + `11-3` + `24-4`): Multi-Omic Fusion vs Single-Modality & `Study_Only` Baselines (`10,000`-Draw Paired Bootstrap)
- **Non-Circular `MYB/MYBL1` SV Prediction (`n = 924`, `168` positives, 5-fold stratified CV + `DATA_SOURCE` LOSO):**

| Arm (`MYB/MYBL1` SV, `n = 924`) | 5-Fold `OOF AUROC` | 5-Fold `OOF Brier` | LOSO Pooled `AUROC` (`Brier`) |
|---|---|---|---|
| `Study_Only` | `0.6368` | `0.1306` | `0.3416` (`0.2279`) |
| `Plain_Mut30_Only` | `0.5640` | `0.1503` | `0.4096` (`0.2653`) |
| `Plain_CNA30_Only` | `0.5028` | `0.1478` | `0.3509` (`0.2145`) |
| `Fused_Mut30_CNA30` | `0.5789` | `0.1498` | `0.4165` (`0.2656`) |
| `Fused_Study_Mut30_CNA30` | `0.6716` | `0.1363` | `NA (uses Study_Only)` |

| SV Paired Bootstrap Contrast (`10,000` draws, BH-FDR `q_bh4`) | `Delta AUROC` (95% Boot CI, `p_boot`, `q_bh4`) | `Delta Brier` (95% Boot CI, `p_boot`, `q_bh4`) |
|---|---|---|
| `Fused_Mut30_CNA30 - Plain_Mut30_Only` | `+0.0150` (`[-0.0117, +0.0422]`, `p=0.2700`, `q=0.2700`) | `-0.0005` (`[-0.0062, +0.0050]`, `p=0.8629`, `q=0.8629`) |
| `Fused_Mut30_CNA30 - Plain_CNA30_Only` | `+0.0761` (`[+0.0182, +0.1335]`, `p=0.0108`, `q=0.0216`) | `+0.0020` (`[-0.0029, +0.0068]`, `p=0.4130`, `q=0.5506`) |
| `Fused_Study_Mut30_CNA30 - Study_Only` | `+0.0349` (`[-0.0186, +0.0881]`, `p=0.2092`, `q=0.2700`) | `+0.0057` (`[-0.0008, +0.0122]`, `p=0.0818`, `q=0.1636`) |
| `Fused_Study_Mut30_CNA30 - Plain_Mut30_Only` | `+0.1076` (`[+0.0656, +0.1498]`, `p=0.0002`, `q=0.0008`) | `-0.0140` (`[-0.0234, -0.0046]`, `p=0.0032`, `q=0.0128`) |

- **Matched `cov = 0.900` Conformal Envelopes (`ALPHA_GRID` `[0.01..0.48]`, `bracket_ok = 1` & strict monotonicity across ALL rows below):**

| Scope & Target | Arm | `R^2` (`Spearman`) | `nom_010` (`cov`, `w`, `wink`, `W/Marg`) | `cov=0.900` (`matched_w`, `matched_wink`, `W/Marg`, `dWink_vs_C0`) |
|---|---|---|---|---|
| `log1p(TMB) 5-Fold CV (n=896)` | `C0_NoModel_Marginal` | `-0.0009` (`+0.0000`) | `0.9074, 2.2731, 2.6957, 1.0000` | `2.2353, 2.6635, 1.0000, +0.0000` |
| `log1p(TMB) 5-Fold CV (n=896)` | `Study_Only` | `+0.4907` (`+0.3536`) | `0.9118, 1.4585, 2.1082, 0.6416` | `1.4316, 2.0679, 0.6404, -0.5956` |
| `log1p(TMB) 5-Fold CV (n=896)` | `Plain_Mut30_Only` | `+0.3934` (`+0.6366`) | `0.9051, 1.8064, 2.2287, 0.7947` | `1.7810, 2.2099, 0.7968, -0.4536` |
| `log1p(TMB) 5-Fold CV (n=896)` | `Plain_CNA30_Only` | `+0.0332` (`+0.0000`) | `0.9062, 2.2310, 2.9612, 0.9815` | `2.1897, 2.9282, 0.9796, +0.2647` |
| `log1p(TMB) 5-Fold CV (n=896)` | `Fused_CNA30_SV` | `+0.0960` (`+0.1677`) | `0.8996, 2.1046, 2.7888, 0.9259` | `2.1079, 2.7917, 0.9430, +0.1281` |
| `log1p(TMB) 5-Fold CV (n=896)` | `Fused_Mut30_CNA30_SV` | `+0.4530` (`+0.6631`) | `0.9040, 1.6695, 2.1348, 0.7344` | `1.6447, 2.1169, 0.7358, -0.5466` |
| `log1p(TMB) 5-Fold CV (n=896)` | `Fused_Study_Mut30_CNA30_SV` | `+0.6812` (`+0.7366`) | `0.9074, 1.2348, 1.6369, 0.5432` | `1.2046, 1.6130, 0.5389, -1.0505` |
| `FGA 5-Fold CV (n=154)` | `C0_NoModel_Marginal` | `-0.0202` (`+0.0000`) | `0.8961, 0.3968, 0.5847, 1.0000` | `0.4240, 0.6199, 1.0000, +0.0000` |
| `FGA 5-Fold CV (n=154)` | `Study_Only` | `+0.0205` (`+0.0774`) | `0.9156, 0.3679, 0.6725, 0.9270` | `0.3057, 0.5959, 0.7211, -0.0240` |
| `FGA 5-Fold CV (n=154)` | `Plain_Mut30_Only` | `-0.0201` (`-0.1604`) | `0.9221, 0.4087, 0.7041, 1.0300` | `0.3307, 0.6135, 0.7800, -0.0063` |
| `FGA 5-Fold CV (n=154)` | `Plain_CNA30_Only` | `-0.0201` (`-0.2083`) | `0.9221, 0.4198, 0.7104, 1.0580` | `0.3340, 0.6139, 0.7877, -0.0060` |
| `FGA 5-Fold CV (n=154)` | `Fused_Mut30_CNA30_SV` | `-0.0173` (`-0.1702`) | `0.9221, 0.3958, 0.7003, 0.9974` | `0.3196, 0.6114, 0.7538, -0.0084` |
| `FGA LOSO (n=154)` | `C0_NoModel_Marginal` | `-0.1727` (`+0.0000`) | `0.8571, 0.3365, 0.7685, 1.0000` | `0.4494, 1.5312, 1.0000, +0.0000` |
| `FGA LOSO (n=154)` | `Study_Only` | `-0.1727` (`-0.2365`) | `0.8831, 0.3552, 0.8095, 1.0556` | `0.5435, 1.0504, 1.2095, -0.4808` |
| `FGA LOSO (n=154)` | `Plain_Mut30_Only` | `-0.1727` (`-0.1613`) | `0.8831, 0.3660, 0.8158, 1.0876` | `0.5380, 1.0278, 1.1973, -0.5034` |
| `FGA LOSO (n=154)` | `Plain_CNA30_Only` | `-0.2884` (`-0.2628`) | `0.8636, 0.3648, 0.8670, 1.0841` | `0.5316, 1.0331, 1.1831, -0.4981` |
| `FGA LOSO (n=154)` | `Fused_Mut30_CNA30_SV` | `-0.1868` (`-0.1731`) | `0.8896, 0.3748, 0.8089, 1.1137` | `0.5375, 1.0155, 1.1962, -0.5157` |

- **10,000-Draw Paired Bootstrap Contrasts for `log1p(TMB)` & `FGA` (`95% CI`, `p_boot`, `q_bh`):**

| Scope & Contrast | `Delta_R2` (95% CI, `p_boot`, `q_bh`) | `Delta_nom010_Winkler` (95% CI, `p_boot`, `q_bh`) | `Delta_matched_Winkler` (`Delta_W/Marg`) |
|---|---|---|---|
| `log1p_TMB_5fold: Fused_CNA30_SV - Plain_CNA30_Only` | `+0.0628` (`[+0.0381, +0.0880]`, `p=0.0002`, `q=0.0003`) | `-0.1725` (`[-0.2317, -0.1162]`, `p=0.0002`, `q=0.0003`) | `-0.1366` (`-0.0366`) |
| `log1p_TMB_5fold: Fused_Mut30_CNA30_SV - Plain_Mut30_Only` | `+0.0597` (`[+0.0290, +0.0904]`, `p=0.0006`, `q=0.0006`) | `-0.0939` (`[-0.1747, -0.0114]`, `p=0.0248`, `q=0.0248`) | `-0.0930` (`-0.0610`) |
| `log1p_TMB_5fold: Fused_Study_Mut30_CNA30_SV - Study_Only` | `+0.1905` (`[+0.1522, +0.2314]`, `p=0.0002`, `q=0.0003`) | `-0.4713` (`[-0.5854, -0.3678]`, `p=0.0002`, `q=0.0003`) | `-0.4549` (`-0.1015`) |
| `log1p_TMB_5fold: Fused_Study_Mut30_CNA30_SV - Plain_Mut30_Only` | `+0.2878` (`[+0.2465, +0.3297]`, `p=0.0002`, `q=0.0003`) | `-0.5918` (`[-0.6992, -0.4839]`, `p=0.0002`, `q=0.0003`) | `-0.5969` (`-0.2578`) |
| `FGA_5fold: Fused_Mut30_CNA30_SV - Plain_Mut30_Only` | `+0.0028` (`[-0.0036, +0.0095]`, `p=0.4268`, `q=0.4268`) | `-0.0037` (`[-0.0161, +0.0119]`, `p=0.5763`, `q=0.5763`) | `-0.0021` (`-0.0262`) |
| `FGA_5fold: Fused_Mut30_CNA30_SV - Study_Only` | `-0.0378` (`[-0.0823, +0.0176]`, `p=0.1468`, `q=0.2936`) | `+0.0278` (`[+0.0021, +0.0469]`, `p=0.0370`, `q=0.0740`) | `+0.0156` (`+0.0328`) |
| `FGA_LOSO: Fused_Mut30_CNA30_SV - Plain_Mut30_Only` | `-0.0141` (`[-0.0381, -0.0004]`, `p=0.0418`, `q=0.0418`) | `-0.0069` (`[-0.0139, -0.0005]`, `p=0.0336`, `q=0.0672`) | `-0.0123` (`-0.0011`) |
| `FGA_LOSO: Fused_Mut30_CNA30_SV - Study_Only` | `-0.0141` (`[-0.0381, -0.0004]`, `p=0.0418`, `q=0.0418`) | `-0.0006` (`[-0.0103, +0.0080]`, `p=0.9295`, `q=0.9295`) | `-0.0349` (`-0.0133`) |

### 4. Leave-One-Study-Out (`LOSO` by `DATA_SOURCE` & `STUDY`) Conformal Shift Audit on `log1p(TMB)` (`n = 896`)

| Split | Arm | `LOSO R^2` | `nom_010` (`cov`, `w`, `wink`) | `sweep_cov` `[min, max]` | `bracket_ok` |
|---|---|---|---|---|---|
| `LOSO_DATA_SOURCE` | `C0_NoModel_Marginal` | `-2.3437` | `0.4699, 1.9380, 5.3567` | `[0.1239, 0.8404]` | `0` |
| `LOSO_DATA_SOURCE` | `Plain_Mut30_Only` | `-0.8031` | `0.5179, 1.6061, 5.2385` | `[0.1786, 0.8728]` | `0` |
| `LOSO_DATA_SOURCE` | `Plain_CNA30_Only` | `-2.3213` | `0.3438, 2.0126, 7.2547` | `[0.1295, 0.9163]` | `1` |
| `LOSO_DATA_SOURCE` | `Fused_CNA30_SV` | `-2.0231` | `0.4408, 2.0448, 6.4284` | `[0.1417, 0.8482]` | `0` |
| `LOSO_DATA_SOURCE` | `Fused_Mut30_CNA30_SV` | `-0.5974` | `0.4911, 1.4537, 5.1149` | `[0.1908, 0.9208]` | `1` |
| `LOSO_STUDY` | `C0_NoModel_Marginal` | `-2.3264` | `0.4821, 1.9520, 5.1266` | `[0.1239, 0.8404]` | `0` |
| `LOSO_STUDY` | `Plain_Mut30_Only` | `-0.7822` | `0.4587, 1.4210, 5.8521` | `[0.1763, 0.8817]` | `0` |
| `LOSO_STUDY` | `Plain_CNA30_Only` | `-2.3063` | `0.3482, 2.0322, 7.0821` | `[0.1295, 0.8951]` | `0` |
| `LOSO_STUDY` | `Fused_CNA30_SV` | `-1.9795` | `0.5324, 2.1826, 5.6695` | `[0.1328, 0.8862]` | `0` |
| `LOSO_STUDY` | `Fused_Mut30_CNA30_SV` | `-0.5717` | `0.5558, 1.5792, 4.5530` | `[0.1987, 0.9118]` | `1` |

## Opposite findings

1. **Partial Part-Whole / Numerator Overlap in `Mut30 -> TMB_NONSYNONYMOUS` (`log1p(TMB)`):** Because `TMB_NONSYNONYMOUS` is `(total nonsynonymous mutations) / (panel Mb)`, once `Study_Only` absorbs per-assay panel size (`Foundation Medicine` vs `MSK-IMPACT` vs `MSK`), `Mut30` (`30` high-frequency nonsynonymous mutation indicators, `curated_mean_alts=63.77` vs `random_mean_alts=27.49`) directly indexes a subset of the target's own numerator (partial part-whole overlap). By contrast, non-tautological `log1p_TMB_R2_CNA30_Only` (`+0.0332` vs random `+0.0818`, `p_emp=0.970149`, `246.7%` flagged), non-circular `MYB/MYBL1` SV (`0.5789` vs `0.6076`, `p_emp=0.885572`, `136.3%` flagged), and `FGA` (`-0.0199`) all fail to beat random panels or null.
2. **Non-Circular `Curated_30` Loses to Random 30-Gene Panels on `MYB/MYBL1` SV and `CNA30_Only` TMB, and `Mut30+CNA30` TMB Triggers `#335`:** Strictly excluding `MYB/MYBL1/NFIB`, `Curated_30` achieves `AUROC = 0.5789` on `MYB/MYBL1` SV vs `B=200` frequency-matched random panels `null_mean = 0.6076` (`rank=178/201`, `p_emp=0.885572`, `136.3%` (`#335` >=50% flagged)). On `log1p(TMB)` `CNA30_Only`, random CNAs beat `Curated_30` (`+0.0332` vs `+0.0818`, `p_emp=0.970149`, `246.7%` (`#335` >=50% flagged)); on `FGA` (`n=154`) `Curated_30` is pure null (`-0.0199` vs `-0.0311`, `p_emp=0.288557`, `100.0%` (clamped: `obs <= 0`, `#335` >=50% flagged)); and on `log1p(TMB)` `Mut30+CNA30`, random panels keep `64.1%` (`#335` >=50% flagged; nearly two-thirds of gain).
3. **`MYB/MYBL1` SV Multi-Omic Fusion Fails Both `Study_Only` and `Plain_Mut30_Only` Baselines (`10-1` / `11-3`):** `Fused_Study_Mut30_CNA30` vs `Study_Only` yields `Delta_AUROC = +0.0349` (`95%` boot `[-0.0186, +0.0881]`, `p_boot=0.2092`, `q=0.2700`), and `Fused_Mut30_CNA30` vs `Plain_Mut30_Only` yields `Delta_AUROC = +0.0150` (`95%` boot `[-0.0117, +0.0422]`, `p_boot=0.2700`). Under `DATA_SOURCE` LOSO, `MYB/MYBL1` SV AUROC collapses below chance (`0.4165`).
4. **`log1p(TMB)` LOSO Conformal Coverage Collapses Under Assay-Denominator Shift (`bracket_ok = 0` in `3/5` `LOSO_DATA_SOURCE` and `4/5` `LOSO_STUDY` Arms):** Because `Foundation Medicine` (`n=730`, `log1p(TMB)` `mean=1.8928`) vs `MSK-IMPACT` (`n=94`, `mean=1.0938`) vs `MSK` WES (`n=72`, `mean=0.3217`) have large platform offsets, `Study_Only` alone reaches `CV R^2 = +0.4907` (`W/Marg=0.6404`), while under `LOSO_DATA_SOURCE` `nom_010` coverage collapses to `0.4699` (`C0`, `max_cov=0.8404`), `0.5179` (`Mut30`, `max_cov=0.8728`), `0.4408` (`Fused_CNA30_SV`, `max_cov=0.8482`), and `0.4911` (`Fused_Mut30_CNA30_SV`, `Winkler=5.1149`), with `LOSO R^2` between `-2.3213` and `-0.5974`.
5. **`FGA` (`n = 154`) Is Absent in Foundation Medicine and Unpredictable in CV and LOSO (`W/Marg` Artifact Explained):** `FGA` is zero-coverage in Foundation Medicine (`0/730`) and negative-`R^2` across all genomic arms in 5-fold CV (`-0.0201` to `-0.0173`) and LOSO (`-0.2884` to `-0.1727`), with LOSO `matched_w_over_marg > 1.18` across all parametric arms (`1.1831` to `1.2095`). Apparent `FGA_5fold` `matched_w_over_marg` narrowing (`0.7211..0.7877`) despite `R^2 <= +0.0205` reflects `C0_NoModel_Marginal`'s discrete asymmetric quantile step jump between `nom_010` (`cov=0.8961`, `width=0.3968`) and exact `cov=0.900` (`matched_width=0.4240`) relative to symmetric split-conformal intervals (`nom_010_w_over_marg=0.9270..1.0580`; genomic `matched_winkler=0.6114..0.6139` vs `C0 0.6199`, `p_boot_nom010_winkler=0.5763`). Meanwhile on 5-fold CV TMB, `Fused_Mut30_CNA30_SV - Plain_Mut30_Only` gains `+0.0597` (`p_boot=0.0006`) and `Fused_CNA30_SV - Plain_CNA30_Only` gains `+0.0628` (`p_boot=0.0002`).

## Exploratory

All outputs in `ext_d241_acc_2019_multistudy_sv_cna_baseline_null_and_random_panels.json`, `ext_d241_acc_2019_multistudy_sv_cna_baseline_null_and_random_panels_summary.psv`, and `ext_d241_acc_2019_multistudy_sv_cna_baseline_null_and_random_panels_facts.md` (under `results/`) are `not human-checked` exploratory research artifacts on `acc_2019` (`cpu_only`, runtime `272.80s`). Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero NHANES; `0/48` CCLE drug overlap (`23-3`); zero GeoMx (`05-3`); zero 3rd EPIC methylation cohort (`06-1`); zero Lean `#66` (`65` modules on `origin/main` after `D225`); zero `OrgaSim-Topo` geometry (`10-3`); zero overlap with `D234`/`D235` (`0/4,675` held-out overlap, `11-2`); and zero mechanistic citation of the running `#316` blend test (`06-4`). Verifier receipts: live `VERIFIER: PASS (live_acc_2019; dedup=924; tmb_n=896; fga_n=154; psv=1623; prim_checked=623; ctrl_series=5; max_diff=1.11e-16)`; offline `VERIFIER: PASS (offline_verified; dedup=924; tmb_n=896; fga_n=154; psv=1623; prim_checked=623; ctrl_series=5; max_diff=1.11e-16)`.

## Corrections after review

Round `REV-2026-12-10-03`, written by a language model (Claude), not human-checked.

- **Checked at source, correct.** Live cBioPortal `acc_2019`: `1049` samples from `1045` patients; the CNA list holds `928`.
- **Honest reading.**
  - The curated panel does worse than random panels on the `MYB/MYBL1` rearrangement (share `136 %`).
  - Its tumour-mutational-burden (TMB) result is partly circular, because the mutations in the panel are counted in TMB. The package discloses this.
  - Across studies, interval coverage fails in `3/5` and `4/5` leave-one-study-out arms, so the models do not transfer between the pooled studies.
- **Not re-run:** the fits, the bootstrap and the 200 panels.
