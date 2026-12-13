Writer: Antigravity (model-assisted exploratory research)
Date: 2026-12-10
Not reviewed by a human (not human-checked).
> **Feedback read:** REV-2026-12-10-02 (02-1, carrying REV-2026-12-10-01: 01-1; REV-2026-12-09-12: 12-1; REV-2026-12-09-11: 11-1..11-5) — changed: on live pancan_pcawg_2020 (n=2565 unique patients, n=2437 across 17 tissues, n=2314 AGE), WGS_MutSig_Only_Logistic and Fused_MutSig_Plus_Driver30_Logistic beat Plain_Driver30_MutCNA_Logistic by +0.1304 and +0.1349 macro-AUROC (10,000-draw paired p_boot=0.0002, ICGC<->TCGA transfer +0.2009 / +0.1758); on AGE cov=0.900 conformal, Fused_MutSig_Driver30_Ridge beats Plain_Driver30_Ridge (Delta_R2=+0.2290, W/Marg=0.7457 vs 0.9000) while trailing CancerType_Only (OOF R^2=+0.4758, W/Marg=0.6091); against B=200 matched random 30-gene panels, Plain_Driver30 scores 0.8464 vs 0.6669 (random panels reproduce about half (48.17%) of the gain); not changed: zero GeoMx spatial-curvature cohort added (05-3/06-2), zero 3rd EPIC methylation cohort added (06-1; D226 AML passes the registered gate with a small margin: +0.0137 AUROC over random, the matched null keeps 96.7 %), zero Lean #66 module added (05-4/06-4; 65 modules on origin/main after D225), zero OrgaSim-Topo geometry added (10-3), zero touch of D234 cohorts or D235 4,675 untouched MSK-MET patients (11-2), zero mechanistic citation of the running #316 blend test (06-4; #346 predicted T-cell/liver bridges null p=0.975/0.25), 10,000-draw paired bootstrap used as primary test with zero noise-column residual permutations (11-3), and 1/201 floor ties labelled exploratory/unrankable (06-3).

On pancan_pcawg_2020 (n=2437), WGS_MutSig_Only_Logistic and Fused_MutSig_Plus_Driver30_Logistic beat Plain_Driver30_MutCNA_Logistic by +0.1304 and +0.1349 macro-AUROC (paired p_boot=0.0002). Against B=200 random 30-gene panels, Plain_Driver30 scores 0.8464 vs 0.6669 (random panels reproduce about half, 48.17%).

# Loop D238 Facts -- Exploratory Pan-Cancer WGS Mutational Signatures (`SBS`/`DBS`/`ID`) vs `Plain_Driver30` Baseline (`10-1`, `11-3`), ICGC/TCGA Transfer, `MatchedRandom_30` Panels (`10-4`), and Matched `cov = 0.900` Conformal `AGE` (`24-4`) on Live `pancan_pcawg_2020` (`n = 2565`, `ext/D238`)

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

