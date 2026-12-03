# Loop D60 Facts — Layers AGIR-1 (CCLE Functional Drug Sensitivity) & AGIR-3 (Pure-Tumor Cellular Attribution) (`ext/D60`)

> **Status:** `not human-checked` — pure descriptive retrieval across `ccle_broad_2019` (`n = 1056` drug-AUC cell lines, `n = 1156` pure tumor RNA-seq lines), `pancan_hcmi_2025` (`n = 949` pure Patient-Derived Organoids), and `luad_tcga_pan_can_atlas_2018` (`n = 510` bulk tumor reference). Zero model fitting; strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 15c92524cdeea301c5250e92504bfcd2e7664045`

## Files opened

- Live public cBioPortal REST API (`https://www.cbioportal.org/api`): `ccle_broad_2019` (drug AUC, mRNA, mutations, CNA), `pancan_hcmi_2025` (organoid TPM, mutations, CNA), `luad_tcga_pan_can_atlas_2018`
- `results/ext_d58_autoresearch_wave6_agir.json (not on main when reviewed; not opened by the script)` (`A12`–`A33`)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Part 1 — Layer AGIR-1 Functional Drug Sensitivity in `ccle_broad_2019` (`n = 1056` cell lines; `AUROC > 0.5` = biomarker group MORE sensitive/lower AUC; `AUROC < 0.5` = MORE resistant/higher AUC):**
  - **Causal Positive Benchmarks:**
    - `TP53-WT` vs `TP53-mut` -> `Nutlin-3a-`: sensitivity `AUROC = 0.82094` (`p = 5.029e-52`).
    - `BRAF-mut` -> `Dabrafenib`: `AUROC = 0.74608` (`p = 2.0013e-17`); `Trametinib`: `AUROC = 0.6891` (`p = 2.3112e-11`).
    - `EGFR-mut` -> `Afatinib-1`: `AUROC = 0.52224` (`p = 0.53689`).
    - `RB1-WT` vs `RB1-mut` -> `Palbociclib`: `AUROC = 0.78962` (`p = 3.4194e-20`).
  - **SocrateAI Biomarkers on Real CCLE Drug Killing (`AUC`):**
    - `KEAP1/NFE2L2` shield vs `Cisplatin` / `Vorinostat` (`rho > 0` = higher shield = HIGHER AUC = MORE RESISTANT): `Shield vs Cisplatin rho = 0.0642` (`p = 0.12542`), `Shield vs Vorinostat rho = 0.41332` (`p = 5.2052e-25`), `KEAP1/NFE2L2 mut -> Cisplatin AUROC = 0.46114` (`p = 0.22693`) vs `TBP` control `rho = -0.0358`.
    - `MTHFD2` expression vs antimetabolites (`rho < 0` = higher `MTHFD2` = LOWER AUC = MORE SENSITIVE): `Methotrexate rho = -0.25593` (`p = 5.6303e-10`), `5-FU rho = -0.19627` (`p = 5.4915e-07`), `Gemcitabine rho = -0.07276` (`p = 0.07113`) vs `TBP -> Methotrexate rho = -0.19237`.
    - `BRCA1/2` mut -> `Olaparib-1` `AUROC = 0.43037` (`p = 0.0054247`), `Talazoparib` `AUROC = 0.44215`.
    - `MTAP` homdel -> `Palbociclib` `AUROC = 0.64714` (`p = 3.2772e-08`), `Methotrexate` `AUROC = 0.4998`.
