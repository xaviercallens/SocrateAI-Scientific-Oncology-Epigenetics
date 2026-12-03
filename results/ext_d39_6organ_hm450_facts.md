# Loop D39 Facts — Live 6-Organ TCGA Firehose HM450 Survey & Cross-Study Probe-Selection Audit (`ext/D39`)

> **Status:** `not human-checked` — pure descriptive retrieval across `2801` real human TCGA Firehose HM450 tumors (`6` organs) with zero model fitting on retrieved data. Strictly research-only observational epigenetics; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 7ab9bd2f8a2b5637c47db963a4019a12fd0219a0`

## Files opened

- Live public cBioPortal REST API (`https://www.cbioportal.org/api`) Firehose HM450 studies: `coadread_tcga`, `luad_tcga`, `paad_tcga`, `brca_tcga`, `prad_tcga`, `skcm_tcga` (plus PanCanAtlas 2018 clinical stage attributes)
- `results/ext_d36_real_crc_h73_h64.json` (merged on `main` @ `7ab9bd2`)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Sample sizes (`2801` HM450 tumors total across `6` organs):** `Breast` (`n = 788`, Stage I `n = 127`), `Prostate` (`n = 499`), `Melanoma` (`n = 473`, Stage I `n = 91`), `Lung` (`n = 460`, Stage I `n = 252`), `Colon` (`n = 396`, Stage I `n = 55`), `Pancreas` (`n = 185`, Stage I `n = 21`).
- **Probe-consistent within-study Stage I vs Stage II–IV observations (same study, same Firehose probe):**
  - `Colon` `SFRP1`: overall mean β = `0.60551` (`frac_gt_0_30 = 0.9899`), Stage I mean β = `0.62542` vs Stage II–IV = `0.60509`.
  - `Pancreas` `SFRP1`: overall mean β = `0.48102` (`frac_gt_0_30 = 0.8973`), Stage I mean β = `0.40961` vs Stage II–IV = `0.49174`.
  - `Breast` `NDRG4`: overall mean β = `0.7285` (`frac_gt_0_30 = 0.96193`), Stage I mean β = `0.75451` vs Stage II–IV = `0.72439`.
  - `Prostate` `GSTP1`: overall mean β = `0.58133` (`frac_gt_0_30 = 0.94188`).
- **Critical negative-control audit across Firehose studies (`ACTB` and `GAPDH`):**
  - `ACTB` mean β spans `0.02993` (`Colon`) to `0.58244` (`Melanoma`), yielding an apparent 1-vs-rest `AUROC = 0.96208` (`kruskal_wallis_H = 2179.1943`).
  - `GAPDH` mean β spans `0.03266` (`Prostate`) to `0.71432` (`Melanoma`), yielding an apparent 1-vs-rest `AUROC = 0.89797` (`kruskal_wallis_H = 2052.9344`).
- **Reproducibility:** Complete standalone Python script (`run_d39_6organ_hm450_compass.py`, `sha256 = f3bb48ea7f06c03e66f6038da41396f46d1f313d60f951b14f1f32db88b1e164`) is embedded verbatim in `results/ext_d39_6organ_hm450_compass.json`.

## Opposite findings

- **Cross-organ gene-level Firehose HM450 Tissue-of-Origin comparison is confounded by per-study probe selection (candidate Anti-Roadmap failure mode):** Because cBioPortal Firehose `*_methylation_hm450` selects one single probe per gene independently in each cancer study (most anti-correlated with mRNA in that study), even housekeeping negative controls `ACTB` (`AUROC = 0.96208`) and `GAPDH` (`AUROC = 0.89797`) look like high-AUROC organ classifiers! Unadjusted cross-organ gene-level AUROCs (`BMP3 = 0.99641`, `VIM = 0.96024`, `NDRG4 = 0.88141`, `GSTP1 = 0.8985`) therefore mix true organ biology with probe-selection differences and are not comparable without Tissue-of-Origin biomarkers without probe-ID-matched (`cg########`) GDC matrices.
- **Missing gene entries across studies:** `SFRP1` (`n = 0`) and `CDKN2A` (`n = 0`) are absent from `prad_tcga_methylation_hm450`, and `BMP3` (`n = 0`) is absent from `skcm_tcga_methylation_hm450`.
- **Lung (`LUAD`, `n = 460`, Stage I `n = 252`) shows low methylation across all 8 queried markers:** Maximum 1-vs-rest AUROC among the 8 markers is `0.49066` (`BMP3`, mean β = `0.23464`).

## Exploratory

- All outputs in `results/ext_d39_*` are `not human-checked` pure descriptive retrieval outputs; none are verdicts or clinical claims.
- Recommended next empirical protocol for SocrateAI L4/L6: harmonize raw CpG probe IDs (`cg########`) directly from GDC HM450/EPIC files (plus matched adjacent-normal tissue) before building any multi-organ Tissue-of-Origin classifier.

## Corrections after review (2026-12-03)

Re-checked by independent read-only reviewers (own recomputation from the public sources, GET-only) and the main session. None of this is a verdict.
- Live HM450 values (cBioPortal `<organ>_tcga_methylation_hm450`) recomputed by a reviewer and matching: n per organ 396, 460, 185, 788, 499, 473 (sum 2,801); Colon SFRP1 mean 0.60551; Pancreas SFRP1 0.48102; Breast NDRG4 0.7285; Prostate GSTP1 0.58133; ACTB Melanoma-vs-rest AUROC 0.96208; GAPDH 0.89797; BMP3 Prostate 0.99641. The JSON values 0.96207 and 0.89799 were corrected to 0.96208 and 0.89797.
- Lung: no marker exceeds AUROC 0.491 and mean beta ranges 0.06-0.39 (RASSF1 0.344, NDRG4 0.389), so 'low methylation across all 8 markers' is loose. The claim that the Firehose summary picks the most mRNA-anti-correlated probe per study is unsourced here (unverified). Pancreas Stage I has n = 21 and purity is not addressed. 'Compass' is a name, not a result: the content is descriptive means and a probe audit.
- About 70 p-values are reported without multiple-testing correction; read every p as descriptive.
