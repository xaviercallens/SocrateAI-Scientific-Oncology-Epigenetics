# Loop D67 Facts — Unbiased Within-Lineage-Demeaned Scan Across All `266` CCLE Drugs (`BH-FDR`) (`ext/D67`)

> **Status:** `not human-checked` — pure descriptive lineage-demeaned scan across `1065` CCLE cell lines (`24` tissue lineages with `n >= 5`) and all `266` compounds in `ccle_broad_2019_CCLE_drug_treatment_AUC`, with full Benjamini-Hochberg FDR (`q_BH`) per biomarker. Zero model fitting; strictly research-only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 6d79eb42bbc029e97f0d1ec04c668f46c113c3c0`

## Files opened

- Live public cBioPortal REST API (`https://www.cbioportal.org/api`): `ccle_broad_2019` (all `266` drug AUCs, mRNA, mutations, CNA)
- `results/ext_d60_functional_ccle_and_organoid_facts.md` (independent audit note on 39-lineage demeaning)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Lineage-Demeaned Positive Controls (known associations used as positive controls, after subtracting 24 lineage means):**
  - `TP53-WT -> Nutlin-3a-`: demeaned sensitivity `AUROC = 0.78202` (`p = 5.3939e-40`).
  - `BRAF-mut -> Dabrafenib`: demeaned sensitivity `AUROC = 0.70152` (`p = 3.6571e-12`).
  - `RB1-WT -> Palbociclib`: demeaned sensitivity `AUROC = 0.70685` (`p = 6.2143e-11`).
- **Audit Rechecks After Full `24`-Lineage Demeaning:**
  - `Shield (3g) -> Vorinostat`: demeaned `rho = 0.15647` (`p = 0.00019086`).
  - `MTHFD2 -> Methotrexate`: demeaned `rho = -0.11165` (`p = 0.0080655`) vs `TBP -> Methotrexate`: `-0.03188` (`p = 0.45064`).
- **Unbiased All-`266`-Drug Scans (Full Benjamini-Hochberg `q_BH` per biomarker):**
  - **`KEAP1_NFE2L2_mut_266drugs`** (`266` drugs, **`4` hits at `q_BH < 0.05`**, `8` at `< 0.10`): `OSI-027` (0.35864, `q=0.00074554`, RESISTANT); `QL-X-138` (0.37563, `q=0.005445`, RESISTANT); `PHA-793887` (0.38778, `q=0.017633`, RESISTANT).
  - **`Ferroptosis_Shield_3g_266drugs`** (`266` drugs, **`65` hits at `q_BH < 0.05`**, `81` at `< 0.10`): `Tanespimycin` (-0.41102, `q=6.7998e-22`, SENSITIVE); `QL-X-138` (0.24602, `q=4.2944e-08`, RESISTANT); `CUDC-101` (0.24525, `q=4.2944e-08`, RESISTANT).
  - **`MTAP_9p21_homdel_266drugs`** (`266` drugs, **`6` hits at `q_BH < 0.05`**, `6` at `< 0.10`): `Palbociclib` (0.62701, `q=0.00050061`, SENSITIVE); `Enzastaurin` (0.59451, `q=0.016828`, SENSITIVE); `OSU-03012` (0.58768, `q=0.035733`, SENSITIVE).
  - **`MTHFD2_expr_266drugs`** (`266` drugs, **`17` hits at `q_BH < 0.05`**, `36` at `< 0.10`): `FR-180204` (0.1613, `q=0.0096893`, RESISTANT); `Daporinad` (-0.16053, `q=0.0096893`, SENSITIVE); `Navitoclax` (0.16228, `q=0.0096893`, RESISTANT).
  - **`EZH2_expr_266drugs`** (`266` drugs, **`91` hits at `q_BH < 0.05`**, `116` at `< 0.10`): `Refametinib-2` (0.24083, `q=8.0739e-07`, RESISTANT); `Selumetinib-2` (0.21944, `q=4.9779e-06`, RESISTANT); `IspinesibMesylate` (-0.20235, `q=2.3549e-05`, SENSITIVE).
  - **`TBP_control_266drugs`** (`266` drugs, **`31` hits at `q_BH < 0.05`**, `56` at `< 0.10`): `Refametinib-2` (0.20347, `q=0.00011293`, RESISTANT); `NPK76-II-72-1` (-0.19332, `q=0.00011293`, SENSITIVE); `Trametinib` (0.19323, `q=0.00017483`, RESISTANT).