- **Part 2 — Layer AGIR-3 Tumor-Intrinsic Replication Inside Pure Tumor Cells (`CCLE`) & Pure Patient-Derived Organoids (`HCMI`):**
  - **`CCLE` Pure Cell Lines (`n = 1156`):** `KEAP1/NFE2L2 -> Shield AUROC = 0.74729` (`p = 3.2967e-18`, vs `TBP = 0.50775`), `9p21 MTAP collapse AUROC = 0.90856` (`p = 1.4621e-92`), `MTHFD2 <-> LDHA rho = -0.18781`, `EZH2 <-> MKI67 rho = 0.51498`, `Clock <-> EZH2 rho = 0.10839`.
  - **`HCMI` Pure Patient-Derived Organoids (`n = 949`):** `KEAP1/NFE2L2 -> Shield AUROC = 0.61077` (`p = 0.036076`), `9p21 MTAP collapse AUROC = 0.81394` (`p = 7.6093e-16`), `MTHFD2 <-> LDHA rho = 0.19733`, `EZH2 <-> MKI67 rho = None`, `Clock <-> EZH2 rho = None`.
- **Part 3 — Layer AGIR-3 Quantitative Cellular Attribution (`gene - TBP` in Bulk TCGA-LUAD vs Pure HCMI Organoids vs Pure CCLE Cell Lines):**
  - `CD8A`: bulk `-0.0194` vs organoid `-3.4032` vs cell-line `-3.2741` (bulk-vs-cell delta `3.25474` log2, `AUROC = 0.97847`, class `MICROENVIRONMENT_DOMINANT_EXTRINSIC`).
  - `CXCL9`: bulk `2.126` vs organoid `-3.8327` vs cell-line `-3.4317` (bulk-vs-cell delta `5.55763` log2, `AUROC = 0.99174`, class `MICROENVIRONMENT_DOMINANT_EXTRINSIC`).
  - `HAVCR2`: bulk `0.9766` vs organoid `None` vs cell-line `-3.314` (bulk-vs-cell delta `4.29061` log2, `AUROC = 0.98791`, class `MICROENVIRONMENT_DOMINANT_EXTRINSIC`).
  - `FAP`: bulk `0.8366` vs organoid `-3.653` vs cell-line `-3.1495` (bulk-vs-cell delta `3.98613` log2, `AUROC = 0.90404`, class `MICROENVIRONMENT_DOMINANT_EXTRINSIC`).
  - `COL1A1`: bulk `7.3813` vs organoid `-1.5615` vs cell-line `-1.2795` (bulk-vs-cell delta `8.66076` log2, `AUROC = 0.95184`, class `MICROENVIRONMENT_DOMINANT_EXTRINSIC`).
  - `SPP1`: bulk `4.4913` vs organoid `-2.3741` vs cell-line `-2.2255` (bulk-vs-cell delta `6.71683` log2, `AUROC = 0.88901`, class `MICROENVIRONMENT_DOMINANT_EXTRINSIC`).
  - `LOXL2`: bulk `1.7611` vs organoid `-1.8492` vs cell-line `-0.7371` (bulk-vs-cell delta `2.49814` log2, `AUROC = 0.6966`, class `TUMOR_CELL_INTRINSIC_PRESERVED`).
  - `SLC7A11`: bulk `0.6003` vs organoid `0.373` vs cell-line `-0.3095` (bulk-vs-cell delta `0.90988` log2, `AUROC = 0.6375`, class `TUMOR_CELL_INTRINSIC_PRESERVED`).
  - `MTHFD2`: bulk `2.5408` vs organoid `0.4338` vs cell-line `2.5385` (bulk-vs-cell delta `0.00231` log2, `AUROC = 0.5082`, class `TUMOR_CELL_INTRINSIC_PRESERVED`).
  - `EZH2`: bulk `0.3801` vs organoid `None` vs cell-line `0.9358` (bulk-vs-cell delta `-0.5557` log2, `AUROC = 0.32481`, class `TUMOR_CELL_INTRINSIC_PRESERVED`).
  - `LDHA`: bulk `6.1597` vs organoid `3.8237` vs cell-line `4.7477` (bulk-vs-cell delta `1.41193` log2, `AUROC = 0.84574`, class `MIXED_TUMOR_AND_MICROENVIRONMENT`).
