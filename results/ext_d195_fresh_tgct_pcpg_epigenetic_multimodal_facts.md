# Loop D195 Facts — Two 100% Fresh TCGA Cohorts (`TCGA-TGCT`, `n = 149`; `TCGA-PCPG`, `n = 160`): HM450 vs mRNA vs CNA + `DualScale` UV-IR Multimodal OOS (`32g` vs `64g`) and Zero-Fallback Histological-Boundary Balanced Forman Curvature (`Delaunay` vs `kNN k=8`) (`ext/D195`)

> **Status:** `not human-checked` | **Writer:** Antigravity / Gemini | **Date:** 2026-12-08. **Cohort Freshness & Live Source Totals (`01-3` & `12-3`):** BOTH `tgct_tcga_pan_can_atlas_2018` (live `/studies/tgct_tcga_pan_can_atlas_2018` `allSampleCount = 149` -> `149` 3-way -> `149` complete unique patients: `63` Seminoma, `86` Non-Seminoma; `clinicalDataType=SAMPLE` & `PATIENT`) and `pcpg_tcga_pan_can_atlas_2018` (live `/studies/pcpg_tcga_pan_can_atlas_2018` `allSampleCount = 178` -> `161` 3-way -> `160` complete unique patients: `133` Pheochromocytoma, `27` Paraganglioma; `clinicalDataType=SAMPLE` & `PATIENT`) have **`0` prior mentions** on `origin/main @ 52ea9b3`. **PSV Filter:** `ext_d195_fresh_tgct_pcpg_epigenetic_multimodal_summary.psv` holds `9692` data rows with lowercase `is_control` (`true`/`false`): `92` primary rows (`is_control == false`) and `9600` structure-matched null control rows (`is_control == true`, `B = 200` draws across all `48` Part A + Part B scopes; `0` duplicate keys, `0/200` zero-var or empty-edge draws across all scopes); filter `is_control == false` before aggregating primary metrics. Multiplicity (`multiplicity` / Benjamini-Hochberg FDR multiple-testing correction): applied across the `m = 24` headline Part A (`M1_Meth_Only`, `M3_RNA_Plus_CNA`, `M5_All3_Standard`, `M6_DualScale-M5_All3`) + Part B (`edge_balanced_forman`, `vertex balanced_forman`) null tests (`q_24`); `2/24` empirical null p-values sit on the `1/201 = 0.00498` floor, which cannot rank ties below that floor and is reported beside exact paired Wilcoxon `p` and `wilcoxon_target_floor`/`wilcoxon_strata_floor`. Strictly exploratory computational research; zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero NHANES access.
> **Feedback read:** REV-2026-12-08-01 (and REV-2026-12-08-02 `02-1` carrying `01-1`..`01-4` forward; answering `01-1`, `01-2`, `01-3`, `01-4`, plus cumulative `10-1`, `10-2`, `12-1`, `12-3`; off-main feedback branches are omitted from `## Files opened` because they are not on `origin/main @ 52ea9b3`) — **`01-1`**: does not apply to `D195` because `D195` evaluates two 100% fresh TCGA multi-omics cohorts (`TGCT` and `PCPG`) with zero `MSK-MET` data and zero vascular drainage prior; **`01-2`**: keeps this data package strictly to numbers plus its single reproducible audit script (`embedded_script`), with zero extra standalone model or GPU scripts embedded; **`01-3` & `12-3`**: records live cBioPortal `/studies/<id>` upstream `allSampleCount` totals (`149` for `TGCT`, `178` for `PCPG`) alongside exact 3-way molecular and complete-patient filter chains in JSON (`cohort_filter_metadata`), PSV, and prose; **`01-4` & `02-1`**: answered `REV-2026-12-08-01` directly here; **`10-1`, `10-2`, `12-1`**: leads BOTH Part A (expression- & CpG-variance-matched random gene panels, `B = 200`, `32g` vs `64g`) and Part B (degree-stratified histology-preserving permutations, `B = 200`, `Delaunay` vs `kNN k=8`, `0/200` degenerate draws asserted) by stating in sentence 1 what each null removes and cannot refute, reporting sensitivity across both panel sizes and both graph families, and printing exact paired Wilcoxon `p` alongside empirical null `p`, `wilcoxon_target_floor`, and `wilcoxon_strata_floor`.

## Rule commit seen

Rule commit seen: `52ea9b363180eed479b09247a8d85c8ca5547266`

## Files opened

- `program/WRITER-INSTRUCTIONS.md`
- `sim/writer_selfcheck.py`
- `sim/ext_pr_check.py`
- `sim/check_ledger.py`
- `results/ext_d188_fresh_laml_epigenetic_multimodal_sensitivity.json`
- `results/ext_d192_dualscale_riesz_a2_esca_histology.json`

## Search record

### 1. Executive Headline (`10-1` Strongest Structure-Matched Nulls FIRST, `10-2` Two-Scale & Two-Graph Sensitivity FIRST)

