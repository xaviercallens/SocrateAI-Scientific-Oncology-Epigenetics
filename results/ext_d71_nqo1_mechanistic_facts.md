# Loop D71 Facts — Descriptive Mechanistic Dissection of the NQO1 Bioactivated Prodrug Axis (`ext/D71`)

> **Status:** `not human-checked` — pure descriptive retrieval on live public `ccle_broad_2019` (`266` drugs, lineage-demeaned `n_lineage >= 5` + BH-FDR, mRNA + real Mass-Spec proteomics + mutations) and `luad_cptac_2020` / `paad_cptac_2021` real Mass-Spec proteomics. Zero model fitting; strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 6d79eb42bbc029e97f0d1ec04c668f46c113c3c0`

## Files opened

- Live public cBioPortal REST API (`https://www.cbioportal.org/api`): `ccle_broad_2019` (`ccle_broad_2019_rna_seq_mrna`, `ccle_broad_2019_protein_quantification`, `ccle_broad_2019_CCLE_drug_treatment_AUC`, `ccle_broad_2019_mutations`), `luad_cptac_2020`, `paad_cptac_2021`
- `results/ext_d64_real_proteomics_and_solid_drugs_facts.md` (already merged on `main`)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Coverage & Missingness (`ccle_broad_2019`):** `266` drugs; mRNA coverage `NQO1=1156`, `SLC7A11=1156`, `GCLM=1156`, `CAT=1156`, `TBP=1156`; real MS protein coverage `NQO1=375`, `CAT=375`, `TBP=357`, `SLC7A11=348`; `NQO1` coding variants found: `11`.
- **Part A — Unbiased 266-Drug Lineage-Demeaned BH-FDR Scans:**
  - **`NQO1` mRNA alone (`54/266` at `q_BH < 0.05`):** `#1` **`Tanespimycin`** (`rho = -0.39428`, `p = 7.9588e-22`, `q_BH = 2.117e-19`, `n = 548`, `SENSITIVE`); `#2` `CUDC-101` (`0.20729`, `q_BH = 3.0481e-05`, `RESISTANT`).
  - **`NQO1` REAL MS PROTEIN alone (`3/266` at `q_BH < 0.05`):** `#1` **`Tanespimycin`** (`rho = -0.37702`, `p = 2.5586e-09`, `q_BH = 6.8059e-07`, `n = 234`, `SENSITIVE`), `#2` **`Enzastaurin`** (`rho = -0.29049`, `q_BH = 0.00019111`, `n = 266`, `SENSITIVE`), `#3` **`Mitomycin-C`** (`rho = -0.21726`, `p = 0.00042871`, `q_BH = 0.038012`, `n = 259`, `SENSITIVE`).
  - **`TBP` negative controls:** `TBP_mRNA` `5/266` hits at `q_BH < 0.05`; `TBP_MS_protein` `0/265` hits at `q_BH < 0.05`.
- **Part B — Quinone vs Non-Quinone HSP90i Mechanistic Control Panel:**
  - **Quinone HSP90i `Tanespimycin`:** `NQO1_mRNA rho = -0.39428` (`q = 2.117e-19`), `NQO1_PROT rho = -0.37702` (`q = 6.8059e-07`).
  - **Quinone prodrug `Mitomycin-C`:** `NQO1_mRNA rho = -0.08817` (`p = 0.03095`), **`NQO1_PROT rho = -0.21726` (`q = 0.038012`)**.
  - **Non-quinone HSP90i `Luminespib` (negative control):** `NQO1_mRNA rho = 0.05948` (`p = 0.15005`), `NQO1_PROT rho = 0.08893` (`p = 0.1568`).
  - **Non-quinone HSP90i `SNX-2112` (negative control):** `NQO1_mRNA rho = 0.06723` (`p = 0.094427`), `NQO1_PROT rho = 0.05362` (`p = 0.38466`).
- **Part C — Partial-Correlation Dissection (Lineage-Demeaned OLS Residualization):**
  - `Tanespimycin`: **`NQO1 | (SLC7A11 + GCLM)`** `partial_rho = -0.30854` (`p = 1.4994e-13`, `n = 548`), whereas **`SLC7A11 | NQO1`** drops to `partial_rho = -0.07134` (`p = 0.095233`) and **`GCLM | NQO1`** drops to `partial_rho = -0.03358` (`p = 0.43276`).
  - `Mitomycin-C`: **`NQO1_protein | NQO1_mRNA`** `partial_rho = -0.12514` (`p = 0.045036`, `n = 257`), whereas `NQO1_mRNA | NQO1_protein` is `partial_rho = -0.07416` (`p = 0.23611`).