- **Reproducibility:** Standalone Python script (`run_d60_functional_ccle_drugs_and_organoid_attribution.py`, `sha256 = 309c24434283375be40d1910ae50e850fba4fff8fb515331921f5cc7a1f75855`) embedded verbatim in JSON.

## Opposite findings

- **Pan-cancer CCLE `BRCA1/2` -> `Olaparib`/`Talazoparib` is weak without biallelic/lineage filtering:** Because pan-cancer cell lines include heterozygous passenger `BRCA1/2` variants across non-HRD lineages (such as hypermutated CRC/melanoma), raw pan-cancer mutation status does not cleanly separate PARP-inhibitor `AUC` (`Olaparib AUROC = 0.43037`), whereas classic drivers (`TP53-WT -> Nutlin-3a`, `BRAF -> Dabrafenib`) separate strongly.
- **CCLE/GDSC1 lacks dedicated PRMT5-MTA, POLQ, and GPX4-ferroptosis inhibitors:** Direct functional testing of those specific target classes requires DepMap CRISPR knockout scores and PRISM/GDSC2 screens.
- **Pure-tumor vs bulk contrast separates tumor-intrinsic from microenvironment-extrinsic markers, but cannot distinguish macrophages from fibroblasts within the non-tumor compartment:** Resolving macrophage (`SPP1`/`HAVCR2`) vs CAF (`FAP`/`COL1A1`) vs T-cell (`CD8A`/`CXCL9`) sub-compartments requires scRNA-seq or spatial transcriptomics.

## Exploratory

- All outputs in `results/ext_d60_*` are `not human-checked` pure descriptive functional & cellular-attribution outputs; none are clinical statements or verdicts.

## Corrections after review (2026-12-03)

Re-checked by an independent read-only reviewer and the main session; none of this is a verdict.
- Live recomputation matched all values checked (Nutlin-3a TP53 0.82094, BRAF Dabrafenib/Trametinib, RB1 Palbociclib, shield vs Cisplatin/Vorinostat, MTHFD2 vs Methotrexate/5-FU/Gemcitabine, CD8A, LOXL2 and MTHFD2 bulk-vs-culture contrasts); the shield correlations match only after the script's log2(x+1) rule. Sources are public cBioPortal endpoints only; no GDSC, DepMap or PRISM data are used. Script sha256 recomputes.
- Section headings 'Causal Positive Benchmarks' and 'Tumor-Intrinsic Replication' are the writer's: the first are known-association positive controls in pan-cancer lines (not lineage-adjusted), the second are expression axes, not replications.
- Pan-cancer CCLE associations are not lineage-adjusted: after subtracting lineage means (39 lineages with n >= 3) shield vs Vorinostat falls from 0.413 to 0.078 and MTHFD2 vs Methotrexate from -0.256 to -0.060. Most reported correlations are lineage effects.
- Bulk is lung-only TCGA-LUAD (n = 510) while CCLE has 55 lineages and HCMI is mostly colorectal, esophagogastric, pancreatic and glioma, so lineage is confounded with tumour-versus-culture. The origin classes (e.g. MICROENVIRONMENT_DOMINANT_EXTRINSIC) come from writer-typed thresholds; LOXL2 is classed 'preserved' with bulk 2.5 log2 above cell lines (AUROC 0.6966, just under the 0.70 cut), and the organoid column for MTHFD2 (2.1 log2 below bulk) is ignored. They are descriptive labels, not cell-type attribution: there is no deconvolution or single-cell data.
- MTAP expression in MTAP-deleted lines (AUROC 0.909) is a gene vs its own deletion, a positive control. The TBP 'control' for MTHFD2 vs Methotrexate (-0.19) is not null. The 'None' HCMI values for EZH2 pairs mean EZH2 was not in the retrieved HCMI set. About 30 uncorrected tests; mutation calls are any non-silent type.