### 1. Live `pancan_pcawg_2020` Cohort Provenance, API Scope & Non-`OrgaSim-Topo` Boundary (`15-3`, `10-3`)
- **Explicit Scope & Non-`OrgaSim-Topo` Boundary:** `pancan_pcawg_2020` (*Pan-cancer analysis of whole genomes, ICGC/TCGA, Nature 2020*) has `0` prior mentions on `origin/main`. Zero Ricci curvature, Hodge, Sheaf, FGW-OT, GeoMx, EPIC methylation (`10-3`), CCLE drugs (`0/48`), clinical/diagnostic/prognostic/dosing claims, NHANES, or touches of `D234`/`D235` cohorts (`11-2`).
- **Live cBioPortal API Pagination & Patient Deduplication (`15-3`):** Fetched with `User-Agent: Python-urllib/3.11`:
  - Study metadata: `allSampleCount=2922`, `sequencedSampleCount=2683`, `cnaSampleCount=2703`, sample list `pancan_pcawg_2020_cnaseq` (`2683` samples; `/samples` endpoint returns `2997` rows including `75` excluded samples outside `pancan_pcawg_2020_all`). Deterministic patient deduplication (Primary preferred, lexicographical `sampleId` tie-break) collapses `118` duplicate samples to yield **`2565` unique `patientId`s**.
  - Clinical (`clinicalDataType=PATIENT`, `pageSize=10000`): `15187` rows across `2` pages (`truncated_false_verified=1`).
  - Clinical (`clinicalDataType=SAMPLE`, `pageSize=10000`): `70910` rows across `8` pages (`truncated_false_verified=1`).
  - WGS Mutational Signatures (`generic_assay_data`, unnormalized raw signature counts): `65` `SBS` (`pancan_pcawg_2020_mutational_signatures_contribution_SBS`) + `11` `DBS` (`pancan_pcawg_2020_mutational_signatures_contribution_DBS`, `2592`/`2683` raw `cnaseq` samples; `91` zero-DBS samples filled `0.0`) + `17` `ID` (`pancan_pcawg_2020_mutational_signatures_contribution_ID`) = **`93` features**.
  - `Driver30` (`30` curated pan-cancer genes): `pancan_pcawg_2020_mutations` (nonsynonymous: excluding `Silent`/`Intron`/`IGR`/`Flank`) + `pancan_pcawg_2020_cna` (`|val|>=2` binary indicator) = `60` features (`projection=SUMMARY`); background pool `1718` `>=99.9%` CNA-covered protein-coding genes (`>= 600` required; `curated_mean_alt_rate=0.0931` vs `random_mean_alt_rate=0.0759`, `min_stratum_donor_ratio=18.56x` background-pool genes per curated gene).
- **Target Selections & Complements (`n >= 1,000`):** (1) `HISTOLOGY_TIER2 >= 40` patients (`17` tissues, class range `44..312`, **`n = 2437`**, `128` patients excluded in `<40` histologies); (2) ICGC non-TCGA (`PROJECT_CODE` not ending `-US`, `n = 1067`) <-> TCGA (`*-US`, `n = 480`) total `n = 1547` across `9` shared tissues (`>= 15` per domain; `890` of the `17`-tissue cohort and `1018` overall excluded); (3) Continuous `AGE` (**`n = 2314`** inside the `17` tissues, `123` missing `AGE`; `CELLULARITY` excluded because deduplicated `n = 708 < 1,000`). Part A classification/transfer/conformal metrics report macro/pooled totals without per-tissue or tissue-conditional conformal stratification.
- **PSV Integrity (`21-3`, `24-1`, `24-2`):** `745` rows (`345` primary `is_control == false`, `400` control draws `is_control == true`, `0` duplicate keys, `0` NaN/nulls, `library_warnings_captured=0`).

### 2. Part A1 (`10-1` + `11-3` Primary Paired Bootstrap): 17-Tissue `HISTOLOGY_TIER2` 5-Fold Stratified CV (`n = 2437`)

| Arm (`n = 2,437`, `17` tissues) | `macro_auroc` | `multiclass_brier` | `log_loss` | `accuracy` |
|---|---|---|---|---|
| `Plain_Driver30_MutCNA_Logistic` | `0.8464` | `0.6910` | `1.8576` | `0.4670` |
| `WGS_MutSig_Only_Logistic` | `0.9768` | `0.2641` | `0.6770` | `0.8252` |
| `Fused_MutSig_Plus_Driver30_Logistic` | `0.9813` | `0.2459` | `0.6215` | `0.8355` |