- **Part D — Real MS Proteomics & mRNA-High / Protein-Low Outlier Audit:**
  - `CCLE` `NQO1` mRNA–protein concordance: `rho = 0.71075` (`p = 2.4663e-58`, `n = 371`). Among lines with `NQO1 mRNA >= median`, `13` lines have collapsed `NQO1` protein (`<= Q25`) vs `173` concordant-high lines; `Tanespimycin` resistance (higher AUC) in discordant vs concordant-high lines: `AUROC = 0.86695` (`p = 0.00012298`, `n_disc = 10`, `n_conc = 118`).
  - `luad_cptac_2020` MS proteomics (`NQO1 n = 110`, `CAT n = 110`): `NQO1` mRNA–protein `rho = 0.68778`; `KEAP1/NFE2L2`-mut (`n = 12`) vs WT (`n = 98`): **`NQO1` protein `AUROC = 0.94133` (`p = 6.6489e-07`)**, **`NQO1 - CAT` protein index `AUROC = 0.93197` (`p = 1.1395e-06`)** vs `TBP` protein control `AUROC = 0.4966`.
  - `paad_cptac_2021` MS proteomics (`NQO1 n = 140`): `NQO1` mRNA–protein `rho = 0.58075`; `KEAP1/NFE2L2` mutated samples in proteomics = `0` (not testable by `KEAP1/NFE2L2` mutation in PAAD).
- **Reproducibility:** Standalone Python script (`run_d71_nqo1_mechanistic_ccle_cptac.py`, `sha256 = 550ae3627544bcb04c60634b15d3f911819b3a8afa30feef0b661a1cba1357da`) embedded verbatim in JSON.

## Opposite findings

- **Germline `NQO1*2` (`rs1800566` / `P187S`) is not directly genotyped in somatic `ccle_broad_2019_mutations`:** Our discordant mRNA-high / protein-low audit (`13` lines) captures the post-transcriptional protein-collapse phenotype, not direct germline SNP calls.
- **`Enzastaurin` (`#2/266` on `NQO1` MS protein, `rho = -0.29049`) is an unconfirmed screening observation** without an established canonical NQO1 quinone-activation mechanism and should not be over-interpreted.
- **`TBP` negative control still produces `5` mRNA hits at `q_BH < 0.05`** (though `0` on MS protein), confirming that residual proliferation/transcriptional covariates persist even after 24-lineage demeaning.
- **In-vitro cell-line AUC does not measure systemic pharmacokinetics, methemoglobinemia, or hepatotoxicity** — `Tanespimycin` itself had historical clinical limitations; these findings strictly characterize the biochemical mechanism for future prodrug design research.

## Exploratory

- All outputs in `results/ext_d71_*` are `not human-checked` pure descriptive retrieval outputs; none are verdicts or medical guidance.

## Corrections after review (2026-12-03)

Re-checked by an independent read-only reviewer (a language model) and the main session; not human-checked; none of this is a verdict. Where the body above and this section differ, this section holds.
- Live recomputation from public cBioPortal matched every value checked (scan hit counts 54/266 mRNA and 3/266 protein; Tanespimycin -0.39428 and -0.37702; Mitomycin-C -0.21726; TBP 5/266 and 0/265; the partial correlations -0.30854, -0.07134, -0.03358; mRNA-protein rho 0.71075; CPTAC-LUAD NQO1 protein AUROC 0.94133). Script sha256 recomputes.
- Multiplicity: BH is applied separately within each of the 8 drug scans (2,128 tests), with no correction across scans; Part C partial correlations and Part D AUROCs are uncorrected. Mitomycin-C (q 0.038) is the weakest protein hit and would not survive correction over all scans.
- No NQO1-directed prodrug is in the source: of the 266 drug entries, the only NQO1-relevant quinones are Tanespimycin and Mitomycin-C; beta-lapachone, deoxynyboquinone, streptonigrin and menadione are absent. The 'prodrug axis' rests on these two compounds, and nothing here bears on the use of any drug.
- The 'partial correlation' is OLS residualisation of lineage-demeaned values on the named genes, then Spearman on residuals (a hybrid, not a rank partial correlation). Purity, proliferation, doubling time and mutational burden are not adjusted for.
- The protein-versus-mRNA reading is selective: for Mitomycin-C protein survives adjustment and mRNA does not, but for Tanespimycin, the top drug, both survive (protein given mRNA -0.19196, p 0.0033; mRNA given protein -0.15787, p 0.016, n 232). The data do not show protein to be the proximal determinant. The discordant-versus-concordant AUROC 0.867 is the one statistic computed without lineage demeaning (10 vs 118 lines, 7 lineages).
- NQO1 is a direct NRF2 target, so NQO1 protein separating KEAP1/NFE2L2-mutant LUAD (0.941) is expected, and the NQO1 - CAT index (0.932) does not improve on NQO1 alone. 'Mutant' is any coding mutation record (10 missense, 1 in-frame deletion, 2 frameshift, 1 nonsense across 12 patients). The germline NQO1*2 (P187S) genotype is not available; none of the 11 somatic CCLE variants is at codon 187.
