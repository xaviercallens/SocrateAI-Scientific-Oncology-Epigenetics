# Loop D64 Facts — Real Mass-Spec Proteomics (`CPTAC`/`CCLE`) & Solid-Lineage Functional Drugs (`ext/D64`)

> **Status:** `not human-checked` — pure descriptive retrieval across `3` independent non-TCGA Mass-Spectrometry proteomics studies (`luad_cptac_2020 n = 110`, `paad_cptac_2021 n = 140`, `ccle_broad_2019 n = 375`) plus solid-lineage-matched CCLE drug sensitivity (`n_solid = 877`, `179` hematologic lines excluded). Zero model fitting; strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: d612760be2dee6aa5b108972292c63befd14db49`

## Files opened

- Live public cBioPortal REST API (`https://www.cbioportal.org/api`): `luad_cptac_2020` (Mass-Spec protein, mRNA, mutations, GISTIC), `paad_cptac_2021` (Mass-Spec protein, mRNA), `ccle_broad_2019` (Mass-Spec protein, mRNA, mutations, CNA, drug AUC)
- `results/ext_d62_autoresearch_wave7_proteomics_tmb.json` (`G12`–`G33`)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Part A — Real Mass-Spectrometry Proteomics Validation (zero mRNA dependency!):**
  - **`luad_cptac_2020` (`n = 110` real human lung tumors):**
    - **`KEAP1/NFE2L2` -> `NQO1 + GCLC` PROTEIN:** `AUROC = 0.96854` (`p = 1.3049e-07`; `NQO1 protein = 0.94133`, `GCLC protein = 0.87415`) vs `TBP` protein control `0.4966`.
    - **`9p21 MTAP` PROTEIN collapse:** `AUROC = 0.97642` (`p = 3.2564e-05`, `n_del = 4`).
    - **`LOXL2` vs `FAP/COL1A1` PROTEIN:** `rho = 0.62882` (`p = 1.8999e-13`, vs `TBP` `-0.10253`); `MTHFD2-LDHA protein rho = 0.21964`; `EZH2-MKI67 protein rho = 0.77184`.
    - **mRNA-vs-Protein Spearman `rho` (`CPTAC-LUAD`):** `NQO1 = 0.68778`, `GCLC = 0.89341`, `MTAP = 0.83966`, `FAP = 0.81518`, `LOXL2 = 0.87098`, `MTHFD2 = 0.88994`.
  - **`paad_cptac_2021` (`n = 140` real human pancreatic tumors):**
    - **`LOXL2` vs `FAP/COL1A1` PROTEIN:** `rho = 0.48687` (`p = 1.0639e-09`, vs `TBP` `-0.03558`); `MTHFD2-LDHA protein rho = -0.17052`; `EZH2-MKI67 protein rho = 0.59636`.
  - **`ccle_broad_2019` (`n = 375` pure cancer cell lines Mass-Spec):**
    - **`KEAP1/NFE2L2` -> Shield PROTEIN:** `AUROC = 0.70269` (`p = 7.7717e-07`, vs `TBP = 0.52677`).
    - **`9p21 MTAP` PROTEIN collapse:** `AUROC = 0.85634` (`p = 8.0977e-30`).
- **Part B — Solid-Lineage-Matched Functional Drug Sensitivity (`n_solid = 877`, `179` heme lines excluded):**
  - **Lineage-confounding rescue (`Lung-only`, `n = 181`):** `EGFR-mut -> Afatinib-1` jumps from pan-CCLE `0.522` to **`AUROC = 0.6871`** (`p = 0.026452`) and `Erlotinib` **`AUROC = 0.57576`** (`p = 0.55294`)!
  - **Solid-only `Vorinostat` resistance by Shield (mRNA AND PROTEIN!):** `mRNA Shield -> Vorinostat rho = 0.22872` (`p = 5.24e-07`), **`PROTEIN Shield -> Vorinostat rho = 0.0415`** (`p = 0.53113`), vs `TBP` control `-0.15104`!
  - **Solid-only `9p21 MTAP` -> `Palbociclib`:** `AUROC = 0.635` (`p = 6.7088e-06`).
  - **Solid-only `MTHFD2` vs `TBP` on `Methotrexate` / `5-FU`:** `MTHFD2 -> Methotrexate rho = -0.12387` (`p = 0.007175`), `5-FU rho = -0.10769` vs `TBP -> Methotrexate rho = -0.01315`.
  - **Breast/Ovary-only `BRCA1/2` (`n = 96`):** `Olaparib AUROC = 0.42639` (`p = 0.29617`), `Talazoparib AUROC = 0.56867`.
- **Reproducibility:** Standalone Python script (`run_d64_real_proteomics_and_solid_lineage_drugs.py`, `sha256 = 3e8557fa24ac477e164809fb9cd582d22f1f247134a2cc0267ec7b6338fce9d0`) embedded verbatim in JSON.

## Opposite findings

- **Removing `179` hematologic lines exposes true lineage confounding on `Vorinostat` while rescuing `EGFR` and `MTHFD2` specificity:** Excluding leukemia/lymphoma lines rescues `Lung EGFR -> Afatinib-1` (`0.522 -> 0.6871`), preserves `Solid 9p21 MTAP -> Palbociclib` (`0.635`), and cleans `TBP -> Methotrexate` to near zero (`-0.01315` vs `MTHFD2 -0.12387`), **HOWEVER** it cuts `mRNA Shield -> Vorinostat` from pan-CCLE `+0.413` to `0.22872` and reduces `PROTEIN Shield (NQO1+GCLC) -> Vorinostat` to null (`0.0415`, `p = 0.53113`), showing that part of the pan-CCLE `Vorinostat` signal was driven by hematologic baseline sensitivity! Similarly, `Breast/Ovary BRCA1/2 -> Olaparib` remains null in CCLE (`0.42639`) and `CPTAC-PAAD` `MTHFD2-LDHA` protein (`-0.17052`) diverges in sign from mRNA.
- **Mass-Spec proteomics has non-uniform coverage across low-abundance nuclear proteins:** Missing values in TMT proteomics reduce sample size for `EZH2` and `MKI67` relative to abundant metabolic enzymes (`NQO1`, `GCLC`, `LDHA`, `MTAP`).
- **Protein abundance is not enzymatic flux or phosphorylation state:** Mass-Spec abundance confirms translation from mRNA to protein, not post-translational activation.

## Exploratory

- All outputs in `results/ext_d64_*` are `not human-checked` pure descriptive proteomics & functional cell-line outputs; none are clinical recommendations or verdicts.