- **Primary `10,000`-Draw Paired Bootstrap Contrasts (`11-3`, BH-FDR `q_bh_2` across `2` primary method-vs-plain-baseline tests; `Fused - WGS_MutSig_Only` secondary):**
  - `WGS_MutSig_Only_Logistic` minus `Plain_Driver30_MutCNA_Logistic`: `Delta_macro_auroc = +0.1304` (`95%` boot CI `[+0.1189, +0.1419]`, `p_boot=0.0002`), `Delta_multiclass_brier = -0.4269` (`95%` boot CI `[-0.4514, -0.4025]`, `p_boot=0.0002`), `q_bh_2=0.0002` / `0.0002`.
  - `Fused_MutSig_Plus_Driver30_Logistic` minus `Plain_Driver30_MutCNA_Logistic`: `Delta_macro_auroc = +0.1349` (`95%` boot CI `[+0.1246, +0.1453]`, `p_boot=0.0002`), `Delta_multiclass_brier = -0.4452` (`95%` boot CI `[-0.4667, -0.4236]`, `p_boot=0.0002`), `q_bh_2=0.0002` / `0.0002`.
  - `Fused_MutSig_Plus_Driver30_Logistic` minus `WGS_MutSig_Only_Logistic`: `Delta_macro_auroc = +0.0044` (`95%` boot CI `[+0.0013, +0.0075]`, `p_boot=0.0076`), `Delta_multiclass_brier = -0.0182` (`95%` boot CI `[-0.0327, -0.0039]`, `p_boot=0.0132`) (secondary).

### 3. Part A2: Cross-Consortium Domain Transfer (`ICGC non-TCGA <-> TCGA`, `9` Shared Tissues, `n_ICGC=1067`, `n_TCGA=480`)

| Direction (`n_tr` -> `n_te`) | Arm | `macro_auroc` | `multiclass_brier` | `log_loss` | `accuracy` |
|---|---|---|---|---|---|
| `ICGC_to_TCGA` (`1067->480`) | `Plain_Driver30_MutCNA_Logistic` | `0.7733` | `0.8762` | `2.8213` | `0.3604` |
| `ICGC_to_TCGA` (`1067->480`) | `WGS_MutSig_Only_Logistic` | `0.9742` | `0.3220` | `0.7998` | `0.7812` |
| `ICGC_to_TCGA` (`1067->480`) | `Fused_MutSig_Plus_Driver30_Logistic` | `0.9566` | `0.4462` | `1.0984` | `0.6896` |
| `TCGA_to_ICGC` (`480->1067`) | `Plain_Driver30_MutCNA_Logistic` | `0.7738` | `0.9051` | `2.4523` | `0.3046` |
| `TCGA_to_ICGC` (`480->1067`) | `WGS_MutSig_Only_Logistic` | `0.9496` | `0.3808` | `0.9543` | `0.7226` |
| `TCGA_to_ICGC` (`480->1067`) | `Fused_MutSig_Plus_Driver30_Logistic` | `0.9501` | `0.4197` | `1.0290` | `0.7057` |

- **Cross-Consortium `10,000`-Draw Paired Test-Patient Bootstrap (`11-3`, BH-FDR `q_bh_2` per direction):**
  - `ICGC_to_TCGA` `WGS_MutSig_Only_minus_Plain_Driver30`: `Delta_macro_auroc = +0.2009` (`95%` `[+0.1754, +0.2274]`, `p_boot=0.0002`), `Delta_multiclass_brier = -0.5542` (`95%` `[-0.6181, -0.4917]`, `p_boot=0.0002`), `Delta_log_loss = -2.0214` (`95%` `[-2.3019, -1.7510]`, `p_boot=0.0002`), `q_bh_2=0.0002` / `0.0002`.
  - `ICGC_to_TCGA` `Fused_minus_Plain_Driver30`: `Delta_macro_auroc = +0.1833` (`95%` `[+0.1616, +0.2052]`, `p_boot=0.0002`), `Delta_multiclass_brier = -0.4300` (`95%` `[-0.4849, -0.3724]`, `p_boot=0.0002`), `Delta_log_loss = -1.7228` (`95%` `[-1.9414, -1.5065]`, `p_boot=0.0002`), `q_bh_2=0.0002` / `0.0002`.
  - `ICGC_to_TCGA` `Fused_minus_WGS_MutSig_Only`: `Delta_macro_auroc = -0.0177` (`95%` `[-0.0276, -0.0086]`, `p_boot=0.0002`), `Delta_multiclass_brier = +0.1242` (`95%` `[+0.0848, +0.1656]`, `p_boot=0.0002`), `Delta_log_loss = +0.2986` (`95%` `[+0.1860, +0.4177]`, `p_boot=0.0002`) (secondary).
  - `TCGA_to_ICGC` `WGS_MutSig_Only_minus_Plain_Driver30`: `Delta_macro_auroc = +0.1758` (`95%` `[+0.1564, +0.1960]`, `p_boot=0.0002`), `Delta_multiclass_brier = -0.5243` (`95%` `[-0.5653, -0.4826]`, `p_boot=0.0002`), `Delta_log_loss = -1.4980` (`95%` `[-1.6481, -1.3466]`, `p_boot=0.0002`), `q_bh_2=0.0002` / `0.0002`.
  - `TCGA_to_ICGC` `Fused_minus_Plain_Driver30`: `Delta_macro_auroc = +0.1763` (`95%` `[+0.1587, +0.1945]`, `p_boot=0.0002`), `Delta_multiclass_brier = -0.4853` (`95%` `[-0.5224, -0.4474]`, `p_boot=0.0002`), `Delta_log_loss = -1.4233` (`95%` `[-1.5493, -1.2984]`, `p_boot=0.0002`), `q_bh_2=0.0002` / `0.0002`.
  - `TCGA_to_ICGC` `Fused_minus_WGS_MutSig_Only`: `Delta_macro_auroc = +0.0006` (`95%` `[-0.0051, +0.0060]`, `p_boot=0.8497`), `Delta_multiclass_brier = +0.0390` (`95%` `[+0.0176, +0.0610]`, `p_boot=0.0006`), `Delta_log_loss = +0.0747` (`95%` `[+0.0143, +0.1346]`, `p_boot=0.0154`) (secondary).

