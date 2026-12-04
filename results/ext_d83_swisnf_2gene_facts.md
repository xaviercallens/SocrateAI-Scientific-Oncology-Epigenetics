# Loop D83 Facts — SWI/SNF Chromatin Remodelers & 2-Gene Combinatorial CCLE 266-Drug Matrix under ONE Unified Global BH-FDR + Real MS Proteomics (`ext/D83`)

> **Status:** `not human-checked` — pure descriptive lineage-demeaned (`n_lineage >= 5`) retrieval across ALL `9` markers x `266` real CCLE drugs (**`2353` total tests corrected inside ONE single unified global BH-FDR family**), plus real CCLE MS proteomics for `SMARCA4`, `ARID1A`, and `PBRM1`. Zero model fitting; strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: d576e1308a148427b924f6f0d5e42505f1a9e959`

## Files opened

- Live public cBioPortal REST API (`https://www.cbioportal.org/api`): `ccle_broad_2019` (`ccle_broad_2019_CCLE_drug_treatment_AUC`, `ccle_broad_2019_mutations`, `ccle_broad_2019_protein_quantification`, `ccle_broad_2019_rna_seq_mrna`)
- `results/ext_d71_nqo1_mechanistic_facts.md` (already merged on `main`, incorporating single unified global-family multiplicity control)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Part A — ONE Unified Global BH-FDR Matrix (`2353` total tests across `9` markers x `266` drugs; `21` global hits at `q_global < 0.05`):**
  - **`ARID1A_mut` (`0/266` hits at unified global `q < 0.05`):** `#1` `Tretinoin` (`AUROC_sens=0.40878`, `RESISTANT`, `p=0.0010532`, `q_global=0.077443`, `n=832`).
  - **`SMARCA4_mut` (`0/266` hits at unified global `q < 0.05`):** `#1` `AZ628` (`AUROC_sens=0.33831`, `RESISTANT`, `p=0.0012364`, `q_global=0.083121`, `n=377`).
  - **`PBRM1_mut` (`0/266` hits at unified global `q < 0.05`):** `#1` `GNF-2` (`AUROC_sens=0.2834`, `RESISTANT`, `p=0.0011207`, `q_global=0.079909`, `n=371`).
  - **`KRAS_and_KEAP1_NFE2L2_mut` (`2/266` hits at unified global `q < 0.05`):** `#1` `Gefitinib` (`AUROC_sens=0.23474`, `RESISTANT`, `p=0.00011639`, `q_global=0.024897`, `n=837`).
  - **`KRAS_and_STK11_mut` (`4/225` hits at unified global `q < 0.05`):** `#1` `Tanespimycin` (`AUROC_sens=0.83418`, `SENSITIVE`, `p=4.5954e-06`, `q_global=0.0027032`, `n=832`).
  - **`TP53_and_RB1_mut` (`1/266` hits at unified global `q < 0.05`):** `#1` `Palbociclib` (`AUROC_sens=0.34769`, `RESISTANT`, `p=5.9955e-06`, `q_global=0.0028215`, `n=810`).
  - **`BRAF_mut_pos_ctrl` (`2/266` hits at unified global `q < 0.05`):** `#1` `Dabrafenib` (`AUROC_sens=0.68143`, `SENSITIVE`, `p=4.2098e-10`, `q_global=4.9528e-07`, `n=860`).
  - **`TP53_WT_pos_ctrl` (`8/266` hits at unified global `q < 0.05`):** `#1` `Nutlin-3a-` (`AUROC_sens=0.78671`, `SENSITIVE`, `p=3.5982e-40`, `q_global=8.4666e-37`, `n=831`).
  - **`TBP_mRNA_neg_ctrl` (`4/266` hits at unified global `q < 0.05`):** `#1` `Etoposide` (`rho=-0.16261`, `SENSITIVE`, `p=6.1211e-05`, `q_global=0.01972`, `n=602`).
