# Loop D72 Facts — Pan-Cancer Human NQO1/CAT Double-Lock Selectivity Atlas & Same-Organ Attribution (`ext/D72`)

> **Status:** `not human-checked` — pure descriptive retrieval across `10` TCGA PanCan Atlas cohorts (`5055` human tumors), exact same-organ matched bulk vs pure organoids vs pure cell lines (`Colorectal`, `Pancreas`, `Lung`), and `3` independent external non-TCGA human cohorts (`METABRIC`, `CPTAC-LUAD`, `CPTAC-PAAD`). Zero model fitting; strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 6d79eb42bbc029e97f0d1ec04c668f46c113c3c0`

## Files opened

- Live public cBioPortal REST API (`https://www.cbioportal.org/api`): `10` TCGA PanCan Atlas studies (`lusc`, `luad`, `paad`, `coadread`, `lihc`, `hnsc`, `stad`, `blca`, `brca`, `kirc`), `pancan_hcmi_2025`, `ccle_broad_2019`, `brca_metabric`, `luad_cptac_2020`, `paad_cptac_2021`
- `results/ext_d64_real_proteomics_and_solid_drugs_facts.md` (already merged on `main`)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Part A — 10-Cancer Human Selectivity Atlas (`n = 5055` TCGA tumors, log2 RSEM+1, global BH-FDR across `27` KEAP1/NFE2L2 tests):**
  - **`LUSC` (`n=484`):** median `NQO1=11.3513`, `CAT=10.3714`, `NQO1-CAT=1.0822`, `NQO1~SLC7A11 rho=0.75448`; mut `n=117` (`24.17%`), `NQO1` x`6.94`, single-lock `AUROC=0.86635` (`q=4.9129e-32`), double-lock `AUROC=0.87007` (`q=1.5098e-32`).
  - **`LUAD` (`n=510`):** median `NQO1=11.6186`, `CAT=10.7507`, `NQO1-CAT=0.9021`, `NQO1~SLC7A11 rho=0.5718`; mut `n=107` (`20.98%`), `NQO1` x`6.84`, single-lock `AUROC=0.87254` (`q=1.0991e-31`), double-lock `AUROC=0.87062` (`q=1.8992e-31`).
  - **`PAAD` (`n=177`):** median `NQO1=12.2109`, `CAT=10.6059`, `NQO1-CAT=1.6115`, `NQO1~SLC7A11 rho=0.44866`; mut `n=2` (`1.13%`, below n>=5 threshold).
  - **`COADREAD` (`n=592`):** median `NQO1=12.2417`, `CAT=10.8942`, `NQO1-CAT=1.2338`, `NQO1~SLC7A11 rho=0.20409`; mut `n=13` (`2.2%`), `NQO1` x`0.83`, single-lock `AUROC=0.45729` (`q=0.70277`), double-lock `AUROC=0.60356` (`q=0.28634`).
  - **`LIHC` (`n=366`):** median `NQO1=8.6043`, `CAT=13.0101`, `NQO1-CAT=-4.169`, `NQO1~SLC7A11 rho=0.30005`; mut `n=29` (`7.92%`), `NQO1` x`46.53`, single-lock `AUROC=0.67738` (`q=0.002745`), double-lock `AUROC=0.64463` (`q=0.014626`).
  - **`HNSC` (`n=515`):** median `NQO1=11.1822`, `CAT=9.8782`, `NQO1-CAT=1.2711`, `NQO1~SLC7A11 rho=0.57081`; mut `n=46` (`8.93%`), `NQO1` x`4.96`, single-lock `AUROC=0.81459` (`q=5.5218e-12`), double-lock `AUROC=0.83564` (`q=1.8855e-13`).
  - **`STAD` (`n=412`):** median `NQO1=12.5567`, `CAT=10.7782`, `NQO1-CAT=1.7112`, `NQO1~SLC7A11 rho=0.23788`; mut `n=13` (`3.16%`), `NQO1` x`1.09`, single-lock `AUROC=0.50723` (`q=0.93022`), double-lock `AUROC=0.5587` (`q=0.60664`).
  - **`BLCA` (`n=407`):** median `NQO1=11.5223`, `CAT=10.4372`, `NQO1-CAT=1.1993`, `NQO1~SLC7A11 rho=0.19865`; mut `n=33` (`8.11%`), `NQO1` x`5.49`, single-lock `AUROC=0.69875` (`q=0.000318`), double-lock `AUROC=0.73294` (`q=2.2347e-05`).
  - **`BRCA` (`n=1082`):** median `NQO1=11.3681`, `CAT=10.578`, `NQO1-CAT=0.7908`, `NQO1~SLC7A11 rho=-0.04289`; mut `n=6` (`0.55%`), `NQO1` x`1.29`, single-lock `AUROC=0.53268` (`q=0.81826`), double-lock `AUROC=0.6425` (`q=0.31699`).
  - **`KIRC` (`n=510`):** median `NQO1=9.6717`, `CAT=11.6751`, `NQO1-CAT=-1.9884`, `NQO1~SLC7A11 rho=0.2552`; mut `n=6` (`1.18%`), `NQO1` x`3.98`, single-lock `AUROC=0.84193` (`q=0.0037496`), double-lock `AUROC=0.85549` (`q=0.0025338`).
