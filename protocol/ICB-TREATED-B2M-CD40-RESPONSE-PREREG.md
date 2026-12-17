# Loop 8 Pre-Registration: Testing Surviving AureliaDB/OncoGraph Cytotoxic (`CYT_8`), `CD4`/`CD40` Licensing (`LICENSE_4`), `STROMA_6`, and `B2M`-Low Signals in Human Patients Treated with Immune Checkpoint Blockade (2026-12-16)

*Written 2026-12-16 by a language model (Antigravity / Gemini). Not human-checked. Research only; no clinical, diagnostic, prognostic, or therapeutic claim. Committed with the script before the run. Feedback read: REV-2026-12-14-07.*

## Motivation (Direction 1 — Moving from Untreated Tumors to Real ICB-Treated Patients)
Loops 5–7 evaluated untreated primary colorectal tumors. The core open medical question is **who responds or resists real immunotherapy (ICB)** — and specifically whether **Loop 4's** preclinical finding (Requesens *et al.* *EMBO Mol Med* 2026: anti-PD-1/CTLA-4 cICB ignites a cytotoxic CD8+ surge inside MHC-I/`B2m`-deficient tumors via `CD4+`/`CD40` licensing) and **Loops 2/3/7's** surviving programs (`CYT_8`, `STROMA_6` including `POSTN`) hold in **real human patients treated with ICB** across multiple cancer types, including **paired Pre- vs On-treatment biopsies**.

### Fixed Gene Programs (Zero Post-Hoc Selection)
- **`CYT_8`**: `CD8A, CD8B, CD3E, CD247, PRF1, GZMB, IFNG, FASLG` (verbatim from Loops 2, 4, 5, 6, 7)
- **`LICENSE_4`**: `CD4, CD40, CD40LG, HLA-DRA` (Loop 4 CD4+/CD40 licensing & MHC-II antigen-presentation axis; `LICENSE_3 = [CD4, CD40, HLA-DRA]` in `GSE176307` where `CD40LG` is absent from the deposited 16,383-gene matrix — pre-specified before lock!)
- **`STROMA_6`**: `POSTN, FAP, COL1A1, COL3A1, FN1, VIM` (CAF/stromal resistance control from Loops 3, 6, 7)
- **`B2M`**: `NCBIGene:567` (MHC-I light chain, Loops 4, 5, 7)

## Four Independent Human ICB-Treated Cohorts (3 Cancer Types, `368` Biopsies, Pinned by SHA-256)
1. **Cohort 1 — Metastatic Melanoma anti-PD-1 (`mel_dfci_2019`, Liu *et al.* *Nat Med* 2019, `PMID:31792460`)**: tarball `mel_dfci_2019.tar.gz` (`2452ad66...`), `data_mrna_seq_tpm.txt` (`20,848 × 121`, `0` bad rows, `21/21` targets, transformed via `log2(TPM + 1)`). `119` RECIST-evaluable patients (`47` Responders [`16 CR + 31 PR`] vs `72` Non-Responders [`56 PD + 16 SD`]; `2` Mixed Response excluded from binary RECIST), plus `121` complete `OS` & `PFS`, `TMB`, `PURITY`, `PRIOR_CTLA4`, and `B2M` somatic mutations (`2` truncating/splice).
2. **Cohort 2 — Metastatic Melanoma anti-PD-1 Paired Pre & On-Treatment (`GSE91061`, Riaz *et al.* *Cell* 2017, `PMID:29033130`)**: `GSE91061_fpkm.csv.gz` (`987c7637...`, `22,187 × 109`, `0` bad rows, Entrez-mapped `19,789` genes, `21/21` targets, `log2(FPKM + 1)`) + `GSE91061_series_matrix.txt.gz` (`f3ebd04d...`). `49` evaluable Pre-treatment (`10 PRCR` vs `39 SD+PD`), `55` evaluable On-treatment (`13 PRCR` vs `42 SD+PD`), and **`43` paired `Pre → On` patients** (`9 PRCR`, `15 SD`, `18 PD`, `1 UNK`).
3. **Cohort 3 — Metastatic Urothelial Cancer anti-PD-1/PD-L1 (`GSE176307`, Rose *et al.* *Br J Cancer* 2021, `PMID:34294892`)**: `GSE176307_log.csv.gz` (`2a59a9fc...`, transposed `89 × 16,383`, `0` bad rows, `20/21` targets) + `GSE176307_series_matrix.txt.gz` (`8f01d22b...`). `87` RECIST-evaluable patients (`16` Responders [`7 CR + 9 PR`] vs `71` Non-Responders [`67 PD + 4 SD`]), plus `88` `OS` and `87` `PFS`.
4. **Cohort 4 — Metastatic MSS CRC + PDAC Combined Nivolumab + Ipilimumab (cICB) + Radiation (`GSE179351`, Parikh *et al.* *Nature Cancer* 2021, `PMID:35122060`)**: `GSE179351_norm.txt.gz` (`b4fece70...`, R-rowname offset `+1` caught by `IM-07`, `76,827` rows [`19,991` protein-coding] × `54` samples, `0` bad rows, `21/21` targets, `log2(norm + 1)`) + `GSE179351_series_matrix.txt.gz` (`78a64666...`). **`16` paired `Pre-Tx → Pre-xRT` patients (`11` MSS CRC + `5` PDAC)** biopsied after pure cICB *before* radiation (MSS CRC `n = 11` also reported separately).

## What Was Looked At Before This Lock (`IM-07`)
Only file integrity, row/column dimensions, R-rowname offset (`GSE179351`), transposed layout (`GSE176307`), Entrez mapping (`GSE91061`), target gene presence, and clinical response/pairing sample counts. **Zero expression-to-response AUROCs, paired On-vs-Pre deltas, `B2M`-low contrasts, or survival hazard ratios were computed or inspected before this commit.**

