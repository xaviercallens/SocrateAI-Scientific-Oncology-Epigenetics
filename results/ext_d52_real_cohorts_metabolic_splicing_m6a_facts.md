# Loop D52 Facts — Live Multi-Organ Lactate-Exhaustion, `MTHFD2/GLS`, `m6A`, and Spliceosome Retrieval (`ext/D52`)

> **Status:** `not human-checked` — pure descriptive retrieval across `6` real TCGA PanCanAtlas organs + `TCGA-LAML` + independent non-TCGA `brca_metabric`. Zero model fitting on retrieved data; strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: f069b152adda65a51fa7c130bcc1fd5123b1f899`

## Files opened

- Live public cBioPortal REST API (`https://www.cbioportal.org/api`): `luad`, `paad`, `brca`, `coadread`, `prad`, `skcm`, `laml` PanCanAtlas 2018 + `brca_metabric`
- `results/ext_d50_autoresearch_wave4_metabolic.json` (on `ext/D50`, not on main at the time of review; the script does not read it)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Axis M1 — Lactate Export (`LDHA + SLC16A3`) vs T-Cell Exhaustion (`TOX/LAG3/HAVCR2/TIGIT`) & `(Exh - CD8A)` Decoupling:**
  - `Lung_LUAD` (`n = 510`): Lactate vs Exhaustion-4g `rho = 0.06129` (`p = 0.167`), Lactate vs `(Exh - CD8A)` decoupling `rho = -0.06027` (`p = 0.17415`), Lactate vs `HAVCR2` `rho = 0.24416`, vs `TBP` control `-0.00563`.
  - `Pancreas_PAAD` (`n = 177`): Lactate vs Exhaustion-4g `rho = -0.25524` (`p = 0.00060667`), Lactate vs `(Exh - CD8A)` decoupling `rho = 0.39146` (`p = 7.1386e-08`), Lactate vs `HAVCR2` `rho = -0.01386`, vs `TBP` control `-0.34187`.
  - `Breast_BRCA` (`n = 1082`): Lactate vs Exhaustion-4g `rho = 0.22888` (`p = 2.5092e-14`), Lactate vs `(Exh - CD8A)` decoupling `rho = 0.31258` (`p = 5.9393e-26`), Lactate vs `HAVCR2` `rho = 0.39081`, vs `TBP` control `-0.03688`.
  - `Colorectal_COADREAD` (`n = 592`): Lactate vs Exhaustion-4g `rho = 0.02705` (`p = 0.51128`), Lactate vs `(Exh - CD8A)` decoupling `rho = -0.02541` (`p = 0.53728`), Lactate vs `HAVCR2` `rho = 0.09527`, vs `TBP` control `0.07309`.
  - `Prostate_PRAD` (`n = 493`): Lactate vs Exhaustion-4g `rho = 0.5218` (`p = 8.9089e-36`), Lactate vs `(Exh - CD8A)` decoupling `rho = -0.01556` (`p = 0.73039`), Lactate vs `HAVCR2` `rho = 0.58561`, vs `TBP` control `0.04118`.
  - `Melanoma_SKCM` (`n = 443`): Lactate vs Exhaustion-4g `rho = 0.06316` (`p = 0.18452`), Lactate vs `(Exh - CD8A)` decoupling `rho = 0.08595` (`p = 0.070708`), Lactate vs `HAVCR2` `rho = 0.17046`, vs `TBP` control `-0.09172`.
  - `Breast_METABRIC_nonTCGA` (`n = 1980`): Lactate vs Exhaustion-4g `rho = 0.32245` (`p = 3.8889e-49`), Lactate vs `(Exh - CD8A)` decoupling `rho = 0.12233` (`p = 4.7553e-08`), Lactate vs `HAVCR2` `rho = 0.42025`, vs `TBP` control `-0.03407`.
