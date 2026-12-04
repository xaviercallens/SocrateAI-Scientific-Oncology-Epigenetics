# Loop D88 Facts — Truncating-Only DDR & Circadian Clock Unified Global-FDR CCLE Scan (`2128` Tests), MS Proteomics & External `METABRIC`/`CPTAC` Audit (`ext/D88`)

> **Status:** `not human-checked` — pure descriptive lineage-demeaned retrieval across `8` markers x `266` real CCLE drugs (**`2128` tests under ONE single unified global BH-FDR family**), real CCLE MS proteomics for `ATM`/`CHEK2`/`BRCA1`/`BRCA2`, and external non-TCGA circadian-clock replication (`METABRIC`, `CPTAC-LUAD`, `CPTAC-PAAD`). Zero model fitting; strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 55f7e2c2aba453c1d113a2ff5e9abd7f58aaac10`

## Files opened

- Live public cBioPortal REST API (`https://www.cbioportal.org/api`): `ccle_broad_2019`, `brca_metabric`, `luad_cptac_2020`, `paad_cptac_2021`
- `results/ext_d64_real_proteomics_and_solid_drugs_facts.md` (already merged on `main`)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Part A — ONE Unified Global BH-FDR Matrix (`2128` total tests across `8` markers x `266` drugs; `33` global hits at `q_global < 0.05`):**
  - **`ATM_trunc` (`0/266` hits at unified `q < 0.05`):** `#1` `SB216763` (`AUROC_sens=0.35097`, `RESISTANT`, `p=0.0028959`, `q_global=0.091977`, `n=738`).
  - **`BRCA2_trunc` (`0/266` hits at unified `q < 0.05`):** `#1` `BMS-536924-2` (`AUROC_sens=0.35784`, `RESISTANT`, `p=0.0020702`, `q_global=0.084719`, `n=918`).
  - **`HRD_4g_trunc` (`0/266` hits at unified `q < 0.05`):** `#1` `Temsirolimus` (`AUROC_sens=0.38796`, `RESISTANT`, `p=0.0025075`, `q_global=0.086706`, `n=826`).
  - **`HRD_4g_all_mut` (`1/266` hits at unified `q < 0.05`):** `#1` `Temsirolimus` (`AUROC_sens=0.41751`, `RESISTANT`, `p=0.00056573`, `q_global=0.041513`, `n=826`).
  - **`TP53_WT_pos_ctrl` (`9/266` hits at unified `q < 0.05`):** `#1` `Nutlin-3a-` (`AUROC_sens=0.78671`, `SENSITIVE`, `p=3.5982e-40`, `q_global=7.657e-37`, `n=831`).
  - **`PARP1_mRNA` (`18/266` hits at unified `q < 0.05`):** `#1` `Daporinad` (`rho=-0.24361`, `SENSITIVE`, `p=2.3785e-09`, `q_global=2.5307e-06`, `n=585`).
  - **`Circadian_Clock_3g` (`0/266` hits at unified `q < 0.05`):** `#1` `SB590885` (`rho=-0.11231`, `SENSITIVE`, `p=0.0095937`, `q_global=0.1973`, `n=531`).
  - **`TBP_mRNA_neg_ctrl` (`5/266` hits at unified `q < 0.05`):** `#1` `Etoposide` (`rho=-0.16261`, `SENSITIVE`, `p=6.1211e-05`, `q_global=0.01002`, `n=602`).
- **Part B — Real CCLE MS Proteomics Audit for DDR Truncating vs Missense Protein Loss (`WT > mut AUROC`):**
  - **`ATM` MS protein (`n=373`):** truncating `WT>mut AUROC=0.73341` (`p=0.00034986`, `n_trunc=21`), missense-only `AUROC=0.55151` (`n_miss=52`).
  - **`CHEK2` MS protein (`n=373`):** truncating `WT>mut AUROC=0.82751` (`p=0.020051`, `n_trunc=4`), missense-only `AUROC=0.62329` (`n_miss=11`).
  - **`BRCA1` MS protein (`n=373`):** truncating `WT>mut AUROC=0.73542` (`p=0.015963`, `n_trunc=9`), missense-only `AUROC=0.49133` (`n_miss=23`).
  - **`BRCA2` MS protein (`n=302`):** truncating `WT>mut AUROC=0.53955` (`p=0.58585`, `n_trunc=17`), missense-only `AUROC=0.49641` (`n_miss=24`).
- **Part C — External Non-TCGA Human Circadian Clock (`ARNTL + PER2 + CRY1`) vs `EZH2` & Proliferation (`MKI67`):**
  - **`METABRIC_Breast` (`n=1980`):** `Clock ~ EZH2 rho=-0.3417` (`p=2.4561e-55`), `Clock ~ MKI67 rho=-0.28263`, **`Clock ~ EZH2 | MKI67 partial_rho=-0.22218` (`p=1.4409e-23`)**, `Clock ~ NQO1=0.05131`, `TBP control=-0.06093`.
  - **`CPTAC_LUAD_mRNA` (`n=110`):** `Clock ~ EZH2 rho=-0.24524` (`p=0.0098136`), `Clock ~ MKI67 rho=-0.20317`, **`Clock ~ EZH2 | MKI67 partial_rho=-0.1182` (`p=0.21875`)**, `Clock ~ NQO1=-0.05071`, `TBP control=0.17311`.
  - **`CPTAC_PAAD_mRNA` (`n=140`):** `Clock ~ EZH2 rho=-0.14075` (`p=0.09718`), `Clock ~ MKI67 rho=-0.03923`, **`Clock ~ EZH2 | MKI67 partial_rho=-0.13043` (`p=0.12453`)**, `Clock ~ NQO1=-0.11398`, `TBP control=0.09257`.
- **Reproducibility:** Standalone Python script (`run_d88_truncating_ddr_circadian_unified_fdr.py`, `sha256 = 3305693302b47f3f9a64c336941c8b9289960f5849f6ef92ba35a8cf6dd70f8d`) embedded verbatim in JSON.

## Opposite findings

- **Even when restricting strictly to TRUNCATING loss-of-function mutations (`ATM_trunc`, `BRCA2_trunc`, `HRD_4g_trunc`), 2D pan-CCLE drug screens yield `0` / `0` / `0` unified global-FDR hits:** Despite real MS protein collapse for `ATM` truncating lines (`AUROC=0.73341`), heterozygous/reverted HRD mutations and short 72-hour 2D CCLE viability assays fail to capture canonical PARP/Platinum sensitivity reliably!
- **In `METABRIC` Breast (`n = 1980`), controlling for proliferation (`MKI67`) sharply attenuates `Clock ~ EZH2` (`-0.3417` -> partial `-0.22218`):** While an independent proliferation-adjusted component remains (`p = 1.4409e-23`), part of the bulk circadian–`EZH2` inverse correlation tracks general cell-cycle proliferation, and static biopsies lack collection time-of-day metadata.
- **`PARP1` mRNA expression yields `18` unified global-FDR hits** (outperforming static HRD mutation calls on DNA-damaging agents in 2D CCLE, though still requiring biological caution against general proliferation confounding).

## Exploratory

- All outputs in `results/ext_d88_*` are `not human-checked` pure descriptive cell-line, proteomics, and external cohort retrieval outputs; none are verdicts or clinical guidance.