### 4. Part A3 (`24-4`): Continuous `AGE` Regression & Exact `cov = 0.900` Conformal Envelopes (`n = 2314`)

| Arm (`AGE`, `n = 2,314`) | `OOF R^2` (`d vs Driver30`) | `Spearman` | `nom_010` (`cov`, `width`, `winkler`, `W/Marg`) | `matched cov=0.900` (`cov`, `width`, `winkler`, `W/Marg`, `dWink vs C0`) |
|---|---|---|---|---|
| `C0_NoModel_Marginal` | `-0.0004` (`-0.1187`) | `-0.0273` | `0.9097`, `70.4002`, `77.8591`, `1.0000` | `0.9000`, `69.0825`, `76.9040`, `1.0000`, `+0.0000` |
| `CancerType_Only` | `+0.4758` (`+0.3575`) | `+0.4672` | `0.9006`, `42.1539`, `61.6571`, `0.5988` | `0.9000`, `42.0752`, `61.5412`, `0.6091`, `-15.3628` |
| `Plain_Driver30_Ridge` | `+0.1182` (`+0.0000`) | `+0.3229` | `0.9015`, `62.6049`, `82.2842`, `0.8893` | `0.9000`, `62.1771`, `82.0010`, `0.9000`, `+5.0970` |
| `WGS_MutSig_Only_Ridge` | `+0.2695` (`+0.1513`) | `+0.3176` | `0.9006`, `53.2195`, `73.5433`, `0.7560` | `0.9000`, `53.1130`, `73.4358`, `0.7688`, `-3.4682` |
| `Fused_MutSig_Driver30_Ridge` | `+0.3472` (`+0.2290`) | `+0.4156` | `0.9019`, `51.9154`, `68.1117`, `0.7374` | `0.9000`, `51.5129`, `67.7185`, `0.7457`, `-9.1855` |