- **Part B — Real CCLE MS Proteomics Confirmation of SWI/SNF Protein Loss (`WT > mut AUROC`):**
  - **`SMARCA4` MS protein (`n=373`):** all-mut `WT>mut AUROC=0.66672` (`p=2.6818e-05`), **truncating `WT>mut AUROC=0.86691` (`p=2.1244e-09`, `n_trunc=24`)**, missense-only `AUROC=0.5466` vs `TBP` protein control `0.4715`.
  - **`ARID1A` MS protein (`n=373`):** all-mut `WT>mut AUROC=0.777` (`p=8.9991e-13`), **truncating `WT>mut AUROC=0.83923` (`p=1.1496e-15`, `n_trunc=55`)**, missense-only `AUROC=0.51375` vs `TBP` protein control `0.39992`.
  - **`PBRM1` MS protein (`n=373`):** all-mut `WT>mut AUROC=0.66074` (`p=0.0026399`), **truncating `WT>mut AUROC=0.82426` (`p=3.9221e-05`, `n_trunc=14`)**, missense-only `AUROC=0.53356` vs `TBP` protein control `0.54585`.
  - `SMARCA4`-mut downstream mRNA: `SMARCA2` `AUROC(mut>WT) = 0.40412` (`p = 0.00015352`), `EZH2` `AUROC = 0.52543` (`p = 0.31542`).
- **Part C — 2-Gene Combinatorial Interaction Contrast (`E[AB] - E[A] - E[B] + E[WT]` on lineage-demeaned AUC):**
  - **`KRASxKEAP1_NFE2L2` on `Trametinib` (`AB=20, A=106, B=77, WT=681`):** mean demeaned AUC `AB=-0.0504` vs `A=-0.0724`, `B=+0.0467`, `WT=+0.0049`; interaction contrast = `-0.0198`, `AB vs A-only AUROC=0.52358` (`p=0.74105`).
  - **`KRASxKEAP1_NFE2L2` on `OSI-027` (`AB=22, A=116, B=80, WT=699`):** mean demeaned AUC `AB=+0.0362` vs `A=-0.0159`, `B=+0.0863`, `WT=-0.0098`; interaction contrast = `-0.0440`, `AB vs A-only AUROC=0.57719` (`p=0.25308`).
  - **`KRASxKEAP1_NFE2L2` on `Tanespimycin` (`AB=18, A=104, B=70, WT=640`):** mean demeaned AUC `AB=-0.1512` vs `A=-0.0026`, `B=-0.0300`, `WT=+0.0088`; interaction contrast = `-0.1098`, `AB vs A-only AUROC=0.29647` (`p=0.0060165`).
  - **`TP53xRB1` on `Palbociclib` (`AB=82, A=473, B=10, WT=245`):** mean demeaned AUC `AB=+0.0500` vs `A=-0.0103`, `B=+0.0817`, `WT=-0.0019`; interaction contrast = `-0.0232`, `AB vs A-only AUROC=0.6652` (`p=1.7585e-06`).
- **Reproducibility:** Standalone Python script (`run_d83_swisnf_2gene_ccle_unified_global_fdr.py`, `sha256 = 054f4501ec144fd886a50978b3d60b0ecc3d4675db338b705c377cad18aa8d73`) embedded verbatim in JSON.

## Opposite findings

- **Under ONE unified global BH-FDR across all `2353` lineage-demeaned drug tests, single-gene SWI/SNF chromatin-remodeler mutations (`ARID1A`, `SMARCA4`, `PBRM1`) yield `0` / `0` / `0` surviving hits in 2D CCLE:** Despite massive real protein loss on MS proteomics for truncating mutations, short-term 2D CCLE cytotoxic assays rarely capture single-agent SWI/SNF vulnerabilities (whereas canonical positive controls `BRAF` and `TP53-WT` produce `2` and `8` unified-FDR hits!).
- **Truncating vs missense distinction is critical:** Real MS proteomics confirms sharp protein collapse in truncating `SMARCA4`/`ARID1A`/`PBRM1` mutants, whereas missense-only calls retain near-wild-type protein abundance!
- **`TBP` negative control yields `4` hits under the unified `2353`-test global BH-FDR** (down sharply from unadjusted scans).

## Exploratory

- All outputs in `results/ext_d83_*` are `not human-checked` pure descriptive cell-line and proteomics retrieval outputs; none are verdicts or clinical guidance.