- **Axis M2 — Mitochondrial One-Carbon (`MTHFD2`) & Glutaminolysis (`GLS`) Coupling with `LDHA`:**
  - `Lung_LUAD`: `MTHFD2` vs `LDHA` `rho = 0.44136` (`p = 1.0002e-25`), `MTHFD2` vs `GLS` `rho = -0.1078`, vs `TBP` control `0.304`.
  - `Pancreas_PAAD`: `MTHFD2` vs `LDHA` `rho = 0.20627` (`p = 0.0058773`), `MTHFD2` vs `GLS` `rho = 0.09714`, vs `TBP` control `-0.01258`.
  - `Breast_BRCA`: `MTHFD2` vs `LDHA` `rho = 0.36178` (`p = 8.4158e-35`), `MTHFD2` vs `GLS` `rho = 0.21037`, vs `TBP` control `0.18758`.
  - `Colorectal_COADREAD`: `MTHFD2` vs `LDHA` `rho = 0.38047` (`p = 7.9169e-22`), `MTHFD2` vs `GLS` `rho = 0.0661`, vs `TBP` control `0.19289`.
  - `Prostate_PRAD`: `MTHFD2` vs `LDHA` `rho = 0.26343` (`p = 2.8578e-09`), `MTHFD2` vs `GLS` `rho = 0.2305`, vs `TBP` control `0.01787`.
  - `Melanoma_SKCM`: `MTHFD2` vs `LDHA` `rho = -0.01185` (`p = 0.80356`), `MTHFD2` vs `GLS` `rho = 0.4133`, vs `TBP` control `0.17966`.
  - `Breast_METABRIC_nonTCGA`: `MTHFD2` vs `LDHA` `rho = 0.35401` (`p = 1.5503e-59`), `MTHFD2` vs `GLS` `rho = -0.15878`, vs `TBP` control `0.20351`.
- **Axis M3 — Epitranscriptomics `m6A` (`METTL3 / FTO / YTHDF1`) vs `LDHA / IFN / CD8A`:**
  - `Lung_LUAD`: `FTO` vs `LDHA` `rho = -0.12843`, `YTHDF1` vs `CD8A` `rho = -0.13637`, `METTL3` vs `IFIH1/ISG15` `rho = -0.11495`.
  - `Pancreas_PAAD`: `FTO` vs `LDHA` `rho = -0.15728`, `YTHDF1` vs `CD8A` `rho = -0.37227`, `METTL3` vs `IFIH1/ISG15` `rho = -0.17478`.
  - `Breast_BRCA`: `FTO` vs `LDHA` `rho = 0.00658`, `YTHDF1` vs `CD8A` `rho = -0.05853`, `METTL3` vs `IFIH1/ISG15` `rho = -0.12947`.
  - `Colorectal_COADREAD`: `FTO` vs `LDHA` `rho = -0.10301`, `YTHDF1` vs `CD8A` `rho = -0.27642`, `METTL3` vs `IFIH1/ISG15` `rho = -0.00932`.
  - `Prostate_PRAD`: `FTO` vs `LDHA` `rho = -0.03237`, `YTHDF1` vs `CD8A` `rho = -0.13625`, `METTL3` vs `IFIH1/ISG15` `rho = -0.02347`.
  - `Melanoma_SKCM`: `FTO` vs `LDHA` `rho = -0.06349`, `YTHDF1` vs `CD8A` `rho = -0.12251`, `METTL3` vs `IFIH1/ISG15` `rho = -0.01157`.
  - `Breast_METABRIC_nonTCGA`: `FTO` vs `LDHA` `rho = 0.05663`, `YTHDF1` vs `CD8A` `rho = -0.07067`, `METTL3` vs `IFIH1/ISG15` `rho = -0.17306`.
- **Axis M4 — Spliceosome Hotspot Mutations (`SF3B1 / U2AF1 / SRSF2`):**
  - `Lung_LUAD` (`n = 510`): `SF3B1 = 16`, `U2AF1 = 13`, `SRSF2 = 5` (any spliceosome rate `0.06667`), `IFIH1/ISG15` mut-vs-wt `AUROC = 0.56747`, `CD8A` `AUROC = 0.52719`, `TBP` control `AUROC = 0.42079`.
  - `Breast_BRCA` (`n = 1082`): `SF3B1 = 21`, `U2AF1 = 2`, `SRSF2 = 3` (any spliceosome rate `0.02403`), `IFIH1/ISG15` mut-vs-wt `AUROC = 0.55631`, `CD8A` `AUROC = 0.5094`, `TBP` control `AUROC = 0.42847`.
  - `Breast_METABRIC_nonTCGA` (`n = 1904`): `SF3B1 = 58`, `U2AF1 = 0`, `SRSF2 = 0` (any spliceosome rate `0.03046`), `IFIH1/ISG15` mut-vs-wt `AUROC = 0.51545`, `CD8A` `AUROC = 0.47432`, `TBP` control `AUROC = 0.59433`.
  - `Myeloid_TCGA_LAML` (`n = 173`): `SF3B1 = 5`, `U2AF1 = 7`, `SRSF2 = 3` (any spliceosome rate `0.08671`), `IFIH1/ISG15` mut-vs-wt `AUROC = 0.55907`, `CD8A` `AUROC = 0.57215`, `TBP` control `AUROC = 0.53671`.