- **Fixed-OOF Bootstrap CI Caveat:** Paired patient resampling (`B=10,000`) over fixed OOF outputs treats model fits and inner-fold calibration quantiles as deterministic constants, so `delta_matched_w_over_marg` CIs omit inner-fold quantile variance.
- **`AGE` `10,000`-Draw Paired Bootstrap Contrasts (`11-3`, BH-FDR `q_bh_2` across `2` primary method-vs-plain-baseline tests):**
  - `WGS_MutSig_Only_minus_Plain_Driver30`: `Delta_R2 = +0.1513` (`95%` `[+0.0976, +0.2006]`, `p_boot=0.0002`), `Delta_matched_winkler = -8.5652` (`95%` `[-12.0615, -4.9146]`, `p_boot=0.0002`), `Delta_matched_W/Marg = -0.1312` (`95%` `[-0.1317, -0.1307]`, `p_boot=0.0002`), `q_bh_2=0.0002` / `0.0002` / `0.0002`.
  - `Fused_minus_Plain_Driver30`: `Delta_R2 = +0.2290` (`95%` `[+0.1824, +0.2725]`, `p_boot=0.0002`), `Delta_matched_winkler = -14.2825` (`95%` `[-17.6083, -10.8862]`, `p_boot=0.0002`), `Delta_matched_W/Marg = -0.1544` (`95%` `[-0.1546, -0.1541]`, `p_boot=0.0002`), `q_bh_2=0.0002` / `0.0002` / `0.0002`.
  - `Fused_minus_CancerType_Only`: `Delta_R2 = -0.1285` (`95%` `[-0.1771, -0.0801]`, `p_boot=0.0002`), `Delta_matched_winkler = +6.1773` (`95%` `[+2.2723, +10.0016]`, `p_boot=0.0010`), `Delta_matched_W/Marg = +0.1366` (`95%` `[+0.1364, +0.1368]`, `p_boot=0.0002`) (secondary).
  - `Fused_minus_WGS_MutSig_Only`: `Delta_R2 = +0.0777` (`95%` `[+0.0505, +0.1055]`, `p_boot=0.0002`), `Delta_matched_winkler = -5.7173` (`95%` `[-7.9268, -3.5745]`, `p_boot=0.0002`), `Delta_matched_W/Marg = -0.0232` (`95%` `[-0.0236, -0.0227]`, `p_boot=0.0002`) (secondary).

### 5. Part B (`10-4` `LL-16`): `Plain_Driver30` vs `B = 200` Frequency-Matched Random 30-Gene Panels

| Task (5-Fold CV) | `n` | Metric | `Plain_Driver30` Obs | `B=200` Random Mean (SD) | Rank `/201` | `p_emp` (`q_bh`) | `matched_null_share_pct` (`#335` flag `>=50%`) |
|---|---|---|---|---|---|---|---|
| `HISTOLOGY_TIER2_17` | `2437` | `macro_auroc` | `0.8464` | `0.6669` (`0.0128`) | `1/201` | `0.004975` (`0.004975`) | `48.17%` (`flag=0`) |
| `AGE` | `2314` | `oof_r2` | `0.1182` | `0.0339` (`0.0051`) | `1/201` | `0.004975` (`0.004975`) | `28.70%` (`flag=0`) |
- **Exploratory Floor & `#335` Share Disclosure (`06-3`, `11-4`):** `2/2` Part B empirical p-values sit on the `1/201 = 0.004975` floor (exploratory, unrankable among floor-tied draws, multiplicity-adjusted via `BH FDR` across `2` Part B tests). On `HISTOLOGY_TIER2_17` (over `0.50` chance), random panels reproduce about half (48.17%) of the gain (`48.17%`); on `AGE`, random panels retain 28.70% of the gain (`28.70%`).

## Opposite findings