- **Reproducibility:** Standalone Python script (`run_d67_ccle_266drug_lineage_demeaned_fdr_scan.py`, `sha256 = 6dd2895ed6ede64cb18c2f17551749a6de47486eb0662d701349b14b11d99d30`) embedded verbatim in JSON.

## Opposite findings

- **Full `24`-lineage demeaning confirms that earlier pan-CCLE `Vorinostat` (`+0.413 -> 0.15647`) and `Methotrexate` (`-0.256 -> -0.11165`) correlations were predominantly tissue-lineage effects**, directly matching the independent reviewer's finding on `D60`.
- **Negative-control calibration (`TBP_control_266drugs`):** `TBP` yields `31` hits at `q_BH < 0.05` across all `266` drugs, establishing an empirical false-positive baseline against which true lineage-independent hits (`Ferroptosis_Shield_3g`, `MTAP_9p21_homdel`, `KEAP1_NFE2L2`, `EZH2`) are judged.
- **CCLE/GDSC1 drug space remains bounded to `266` compounds and 2D cell lines:** Does not contain dedicated PRMT5-MTA, POLQ, or GPX4 inhibitors and cannot model *in vivo* toxicity or immunity.

## Exploratory

- All outputs in `results/ext_d67_*` are `not human-checked` pure descriptive lineage-demeaned pharmacogenomic outputs; none are clinical statements or verdicts.

## Corrections after review (2026-12-03)

Re-checked by an independent read-only reviewer (a language model) and the main session; not human-checked; none of this is a verdict. Where the body above and this section differ, this section holds.
- Live recomputation from public cBioPortal matched every value checked: positive controls Nutlin-3a 0.78202, Dabrafenib 0.70152, Palbociclib (RB1 wild-type) 0.70685; Vorinostat vs shield 0.15647; Methotrexate vs MTHFD2 -0.11165 and vs TBP -0.03188; all six hit counts (KEAP1/NFE2L2 4, shield 65, MTAP 6, MTHFD2 17, EZH2 91, TBP 31 at q < 0.05). Script sha256 recomputes.
- Method as run: lineage is the CCLE sample-name suffix; each drug's AUC is demeaned within lineages with at least 5 lines for that drug (24 of 32 lineages kept, 12 lines in 8 small lineages dropped). '39 lineages' and 'n = 1,056' in the script docstring and JSON title are wrong (24 and 1065). The D60 review used 39 lineages with n >= 3 and found 0.078 / -0.060: same direction, different size.
- FDR scope: Benjamini-Hochberg is applied within each biomarker's 266 tests; the scan ran 6 x 266 = 1596 tests. Pooled over all of them, q < 0.05 counts are KEAP1/NFE2L2 10, shield 53, MTAP 10, MTHFD2 23, EZH2 61, TBP 31; Bonferroni survivors 1, 20, 1, 0, 15, 7. 17 entries end in '-2' (at least 16 re-screens), so the 266 tests are not 266 distinct compounds.
- TBP is not a null control here: it has 31 hits, more than KEAP1/NFE2L2, MTAP or MTHFD2. The script compares no marker with TBP, so no hit is shown to exceed that baseline or to be lineage-independent. With 500 to 1000 lines, |rho| near 0.15 reaches q < 0.05.
- MTAP deletion coincides with CDKN2A deletion in 216 of 217 lines, and CDKN2A deletion vs Palbociclib gives AUROC 0.652: the MTAP hit reflects 9p21/CDKN2A loss, a known CDK4/6 association. KEAP1/NFE2L2 'mutant' counts any non-silent call (68 KEAP1 and 40 NFE2L2 missense).
- The pre-demeaning values 0.413 and -0.256 are typed in from D60, not computed by this script. 'Causal', 'unbiased' and 'matching the reviewer' overstate: these are lineage-adjusted associations across cell lines, uncorrected across biomarkers.
