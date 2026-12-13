Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-10
Not reviewed by a human (not human-checked).
> **Feedback read:** REV-2026-12-10-02 (02-1, carrying REV-2026-12-10-01: 01-1; REV-2026-12-09-12: 12-1; REV-2026-12-09-11: 11-1..11-5) — changed: on live dlbcl_duke_2017 (n=1001 WES+log2CNA patients, 140 shared genes), Fused_Mut30_Plus_CNA30_Logistic differs from Plain_Mut30_Logistic (+0.0239) and beats Plain_CNA30_Logistic (+0.0494) on TUMOR_PURITY_GE70 (p_boot=0.0512/0.0016) while trailing Plain_CNA30 on HIGH_IPI_GE3 (-0.0191, p_boot=0.2374, Brier +0.0128, q_bh_6=0.0036); cov=0.900 conformal W/Marg is 0.9436 on AGE_AT_DIAGNOSIS and 0.6913 vs 0.9329 on NONPANEL_CNA_BURDEN; against B=200 frequency/variance-matched random 30-gene panels, Fused30 on TUMOR_PURITY_GE70 scores 0.7076 vs 0.6686 (random panels reproduce 81.20% of the gain (#335 flagged >=50%)); not changed: zero GeoMx spatial-curvature cohort added (05-3/06-2), zero 3rd EPIC methylation cohort added (06-1; D226 AML passes the registered gate with a small margin: +0.0137 AUROC over random, the matched null keeps 96.7 %), zero Lean #66 module added (05-4/06-4; 65 modules on origin/main after D225), zero OrgaSim-Topo geometry added (10-3), zero touch of D234 cohorts or D235 4,675 untouched MSK-MET patients (11-2), zero mechanistic citation of the running #316 blend test (06-4; #346 predicted T-cell/liver bridges null p=0.975/0.25), 10,000-draw paired bootstrap used as primary test with zero noise-column residual permutations (11-3), and 1/201 floor ties labelled exploratory/unrankable (06-3).

On dlbcl_duke_2017 TUMOR_PURITY_GE70 (n=1001), Fused_Mut30_Plus_CNA30_Logistic differs by +0.0239 AUROC vs Plain_Mut30_Logistic and +0.0494 vs Plain_CNA30_Logistic (p_boot=0.0512/0.0016). Against B=200 random 30-gene panels, Fused30 scores 0.7076 vs 0.6686 (81.20% flagged) on purity and +0.0193 vs +0.0080 (about half, 41.31%) on age.

# Loop D239 Facts -- Exploratory DLBCL Multi-Omic WES Mutations + `log2CNA` vs Single-Modality Baselines (`10-1`, `11-3`), Exact `cov = 0.900` Conformal (`24-4`), and Frequency/Variance-Matched `MatchedRandom_30` Panels (`10-4`) on Live `dlbcl_duke_2017` (`n = 1001`, `ext/D239`)

## Rule commit seen: `45edd94dce85da07b06a0a296df59922ceab9835`
- `origin/main` commit `45edd94d` (`65` Lean modules on `origin/main`; zero new Lean modules added here; `REV-2026-12-09-11`, `REV-2026-12-09-12`, `REV-2026-12-10-01`, and `REV-2026-12-10-02` read on off-main feedback branches).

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

### 1. Live `dlbcl_duke_2017` Cohort Provenance, API Scope & Non-`OrgaSim-Topo` Boundary (`15-3`, `10-3`)
- **Explicit Scope & Non-`OrgaSim-Topo` Boundary:** `dlbcl_duke_2017` (*Diffuse Large B-Cell Lymphoma, Duke, Cell 2017*) has `0` prior mentions on `origin/main`. Zero Ricci curvature, Hodge, Sheaf, FGW-OT, GeoMx, EPIC methylation (`10-3`), CCLE drugs (`0/48`), clinical/diagnostic/prognostic/dosing claims, NHANES, or touches of `D234`/`D235` cohorts (`11-2`).
- **Live cBioPortal API Pagination (`15-3`):** Fetched with `User-Agent: Python-urllib/3.11`:
  - Study metadata & sample lists: `allSampleCount=1001`, `sequencedSampleCount=1001`, `dlbcl_duke_2017_all=1001`, `dlbcl_duke_2017_sequenced=1001`, `dlbcl_duke_2017_log2CNA=1001` (`1001` `/samples` rows = **`1001` unique `patientId`s**).
  - Clinical (`clinicalDataType=PATIENT`, `pageSize=10000`): `13352` rows across `2` pages (`truncated_false_verified=1`).
  - Clinical (`clinicalDataType=SAMPLE`, `pageSize=10000`): `8091` rows across `1` pages (`truncated_false_verified=1`).
  - Shared WES + `log2CNA` Gene Universe: `150` mutated WES genes intersected with `log2CNA` yields **`140` complete genes** (`10` mutation-only genes excluded). All `30` curated DLBCL genes (`CURATED30`) lie inside the `140` genes, leaving `110` disjoint donor genes stratified in a `2` `mut_freq` x `2` `cna_sd` grid (`min_stratum_donor_ratio=1.32x`; `curated_mean_mut_freq=0.0738` vs `random_mean_mut_freq=0.0495` vs `bg=0.0334`; `curated_mean_cna_sd=0.2946` vs `random=0.2796` vs `bg=0.2648`).
  - Targets: `TUMOR_PURITY_GE70` (`n=1001`, `pos=784`, `corr_purity_total_mut=0.3344`, `corr_purity_mean_abs_cna=0.1827`), `IPI_LDH` (`n=891`, `pos=493`), `HIGH_IPI_GE3` (`n=761`, `pos=337`), `AGE_AT_DIAGNOSIS` (`n=950`), and out-of-panel `NONPANEL_CNA_BURDEN` (`n=1001` across the `110` non-curated genes).
- **PSV Integrity (`21-3`, `24-1`, `24-2`):** `3051` rows (`651` primary `is_control == false`, `2400` control draws `is_control == true`, `0` duplicate keys, `0` NaN/nulls, `library_warnings_captured=0`).

### 2. Part A1 (`10-1` + `11-3` Primary Paired Bootstrap): Multi-Omic `Mut30 + CNA30` vs Single-Modality Baselines (5-Fold Stratified CV)

| Target (`n`, `pos`) | Arm | `auroc` | `brier` | `log_loss` | `accuracy` |
|---|---|---|---|---|---|
| `TUMOR_PURITY_GE70` (`1001`, `784`) | `Plain_Mut30_Logistic` | `0.6837` | `0.1585` | `0.4876` | `0.7782` |
| `TUMOR_PURITY_GE70` (`1001`, `784`) | `Plain_CNA30_Logistic` | `0.6582` | `0.1626` | `0.4992` | `0.7792` |
| `TUMOR_PURITY_GE70` (`1001`, `784`) | `Fused_Mut30_Plus_CNA30_Logistic` | `0.7076` | `0.1568` | `0.4807` | `0.7682` |
| `TUMOR_PURITY_GE70` (`1001`, `784`) | `All140_Mut_Logistic` | `0.6941` | `0.1652` | `0.5116` | `0.7542` |
| `TUMOR_PURITY_GE70` (`1001`, `784`) | `All140_CNA_Logistic` | `0.6468` | `0.1673` | `0.5146` | `0.7712` |
| `TUMOR_PURITY_GE70` (`1001`, `784`) | `All140_Fused_Logistic` | `0.7116` | `0.1694` | `0.5272` | `0.7552` |
| `IPI_LDH` (`891`, `493`) | `Plain_Mut30_Logistic` | `0.5396` | `0.2498` | `0.6943` | `0.5488` |
| `IPI_LDH` (`891`, `493`) | `Plain_CNA30_Logistic` | `0.5775` | `0.2453` | `0.6850` | `0.5612` |
| `IPI_LDH` (`891`, `493`) | `Fused_Mut30_Plus_CNA30_Logistic` | `0.5891` | `0.2472` | `0.6918` | `0.5612` |
| `IPI_LDH` (`891`, `493`) | `All140_Mut_Logistic` | `0.5058` | `0.2957` | `0.8289` | `0.5219` |
| `IPI_LDH` (`891`, `493`) | `All140_CNA_Logistic` | `0.5666` | `0.2643` | `0.7416` | `0.5455` |
| `IPI_LDH` (`891`, `493`) | `All140_Fused_Logistic` | `0.5581` | `0.2961` | `0.8601` | `0.5297` |
| `HIGH_IPI_GE3` (`761`, `337`) | `Plain_Mut30_Logistic` | `0.4996` | `0.2586` | `0.7127` | `0.5375` |
| `HIGH_IPI_GE3` (`761`, `337`) | `Plain_CNA30_Logistic` | `0.5561` | `0.2472` | `0.6879` | `0.5585` |
| `HIGH_IPI_GE3` (`761`, `337`) | `Fused_Mut30_Plus_CNA30_Logistic` | `0.5369` | `0.2600` | `0.7200` | `0.5519` |
| `HIGH_IPI_GE3` (`761`, `337`) | `All140_Mut_Logistic` | `0.5099` | `0.2847` | `0.7942` | `0.5440` |
| `HIGH_IPI_GE3` (`761`, `337`) | `All140_CNA_Logistic` | `0.5590` | `0.2613` | `0.7314` | `0.5585` |
| `HIGH_IPI_GE3` (`761`, `337`) | `All140_Fused_Logistic` | `0.5632` | `0.2877` | `0.8412` | `0.5742` |

- **Constant-Prevalence Null References (`C0_ConstPrev_Null`) & Primary Family Complement (`11-3`):** `TUMOR_PURITY_GE70` (`prev=0.7832`, `maj_acc=0.7832`, `const_brier=0.1698`, `const_log_loss=0.5228` — all `6` logistic arms underperform majority-class accuracy `0.7832`); `IPI_LDH` (`prev=0.5533`, `maj_acc=0.5533`, `const_brier=0.2472`, `const_log_loss=0.6875`); `HIGH_IPI_GE3` (`prev=0.4428`, `maj_acc=0.5572`, `const_brier=0.2467`, `const_log_loss=0.6866`). Across the `6` primary multi-omic-vs-single-modality `q_bh_6` tests, `4/6` AUROC contrasts and `5/6` Brier contrasts fail `q_bh_6 < 0.05` (the sole significant Brier `q_bh_6` is `HIGH_IPI_GE3` `Fused30 - Plain_CNA30` degradation `+0.0128`, `q_bh_6=0.0036`).
- **Primary `10,000`-Draw Paired Bootstrap Contrasts (`11-3`, BH-FDR `q_bh_6` across `6` primary multi-omic-vs-single-modality tests; `CNA30 - Mut30` and `Fused30 - All140` secondary):**
  - `TUMOR_PURITY_GE70` `Fused30_minus_Plain_Mut30`: `Delta_auroc = +0.0239` (`95%` `[-0.0001, +0.0471]`, `p_boot=0.0512`), `Delta_brier = -0.0017` (`95%` `[-0.0060, +0.0026]`, `p_boot=0.4524`), `q_bh_6=0.0768` / `0.6926`.
  - `TUMOR_PURITY_GE70` `Fused30_minus_Plain_CNA30`: `Delta_auroc = +0.0494` (`95%` `[+0.0189, +0.0794]`, `p_boot=0.0016`), `Delta_brier = -0.0058` (`95%` `[-0.0110, -0.0006]`, `p_boot=0.0308`), `q_bh_6=0.0048` / `0.0924`.
  - `TUMOR_PURITY_GE70` `Plain_CNA30_minus_Plain_Mut30`: `Delta_auroc = -0.0254` (`95%` `[-0.0747, +0.0232]`, `p_boot=0.3108`), `Delta_brier = +0.0041` (`95%` `[-0.0027, +0.0110]`, `p_boot=0.2354`) (secondary).
  - `TUMOR_PURITY_GE70` `Fused30_minus_All140_Fused`: `Delta_auroc = -0.0040` (`95%` `[-0.0363, +0.0279]`, `p_boot=0.7883`), `Delta_brier = -0.0126` (`95%` `[-0.0222, -0.0032]`, `p_boot=0.0076`) (secondary).
  - `IPI_LDH` `Fused30_minus_Plain_Mut30`: `Delta_auroc = +0.0495` (`95%` `[+0.0173, +0.0818]`, `p_boot=0.0016`), `Delta_brier = -0.0027` (`95%` `[-0.0100, +0.0047]`, `p_boot=0.4766`), `q_bh_6=0.0048` / `0.6926`.
  - `IPI_LDH` `Fused30_minus_Plain_CNA30`: `Delta_auroc = +0.0117` (`95%` `[-0.0170, +0.0398]`, `p_boot=0.4240`), `Delta_brier = +0.0019` (`95%` `[-0.0049, +0.0087]`, `p_boot=0.5771`), `q_bh_6=0.4240` / `0.6926`.
  - `IPI_LDH` `Plain_CNA30_minus_Plain_Mut30`: `Delta_auroc = +0.0379` (`95%` `[-0.0142, +0.0894]`, `p_boot=0.1506`), `Delta_brier = -0.0046` (`95%` `[-0.0145, +0.0053]`, `p_boot=0.3652`) (secondary).
  - `IPI_LDH` `Fused30_minus_All140_Fused`: `Delta_auroc = +0.0310` (`95%` `[-0.0073, +0.0703]`, `p_boot=0.1158`), `Delta_brier = -0.0489` (`95%` `[-0.0651, -0.0328]`, `p_boot=0.0002`) (secondary).
  - `HIGH_IPI_GE3` `Fused30_minus_Plain_Mut30`: `Delta_auroc = +0.0374` (`95%` `[+0.0013, +0.0730]`, `p_boot=0.0424`), `Delta_brier = +0.0014` (`95%` `[-0.0069, +0.0100]`, `p_boot=0.7549`), `q_bh_6=0.0768` / `0.7549`.
  - `HIGH_IPI_GE3` `Fused30_minus_Plain_CNA30`: `Delta_auroc = -0.0191` (`95%` `[-0.0516, +0.0130]`, `p_boot=0.2374`), `Delta_brier = +0.0128` (`95%` `[+0.0054, +0.0205]`, `p_boot=0.0006`), `q_bh_6=0.2849` / `0.0036`.
  - `HIGH_IPI_GE3` `Plain_CNA30_minus_Plain_Mut30`: `Delta_auroc = +0.0565` (`95%` `[+0.0006, +0.1147]`, `p_boot=0.0486`), `Delta_brier = -0.0114` (`95%` `[-0.0224, -0.0009]`, `p_boot=0.0340`) (secondary).
  - `HIGH_IPI_GE3` `Fused30_minus_All140_Fused`: `Delta_auroc = -0.0262` (`95%` `[-0.0693, +0.0158]`, `p_boot=0.2116`), `Delta_brier = -0.0277` (`95%` `[-0.0445, -0.0111]`, `p_boot=0.0008`) (secondary).

### 3. Part A2 (`24-4`, `11-3`): Continuous Regression & Exact `cov = 0.900` Conformal Envelopes

| Target (`n`) | Arm | `OOF R^2` (`d vs Mut30`) | `Spearman` | `nom_010` (`cov`, `width`, `winkler`, `W/Marg`) | `matched cov=0.900` (`cov`, `width`, `winkler`, `W/Marg`, `dWink vs C0`) |
|---|---|---|---|---|---|
| `AGE_AT_DIAGNOSIS` (`950`) | `C0_NoModel_Marginal` | `-0.0017` (`-0.0053`) | `-0.0535` | `0.8968`, `51.7000`, `62.8579`, `1.0000` | `0.9000`, `52.0672`, `63.1528`, `1.0000`, `+0.0000` |
| `AGE_AT_DIAGNOSIS` (`950`) | `Plain_Mut30_Ridge` | `+0.0036` (`+0.0000`) | `+0.0270` | `0.9021`, `50.2646`, `64.5349`, `0.9722` | `0.9000`, `49.9496`, `64.2997`, `0.9593`, `+1.1469` |
| `AGE_AT_DIAGNOSIS` (`950`) | `Plain_CNA30_Ridge` | `+0.0161` (`+0.0126`) | `+0.1378` | `0.9000`, `49.5479`, `64.6230`, `0.9584` | `0.9000`, `49.5479`, `64.6230`, `0.9516`, `+1.4703` |
| `AGE_AT_DIAGNOSIS` (`950`) | `Fused_Mut30_CNA30_Ridge` | `+0.0193` (`+0.0157`) | `+0.1212` | `0.8989`, `48.9359`, `64.1089`, `0.9465` | `0.9000`, `49.1301`, `64.2428`, `0.9436`, `+1.0900` |
| `AGE_AT_DIAGNOSIS` (`950`) | `All140_Mut_Ridge` | `-0.0030` (`-0.0065`) | `+0.0489` | `0.9000`, `49.9376`, `65.3260`, `0.9659` | `0.9000`, `49.9376`, `65.3260`, `0.9591`, `+2.1732` |
| `AGE_AT_DIAGNOSIS` (`950`) | `All140_CNA_Ridge` | `+0.0183` (`+0.0147`) | `+0.1519` | `0.8989`, `49.5696`, `64.5501`, `0.9588` | `0.9000`, `49.7491`, `64.7017`, `0.9555`, `+1.5490` |
| `AGE_AT_DIAGNOSIS` (`950`) | `All140_Fused_Ridge` | `+0.0201` (`+0.0166`) | `+0.1423` | `0.9011`, `49.6724`, `64.6189`, `0.9608` | `0.9000`, `49.4871`, `64.4567`, `0.9504`, `+1.3040` |
| `NONPANEL_CNA_BURDEN` (`1001`) | `C0_NoModel_Marginal` | `-0.0025` (`-0.0674`) | `-0.0715` | `0.9021`, `0.2571`, `0.3187`, `1.0000` | `0.9000`, `0.2559`, `0.3173`, `1.0000`, `+0.0000` |
| `NONPANEL_CNA_BURDEN` (`1001`) | `Plain_Mut30_Ridge` | `+0.0649` (`+0.0000`) | `+0.2713` | `0.9051`, `0.2416`, `0.3240`, `0.9397` | `0.9000`, `0.2387`, `0.3206`, `0.9329`, `+0.0033` |
| `NONPANEL_CNA_BURDEN` (`1001`) | `Plain_CNA30_Ridge` | `+0.4801` (`+0.4152`) | `+0.7192` | `0.9061`, `0.1802`, `0.2502`, `0.7008` | `0.9000`, `0.1767`, `0.2464`, `0.6908`, `-0.0710` |
| `NONPANEL_CNA_BURDEN` (`1001`) | `Fused_Mut30_CNA30_Ridge` | `+0.4881` (`+0.4231`) | `+0.7181` | `0.9061`, `0.1804`, `0.2469`, `0.7015` | `0.9000`, `0.1769`, `0.2433`, `0.6913`, `-0.0740` |
| `NONPANEL_CNA_BURDEN` (`1001`) | `All140_Mut_Ridge` | `+0.0424` (`-0.0225`) | `+0.2176` | `0.8981`, `0.2442`, `0.3247`, `0.9495` | `0.9000`, `0.2456`, `0.3263`, `0.9597`, `+0.0089` |

- **Leakage Exclusion on `NONPANEL_CNA_BURDEN` (`5` vs `7` Arms) & Fixed-OOF Bootstrap Caveat:** `NONPANEL_CNA_BURDEN` omits `All140_CNA_Ridge`, `All140_Fused_Ridge`, and Part B `MatchedRandom_30` by design to prevent target leakage because the target (`mean(|log2CNA|)`) is computed directly over the `110` non-curated background genes contained inside `All140_CNA` and the donor pool. Bootstrap CIs resample fixed OOF predictions/half-widths across patients (`B=10,000`), so `delta_matched_w_over_marg` CIs omit inner-fold calibration quantile variance.
- **Continuous `10,000`-Draw Paired Bootstrap Contrasts (`11-3`, BH-FDR `q_bh_4` across `4` primary modality contrasts):**
  - `AGE_AT_DIAGNOSIS` `Fused30_minus_Plain_Mut30`: `Delta_R2 = +0.0157` (`95%` `[+0.0025, +0.0285]`, `p_boot=0.0204`), `Delta_matched_winkler = -0.0569` (`95%` `[-0.6696, +0.5644]`, `p_boot=0.8543`), `Delta_matched_W/Marg = -0.0157` (`95%` `[-0.0165, -0.0150]`, `p_boot=0.0002`), `q_bh_4=0.0408` / `0.8543` / `0.0003`.
  - `AGE_AT_DIAGNOSIS` `Fused30_minus_Plain_CNA30`: `Delta_R2 = +0.0032` (`95%` `[-0.0056, +0.0120]`, `p_boot=0.4762`), `Delta_matched_winkler = -0.3803` (`95%` `[-0.8017, +0.0167]`, `p_boot=0.0594`), `Delta_matched_W/Marg = -0.0080` (`95%` `[-0.0086, -0.0074]`, `p_boot=0.0002`), `q_bh_4=0.4762` / `0.1188` / `0.0003`.
  - `AGE_AT_DIAGNOSIS` `Plain_CNA30_minus_Plain_Mut30`: `Delta_R2 = +0.0126` (`95%` `[-0.0058, +0.0308]`, `p_boot=0.1776`), `Delta_matched_winkler = +0.3234` (`95%` `[-0.4684, +1.1606]`, `p_boot=0.4418`), `Delta_matched_W/Marg = -0.0077` (`95%` `[-0.0088, -0.0066]`, `p_boot=0.0002`) (secondary).
  - `NONPANEL_CNA_BURDEN` `Fused30_minus_Plain_Mut30`: `Delta_R2 = +0.4231` (`95%` `[+0.3642, +0.4769]`, `p_boot=0.0002`), `Delta_matched_winkler = -0.0773` (`95%` `[-0.0954, -0.0589]`, `p_boot=0.0002`), `Delta_matched_W/Marg = -0.2415` (`95%` `[-0.2421, -0.2409]`, `p_boot=0.0002`), `q_bh_4=0.0008` / `0.0008` / `0.0003`.
  - `NONPANEL_CNA_BURDEN` `Fused30_minus_Plain_CNA30`: `Delta_R2 = +0.0079` (`95%` `[-0.0081, +0.0240]`, `p_boot=0.3252`), `Delta_matched_winkler = -0.0030` (`95%` `[-0.0083, +0.0022]`, `p_boot=0.2536`), `Delta_matched_W/Marg = +0.0006` (`95%` `[-0.0000, +0.0011]`, `p_boot=0.0506`), `q_bh_4=0.4336` / `0.3381` / `0.0506`.
  - `NONPANEL_CNA_BURDEN` `Plain_CNA30_minus_Plain_Mut30`: `Delta_R2 = +0.4152` (`95%` `[+0.3503, +0.4749]`, `p_boot=0.0002`), `Delta_matched_winkler = -0.0742` (`95%` `[-0.0931, -0.0550]`, `p_boot=0.0002`), `Delta_matched_W/Marg = -0.2421` (`95%` `[-0.2427, -0.2415]`, `p_boot=0.0002`) (secondary).

### 4. Part B (`10-4` `LL-16`): `CURATED30` vs `B = 200` Frequency/Variance-Matched Random 30-Gene Panels (`BH-FDR` across `12` tests)

| Target (`n`) | Modality | Metric | `CURATED30` Obs | `B=200` Random Mean (SD) | Rank `/201` | `p_emp` (`q_bh`) | `matched_null_share_pct` (`#335` flag `>=50%`) |
|---|---|---|---|---|---|---|---|
| `TUMOR_PURITY_GE70` (`1001`) | `Mut30` | `auroc` | `0.6837` | `0.6250` (`0.0160`) | `1/201` | `0.004975` (`0.009950`) | `68.08%` (`flag=1`) |
| `TUMOR_PURITY_GE70` (`1001`) | `CNA30` | `auroc` | `0.6582` | `0.6248` (`0.0125`) | `1/201` | `0.004975` (`0.009950`) | `78.90%` (`flag=1`) |
| `TUMOR_PURITY_GE70` (`1001`) | `Fused30` | `auroc` | `0.7076` | `0.6686` (`0.0130`) | `1/201` | `0.004975` (`0.009950`) | `81.20%` (`flag=1`) |
| `IPI_LDH` (`891`) | `Mut30` | `auroc` | `0.5396` | `0.4682` (`0.0165`) | `1/201` | `0.004975` (`0.009950`) | `-80.47%` (`flag=0`) |
| `IPI_LDH` (`891`) | `CNA30` | `auroc` | `0.5775` | `0.5432` (`0.0153`) | `4/201` | `0.019900` (`0.026534`) | `55.78%` (`flag=1`) |
| `IPI_LDH` (`891`) | `Fused30` | `auroc` | `0.5891` | `0.5105` (`0.0183`) | `1/201` | `0.004975` (`0.009950`) | `11.79%` (`flag=0`) |
| `HIGH_IPI_GE3` (`761`) | `Mut30` | `auroc` | `0.4996` | `0.4742` (`0.0201`) | `19/201` | `0.094527` (`0.094527`) | `100.00%` (`flag=1`) |
| `HIGH_IPI_GE3` (`761`) | `CNA30` | `auroc` | `0.5561` | `0.5139` (`0.0190`) | `2/201` | `0.009950` (`0.017058`) | `24.76%` (`flag=0`) |
| `HIGH_IPI_GE3` (`761`) | `Fused30` | `auroc` | `0.5369` | `0.4956` (`0.0196`) | `7/201` | `0.034826` (`0.037992`) | `-11.83%` (`flag=0`) |
| `AGE_AT_DIAGNOSIS` (`950`) | `Mut30` | `oof_r2` | `0.0036` | `-0.0040` (`0.0027`) | `1/201` | `0.004975` (`0.009950`) | `-112.91%` (`flag=0`) |
| `AGE_AT_DIAGNOSIS` (`950`) | `CNA30` | `oof_r2` | `0.0161` | `0.0067` (`0.0036`) | `6/201` | `0.029851` (`0.035821`) | `41.37%` (`flag=0`) |
| `AGE_AT_DIAGNOSIS` (`950`) | `Fused30` | `oof_r2` | `0.0193` | `0.0080` (`0.0043`) | `3/201` | `0.014925` (`0.022388`) | `41.31%` (`flag=0`) |
- **Exploratory Floor & `#335` Share Disclosure (`06-3`, `11-4`):** `6/12` Part B empirical p-values sit on the `1/201 = 0.004975` floor (exploratory, unrankable among floor-tied draws, multiplicity-adjusted via `BH FDR` across `12` Part B tests), and `5/12` trigger the `#335` `>= 50.0%` flag (`TUMOR_PURITY_GE70` `Fused30` `81.20%`, `CNA30` `78.90%`, `Mut30` `68.08%`; `IPI_LDH` `CNA30` `55.78%`; and `HIGH_IPI_GE3` `Mut30` clamped at `100.00%` because `curated_obs=0.4996 < 0.50` chance). By `11-4`, on `TUMOR_PURITY_GE70`, random panels reproduce 81.20% of the gain (#335 flagged >=50%) for `Fused30`, random panels reproduce 78.90% of the gain (#335 flagged >=50%) for `CNA30`, and random panels reproduce 68.08% of the gain (#335 flagged >=50%) for `Mut30`; on `IPI_LDH`, random panels reproduce about half (55.78%) of the gain (#335 flagged >=50%) for `CNA30`; and on `AGE_AT_DIAGNOSIS`, random panels reproduce about half (41.37%) of the gain for `CNA30` and random panels reproduce about half (41.31%) of the gain for `Fused30`.

## Opposite findings

1. **Fusing `Mut30` Into `CNA30` Trails `Plain_CNA30` on `HIGH_IPI_GE3` (`-0.0191` AUROC, Brier `+0.0128`) and Adds Null Gain on `IPI_LDH` (`+0.0117`) and `NONPANEL_CNA_BURDEN` (`+0.0079` `R^2`):** On `HIGH_IPI_GE3`, `Fused_Mut30_Plus_CNA30_Logistic` (`0.5369`) trails standalone `Plain_CNA30_Logistic` (`0.5561`, paired `Delta=-0.0191`, `95%` `[-0.0516, +0.0130]`, `p_boot=0.2374`) while significantly degrading Brier (`+0.0128`, `p_boot=0.0006`, `q_bh_6=0.0036`; `Plain_CNA30 - Plain_Mut30 = +0.0565`, `p_boot=0.0486`). `Fused30` also trails `C0_ConstPrev_Null` on `HIGH_IPI_GE3` calibration (`Brier=0.2600` vs `0.2467`), and all `6` `TUMOR_PURITY_GE70` arms fall below majority-class accuracy (`0.7832`). On `IPI_LDH`, `Fused30 - Plain_CNA30` gives `Delta=+0.0117` (`p_boot=0.4240`; `Plain_CNA30 - Plain_Mut30 = +0.0379`, `p_boot=0.1506`), and on `NONPANEL_CNA_BURDEN`, `Fused_Mut30_CNA30_Ridge - Plain_CNA30_Ridge` gives `Delta_R2 = +0.0079` (`p_boot=0.3252`, `W/Marg = 0.6913` vs `0.6908`, `Delta=+0.0006`).
2. **`AGE_AT_DIAGNOSIS` Genomic Predictability Is Minimal and Conformal Envelopes Stay Near-Marginal (`W/Marg = 0.9436`):** Across `n = 950`, `Fused_Mut30_CNA30_Ridge` reaches only `OOF R^2 = +0.0193` (`Plain_CNA30 = +0.0161`, `Plain_Mut30 = +0.0036`) and loses to `C0_NoModel_Marginal` on `matched_winkler` (`+1.0900`, all genomic arms `W/Marg = 0.9436..0.9593`).
3. **`TUMOR_PURITY_GE70` Reflects Assay Sensitivity (`corr=0.3344` / `0.1827`) and Random Panels Retain High Share:** Higher tumor purity increases somatic mutation calling and `log2CNA` amplitude (`corr_purity_total_mut=0.3344`, `corr_purity_mean_abs_cna=0.1827`), so `B = 200` matched random 30-gene panels achieve `0.6686` AUROC (`random panels reproduce 81.20% of the gain (#335 flagged >=50%)`, `#335` flag `1`).
4. **Targeted WES+CNA Pool Bounds (`10` Excluded Genes & `min_stratum_donor_ratio=1.32x`):** Only `140/150` WES genes carry `log2CNA` data, and `CURATED30` exhibits higher `mut_freq` (`0.0738` vs background `0.0334`, matched random `0.0495`) and `cna_sd` (`0.2946` vs background `0.2648`, matched random `0.2796`).

## Exploratory

All outputs in `ext_d239_dlbcl_duke_2017_cna_vs_mutations_and_random_panels.json`, `ext_d239_dlbcl_duke_2017_cna_vs_mutations_and_random_panels_summary.psv`, and `ext_d239_dlbcl_duke_2017_cna_vs_mutations_and_random_panels_facts.md` (under `results/`) are `not human-checked` exploratory research artifacts on `dlbcl_duke_2017` (`cpu_only`, runtime `72.41s`). Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero NHANES; zero CCLE drugs (`0/48`); zero GeoMx (`05-3`); zero 3rd EPIC methylation cohort (`06-1`); zero Lean #66 modules (`05-4/06-4`); zero `OrgaSim-Topo` geometry (`10-3`); zero touch of `D234`/`D235` cohorts (`11-2`); zero mechanistic citation of running `#316` blend test (`06-4`); and zero edits outside `ext_d239_dlbcl_duke_2017_cna_vs_mutations_and_random_panels*`. Verifier receipts: live `VERIFIER: PASS (live_dlbcl_duke_2017; n=1001; psv=3051; prim_checked=651; ctrl_series=12; max_diff=4.98e-11)`; offline `VERIFIER: PASS (offline_verified; n=1001; psv=3051; prim_checked=651; ctrl_series=12; max_diff=4.98e-11)`.

## Corrections after review

Round `REV-2026-12-10-03`, written by a language model (Claude), not human-checked.

- **Checked at source, correct.** Live cBioPortal `dlbcl_duke_2017`: `1001` samples from `1001` patients.
- **Honest reading.** Fusing mutations and copy number is not shown to beat mutations alone on tumour purity (`+0.024`, `p_boot = 0.051`). Random panels reproduce `81 %` of the fused panel's gain, which is flagged. On high IPI the fusion does worse than copy number alone. Taken together, no multi-omic gain is shown in this cohort.
- **Not re-run:** the fits, the bootstrap and the 200 panels.