- **PART A HEADLINE (Multimodal OOS `32g` vs `64g` across `TGCT` & `PCPG` — Expression- & CpG-Variance-Matched Null Control FIRST):** Our structure-matched null control (`B = 200` random protein-coding gene panels stratified on BOTH mRNA expression mean tercile and HM450 CpG SD tercile from `1310` complete `TGCT` and `1312` complete `PCPG` background genes) **removes global transcriptome expression level, promoter methylation variance, sample size, and target-correlation baseline predictability**, while it **cannot refute broad co-regulated lineage modules shared by non-curated genes across the genome** (making this null a genuinely strong baseline). On **`TCGA-TGCT`** (`n = 149`, `5` complete targets; exact target Wilcoxon floor = `0.0625` -> `underpowered_by_construction`), `M1_Meth_Only` achieves mean OOS Spearman `rho = 0.3386` at `32g` (null `0.2920 ± 0.0373`, p = 0.12438 (rank #25/201), target Wilc `p = 0.0625`, `floor = 0.0625`, `underpowered_by_construction`, `HISTOLOGY_SEMINOMA rho = 0.8095`) and `0.3571` at `64g` (p = 0.06965 (rank #14/201)), while **`M3_RNA_Plus_CNA`** reaches `0.3846` at `32g` (null `0.4033 ± 0.0250`, p = 0.76119 (rank #153/201)) and `0.4162` at `64g` (top `TGCT 64g` model, null `0.4300 ± 0.0179`, p = 0.78109 (rank #157/201)), vs `M2_RNA_Only` (`0.3141` at `32g`; `0.3678` at `64g`) and `M5_All3_Standard` (`0.3783` at `32g`; `0.3307` at `64g`); **`M6_DualScale_UV_IR` vs `M5_All3_Standard`** yields `Delta rho = +0.0118` at `32g` (p = 0.13930 (rank #28/201), target Wilc `p = 1.0000`, `underpowered_by_construction`) and `-0.0163` at `64g` (p = 0.67164 (rank #135/201), target Wilc `p = 0.3125`, `underpowered_by_construction`). On **`TCGA-PCPG`** (`n = 160`, `6` complete targets; exact target Wilcoxon floor = `0.03125` -> `powered`), **`M3_RNA_Plus_CNA`** is the strongest model at BOTH scales, reaching `rho = 0.3439` at `32g` (null `0.2592 ± 0.0352`, p = 0.00995 (rank #2/201), exact target Wilc `p = 0.0312`) and `0.3713` at `64g` (null `0.3018 ± 0.0299`, p <= 1/201 (0.00498, floor at B=200), exact target Wilc `p = 0.0312`), whereas `M1_Meth_Only` yields `0.1260` at `32g` (p = 0.20398 (rank #41/201), Wilc `p = 0.6875`) and `0.2060` at `64g` (p = 0.01493 (rank #3/201)), vs `M2_RNA_Only` (`0.2293` at `32g`; `0.2800` at `64g`) and `M5_All3_Standard` (`0.2949` at `32g`; `0.2176` at `64g`); **`M6_DualScale_UV_IR` vs `M5_All3_Standard`** yields `Delta rho = -0.0038` at `32g` (p = 0.44279 (rank #89/201), target Wilc `p = 0.4375`) and `-0.0431` at `64g` (p = 0.98010 (rank #197/201), target Wilc `p = 0.2188`).
- **PART B HEADLINE (Zero-Fallback Histological-Boundary Balanced Forman [Topping et al. ICLR 2022, Def. 1] & Continuous `f_cross` across `Delaunay` vs `kNN k=8` — Degree-Stratified Null Control FIRST):** Our `B = 200` degree-stratified histology-proportion-preserving permutation null (`0/200` zero-var and `0/200` empty-edge draws across ALL four cohort-graph combinations) **removes graph degree distribution, boundary-margin geometry (convex hull + 1-hop excluded), and global histological class imbalance**, while it **cannot refute generic linear PCA-space cluster separation (which naturally places low-curvature bridge edges between separated subtype clouds)**. On **`TCGA-TGCT`** (`n_interior = 110`), interior edge Balanced Forman curvature (`Cross - Same`) is **`-0.1111`** on `Delaunay` (null `-0.0033 ± 0.0297`, dir p <= 1/201 (0.00498, floor at B=200), MWU `p = 8.988e-03`, deg-sum exact Wilc `p = 0.4609`, `floor = 0.0078`, `underpowered_by_construction = False`) and **`+0.0210`** on `kNN k=8` (null `+0.0015 ± 0.0434`, dir p = 0.64677 (rank #130/201), MWU `p = 9.462e-01`, deg-sum exact Wilc `p = 0.5195`, `floor = 0.0010`, `underpowered = False`); continuous vertex `rho(f_cross, balanced_forman)` is `-0.2747` (`Delaunay`, dir p = 0.00995 (rank #2/201)) vs `-0.0600` (`kNN k=8`, dir p = 0.32836 (rank #66/201)). On **`TCGA-PCPG`** (`n_interior = 116`), interior edge Balanced Forman (`Cross - Same`) is **`+0.0373`** on `Delaunay` (null `+0.0320 ± 0.0359`, dir p = 0.58209 (rank #117/201), MWU `p = 5.726e-01`, deg-sum exact Wilc `p = 0.1562`, `floor = 0.0078`, `underpowered = False`) and **`+0.0665`** on `kNN k=8` (null `-0.0140 ± 0.0672`, dir p = 0.88557 (rank #178/201), MWU `p = 1.713e-01`, deg-sum exact Wilc `p = 1.0000`, `floor = 0.0020`, `underpowered = False`); continuous vertex `rho(f_cross, balanced_forman)` is `-0.1010` (`Delaunay`, dir p = 0.07463 (rank #15/201)) vs `+0.0956` (`kNN k=8`, dir p = 0.81095 (rank #163/201)).

#### Table 1 — Live Upstream cBioPortal Source Totals and Complete 3-Way Patient Filter Chains (`01-3` & `12-3`)

| Fresh Cohort Study ID | Upstream `allSampleCount` | `RNA` / `HM450` / `CNA` | 3-Way Intersection | Final Complete Patients `n` | Histological Split | Targets (`n_targets`) |
| :--- | ---: | :--- | ---: | ---: | :--- | :--- |
| `tgct_tcga_pan_can_atlas_2018` | `149` | `149` / `149` / `149` | `149` | `149` | `63` Seminoma vs `86` Non-Seminoma | `5` (`HISTOLOGY_SEMINOMA`, `FGA`, `TMB_LOG1P`, `ANEUPLOIDY_SCORE`, `MSI_MANTIS`; `AGE` present in `133/149`, omitted to preserve all `149`) |
| `pcpg_tcga_pan_can_atlas_2018` | `178` | `178` / `178` / `161` | `161` | `160` | `133` Pheochromocytoma vs `27` Paraganglioma | `6` (`HISTOLOGY_PHEO`, `FGA`, `TMB_LOG1P`, `ANEUPLOIDY_SCORE`, `MSI_MANTIS`, `AGE`) |

#### Table 2 — Part A Fold-Internal Multimodal OOS Mean Spearman `rho` (`32g` vs `64g`, Expression- & CpG-Variance-Matched Null `B = 200`)

| Cohort | Panel (`n_genes`) | Model | Obs Mean `rho` | Histology `rho` | Matched Null Mean (`± SD`) | Empirical `p` (`B=200`) | Exact Target Wilc `p` (`k`, Floor, Flag) |
| :--- | :--- | :--- | ---: | ---: | :--- | :--- | :--- |
| `TGCT` | `panel_32g` (`32`) | `M0_CNA_Only` | `0.3625` | `0.7281` | `0.3495 ± 0.0368` | p = 0.39303 (rank #79/201) | `0.6250` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `TGCT` | `panel_32g` (`32`) | `M1_Meth_Only` | `0.3386` | `0.8095` | `0.2920 ± 0.0373` | p = 0.12438 (rank #25/201) | `0.0625` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `TGCT` | `panel_32g` (`32`) | `M2_RNA_Only` | `0.3141` | `0.7846` | `0.3471 ± 0.0365` | p = 0.79104 (rank #159/201) | `0.0625` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `TGCT` | `panel_32g` (`32`) | `M3_RNA_Plus_CNA` | `0.3846` | `0.7868` | `0.4033 ± 0.0250` | p = 0.76119 (rank #153/201) | `1.0000` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `TGCT` | `panel_32g` (`32`) | `M4_RNA_Plus_Meth` | `0.3358` | `0.7969` | `0.3523 ± 0.0302` | p = 0.73632 (rank #148/201) | `0.4375` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `TGCT` | `panel_32g` (`32`) | `M5_All3_Standard` | `0.3783` | `0.8001` | `0.3903 ± 0.0252` | p = 0.71642 (rank #144/201) | `0.4375` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `TGCT` | `panel_32g` (`32`) | `M6_DualScale_UV_IR` | `0.3901` | `0.7947` | `0.3900 ± 0.0260` | p = 0.50746 (rank #102/201) | `0.6250` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `TGCT` | `panel_64g` (`64`) | `M0_CNA_Only` | `0.4050` | `0.7337` | `0.3886 ± 0.0246` | p = 0.25871 (rank #52/201) | `0.6250` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `TGCT` | `panel_64g` (`64`) | `M1_Meth_Only` | `0.3571` | `0.8004` | `0.3181 ± 0.0282` | p = 0.06965 (rank #14/201) | `0.1250` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `TGCT` | `panel_64g` (`64`) | `M2_RNA_Only` | `0.3678` | `0.8023` | `0.3791 ± 0.0256` | p = 0.67662 (rank #136/201) | `0.3125` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `TGCT` | `panel_64g` (`64`) | `M3_RNA_Plus_CNA` | `0.4162` | `0.7994` | `0.4300 ± 0.0179` | p = 0.78109 (rank #157/201) | `1.0000` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `TGCT` | `panel_64g` (`64`) | `M4_RNA_Plus_Meth` | `0.3497` | `0.8114` | `0.3637 ± 0.0274` | p = 0.73134 (rank #147/201) | `0.6250` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `TGCT` | `panel_64g` (`64`) | `M5_All3_Standard` | `0.3307` | `0.7161` | `0.2997 ± 0.0339` | p = 0.16915 (rank #34/201) | `0.6250` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `TGCT` | `panel_64g` (`64`) | `M6_DualScale_UV_IR` | `0.3143` | `0.7224` | `0.2925 ± 0.0327` | p = 0.24378 (rank #49/201) | `0.6250` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `PCPG` | `panel_32g` (`32`) | `M0_CNA_Only` | `0.2283` | `0.1216` | `0.1817 ± 0.0332` | p = 0.07463 (rank #15/201) | `0.0938` (`k=6`, floor `0.03125`, `powered`) |
| `PCPG` | `panel_32g` (`32`) | `M1_Meth_Only` | `0.1260` | `0.5121` | `0.0833 ± 0.0447` | p = 0.20398 (rank #41/201) | `0.6875` (`k=6`, floor `0.03125`, `powered`) |
| `PCPG` | `panel_32g` (`32`) | `M2_RNA_Only` | `0.2293` | `0.4847` | `0.1740 ± 0.0370` | p = 0.05473 (rank #11/201) | `0.3125` (`k=6`, floor `0.03125`, `powered`) |
| `PCPG` | `panel_32g` (`32`) | `M3_RNA_Plus_CNA` | `0.3439` | `0.4775` | `0.2592 ± 0.0352` | p = 0.00995 (rank #2/201) | `0.0312` (`k=6`, floor `0.03125`, `powered`) |
| `PCPG` | `panel_32g` (`32`) | `M4_RNA_Plus_Meth` | `0.2411` | `0.5013` | `0.1992 ± 0.0422` | p = 0.14428 (rank #29/201) | `0.4375` (`k=6`, floor `0.03125`, `powered`) |
| `PCPG` | `panel_32g` (`32`) | `M5_All3_Standard` | `0.2949` | `0.4601` | `0.2607 ± 0.0355` | p = 0.16418 (rank #33/201) | `0.6875` (`k=6`, floor `0.03125`, `powered`) |
| `PCPG` | `panel_32g` (`32`) | `M6_DualScale_UV_IR` | `0.2911` | `0.4583` | `0.2567 ± 0.0372` | p = 0.15423 (rank #31/201) | `0.6875` (`k=6`, floor `0.03125`, `powered`) |
| `PCPG` | `panel_64g` (`64`) | `M0_CNA_Only` | `0.2458` | `0.1024` | `0.2147 ± 0.0263` | p = 0.14428 (rank #29/201) | `0.0625` (`k=6`, floor `0.03125`, `powered`) |
| `PCPG` | `panel_64g` (`64`) | `M1_Meth_Only` | `0.2060` | `0.4164` | `0.1035 ± 0.0411` | p = 0.01493 (rank #3/201) | `0.2188` (`k=6`, floor `0.03125`, `powered`) |
| `PCPG` | `panel_64g` (`64`) | `M2_RNA_Only` | `0.2800` | `0.4793` | `0.2146 ± 0.0326` | p = 0.01990 (rank #4/201) | `0.1562` (`k=6`, floor `0.03125`, `powered`) |
| `PCPG` | `panel_64g` (`64`) | `M3_RNA_Plus_CNA` | `0.3713` | `0.4713` | `0.3018 ± 0.0299` | p <= 1/201 (0.00498, floor at B=200) | `0.0312` (`k=6`, floor `0.03125`, `powered`) |
| `PCPG` | `panel_64g` (`64`) | `M4_RNA_Plus_Meth` | `0.3023` | `0.4522` | `0.2339 ± 0.0360` | p = 0.02488 (rank #5/201) | `0.4375` (`k=6`, floor `0.03125`, `powered`) |
| `PCPG` | `panel_64g` (`64`) | `M5_All3_Standard` | `0.2176` | `0.2845` | `0.1697 ± 0.0360` | p = 0.11443 (rank #23/201) | `0.2188` (`k=6`, floor `0.03125`, `powered`) |
| `PCPG` | `panel_64g` (`64`) | `M6_DualScale_UV_IR` | `0.1745` | `0.2654` | `0.1733 ± 0.0354` | p = 0.49751 (rank #100/201) | `1.0000` (`k=6`, floor `0.03125`, `powered`) |

#### Table 3 — Part A Multimodal Ablation & `DualScale` UV-IR Contrasts (`32g` vs `64g`, Matched Null `B = 200`)

| Cohort | Panel | Contrast | Obs `Delta rho` | Matched Null `Delta` (`± SD`) | Empirical `p` (`B=200`) | Exact Target Wilc `p` (`k`, Floor, Flag) |
| :--- | :--- | :--- | ---: | :--- | :--- | :--- |
| `TGCT` | `panel_32g` | `M1_Meth-M2_RNA` | `+0.0245` | `-0.0551 ± 0.0521` | p = 0.06965 (rank #14/201) | `0.4375` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `TGCT` | `panel_32g` | `M3_RNA_Plus_CNA-M0_CNA` | `+0.0222` | `+0.0538 ± 0.0314` | p = 0.86070 (rank #173/201) | `0.0625` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `TGCT` | `panel_32g` | `M4_RNA_Plus_Meth-M1_Meth` | `-0.0028` | `+0.0603 ± 0.0368` | p = 0.98010 (rank #197/201) | `0.6250` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `TGCT` | `panel_32g` | `M4_RNA_Plus_Meth-M2_RNA` | `+0.0217` | `+0.0051 ± 0.0231` | p = 0.23383 (rank #47/201) | `0.6250` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `TGCT` | `panel_32g` | `M5_All3-M2_RNA` | `+0.0642` | `+0.0432 ± 0.0315` | p = 0.26368 (rank #53/201) | `0.3125` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `TGCT` | `panel_32g` | `M6_DualScale-M5_All3` | `+0.0118` | `-0.0003 ± 0.0103` | p = 0.13930 (rank #28/201) | `1.0000` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `TGCT` | `panel_64g` | `M1_Meth-M2_RNA` | `-0.0107` | `-0.0610 ± 0.0359` | p = 0.08955 (rank #18/201) | `0.8125` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `TGCT` | `panel_64g` | `M3_RNA_Plus_CNA-M0_CNA` | `+0.0112` | `+0.0413 ± 0.0208` | p = 0.94527 (rank #190/201) | `0.4375` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `TGCT` | `panel_64g` | `M4_RNA_Plus_Meth-M1_Meth` | `-0.0074` | `+0.0456 ± 0.0285` | p = 0.98507 (rank #198/201) | `1.0000` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `TGCT` | `panel_64g` | `M4_RNA_Plus_Meth-M2_RNA` | `-0.0182` | `-0.0154 ± 0.0223` | p = 0.56219 (rank #113/201) | `0.6250` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `TGCT` | `panel_64g` | `M5_All3-M2_RNA` | `-0.0372` | `-0.0795 ± 0.0383` | p = 0.12438 (rank #25/201) | `0.4375` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `TGCT` | `panel_64g` | `M6_DualScale-M5_All3` | `-0.0163` | `-0.0072 ± 0.0192` | p = 0.67164 (rank #135/201) | `0.3125` (`k=5`, floor `0.06250`, `underpowered_by_construction`) |
| `PCPG` | `panel_32g` | `M1_Meth-M2_RNA` | `-0.1034` | `-0.0907 ± 0.0566` | p = 0.59204 (rank #119/201) | `0.2188` (`k=6`, floor `0.03125`, `powered`) |
| `PCPG` | `panel_32g` | `M3_RNA_Plus_CNA-M0_CNA` | `+0.1156` | `+0.0775 ± 0.0292` | p = 0.09453 (rank #19/201) | `0.4375` (`k=6`, floor `0.03125`, `powered`) |
| `PCPG` | `panel_32g` | `M4_RNA_Plus_Meth-M1_Meth` | `+0.1152` | `+0.1159 ± 0.0439` | p = 0.49254 (rank #99/201) | `0.1562` (`k=6`, floor `0.03125`, `powered`) |
| `PCPG` | `panel_32g` | `M4_RNA_Plus_Meth-M2_RNA` | `+0.0118` | `+0.0252 ± 0.0305` | p = 0.67662 (rank #136/201) | `0.4375` (`k=6`, floor `0.03125`, `powered`) |
| `PCPG` | `panel_32g` | `M5_All3-M2_RNA` | `+0.0655` | `+0.0867 ± 0.0400` | p = 0.73134 (rank #147/201) | `0.3125` (`k=6`, floor `0.03125`, `powered`) |
| `PCPG` | `panel_32g` | `M6_DualScale-M5_All3` | `-0.0038` | `-0.0040 ± 0.0154` | p = 0.44279 (rank #89/201) | `0.4375` (`k=6`, floor `0.03125`, `powered`) |
| `PCPG` | `panel_64g` | `M1_Meth-M2_RNA` | `-0.0740` | `-0.1112 ± 0.0524` | p = 0.22388 (rank #45/201) | `0.4375` (`k=6`, floor `0.03125`, `powered`) |
| `PCPG` | `panel_64g` | `M3_RNA_Plus_CNA-M0_CNA` | `+0.1255` | `+0.0871 ± 0.0275` | p = 0.08458 (rank #17/201) | `0.3125` (`k=6`, floor `0.03125`, `powered`) |
| `PCPG` | `panel_64g` | `M4_RNA_Plus_Meth-M1_Meth` | `+0.0964` | `+0.1305 ± 0.0419` | p = 0.76617 (rank #154/201) | `0.2188` (`k=6`, floor `0.03125`, `powered`) |
| `PCPG` | `panel_64g` | `M4_RNA_Plus_Meth-M2_RNA` | `+0.0223` | `+0.0193 ± 0.0263` | p = 0.40299 (rank #81/201) | `1.0000` (`k=6`, floor `0.03125`, `powered`) |
| `PCPG` | `panel_64g` | `M5_All3-M2_RNA` | `-0.0624` | `-0.0450 ± 0.0448` | p = 0.66169 (rank #133/201) | `0.1562` (`k=6`, floor `0.03125`, `powered`) |
| `PCPG` | `panel_64g` | `M6_DualScale-M5_All3` | `-0.0431` | `+0.0036 ± 0.0191` | p = 0.98010 (rank #197/201) | `0.2188` (`k=6`, floor `0.03125`, `powered`) |

#### Table 4 — Part B2 Interior Edge-Level Cross-Histology vs Same-Histology Contrast (`Delaunay` vs `kNN k=8`, `0/200` Empty Draws)

| Cohort | Graph | Edge Metric (`Dir`) | Cross (`n_c`) vs Same (`n_s`) | Obs `Delta` (`C - S`) | Deg-Strat Null (`± SD`, Dir Emp `p`) | MWU `p` | Deg-Sum Exact Wilc `p` (`k`, Floor, Flag) |
| :--- | :--- | :--- | :--- | ---: | :--- | ---: | :--- |
| `TGCT` | `Delaunay` | `edge_balanced_forman` (`lower`) | `-0.3753` (`41`) vs `-0.2643` (`238`) | `-0.1111` | `-0.0033 ± 0.0297` (p <= 1/201 (0.00498, floor at B=200)) | `8.988e-03` | `0.4609` (`k=8`, floor `0.0078`, `powered`) |
| `TGCT` | `Delaunay` | `edge_midpoint_delta_E_s3` (`upper`) | `+483.8919` (`41`) vs `+726.8348` (`238`) | `-242.9429` | `-30.7744 ± 475.9958` (p = 0.69652 (rank #140/201)) | `2.469e-01` | `0.2500` (`k=8`, floor `0.0078`, `powered`) |
| `TGCT` | `Delaunay` | `edge_midpoint_delta_E_s4` (`upper`) | `+48826.4694` (`41`) vs `+75218.2447` (`238`) | `-26391.7754` | `-3345.9769 ± 50959.0458` (p = 0.69652 (rank #140/201)) | `2.206e-01` | `0.2500` (`k=8`, floor `0.0078`, `powered`) |
| `TGCT` | `kNN_k8` | `edge_balanced_forman` (`lower`) | `+0.0617` (`48`) vs `+0.0407` (`439`) | `+0.0210` | `+0.0015 ± 0.0434` (p = 0.64677 (rank #130/201)) | `9.462e-01` | `0.5195` (`k=11`, floor `0.0010`, `powered`) |
| `TGCT` | `kNN_k8` | `edge_midpoint_delta_E_s3` (`upper`) | `+45.3464` (`48`) vs `+704.0365` (`439`) | `-658.6901` | `+14.6434 ± 325.4021` (p = 0.95025 (rank #191/201)) | `8.324e-02` | `0.5771` (`k=11`, floor `0.0010`, `powered`) |
| `TGCT` | `kNN_k8` | `edge_midpoint_delta_E_s4` (`upper`) | `+892.0177` (`48`) vs `+72572.5774` (`439`) | `-71680.5597` | `+1544.8806 ± 34826.3400` (p = 0.95025 (rank #191/201)) | `1.151e-01` | `0.4131` (`k=11`, floor `0.0010`, `powered`) |
| `PCPG` | `Delaunay` | `edge_balanced_forman` (`lower`) | `-0.2690` (`59`) vs `-0.3063` (`238`) | `+0.0373` | `+0.0320 ± 0.0359` (p = 0.58209 (rank #117/201)) | `5.726e-01` | `0.1562` (`k=8`, floor `0.0078`, `powered`) |
| `PCPG` | `Delaunay` | `edge_midpoint_delta_E_s3` (`upper`) | `+5.9348` (`59`) vs `+97.7704` (`238`) | `-91.8356` | `-8.2000 ± 76.9010` (p = 0.88060 (rank #177/201)) | `1.320e-02` | `0.0234` (`k=8`, floor `0.0078`, `powered`) |
| `PCPG` | `Delaunay` | `edge_midpoint_delta_E_s4` (`upper`) | `+45.2284` (`59`) vs `+4456.6644` (`238`) | `-4411.4360` | `-428.3277 ± 3785.6336` (p = 0.84080 (rank #169/201)) | `6.479e-02` | `0.0234` (`k=8`, floor `0.0078`, `powered`) |
| `PCPG` | `kNN_k8` | `edge_balanced_forman` (`lower`) | `+0.0242` (`100`) vs `-0.0423` (`387`) | `+0.0665` | `-0.0140 ± 0.0672` (p = 0.88557 (rank #178/201)) | `1.713e-01` | `1.0000` (`k=10`, floor `0.0020`, `powered`) |
| `PCPG` | `kNN_k8` | `edge_midpoint_delta_E_s3` (`upper`) | `+42.1827` (`100`) vs `+82.8183` (`387`) | `-40.6355` | `+12.6252 ± 77.6860` (p = 0.64179 (rank #129/201)) | `3.524e-03` | `0.0273` (`k=10`, floor `0.0020`, `powered`) |
| `PCPG` | `kNN_k8` | `edge_midpoint_delta_E_s4` (`upper`) | `+1795.3715` (`100`) vs `+3675.1426` (`387`) | `-1879.7712` | `+675.3247 ± 3824.2864` (p = 0.63682 (rank #128/201)) | `3.672e-02` | `0.0488` (`k=10`, floor `0.0020`, `powered`) |

#### Table 5 — Part B1 Continuous Vertex `f_cross(u)` Spearman `rho(f_cross, M)` (`Delaunay` vs `kNN k=8`, `0/200` Zero-Var Draws)

| Cohort | Graph | Vertex Metric (`Dir`) | Obs `rho` | Deg-Strat Null (`± SD`, Dir Emp `p`, 2-Sided `p`) | Deg-Strata Exact Wilc `p` (`k`, Floor, Flag) |
| :--- | :--- | :--- | ---: | :--- | :--- |
| `TGCT` | `Delaunay` | `balanced_forman` (`lower`) | `-0.2747` | `-0.0198 ± 0.1052` (p = 0.00995 (rank #2/201), 2s `0.00995`) | `0.0312` (`k=6`, floor `0.0312`, `powered`) |
| `TGCT` | `Delaunay` | `delta_E_s3` (`upper`) | `-0.0627` | `-0.0031 ± 0.1291` (p = 0.62687 (rank #126/201), 2s `0.70647`) | `0.2188` (`k=6`, floor `0.0312`, `powered`) |
| `TGCT` | `Delaunay` | `delta_E_s4` (`upper`) | `-0.0797` | `-0.0039 ± 0.1261` (p = 0.70647 (rank #142/201), 2s `0.58706`) | `0.2188` (`k=6`, floor `0.0312`, `powered`) |
| `TGCT` | `Delaunay` | `psi6` (`lower`) | `-0.0853` | `+0.0093 ± 0.0911` (p = 0.15423 (rank #31/201), 2s `0.38308`) | `0.3125` (`k=6`, floor `0.0312`, `powered`) |
| `TGCT` | `Delaunay` | `defect_57_rate` (`upper`) | `-0.1134` | `-0.0139 ± 0.0939` (p = 0.87065 (rank #175/201), 2s `0.22388`) | `1.0000` (`k=0`, floor `1.0000`, `underpowered_by_construction`) |
| `TGCT` | `kNN_k8` | `balanced_forman` (`lower`) | `-0.0600` | `-0.0063 ± 0.1124` (p = 0.32836 (rank #66/201), 2s `0.59701`) | `0.4688` (`k=7`, floor `0.0156`, `powered`) |
| `TGCT` | `kNN_k8` | `delta_E_s3` (`upper`) | `+0.1472` | `+0.0111 ± 0.1184` (p = 0.14428 (rank #29/201), 2s `0.21891`) | `0.1094` (`k=7`, floor `0.0156`, `powered`) |
| `TGCT` | `kNN_k8` | `delta_E_s4` (`upper`) | `+0.1118` | `+0.0112 ± 0.1149` (p = 0.20896 (rank #42/201), 2s `0.38308`) | `0.2188` (`k=7`, floor `0.0156`, `powered`) |
| `TGCT` | `kNN_k8` | `psi6` (`lower`) | `-0.1546` | `-0.0032 ± 0.1028` (p = 0.07463 (rank #15/201), 2s `0.14428`) | `0.0938` (`k=7`, floor `0.0156`, `powered`) |
| `TGCT` | `kNN_k8` | `defect_57_rate` (`upper`) | `-0.1037` | `+0.0017 ± 0.1012` (p = 0.81592 (rank #164/201), 2s `0.34826`) | `0.1094` (`k=7`, floor `0.0156`, `powered`) |
| `PCPG` | `Delaunay` | `balanced_forman` (`lower`) | `-0.1010` | `+0.0597 ± 0.1020` (p = 0.07463 (rank #15/201), 2s `0.39303`) | `0.3125` (`k=6`, floor `0.0312`, `powered`) |
| `PCPG` | `Delaunay` | `delta_E_s3` (`upper`) | `-0.2387` | `+0.0397 ± 0.1232` (p = 0.99005 (rank #199/201), 2s `0.06468`) | `0.1562` (`k=6`, floor `0.0312`, `powered`) |
| `PCPG` | `Delaunay` | `delta_E_s4` (`upper`) | `-0.2066` | `+0.0401 ± 0.1167` (p = 0.98507 (rank #198/201), 2s `0.08458`) | `1.0000` (`k=6`, floor `0.0312`, `powered`) |
| `PCPG` | `Delaunay` | `psi6` (`lower`) | `-0.0472` | `+0.0096 ± 0.1035` (p = 0.31343 (rank #63/201), 2s `0.67662`) | `0.6875` (`k=6`, floor `0.0312`, `powered`) |
| `PCPG` | `Delaunay` | `defect_57_rate` (`upper`) | `+0.1360` | `+0.0321 ± 0.0845` (p = 0.11443 (rank #23/201), 2s `0.14428`) | `1.0000` (`k=0`, floor `1.0000`, `underpowered_by_construction`) |
| `PCPG` | `kNN_k8` | `balanced_forman` (`lower`) | `+0.0956` | `-0.0391 ± 0.1544` (p = 0.81095 (rank #163/201), 2s `0.55224`) | `0.0234` (`k=8`, floor `0.0078`, `powered`) |
| `PCPG` | `kNN_k8` | `delta_E_s3` (`upper`) | `-0.2638` | `-0.1088 ± 0.1160` (p = 0.92537 (rank #186/201), 2s `0.07960`) | `0.0234` (`k=8`, floor `0.0078`, `powered`) |
| `PCPG` | `kNN_k8` | `delta_E_s4` (`upper`) | `-0.2326` | `-0.1022 ± 0.1100` (p = 0.90050 (rank #181/201), 2s `0.10448`) | `0.0391` (`k=8`, floor `0.0078`, `powered`) |
| `PCPG` | `kNN_k8` | `psi6` (`lower`) | `+0.0180` | `+0.0127 ± 0.1268` (p = 0.49751 (rank #100/201), 2s `0.90547`) | `0.5469` (`k=8`, floor `0.0078`, `powered`) |
| `PCPG` | `kNN_k8` | `defect_57_rate` (`upper`) | `+0.1513` | `+0.0142 ± 0.1004` (p = 0.10448 (rank #21/201), 2s `0.15423`) | `0.3125` (`k=8`, floor `0.0078`, `powered`) |

### 2. Mechanical & Statistical Audit Invariants (`F4`, `F5`, `F7`)

- **`F4` Non-Vacuous Leakage Sentinels:** On `TGCT`, oracle target leak shifts `M5_All3_Standard` mean `rho` by `+0.5915` and target shuffle shifts it by `-0.4980` (`passed = True`). On `PCPG`, oracle leak shifts `M5` mean `rho` by `+0.6447` and target shuffle shifts it by `-0.4679` (`passed = True`).
- **`F5` Independent Brute-Force & Known-Graph Balanced Forman Parity (Topping et al. ICLR 2022, Def. 1):** Known-graph unit check verifies `C_4` (`4` edges) gives exact `BF = +1.000000` (`max_abs_err = 0.000e+00` vs `+1.0`), the flat `5x5 Z^2` torus (`50` edges, 2 grid plaquettes/edge, no length-4 wrap cycles) gives exact `BF = +0.000000` (`max_abs_err = 0.000e+00` vs `0.0`), and the `4x4 Z^2` torus (`32` edges, 2 plaquettes + 1 wrapping 4-cycle/edge) gives exact `BF = +0.500000` (`max_abs_err = 0.000e+00` vs `+0.5`, `passed = True`). Pure-Python brute-force recomputation on 10 Delaunay edges per cohort matches vectorized edge Balanced Forman with max abs diff `TGCT = 0.000e+00` and `PCPG = 0.000e+00`.
- **`F7` Disk PSV Recomputation:** Re-reading the written PSV from disk verified `9692` rows (`92` primary, `9600` null control across all `48` scopes), `0` duplicate keys, `0` forbidden tokens, and exact recomputation of null means across all `48` scopes with max abs diff `5.618e-10` (`passed = True`).

## Opposite findings

1. **Matched-null stringency (`M6_DualScale_UV_IR` vs `M5_All3_Standard`):** Adding fold-internal `DualScale` UV-IR spectral IPR features yields small or mixed deltas relative to `M5_All3_Standard` (`TGCT 32g: +0.0118`, `64g: -0.0163`; `PCPG 32g: -0.0038`, `64g: -0.0431`), demonstrating honestly where `DualScale` helps vs trails standard 3-modality concatenation.
2. **Exact Wilcoxon discreteness & `underpowered_by_construction` accounting (100% dynamic from JSON):** In Part A, `26/52` target-level exact Wilcoxon tests are `underpowered_by_construction` — specifically ALL `TGCT` Part A tests (`k = 5` targets, exact two-sided floor `2/2^5 = 0.0625 >= 0.05`), whereas all `PCPG` Part A tests (`k = 6` targets, floor `2/2^6 = 0.03125 < 0.05`) are powered. In Part B, `2/20` vertex-level degree-stratum Wilcoxon tests are `underpowered_by_construction` (`TGCT Delaunay defect_57_rate` (`k=0`, floor `1.0000`), `PCPG Delaunay defect_57_rate` (`k=0`, floor `1.0000`), where `Delaunay defect_57_rate` has `k = 0` / `floor = 1.0000` by algebraic necessity because `I(deg_Delaunay != 6)` is constant within exact `deg_Delaunay` strata; all remaining `18/20` vertex tests have `k in [6, 8]`), and `0/12` edge-level degree-sum Wilcoxon tests are `underpowered_by_construction` (none; all `12` edge tests have `k in [8, 11]`, floors in `[0.0010, 0.0078]`).
3. **Part B graph-family & cohort specificity (100% dynamic from JSON):** Despite significant PCA separation between histologies (`TGCT PC1 MWU p = 5.420e-23`, `PCPG PC1 MWU p = 1.678e-04`), only `1/12` edge-level directional tests (`TGCT Delaunay edge_balanced_forman` (`Delta=-0.1111`, dir `p=0.00498`)) and `1/20` vertex-level directional tests (`TGCT Delaunay balanced_forman` (`rho=-0.2747`, dir `p=0.00995`)) reach empirical `p < 0.05` under `B = 200` degree-stratified permutations. In particular, `TGCT` edge Balanced Forman shifts negatively on `Delaunay` (`Delta = -0.1111`, `p = 0.00498`) but flips sign to null on `kNN k=8` (`Delta = +0.0210`, `p = 0.64677`), while `PCPG` is null on both graphs (`Del p = 0.58209`, `kNN p = 0.88557`), and Riesz `s=3`/`s=4` excess, `psi6`, and `defect_57_rate` do not reach directional `p < 0.05` in either cohort.
4. **TGCT `AGE` completeness tradeoff:** `AGE` is missing in `16/149` `TCGA-TGCT` 3-way samples (`133/149` non-null); omitting `AGE` from `TGCT` preserved all `149/149` complete 3-way patients (`5` targets), whereas `PCPG` had `160/161` complete across all `6` targets including `AGE`.

## Exploratory

Strictly descriptive exploratory per-target breakdown of `M0_CNA_Only` vs `M1_Meth_Only` vs `M2_RNA_Only` vs `M3_RNA_Plus_CNA` vs `M5_All3_Standard` vs `M6_DualScale_UV_IR` at `32g` (uncorrected per-target Spearman `rho`, zero clinical claims):

| Cohort | Target | `M0_CNA_Only` | `M1_Meth_Only` | `M2_RNA_Only` | `M3_RNA_Plus_CNA` | `M5_All3_Standard` | `M6_DualScale_UV_IR` |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `TGCT` | `HISTOLOGY_SEMINOMA` | `0.7281` | `0.8095` | `0.7846` | `0.7868` | `0.8001` | `0.7947` |
| `TGCT` | `FGA` | `0.7085` | `0.5472` | `0.4237` | `0.7185` | `0.6962` | `0.6957` |
| `TGCT` | `TMB_LOG1P` | `-0.0178` | `0.0722` | `-0.0123` | `-0.0177` | `0.0328` | `0.0949` |
| `TGCT` | `ANEUPLOIDY_SCORE` | `0.1039` | `-0.0001` | `0.1160` | `0.1437` | `0.0838` | `0.0832` |
| `TGCT` | `MSI_MANTIS` | `0.2897` | `0.2640` | `0.2584` | `0.2919` | `0.2788` | `0.2821` |
| `PCPG` | `HISTOLOGY_PHEO` | `0.1216` | `0.5121` | `0.4847` | `0.4775` | `0.4601` | `0.4583` |
| `PCPG` | `FGA` | `0.6315` | `0.1292` | `0.3862` | `0.6383` | `0.5738` | `0.5509` |
| `PCPG` | `TMB_LOG1P` | `0.0652` | `-0.1025` | `0.1686` | `0.1145` | `-0.0048` | `-0.0183` |
| `PCPG` | `ANEUPLOIDY_SCORE` | `0.5472` | `-0.0019` | `0.1785` | `0.5349` | `0.4345` | `0.3900` |
| `PCPG` | `MSI_MANTIS` | `0.1090` | `-0.0559` | `-0.1451` | `0.0258` | `-0.0567` | `0.0334` |
| `PCPG` | `AGE` | `-0.1048` | `0.2746` | `0.3031` | `0.2726` | `0.3623` | `0.3323` |


## Corrections after review

Round REV-2026-12-08-03 recomputed from the PSV: PCPG M3 (RNA + CNA) observed rho 0.3439 against matched null 0.2592 (SD 0.0352), rank 2/201 (32g); 0.3713 against 0.3018, rank 1/201 (64g); TGCT M3 64g observed 0.4162 against null 0.4300, rank 157/201; TGCT M1 32g 0.3386 against 0.2920, rank 25/201 (match). Cohort sizes at cBioPortal: tgct 149, pcpg 178 (match). Reading: in PCPG, adding copy number to mRNA beats matched random gene panels at both panel sizes; in TGCT no model does (and its Wilcoxon floor of 0.0625 makes a per-target test impossible). One cohort, one contrast: not a replication. The topology part (Part B) is null in the summary rows read, except the TGCT Delaunay edge curvature (-0.111) that does not hold on the kNN graph.
