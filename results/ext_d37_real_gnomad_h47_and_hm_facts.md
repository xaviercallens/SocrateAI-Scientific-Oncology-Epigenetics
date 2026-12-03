# Loop D37 Facts — Live Ensembl/gnomAD Multi-Ancestry PGx (`H47`) & Real TCGA Benchmarks (`H38`, `H28`) (`ext/D37`)

> **Status:** `not human-checked` — live public Ensembl REST / gnomAD multi-ancestry validation of `PREREG-FIB-TOP2-H47` plus real TCGA PanCanAtlas 2018 benchmark evaluation of Round-6 Honorable Mentions `#4 H38` (Melanoma) and `#5 H28` (Prostate). Research-only observational genomics; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 22ff3c6a44c8859084e578173813149fe70a45cf`

## Files opened

- `results/ext_d33_fibonacci_81_to_13.json` (merged on `main` @ `22ff3c6`)
- `results/ext_d35_fibonacci_top3_lean4_and_prereg.json` (on `ext/D35`, fixed `PREREG-FIB-TOP2-H47` SHA-256 `4695442c29259f7ca06058d4193d2eeb8b9be03ae65196793603f2e751d4f2de`)
- Live Ensembl REST API (`https://rest.ensembl.org/variation/human/...`) for `6` PGx variants (`NUDT15*3/*4/*5`, `TPMT*3C/*3B/*2`) + `3` neutral housekeeping controls (`GAPDH`, `ACTB`, `B2M`)
- Live cBioPortal REST API (`https://www.cbioportal.org/api`) studies `skcm_tcga_pan_can_atlas_2018` and `prad_tcga_pan_can_atlas_2018`
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **`PREREG-FIB-TOP2-H47` (`NUDT15` / `TPMT` real multi-ancestry gnomAD genetics, `data_sha256 = 89ccdaeaf3e0afe453510b40d98621bc75dc303bcb2f54f34a32e68dcf1c61c1`):**
  - `NUDT15*3` (`rs116855232`): `EAS` allele frequency = `0.1035` (`4078` / `39390` alleles; Hardy-Weinberg carrier fraction `0.196288`) vs `NFE` allele frequency = `0.002527` (`2809` / `1111424` alleles; carrier fraction `0.005048`).
  - Cross-ancestry enrichment ratio `EAS / NFE` = `40.9577`, exact gnomAD allele-count G-test LR = `18810.9493`, balanced `n = 400` individual LR = `45.0758` vs `200`-permutation null `q99 = 5.1708` (`p_perm = 0.004975`).
  - Complementary ancestry polarity in `TPMT*3C` (`rs1142345`): `AFR` AF = `0.05531` vs `EAS` AF = `0.01297` (`AFR / EAS = 4.2645`), yielding high combined `NUDT15*3` or `TPMT*3C` carrier burden across distinct ancestries (`EAS = 0.217001`, `AFR = 0.109914`, `NFE = 0.096394`).
  - Neutral housekeeping controls (`rs2070729`, `rs852426`, `rs2255235`) exhibit modest cross-ancestry fold gaps (`<= 3.1311`), orders of magnitude smaller than `NUDT15*3`.
- **Real TCGA-SKCM benchmark of Honorable Mention `#4 H38` (`IFNG` -> `CD274/PDCD1/CXCL9`, `n = 443`, `data_sha256 = 4860f484ce9560fda8552c1370567e1676961b4a3e456975d7f5aa26f05b1cab`):**
  - `60%` Dev (`266`) / `40%` Holdout (`177`): Spearman `rho = 0.92846` (`p = 8.3618e-192`), Michaelis-Menten holdout OOS LR = `99.1313` vs `200`-perm null `q99 = -114.5685` (`p_perm = 0.004975`), above the `TBP` (holdout OOS LR = `-605.2521`, `rho = 0.16135`).
- **Real TCGA-PRAD benchmark of Honorable Mention `#5 H28` (`TP53/PTEN` -> `FRACTION_GENOME_ALTERED`, `n = 489`, `data_sha256 = bed9aee8bb1b30feb06a7e8d49818c597b0f058d842641c1500f2ffae8381899`):**
  - `TP53/PTEN` mutated (`n = 74`) mean FGA = `0.15175` vs wild-type (`n = 415`) mean FGA = `0.07951` (`1.9086`x fold escalation, Mann-Whitney `p = 1.0546e-10`); `60/40` holdout OOS LR = `19.6218` vs `200`-perm null `q99 = 2.193` (`p_perm = 0.004975`).
- **Reproducibility:** Complete standalone Python script (`run_d37_real_gnomad_and_hm.py`, `sha256 = 1a40a2a1cb1041128d3833f77a9d34796a10ffbc40fcd593ad0de01b52c66a6c`) is embedded verbatim in `results/ext_d37_real_gnomad_h47_and_hm.json`.

## Opposite findings

- **Different tests, not comparable:** H38, H28 and H73 were evaluated on different data types and tests (SKCM mRNA, PRAD copy-number fraction, CRC bulk mRNA); no ranking between them is drawn. H38 is a gene versus the mean of correlated immune genes in the same tumours, so a high rho is expected.
- **`H47` live validation tests allele-frequency stratification, NOT clinical pharmacokinetic clearance:** Ensembl/gnomAD validates massive multi-ancestry genetic stratification (`NUDT15*3` and `TPMT*3C`), but direct empirical measurement of `t2` (homozygous enzymatic clearance attenuation) still requires external pharmacokinetic/clinical cohort data outside gnomAD.
- **No clinical guidance:** All PGx stratification metrics are population-genetics research findings, not prescribing or dosing recommendations.

## Exploratory

- All files in `results/ext_d37_*` are `not human-checked` research-only outputs.

## Corrections after review (2026-12-03)

Checked by the main session and independent read-only reviewers; none of this is a verdict.
- Live values recomputed by a reviewer (GET-only) and matching: rs116855232 gnomAD EAS AF 0.1035 (4078/39390) vs NFE 0.002527 (2809/1111424), ratio 40.96 (40.9577 from the rounded AFs); rs1142345 AFR 0.05531, EAS 0.01297 (the allele used is C; the script falls back to the lowest-frequency allele when the target is absent); carrier fractions 0.196288 and 0.005048 under the 2pq + p^2 form; SKCM n = 443, IFNG vs mean(CD274, PDCD1, CXCL9) rho 0.92846 (p 8.3618e-192); PRAD n = 489, TP53/PTEN-mutated n = 74 mean FGA 0.15175 vs wild-type n = 415 0.07951 (Mann-Whitney p 1.0546e-10). Embedded-script sha256 matches.
- H38 is a gene versus the mean of correlated interferon-induced genes in the same tumours, so a high rho is expected. H47 is allele-frequency stratification (textbook population genetics), not a test of a clearance model. 'Replicated' labels and the G-test LR of 18,810 do not change that. The OOS LRs are writer-fitted models on retrieved values (exploratory); a negative-LR null quantile (-114.6) is not a usable threshold and the TBP comparison is between fitted numbers. PRAD LR 19.62 is below the writer's own reference of 25.
- No dose, prescribing or clinical advice is given or implied for thiopurines; allele frequencies only. 'Rank inversion' between H73, H38 and H28 was removed: the data types and tests differ.
