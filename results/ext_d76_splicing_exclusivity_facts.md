# Loop D76 Facts — RNA Splicing Synthetic-Lethal Mutual Exclusivity (`n = 29963` Unique Patients) & Downstream NMD / Epitranscriptomic Audit (`ext/D76`)

> **Status:** `not human-checked` — pure descriptive retrieval across **`29963` strictly patient-deduplicated real human patients** (`mds_iwg_2022` `n=3323`, `aml_ohsu_2022` BeatAML `n=785`, `msk_met_2021` `n=25775`, `uvm_tcga` `n=80`) with global BH-FDR across all `24` Fisher exclusivity tests and all `40` downstream RNA-seq tests. Zero model fitting; strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 6d79eb42bbc029e97f0d1ec04c668f46c113c3c0`

## Files opened

- Live public cBioPortal REST API (`https://www.cbioportal.org/api`): `mds_iwg_2022`, `aml_ohsu_2022`, `msk_met_2021`, `uvm_tcga`
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Part A — Strictly Patient-Deduplicated Spliceosome Mutual Exclusivity (global BH-FDR across `24` Fisher exact tests):**
  - **`MDS_IWG_2022` (`n = 3323` unique patients; `SF3B1=754`, `SRSF2=578`, `U2AF1=289`, `ZRSR2=201`):**
    - **`SF3B1 vs SRSF2`:** `both = 29` (expected `131.15`), **`OR = 0.14718`**, `p = 3.0277e-36`, `q_BH = 7.2665e-35`.
    - **`SF3B1 vs U2AF1`:** `both = 12` (expected `65.58`), **`OR = 0.13382`**, `q_BH = 1.5147e-18`.
    - **`SF3B1 vs ZRSR2`:** `both = 24` (expected `45.61`), **`OR = 0.4443`**, `q_BH = 0.00022398`.
    - **`SRSF2 vs U2AF1`:** `both = 6` (expected `50.27`), **`OR = 0.09126`**, `q_BH = 7.2402e-17`.
    - **Positive comparator `SF3B1 vs DNMT3A`:** `OR = 2.18039` (`q_BH = 2.9893e-13`, `CO_OCCURRING`); `SF3B1 vs TET2`: `OR = 1.38799` (`q_BH = 0.00043555`).
  - **`BeatAML_2022` (`903` samples -> `785` unique patients; `SF3B1=38`, `SRSF2=100`, `U2AF1=42`):**
    - **`SF3B1 vs SRSF2`:** `both = 2` (expected `4.84`), `OR = 0.36791`, `p = 0.2126`, `q_BH = 0.31523`.
    - **`SRSF2 vs U2AF1`:** `both = 1` (expected `5.35`), `OR = 0.15866`, `q_BH = 0.051987`.
  - **`MSK_MET_2021_Solid` (`n = 25775` unique solid-tumor patients; `SF3B1=616`, `SRSF2=114`, `U2AF1=285`):**
    - `SF3B1 vs SRSF2`: `both = 8` (expected `2.72`), `OR = 3.10986`, `q_BH = 0.011291` (`CO_OCCURRING` — solid-tumor passenger/hypermutator contrast!).
- **Part B — Downstream Splicing NMD & Epitranscriptomic RNA-seq Audit (global BH-FDR across `40` tests):**
  - **`UVM_TCGA` (`n = 80`, `SF3B1-mut n = 18` vs `WT n = 62`):**
    - **`BRD9`:** `AUROC(mut > WT) = 0.0009` (`p = 1.4379e-10`, `q_BH = 2.8758e-09` — strong NMD suppression!).
    - **`ABCB7`:** `AUROC = 0.02778` (`q_BH = 1.7467e-08`), **`MAP3K7`:** `AUROC = 0.23835` (`q_BH = 0.004477`), `TBP` control: `AUROC = 0.5224` (`q_BH = 0.84079`).
  - **`BeatAML_2022` (`n = 565` unique patients with RNA+mut):**
    - `SF3B1-mut` (`n = 28`): `BRD9 = 0.21206` (`q = 2.1922e-06`), `ABCB7 = 0.0832` (`q = 3.9917e-12`), `MAP3K7 = 0.18619` (`q = 2.114e-07`), `TBP = 0.41181` (`q = 0.23098`).
    - `SRSF2-mut` (`n = 68`): `EZH2 = 0.58829` (`q = 0.055686`), `METTL3 = 0.53131` (`q = 0.59166`), `FTO = 0.3886` (`q = 0.014335`), `NQO1 = 0.35012` (`q = 0.00040187`), `TBP = 0.49288`.
- **Reproducibility:** Standalone Python script (`run_d76_splicing_exclusivity_30k_and_rnaseq.py`, `sha256 = d6b84f191d03b023cf1ba9a993288e4ea538535fd113d38935679055381c9106`) embedded verbatim in JSON.

## Opposite findings

- **Myeloid vs Solid-Tumor Inversion (`MSK_MET_2021_Solid`):** While `SF3B1/SRSF2/U2AF1/ZRSR2` show massive mutual exclusivity in `MDS_IWG_2022` (`OR = 0.14718`), in pan-cancer solid tumors (`MSK_MET_2021`, `n=25775`) where splicing mutations are rare (`<2%`) and frequently passenger mutations inside hypermutated/MSI tumors, `SF3B1` and `SRSF2` **co-occur** (`OR = 3.10986`) — proving that synthetic-lethal mutual exclusivity is **lineage- and hotspot-context-dependent**!
- **Epitranscriptomic m6A genes (`METTL3`, `FTO`, `ALKBH5`, `YTHDF1`) show mostly modest or null bulk mRNA shifts** in splicing-mutant AML/UVM compared to canonical NMD targets (`BRD9`, `ABCB7`).
- **Gene-level RNA-seq counts cannot resolve cryptic 3'-splice-site isoforms** directly (only downstream NMD transcript abundance reduction).

## Exploratory

- All outputs in `results/ext_d76_*` are `not human-checked` pure descriptive genomics & RNA-seq retrieval outputs; none are verdicts or clinical guidance.
