# Loop D56 Facts — Live 7-Cohort Circadian Clock & `EZH2`/EMT Plasticity Atlas (`ext/D56`)

> **Status:** `not human-checked` — pure descriptive retrieval across `7` distinct human cohorts (`6` TCGA PanCanAtlas organs + independent non-TCGA `brca_metabric`, totaling `5277` distinct tumors with mRNA). Zero model fitting on retrieved data; strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 15c92524cdeea301c5250e92504bfcd2e7664045`

## Files opened

- Live public cBioPortal REST API (`https://www.cbioportal.org/api`): `luad`, `paad`, `brca`, `coadread`, `prad`, `skcm` PanCanAtlas 2018 + `brca_metabric`
- `results/ext_d54_autoresearch_wave5_circadian_simpson.json (not on main when reviewed; not opened by the script)` (Wave-5 screening candidates `C12`–`C22`, `C34`–`C44`)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **7-Cohort Distinct Summary (`n = 5277` distinct tumors across `7` non-overlapping cohorts):**
  - `Lung_LUAD` (`n = 510`): Clock vs `MKI67` `rho = -0.3905` (`p = 5.0244e-20`), Clock vs `EZH2` `-0.45812`, Clock vs `LDHA` `-0.29709`, Clock vs `TBP` `-0.2441` | `EZH2` vs `MKI67` `0.6823`, `EZH2` vs `MHC-I` `-0.0472`, `EMT` vs `CD8A` `0.30177`.
  - `Pancreas_PAAD` (`n = 177`): Clock vs `MKI67` `rho = -0.18999` (`p = 0.011312`), Clock vs `EZH2` `-0.31004`, Clock vs `LDHA` `-0.03598`, Clock vs `TBP` `-0.21823` | `EZH2` vs `MKI67` `0.74269`, `EZH2` vs `MHC-I` `0.24584`, `EMT` vs `CD8A` `0.46736`.
  - `Breast_BRCA` (`n = 1082`): Clock vs `MKI67` `rho = -0.41116` (`p = 2.1862e-45`), Clock vs `EZH2` `-0.47557`, Clock vs `LDHA` `-0.23646`, Clock vs `TBP` `-0.16774` | `EZH2` vs `MKI67` `0.69866`, `EZH2` vs `MHC-I` `0.12454`, `EMT` vs `CD8A` `0.31657`.
  - `Breast_METABRIC_nonTCGA` (`n = 1980`): Clock vs `MKI67` `rho = -0.33202` (`p = 3.6611e-52`), Clock vs `EZH2` `-0.45498`, Clock vs `LDHA` `-0.25181`, Clock vs `TBP` `-0.14024` | `EZH2` vs `MKI67` `0.65016`, `EZH2` vs `MHC-I` `0.10735`, `EMT` vs `CD8A` `0.26124`.
  - `Colorectal_COADREAD` (`n = 592`): Clock vs `MKI67` `rho = 0.00697` (`p = 0.86562`), Clock vs `EZH2` `-0.29545`, Clock vs `LDHA` `-0.26166`, Clock vs `TBP` `-0.23576` | `EZH2` vs `MKI67` `0.48325`, `EZH2` vs `MHC-I` `-0.10962`, `EMT` vs `CD8A` `0.44958`.
  - `Prostate_PRAD` (`n = 493`): Clock vs `MKI67` `rho = -0.24453` (`p = 3.8092e-08`), Clock vs `EZH2` `-0.41971`, Clock vs `LDHA` `-0.12994`, Clock vs `TBP` `-0.06224` | `EZH2` vs `MKI67` `0.68997`, `EZH2` vs `MHC-I` `-0.34437`, `EMT` vs `CD8A` `0.38748`.
  - `Melanoma_SKCM` (`n = 443`): Clock vs `MKI67` `rho = -0.07263` (`p = 0.12693`), Clock vs `EZH2` `-0.21997`, Clock vs `LDHA` `0.05215`, Clock vs `TBP` `0.02203` | `EZH2` vs `MKI67` `0.56515`, `EZH2` vs `MHC-I` `-0.08086`, `EMT` vs `CD8A` `-0.05343`.
- **Reproducibility:** Complete standalone Python script (`run_d56_circadian_clock_and_ezh2_plasticity.py`, `sha256 = 42a0edbc68c39a78e4f1104e951393c632a355a1c361018ac795cfbeaf92403f`) embedded verbatim in JSON.

## Opposite findings

- **Un-timestamped bulk tumor RNA cannot measure 24-hour circadian phase:** Correlations of `PER1/PER2/PER3/CRY2/NR1D1` with `MKI67`, `EZH2`, and `LDHA` reflect steady-state transcriptional co-regulation (clock-arm suppression in rapidly cycling tumors), NOT direct measurement of circadian oscillation phase or amplitude across time of day.
- **Bulk `EZH2` vs `MHC-I` (`B2M/HLA-A`) and `EMT` vs `CD8A` show strong organ/purity heterogeneity:** Unlike the universal `EZH2-MKI67` proliferation axis, bulk `EZH2` vs `MHC-I` varies in sign/magnitude across organs and `VIM - CDH1` in bulk RNA-seq mixes stromal fibroblast vimentin with epithelial-mesenchymal transition, so cellular attribution requires single-cell or spatial profiling.
- **`Clock vs TBP` control is non-zero in several organs:** Reflects global transcriptional/purity covariance in bulk RNA-seq and must be contrasted directly against target correlation magnitudes.

## Exploratory

- All outputs in `results/ext_d56_*` are `not human-checked` pure descriptive retrieval outputs; none are verdicts or clinical statements.

## Corrections after review (2026-12-03)

Re-checked by an independent read-only reviewer and the main session; none of this is a verdict.
- All 49 PSV values recompute (7 cohorts x 7 columns), cohort sizes sum to 5277, script sha256 recomputes. The cohorts are separate studies (two breast; patient-level overlap not checked), not independent replicates.
- The script also computes clock vs CD8A, EZH2 vs CD8A and EZH2 vs TBP, not tabulated: clock vs CD8A -0.106 (LUAD), +0.361 (PRAD), -0.219 (METABRIC); EZH2 vs TBP up to +0.36 (LUAD). TBP is not a null control (clock vs TBP -0.24 LUAD, -0.22 PAAD, -0.24 COADREAD).
- The clock composite is dominated by CRY2 (rho -0.57 to -0.62 vs MKI67 in LUAD, PAAD, BRCA); NR1D1 is about 0 or positive; COADREAD and SKCM are about 0. Correlations with PCNA and TOP2A are similar, consistent with a general proliferation axis. A composite vs co-regulated genes is not an independent finding. No purity adjustment was applied (partial correlation on PTPRC and CD8A left LUAD at -0.359 vs -0.391).
- 77 Spearman p-values, no multiplicity correction. 'Zero model fitting' holds apart from a log2(x+1) rescale of RSEM values.