## Pre-Registered Hypotheses (`I1`–`I4`) & Dual-Null Decision Rules
All tests use `seed = 20261216`, `B_perm = B_panel = B_boot = 2,000` (`p_floor = 0.000500`), and `200` expression-matched non-target genes per target gene:

- **`I1a` (Pre-treatment `CYT_8` RECIST response prediction across 3 cohorts)**:
  - Per cohort (`mel_dfci_2019`, `GSE91061 Pre`, `GSE176307`): passes if `AUROC(z_CYT8, CR/PR) >= 0.62` AND label-permutation `p_perm < 0.05` AND `2,000` matched-panel `p_panel < 0.05`.
  - Overall: `CONFIRMED` if `>= 2/3` pass and all 3 `AUROC > 0.50`; `REFUTED` if all 3 `AUROC <= 0.50`; else `NOT CONFIRMED`.
- **`I1b` (Pre-treatment `LICENSE_4` RECIST response prediction across 3 cohorts)**:
  - Same rule on `z(LICENSE_4)` (`LICENSE_3` in `GSE176307`). (`z(CYT_8) − z(STROMA_6)` immune-minus-stroma balance also reported descriptively.)
- **`I2a` (Paired `On − Pre` `CYT_8` induction under human ICB)**:
  - Tested in `GSE91061` (`n = 43` melanoma anti-PD-1 paired `On − Pre`) and `GSE179351` (`n = 16` MSS CRC+PDAC paired pure cICB `Pre-xRT − Pre-Tx`; MSS CRC `n = 11` reported alongside).
  - Per cohort passes if mean paired delta `>= +0.25` (log2) AND paired within-patient sign-flip `p_perm < 0.05` AND matched-panel `p_panel < 0.05`.
  - Overall: `CONFIRMED` if **2/2** cohorts pass; `REFUTED` if both `<= 0.0`; else `NOT CONFIRMED`.
- **`I2b` (Paired `On − Pre` `LICENSE_4` induction AND On-treatment response sharpening in `GSE91061`)**:
  - Passes if `GSE91061` paired `LICENSE_4` delta `>= +0.20` (`p_perm < 0.05`, `p_panel < 0.05`) AND `GSE91061` On-treatment (`n = 55`) `AUROC(z_CYT8 + z_LICENSE4, PRCR) >= 0.70` (`p_perm < 0.05`, `p_panel < 0.05`) AND On-treatment AUROC exceeds Pre-treatment AUROC.
  - Overall: `CONFIRMED` if all criteria met; `REFUTED` if paired delta `<= 0.0` AND On-treatment AUROC `<= 0.50`; else `NOT CONFIRMED`.
- **`I3` (Direct Human Test of Loop 4 `B2M`-Low + `CD4`/`CD40` Licensing Under ICB)**:
  - **`I3a` (`GSE91061` bottom-third pre-treatment `B2M`-low paired patients, `n = 14`)**: passes if `On − Pre` `CYT_8` delta `>= +0.25` (paired sign-flip `p_perm < 0.05`, `p_panel < 0.05`) AND `LICENSE_4` delta `> 0.0` (`p_perm < 0.05`).
  - **`I3b` (`mel_dfci_2019` bottom-quartile pre-treatment `B2M`-low patients, `n = 30`)**: passes if `AUROC(z_LICENSE4, CR/PR) >= 0.65` AND `p_perm < 0.05` AND `p_panel < 0.05`. (Also reports `B2M`-mutated patients descriptively.)
  - Overall `I3`: `CONFIRMED` if BOTH `I3a` and `I3b` pass; `REFUTED` if `I3a` delta `<= 0.0` AND `I3b` AUROC `<= 0.50`; else `NOT CONFIRMED`.
- **`I4a` (ICB Overall Survival protection of `CYT_8` adjusted for `STROMA_6` in `mel_dfci_2019` `n=121` and `GSE176307` `n=88`)**:
  - Per cohort passes if Cox `HR(CYT_8 adj STROMA_6, OS) <= 0.85` AND permutation `p_perm < 0.05` AND matched-panel `p_panel < 0.05` (`PFS` and `TMB+Purity` adjustment in `mel_dfci_2019` reported descriptively).
  - Overall: `CONFIRMED` if **2/2** pass; `REFUTED` if both `HR >= 1.0`; else `NOT CONFIRMED`.
- **`I4b` (CAF/Stromal resistance — `STROMA_6` adverse `OS` under ICB in `mel_dfci_2019` and `GSE176307`)**:
  - Per cohort passes if Cox `HR(STROMA_6, OS) >= 1.15` AND `p_perm < 0.05` AND `p_panel < 0.05`.
  - Overall: `CONFIRMED` if **2/2** pass; `REFUTED` if both `HR <= 1.0`; else `NOT CONFIRMED`.

## Reading written in advance
`CONFIRMED` results show which surviving AureliaDB/OncoGraph signals actually translate to real ICB-treated human patients (pre-treatment response, paired on-treatment induction, `B2M`-low licensing, and survival). `NOT CONFIRMED` or `REFUTED` results honestly bound where bulk pre-treatment or `B2M`-low transcripts fail to predict human clinical ICB response. Research only; zero clinical claims.

## Command
`uv run --project aureliadb python -I -B sim/icb_treated_b2m_cd40_response.py --icb-dir ICB_DIR --tcga-rna TCGA_RNA --out results/icb_treated_b2m_cd40_response_20261216_result.json`