- **Part B — Exact Same-Organ Tumor-Intrinsic Attribution (`AUROC = P(Bulk rel TBP > Pure Culture rel TBP)`; `<0.5` = enriched in pure tumor cells, `>0.8` = stromal/immune extrinsic):**
  - Denominators: `Colorectal` (`TCGA n=592`, `HCMI-CRC org n=245`, `CCLE-Colon n=57`); `Pancreas` (`TCGA n=177`, `HCMI-PAAD org n=151`, `CCLE-Pancreas n=49`); `Lung` (`TCGA n=510`, `CCLE-Lung n=198`).
  - **`NQO1`:** CRC `Bulk>Cell=0.59655` / `Bulk>Org=0.56986` | PAAD `Bulk>Cell=0.5524` / `Bulk>Org=0.48816` | LUAD `Bulk>Cell=0.59839`.
  - **`CAT`:** CRC `Bulk>Cell=0.93068` / `Bulk>Org=0.75212` | PAAD `Bulk>Cell=0.94212` / `Bulk>Org=0.83657` | LUAD `Bulk>Cell=0.9571`.
  - **`SLC7A11`:** CRC `Bulk>Cell=0.7246` / `Bulk>Org=0.51675` | PAAD `Bulk>Cell=0.51643` / `Bulk>Org=0.33498` | LUAD `Bulk>Cell=0.56238`.
  - **`GCLM`:** CRC `Bulk>Cell=0.76348` / `Bulk>Org=0.69163` | PAAD `Bulk>Cell=0.67059` / `Bulk>Org=0.72582` | LUAD `Bulk>Cell=0.70184`.
  - **`PARP1`:** CRC `Bulk>Cell=0.94002` / `Bulk>Org=0.99792` | PAAD `Bulk>Cell=0.97014` / `Bulk>Org=0.99929` | LUAD `Bulk>Cell=0.94634`.
  - **`COL1A1`:** CRC `Bulk>Cell=0.99967` / `Bulk>Org=0.96322` | PAAD `Bulk>Cell=1.0` / `Bulk>Org=0.95854` | LUAD `Bulk>Cell=0.98709`.
  - **`CD8A`:** CRC `Bulk>Cell=0.79356` / `Bulk>Org=0.74733` | PAAD `Bulk>Cell=0.95561` / `Bulk>Org=0.87586` | LUAD `Bulk>Cell=0.97974`.
- **Part C — Independent External Non-TCGA Human Replication:**
  - **`METABRIC` Breast (`n = 1980`):** `NQO1 ~ SLC7A11 rho = -0.01012` (`p = 0.65271`), `NQO1 ~ CAT rho = -0.07931`, median `NQO1 - CAT = 1.2131`.
  - **`CPTAC-LUAD` mRNA (`n = 110`):** `NQO1 ~ SLC7A11 rho = 0.40515` (`p = 1.1307e-05`), median `NQO1 - CAT = -0.4024`.
  - **`CPTAC-PAAD` mRNA (`n = 140`):** `NQO1 ~ SLC7A11 rho = 0.34673` (`p = 2.7079e-05`), median `NQO1 - CAT = 1.1398`.
- **Reproducibility:** Standalone Python script (`run_d72_nqo1_selectivity_pancancer_same_organ.py`, `sha256 = 21c0658ea3c45214da6e3dd154828efd149c013b7d6bd242e4f5e40db2faa45b`) embedded verbatim in JSON.

## Opposite findings

- **Zero matched normal-tissue baselines exist inside cBioPortal TCGA PanCan Atlas / CPTAC studies:** While tumor-vs-tumor selectivity (`KEAP1/NFE2L2`-mut vs WT, and `LIHC` hepatic `CAT` buffering `-4.17`) is directly quantified here, direct matched Tumor-vs-Normal tissue safety margins require external `GTEx` or `GDC` Solid Tissue Normal expression datasets.
- **Double-lock (`NQO1 + SLC7A11 - 2*CAT`) does not uniformly beat single-lock (`NQO1 - CAT`) across all 10 cancers:** Where `KEAP1/NFE2L2` mutations are rare or non-driver (`COADREAD`, `STAD`, `BRCA`), neither index separates mutated from wild-type tumors (`q_BH > 0.25`), and in `LUAD` (`0.8706` vs `0.8725`) and `LIHC` (`0.6446` vs `0.6774`) single-lock matches or slightly exceeds double-lock.
- **Cross-platform scaling (`RSEM` vs `TPM` vs `CCLE` RNA-seq) leaves residual baseline offsets beyond `TBP` normalization** in bulk-vs-organoid contrasts, which is why same-organ rank separation against extrinsic controls (`COL1A1`, `CD8A`) is more informative than raw median differences.

## Exploratory

- All outputs in `results/ext_d72_*` are `not human-checked` pure descriptive retrieval outputs; none are verdicts or clinical recommendations.
