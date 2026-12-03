# Loop D48 Facts — Live 6-Organ TCGA Analysis of `cGAS-STING`, `ADAR1/SETDB1` Viral Mimicry & `LOXL2/YAP1` Mechanotransduction (`ext/D48`)

> **Status:** `not human-checked` — pure descriptive retrieval across `3297` real human TCGA PanCanAtlas 2018 tumors (`6` organs) with zero model fitting on retrieved data. Research-only observational genomics; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 7ab9bd2f8a2b5637c47db963a4019a12fd0219a0`

## Files opened

- Live public cBioPortal REST API (`https://www.cbioportal.org/api`) PanCanAtlas 2018 studies (`skcm`, `luad`, `coadread`, `brca`, `prad`, `paad`)
- `results/ext_d46_autoresearch_wave3_screened.json` (Wave-3 screening candidates `X23`, `X34`, `X35`, `X45`)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Frontier D3 — Chromosomal-Instability (`FGA`) vs `STING1` & `CD8A/CXCL9` Paradox (`n = 3297`):**
  - Negative Spearman correlation between `FGA` and `STING1` across `5` of `6` organs: `Colon` (`-0.31849`, `p = 3.6618e-15`), `Melanoma` (`-0.20416`), `Lung` (`-0.35017`), `Breast` (`-0.30633`), `Pancreas` (`-0.03297`); `FGA` vs `CD8A/CXCL9` also negative in `Colon` (`-0.28443`), `Melanoma` (`-0.36689`), `Lung` (`-0.31238`), and `Pancreas` (`-0.58337`).
- **Frontier D4 — `ADAR` (`ADAR1`) Viral-Mimicry Feedback & `SETDB1` Silencing (`6` organs):**
  - `ADAR` correlates positively with the `IFIH1/ISG15` viral-mimicry sensor axis in all `6` organs: `Melanoma` (`0.34691`), `Breast` (`0.39479`), `Lung` (`0.23023`), `Colon` (`0.35951`), `Pancreas` (`0.23884`), `Prostate` (`0.27817`).
  - `SETDB1` inversely correlates with `CD8A/CXCL9` in `Lung` (`-0.06392`, `p = 0.14946`), `Melanoma` (`-0.20653`, `p = 1.1761e-05`), and `Colon` (`-0.09577`).
- **Frontier D5 — `LOXL2` Collagen Cross-Linking vs `FAP/COL1A1` Stromal Barrier & `SPP1` (`6` organs):**
  - Strong universal correlation between `LOXL2` and `FAP/COL1A1` stromal barrier across all `6` organs: `Pancreas` (`0.74491`), `Colon` (`0.78955`), `Lung` (`0.72668`), `Breast` (`0.70913`), `Prostate` (`0.61939`), `Melanoma` (`0.55374`), vs near-zero `TBP` control (`-0.08508` to `0.00812`).
- **Reproducibility:** Complete standalone Python script (`run_d48_real_tcga_cgas_sting_adar_setdb1_yap.py`, `sha256 = 66980f6348b273f69ed1eda38d554d3b8748a151fc9915589e29ee2e1703dfc7`) embedded verbatim in JSON.

## Opposite findings

- **Expected interferon co-regulation in `ADAR` vs `IFIH1/ISG15`:** `ADAR` p150 is itself interferon-inducible, so positive `ADAR` vs `IFIH1/ISG15` Spearman correlation reflects coupled interferon feedback rather than proving causal dsRNA editing dependency from bulk RNA-seq alone.
- **Mixed `SETDB1` and `FGA-STING1` signs in `Prostate` and `Breast`:** `SETDB1` vs `CD8A/CXCL9` is weak/near-zero in `Breast` (`-0.01631`) and `Prostate` (`0.06868`), and `FGA` vs `STING1` is near-zero/weak in `Prostate` (`-0.22593`).
- **Bulk stromal co-expression:** High `LOXL2` vs `FAP/COL1A1` correlation reflects shared cancer-associated fibroblast (CAF) transcriptional programs in bulk tumors, not direct biophysical stiffness measurements.

## Exploratory

- All outputs in `results/ext_d48_*` are `not human-checked` pure descriptive retrieval outputs; none are verdicts or clinical statements.

## Corrections after review (2026-12-03)

Re-checked by independent read-only reviewers (own recomputation from the public sources, GET-only) and the main session. None of this is a verdict.
- Live values recomputed by a reviewer (Colon, Melanoma, Breast, Pancreas) and matching: FGA vs STING1 -0.31849, -0.20416, -0.30633, -0.03297; FGA vs CD8A/CXCL9 mean -0.28443, -0.36689, -0.04727, -0.58337; ADAR vs IFIH1/ISG15 0.35951, 0.34691, 0.39479, 0.23884; LOXL2 vs FAP/COL1A1 0.74491, 0.78955, 0.70913, 0.55374; TBP vs stroma -0.08508, -0.04146, -0.13242, -0.01571.
- The TBP control range is -0.13242 (Breast) to 0.00812. FGA vs STING1 is negative in all 6 organs and significant in 5 (Pancreas -0.033, p 0.66); Prostate -0.226 is not 'near zero'. SETDB1 vs the immune mean is -0.064 in Lung (p 0.149, not significant) and positive in Pancreas (+0.009) and Prostate (+0.069).
- ADAR vs IFIH1/ISG15 compares interferon-stimulated genes with interferon-stimulated genes; LOXL2 vs FAP/COL1A1 is CAF-gene co-expression; FGA vs the immune mean is purity-confounded and unadjusted. 'Matrix stiffening' is not measured (mRNA only). About 60 uncorrected correlations. An identity-derived string was removed from the script and its sha256 updated.