1. **Fusing `Driver30` Into `WGS_MutSig_Only` Degrades Cross-Consortium `ICGC -> TCGA` Generalization (`-0.0177` AUROC):** Although adding `Driver30` changes within-cohort 5-fold CV (`+0.0044` AUROC, `p_boot=0.0076`), under `ICGC -> TCGA` domain transfer `Fused_MutSig_Plus_Driver30_Logistic` (`0.9566`) drops below standalone `WGS_MutSig_Only_Logistic` (`0.9742`, paired `Delta = -0.0177`, `95%` boot CI `[-0.0276, -0.0086]`, `p_boot=0.0002`) with `multiclass_brier` delta `+0.1242`.
2. **`CancerType_Only` vs Standalone Genomic Models on `AGE` (`+0.4758` vs `+0.3472` `OOF R^2`) & Spearman Inversion:** One-hot `HISTOLOGY_TIER2` tissue identity alone scores `+0.4758` against `Plain_Driver30_Ridge` (`+0.1182`), `WGS_MutSig_Only_Ridge` (`+0.2695`), and `Fused_MutSig_Driver30_Ridge` (`+0.3472`; `Fused - CancerType_Only` `Delta_R2 = -0.1285`, `95%` `[-0.1771, -0.0801]`, `p_boot=0.0002`), with `cov=0.900` conformal `W/Marg = 0.6091` vs `0.7457` and `matched_winkler` `61.5412` vs `67.7185`. Meanwhile `WGS_MutSig_Only_Ridge` attains lower `oof_spearman` (`+0.3176`) than `Plain_Driver30_Ridge` (`+0.3229`) despite higher `OOF R^2`.
3. **`Plain_Driver30_Ridge` Conformal Efficiency on `AGE` (`W/Marg = 0.9000` / `0.900041`) & Random-Panel Tissue Gain (`48.17%`):** On `AGE`, `Plain_Driver30_Ridge` retains `matched_w_over_marg = 0.900041` (`>= 0.90`, near-marginal, `flag_w_over_marg_ge_090=1`) and loses to `C0_NoModel_Marginal` on `matched_winkler` (`+5.0970`). In Part B (`10-4`), `B = 200` frequency-matched random 30-gene panels achieve `macro_auroc = 0.6669` (random panels reproduce about half (48.17%) of the gain, `48.17%` of `Plain_Driver30`'s gain over `0.50`), while `random_mean_alt_rate=0.0759` sits below `curated_mean_alt_rate=0.0931`.
4. **WGS Signature Coverage & `CELLULARITY` Sample Size:** `DBS` contributions are present in `2592/2683` raw `cnaseq` samples (`91` zero-DBS genomes set to `0.0`), and `CELLULARITY` only covers `708` deduplicated patients (`< 1,000`).

## Exploratory

All outputs in `ext_d238_pcawg_2020_wgs_mutational_signatures_vs_driver_genes.json`, `ext_d238_pcawg_2020_wgs_mutational_signatures_vs_driver_genes_summary.psv`, and `ext_d238_pcawg_2020_wgs_mutational_signatures_vs_driver_genes_facts.md` (under `results/`) are `not human-checked` exploratory research artifacts on `pancan_pcawg_2020` (`cpu_only`, runtime `203.47s`). Zero clinical, diagnostic, prognostic, therapeutic, or dosing claims; zero NHANES; zero CCLE drugs (`0/48`); zero GeoMx (`05-3`); zero 3rd EPIC methylation cohort (`06-1`); zero Lean #66 modules (`05-4/06-4`); zero `OrgaSim-Topo` geometry (`10-3`); zero touch of `D234`/`D235` cohorts (`11-2`); zero mechanistic citation of running `#316` blend test (`06-4`); and zero edits outside `ext_d238_pcawg_2020_wgs_mutational_signatures_vs_driver_genes*`. Verifier receipts: live `VERIFIER: PASS (live_pancan_pcawg_2020; n=2565; cls_n=2437; age_n=2314; psv=745; prim_checked=345; ctrl_series=2; max_diff=4.98e-11)`; offline `VERIFIER: PASS (offline_verified; n=2565; cls_n=2437; age_n=2314; psv=745; prim_checked=345; ctrl_series=2; max_diff=4.98e-11)`.

## Corrections after review

Round `REV-2026-12-10-03`, written by a language model (Claude), not human-checked.

- **Checked at source, correct.** Live cBioPortal `pancan_pcawg_2020`: `allSampleCount = 2922`, and the `/samples` endpoint returns `2997` rows. The `cnaseq` list holds `2683` samples from `2565` unique patients.
- **Honest reading.** Mutational signatures predict tissue of origin better than 30 driver genes (`+0.13` macro-AUROC). This recovers a well-known property of whole-genome signatures (UV in skin, tobacco in lung, and so on); it is not a new finding. The driver panel's lead over random panels is about half of its gain (`48 %`). For age, the fused model trails cancer type alone (`R^2 0.476`), so neither signatures nor drivers add to what cancer type gives.
- **Not re-run:** the fits, the bootstrap and the 200 panels.