- **Reproducibility:** Complete standalone Python script (`run_d52_lactate_exhaustion_splicing_m6a.py`, `sha256 = 28dde6f33e9181194ad066d25f0f7f2a21f4d41c43ef65484ca79045df639f92`) embedded verbatim in `ext_d52_real_cohorts_metabolic_splicing_m6a.json`.

## Opposite findings

- **Bulk `m6A` transcript abundance (`METTL3 / FTO / YTHDF1`) shows modest magnitudes and a sign flip for `FTO`:** While `YTHDF1` vs `CD8A` (`-0.372` in `PAAD`, `-0.276` in `COADREAD`, negative in `7/7` cohorts) and `METTL3` vs `IFIH1/ISG15` (negative in `7/7` cohorts, strongest `-0.175` in `PAAD` and `-0.173` in `METABRIC`) are directionally consistent across all `7` cohorts, effect sizes are tiny (`|rho| < 0.08`) in several organs and `FTO` vs `LDHA` flips sign between `PAAD` (`-0.157`) and `METABRIC` (`+0.057`), not tested, but consistent with the possibility that bulk mRNA abundance of `m6A` enzymes only weakly proxies epitranscriptomic modification stoichiometry.
- **Melanoma (`SKCM`) breaks the epithelial `MTHFD2-LDHA` coupling (`rho = -0.012`, `p = 0.804`):** Whereas `MTHFD2` tracks `LDHA` in `6/7` cohorts (`+0.206` to `+0.441`), `SKCM` switches completely to `MTHFD2-GLS` coupling (`rho = +0.413`), suggesting, untested, an organ-specific metabolic wiring boundary.
- **Spliceosome mutations (`SF3B1/U2AF1/SRSF2`) show weak or null bulk `IFIH1/ISG15` and `CD8A` separation:** Across `TCGA-BRCA`, `METABRIC`, `TCGA-LUAD`, and `TCGA-LAML`, `AUROC` values for bulk `IFIH1/ISG15` and `CD8A` between spliceosome-mutant and wild-type tumors sit near `0.50` (comparable to `TBP` controls), not testing whether exon-level junction quantification rather than gene-level bulk mRNA is required to detect splicing neoantigen dynamics.
- **Bulk lactate-export vs `Exhaustion` correlation reflects mixed myeloid/T-cell/tumor composition:** `HAVCR2` (`TIM3`) and `SLC16A3` (`MCT4`) are co-expressed by both myeloid cells and tumor cells in bulk RNA-seq; in `PAAD`, raw Lactate vs Exhaustion is negative (`-0.255`) while `(Exh - CD8A)` decoupling jumps to `+0.391`, whereas in `PRAD` raw Lactate vs Exhaustion is `+0.522` while `(Exh - CD8A)` is flat (`-0.016`), underscoring that single-cell spatial data remain necessary for cellular attribution.

## Exploratory

- All outputs in `results/ext_d52_*` are `not human-checked` pure descriptive retrieval outputs; none are verdicts or clinical statements.

## Corrections after review (2026-12-03)

Re-checked by an independent read-only reviewer and the main session; none of this is a verdict.
- Live recomputation matched the headline values checked: all seven cohort sizes and lactate-exhaustion rhos, PAAD and PRAD decoupling, lactate-TBP, MTHFD2-LDHA for all cohorts, FTO-LDHA, YTHDF1-CD8A, and the LUAD and METABRIC spliceosome AUROCs. Not rechecked: BRCA and LAML splicing, METTL3/YTHDF1 vs IFN, p-values. The embedded script's sha256 recomputes.
- The 4-gene exhaustion composite largely tracks CD8 infiltration (Spearman with CD8A: LUAD 0.81, PAAD 0.83, BRCA 0.85, COADREAD 0.65, PRAD 0.78, SKCM 0.96, METABRIC 0.71). LDHA and SLC16A3 are hypoxia/proliferation genes, and HAVCR2/SLC16A3 are also myeloid. '(Exh - CD8A)' is arithmetically coupled to CD8A: in PAAD lactate vs CD8A is -0.383, so the +0.391 decoupling comes mostly from the subtraction.
- TBP is not a null: PAAD lactate-TBP -0.342, TBP-LDHA -0.352; MTHFD2-TBP 0.30 (LUAD), 0.19 (BRCA), 0.20 (METABRIC). This weakens every PAAD reading. Nothing is adjusted for purity or composition.
- About 100 uncorrected tests. TCGA-BRCA and METABRIC are two of the seven cohorts, so '7/7' counts are not seven independent organs. Spliceosome calls are any non-silent call with n_mut 2 to 21 per gene: underpowered.
- The statements about m6A enzyme mRNA as a proxy, an organ-specific wiring boundary and exon-level quantification are interpretations the script does not test; they are reworded as untested. The D50 file was not on main at review time.
