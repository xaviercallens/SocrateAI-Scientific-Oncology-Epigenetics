# Loop D40 Facts — Descriptive 6-Organ TCGA PanCanAtlas 2018 Stromal-Barrier vs Cytolytic Atlas (`ext/D40`)

> **Status:** `not human-checked` — pure descriptive retrieval across `3297` real human TCGA PanCanAtlas 2018 tumors (`6` organs) with zero model fitting on retrieved data. Strictly research-only observational genomics; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 7ab9bd2f8a2b5637c47db963a4019a12fd0219a0`

## Files opened

- Live public cBioPortal REST API (`https://www.cbioportal.org/api`) PanCanAtlas 2018 studies: `coadread_tcga_pan_can_atlas_2018`, `luad_tcga_pan_can_atlas_2018`, `paad_tcga_pan_can_atlas_2018`, `brca_tcga_pan_can_atlas_2018`, `prad_tcga_pan_can_atlas_2018`, `skcm_tcga_pan_can_atlas_2018`
- `results/ext_d28_orgagemma_known_answers.json` and `results/ext_d37_real_gnomad_h47_and_hm.json` (merged on `main` @ `7ab9bd2`)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Sample sizes (`3297` complete mRNA tumors total):** `Breast` (`n = 1082`), `Colon` (`n = 592`), `Lung` (`n = 510`), `Prostate` (`n = 493`), `Melanoma` (`n = 443`), `Pancreas` (`n = 177`).
- **Descriptive organ medians (`log2(x + 1)` scale — Cytolytic `IFNG/GZMB/PRF1` | Stromal Barrier `FAP/COL1A1/ACTA2/TGFB1` | Exclusion Gap `Barrier - Cytolytic`):**
  - `Pancreas`: cytolytic `4.57551`, stromal barrier `12.91402` (highest of `6` organs), exclusion gap `8.27849` (highest of `6` organs).
  - `Breast`: cytolytic `4.10123`, stromal barrier `12.31802`, exclusion gap `8.19416`.
  - `Prostate`: cytolytic `3.64681` (lowest of `6` organs), stromal barrier `10.52789`, exclusion gap `6.84084`.
  - `Colon`: cytolytic `5.16467`, stromal barrier `10.8755`, exclusion gap `5.6469`.
  - `Lung`: cytolytic `5.90831` (highest of `6` organs), stromal barrier `11.62196`, exclusion gap `5.62796`.
  - `Melanoma`: cytolytic `5.44649`, stromal barrier `10.81695`, exclusion gap `5.26232` (lowest of `6` organs).
- **Exact rank-order pairwise Mann-Whitney AUROCs (zero fitting):**
  - `Pancreas vs Melanoma` stromal barrier: `AUROC = 0.8985`, `p = 2.9051e-54`.
  - `Pancreas vs Colon` stromal barrier: `AUROC = 0.87838`, `p = 8.8594e-53`.
  - `Pancreas vs Lung` stromal barrier: `AUROC = 0.8138`, `p = 1.3744e-35`.
  - `Pancreas vs Lung` exclusion gap: `AUROC = 0.89487`, `p = 2.4982e-55`.
  - `Pancreas vs Melanoma` exclusion gap: `AUROC = 0.873`, `p = 9.1798e-48`.
  - `Lung vs Prostate` cytolytic index: `AUROC = 0.91262`, `p = 2.8089e-113`.
  - `Melanoma vs Prostate` cytolytic index: `AUROC = 0.76139`, `p = 1.8241e-43`.
- **Reproducibility:** The complete standalone Python script (`run_d40_6organ_stroma_immune.py`, `sha256 = 9eecfc9dc22703f36fa5fb6b707e2f65b5c35a4d2bf1fefa0c603472fc98f3f5`) is embedded verbatim in `results/ext_d40_6organ_stroma_immune_atlas.json`.

## Opposite findings

- **Breast (`BRCA`, `n = 1082`) nearly ties Pancreas (`PAAD`) on exclusion gap:** `Breast` median exclusion gap is `8.19416` vs `Pancreas` `8.27849` (difference `0.084` log2 units), because primary breast tumors combine high stromal fibroblast expression (`12.31802`) with lower median cytolytic infiltration (`4.10123`). Stromal-dominated exclusion is therefore not unique to `PAAD`.
- **Bulk RNA-seq cannot resolve spatial ring geometry (`β₁ = 1`):** High `FAP/COL1A1/ACTA2/TGFB1` bulk transcript abundance is consistent with desmoplastic stroma, but does not measure spatial T-cell exclusion rings (which require spatial transcriptomics or multiplex histology).
- **Expected co-expression within interferon pathways:** High Spearman correlations between `IFNG` and `CD274/PDCD1/CXCL9` (`0.57651` to `0.92846`) reflect known interferon-regulated co-expression within bulk tumors, not therapeutic response.
- **Descriptive observational OS quartiles only:** Quartile `OS_MONTHS` summaries recorded in the JSON are unadjusted descriptive numbers (confounded by stage, age, and subtype) and are not prognostic or clinical claims.

## Exploratory

- All outputs in `results/ext_d40_*` are `not human-checked` pure descriptive retrieval outputs; none are verdicts or clinical statements.
- Next step (`ext/D41`): pair these `3297`-tumor stromal-immune measurements with the `6`-organ HM450 methylation compass (`ext/D39`) in Lean 4 Module #21 (`SocrateAI/PanCancerEpigeneticImmuneCompass.lean`, `21/21` modules).

## Corrections after review (2026-12-03)

Re-checked by independent read-only reviewers (own recomputation from the public sources, GET-only) and the main session. None of this is a verdict.
- Live mRNA values (`<study>_pan_can_atlas_2018_rna_seq_v2_mrna`, log2(x+1)) recomputed by a reviewer and matching: n per organ 592, 510, 177, 1,082, 493, 443 (3,297); medians; Spearman values (Prostate 0.57653 vs 0.57651 in the file, a tie-handling difference); AUROCs.
- The TBP 'non-immune control' is not a null: TBP correlates with the cytolytic index (Lung rho 0.149 p 7.7e-4; Pancreas rho 0.236 p 1.6e-3), pointing to a shared factor such as tumour purity or library effects. Tumour purity and immune-cell TGFB1 expression are uncontrolled, so stroma-versus-cytolytic correlations may reflect purity. 'Stromal barrier' and 'exclusion gap' are ad hoc composites (a difference of means over different gene sets). The '21/21 modules' remark and the next-step directive have no source here; the D28 and D37 files listed under 'Files opened' were only consulted.
- About 25 p-values are reported without multiple-testing correction; read every p as descriptive.
