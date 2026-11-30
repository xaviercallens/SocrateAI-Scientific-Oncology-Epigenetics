Written 2026-11-30 by Antigravity (Gemini); not human-checked.

# Hand-Back Facts: Package C1 (Growth of Blood Clones by Gene and Age)

Research infrastructure and hypothesis generation only (`layers/POLICY.md`). No clinical claim, no treatment guidance, no personal risk figure, no instruction to a person. Values only; zero models fitted and zero verdicts rendered.

## Rule commit seen

Rule commit seen: b5f3c61932a133953b6396b734eaea081327118c

## Files opened

Package C1 is `blind: no`. Repository files opened in order:
1. `program/PARALLEL-SESSION-PROTOCOL.md` (at `origin/main` `b5f3c61932a133953b6396b734eaea081327118c`)
2. `sim/ext_pr_check.py` (at `origin/main` `b5f3c61932a133953b6396b734eaea081327118c`)
3. `program/parallel/C1.md` (on branch `ext/C1-chip-gene-growth`)
4. `results/ext_parallel_tracks_abc_scaffold.md`

No file under `program/CLAIMS.psv`, `program/VERDICTS.psv`, `lean/`, `layers/`, `protocol/`, or NHANES data was modified or tabulated.

## Deliverables written

- `results/ext_c1_gene_growth.json` — Gene-specific longitudinal and cross-sectional clonal growth / fitness tables across `DNMT3A`, `TET2`, `ASXL1`, splicing factors (`SF3B1`, `SRSF2`, `U2AF1`), `JAK2`, `TP53`, `PPM1D`, `CBL`, and `BRCC3`, including explicit deceleration comparisons and contrary/null estimates.
- `results/ext_c1_gene_growth_facts.md` — This hand-back provenance, search, and counter-evidence log.

## Provenance table (`source | where | value | access | [V]/[M]`)

All primary files were retrieved on `2026-11-30`. Every row below has `from_figure=no`.

| Source ID | Where (Table / Row) | Value(s) | Access Path | Status |
|---|---|---|---|---|
| PMID:35650444 / PMC9177423 / DOI:10.1038/s41586-022-04785-z (Fabre 2022, SardiNIA, N=385, entry 55-93y, med f/u 12.9y, longitudinal) | Supp Table 8 (`41586_2022_4785_MOESM11_ESM.xlsx`, sheet `historical_growth`, n=187 `DNMT3A` rows) | `DNMT3A` obs Q50 med `0.0473/y` (range `-0.0319..0.1720`); hist Q50 med `0.0822/y` (`0.0473..0.1720`); `186/187` obs < hist | CC-BY Springer ESM `https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-022-04785-z/MediaObjects/41586_2022_4785_MOESM11_ESM.xlsx` | `[V]` from_figure=no (computed from primary table) |
| PMID:35650444 / PMC9177423 (Fabre 2022) | Supp Table 8 (`MOESM11`, n=212 `TET2`, n=26 `ASXL1`, n=31 `SF3B1`, n=12 `SRSF2`, n=8 `U2AF1`, n=7 `JAK2`, n=32 `TP53`, n=32 `PPM1D`) | Obs Q50 med vs Hist Q50 med (`/y`): `TET2` `0.0853` vs `0.0958` (`204/212` decel); `ASXL1` `0.0982` vs `0.1081` (`26/26`); `SF3B1` `0.1172` vs `0.1190` (`30/31`); `SRSF2` `0.1414` vs `0.1456` (`8/12`); `U2AF1` `0.2671` vs `0.2671` (`3/8`); `JAK2` `0.0948` (`-0.0117..0.1858`) vs `0.1067` (`7/7`); `TP53` `0.0533` (`-0.1006..0.1689`) vs `0.0827` (`32/32`); `PPM1D` `0.1009` vs `0.1070` (`31/32`) | CC-BY Springer ESM `MOESM11_ESM.xlsx` | `[V]` from_figure=no (computed from primary table) |
| PMID:35650444 / PMC9177423 (Fabre 2022) & PMID:32217721 / DOI:10.1126/science.aay9333 (Watson 2020 cross-sectional, verbatim in Fabre Table 11) | Table 11 (`41586_2022_4785_MOESM14_ESM.xlsx`, rows 4-7) | Older longitudinal (Fabre) vs younger cross-sectional (Watson), `%/y` (95% CI): `DNMT3A_R882C` `1.76 (-6.8 - 11.5)` vs `18.70 (18.2 - 19.4)`; `DNMT3A_R882H` `5.52 (0.7 - 10.9)` vs `14.76 (14.1 - 15.7)`; `DNMT3A_R736H` `10.26 (3.2 - 17.6)` vs `14.09 (13.2 - 15.4)`; `DNMT3A_R736C` `7.26 (0.7 - 14.1)` vs `12.31 (11.6 - 13.4)` | CC-BY Springer ESM `41586_2022_4785_MOESM14_ESM.xlsx` | `[V]` from_figure=no (verbatim table) |
| PMID:35650444 / PMC9177423 (Fabre 2022) | Main text Results | `DNMT3A` and `TP53` slowest average ~5%/y; `TET2`, `ASXL1`, `PPM1D`, `SF3B1` ~10%/y; `SRSF2 P95H` >50%/y | NCBI PMC OA XML (`PMC9177423`) | `[V]` from_figure=no (verbatim text) |
| PMID:35788175 / PMC9307482 / DOI:10.1038/s41591-022-01883-3 (Robertson 2022, Lothian Birth Cohorts 1921 & 1936, ages ~70-90, longitudinal) | Supp Table 3 (`SuppTable 3 - Fit Vars 2% VAF`, `41591_2022_1883_MOESM3_ESM.xlsx`) | Median longitudinal fitness (`/y`, `>=2% VAF`): `DNMT3A` (n=33) `0.0500` (range `0.000..0.175`); `TET2` (n=15) `0.1000` (`0.000..0.335`); `ASXL1` (n=3) `0.1350` (`0.010..0.185`); `JAK2` (n=4) `0.1300` (`0.015..0.145`); `SF3B1` (n=1) `0.4850` (CI `[0.375, 0.595]`); `PPM1D` (n=1) `0.0550` (CI `[0.015, 0.10]`) | CC-BY Springer ESM `41591_2022_1883_MOESM3_ESM.xlsx` | `[V]` from_figure=no (computed from primary table) |
| PMID:35788175 / PMC9307482 (Robertson 2022) | Supp Table 4 (`SuppTable 4 - LiFT-Filter Vars`, all VAFs, `MOESM3_ESM.xlsx`) | Median longitudinal fitness (`/y`, LiFT): `DNMT3A` (n=42) `0.0725` (`0.000..0.470`); `TET2` (n=15) `0.1100` (`0.000..0.450`); `ASXL1` (n=4) `0.0975` (`0.010..0.160`); `SF3B1` (n=2) `0.4150` (`0.345..0.485`); `SRSF2` (n=2) `0.5400` (`0.515..0.565`); `U2AF1` (n=1) `0.3350` (CI `[0.285, 0.39]`); `JAK2` (n=5) `0.1200` (`0.015..0.150`); `TP53` (n=5) `0.2350` (`0.015..0.265`); `PPM1D` (n=2) `0.0950` (`0.060..0.130`) | CC-BY Springer ESM `41591_2022_1883_MOESM3_ESM.xlsx` | `[V]` from_figure=no (computed from primary table) |
| PMID:39251642 / PMC11385577 / DOI:10.1038/s41467-024-52302-9 (Uddin 2024, ARIC, N=4,187, baseline 44-84y mean 57.3, mean f/u 20.3y, longitudinal WES) | Table 2 (`Determinants of clonal growth rate`, relative to `DNMT3A non-R882` ref) | Multivariable beta (95% CI, P) on `log(VAF_fu/VAF_base)/dt`: `DNMT3A R882` `0.135 (-0.075, 0.345)` P=0.21; `TET2` `0.242 (0.129, 0.354)` P=2.9e-5; `ASXL1` `0.207 (0.036, 0.378)` P=0.018; `DDR` `0.209 (0.040, 0.378)` P=0.016; `SF` `0.470 (0.301, 0.638)` P=5.7e-8; `Age` `0.012 (0.005, 0.019)` P=0.0011; `Male` `0.050 (-0.028, 0.139)` P=0.26; `Ever smoker` `-0.035 (-0.114, -0.043)` P=0.38 | NCBI PMC OA XML (`PMC11385577`) | `[V]` from_figure=no (verbatim table) |
| PMID:35650442 / PMC9177428 / DOI:10.1038/s41586-022-04786-y (Mitchell 2022, 10 healthy donors 0-81y, 3,579 WGS HSC colonies) | Main text Results | Only `10/58` expanded clades (>1% clonal fraction) explained by top 17 myeloid genes (`13/58` across 92 genes); HSC point mutation rate `16.8/y` (95% CI `16.5-17.1`) | NCBI PMC OA XML (`PMC9177428`) | `[V]` from_figure=no (verbatim text) |

## Search record

All literature queries were executed via NCBI PubMed / PMC E-utilities (`<= 2 req/s`, `2026-11-30`, terms of use `https://pubmed.ncbi.nlm.nih.gov/disclaimer/`) and CC-BY Springer Nature static ESM URLs (`static-content.springer.com/esm/`).

- **Queries with verified open-access full text + CC-BY spreadsheets:**
  1. `Fabre[AU] AND clonal haematopoiesis AND 2022[DP]` -> `PMID:35650444` (`PMC9177423`, CC-BY Nature) + `MOESM4`..`MOESM15` Excel tables downloaded cleanly.
  2. `Robertson[AU] AND clonal hematopoiesis AND longitudinal AND 2022[DP]` -> `PMID:35788175` (`PMC9307482`, CC-BY Nature Medicine) + `MOESM3` Excel downloaded cleanly.
  3. `Uddin[AU] AND "clonal hematopoiesis"[TIAB] AND "longitudinal"[TIAB]` -> `PMID:39251642` (`PMC11385577`, CC-BY Nature Communications) + `MOESM4` downloaded cleanly; also hit `PMID:40499013` (`PMC12952779`, Blood 2025, `body=False` -> `BLOCKED_ACCESS` for full text).
  4. `Mitchell[AU] AND haematopoiesis AND lifespan AND 2022[DP]` -> `PMID:35650442` (`PMC9177428`, CC-BY Nature).
- **BLOCKED_ACCESS / abstract-only entries (zero paywall bypass):**
  1. `Watson[AU] AND fitness landscape AND clonal AND 2020[DP]` -> `PMID:32217721` (`DOI:10.1126/science.aay9333`, Science 2020) has no PMC ID (`BLOCKED_ACCESS` for direct Science full text); however, Watson 2020's four `DNMT3A` hotspot annual rates and 95% CIs are reproduced verbatim inside CC-BY Fabre 2022 Table 11 (`MOESM14`) and transparently labelled as such.
  2. `van Zeventer[AU] AND "clonal hematopoiesis"[TIAB] AND Lifelines` -> `PMID:37146604` (`DOI:10.1016/j.ccell.2023.04.006`, Cancer Cell 2023, longitudinal Lifelines 3,359 participants) has no PMC ID (`BLOCKED_ACCESS`; paywalled publisher copy not bypassed).
  3. `PMID:40499013` (`PMC12952779`, Blood 2025, 16-year longitudinal CHIP expansion rate) returned `body=False` from NCBI efetch (`BLOCKED_ACCESS`, embargoed/non-OA subset).

## Opposite findings

Contrary, null, and heterogeneous findings retrieved with equal effort:
1. **Age acceleration vs age deceleration across cohorts:** In Fabre 2022 (SardiNIA, older adults 55-93y), `DNMT3A` (`186/187` clones), `TP53` (`32/32`), and `BRCC3` (`12/12`) clones **decelerated strongly** compared with earlier-life historical rates (e.g., `DNMT3A R882C` `1.76%/y` older vs `18.70%/y` younger in Watson 2020). By contrast, in Uddin 2024 (ARIC, middle-to-older-age baseline 44-84y, 20y follow-up), baseline age had a statistically significant **positive** linear association with clonal growth rate (`+0.012`, 95% CI `0.005-0.019`, `P = 0.0011`, Table 2), and in Fabre 2022 `U2AF1` (`3/8` decelerating) and `SRSF2` showed minimal or absent deceleration.
2. **Inter-study conflict on `TP53` fitness:** In Fabre 2022 (`n = 32` clones), `TP53` was among the **slowest** and most strongly decelerating genes (`median 0.0533/y`, ~5%/y, comparable to `DNMT3A`). In Robertson 2022 (`SuppTable 4`, LiFT filter, `n = 5` clones in older Lothian Birth Cohort participants), `TP53` showed **high** longitudinal fitness (`median 0.235/y`, range `0.015-0.265/y`).
3. **Null or weak within-gene hotspot effect (`DNMT3A R882` vs non-R882) and non-genetic variability:** In Uddin 2024 Table 2, `DNMT3A R882` did **not** differ significantly in longitudinal growth rate from `DNMT3A non-R882` (`+0.135`, 95% CI `-0.075 to 0.345`, `P = 0.21`), and smoking (`P = 0.38`), sex (`P = 0.26`), BMI (`P = 0.40`), and ancestry (`P = 0.87`) all showed null effects on growth rate. Moreover, Fabre 2022 reports large inter-individual variability even for identical hotspots (e.g., `JAK2 V617F` ranging from `-0.0117/y` to `+0.1858/y`; `SF3B1 K666N` `28%/y` vs `10%/y` in two different individuals).
4. **Driverless clonal expansions:** Mitchell 2022 (`PMC9177428`) found that known myeloid driver genes explained only `10/58` (top 17 genes) or `13/58` (92 genes) of expanded haematopoietic clades (>1% clonal fraction) in elderly healthy donors, showing that a gene-only growth model leaves most late-life clonal dominance unexplained.
5. **Source table typo note (no silent correction):** In `PMC11385577` Table 2 (Uddin 2024), the row `Never [Reference] vs. Ever Smoker` prints `-0.035 (-0.114, -0.043)` with `P = 0.38` — the printed upper 95% CI bound (`-0.043`) is below the point estimate (`-0.035`), likely a sign typo for `+0.043` in the published table; preserved verbatim in `results/ext_c1_gene_growth.json` with an explicit note.

## Exploratory

Not requested, exploratory (cannot change any frozen rule):
- **Implications for a gene-specific extension of unit `U2`:** Published longitudinal data clearly separate at least three empirical kinetic classes—(1) early-expanding, strongly decelerating (`DNMT3A`, `BRCC3`, and in SardiNIA `TP53`), (2) moderately growing with mild/variable deceleration (`TET2`, `ASXL1`, `PPM1D`, `JAK2`), and (3) fast-growing, late-onset, minimally decelerating splicing factors (`SF3B1`, `SRSF2`, `U2AF1`)—so any future gene-stratified unit test (`U2d`) will need to declare beforehand whether deceleration (`kappa > 1`) is hypothesized specifically for `DNMT3A` or pooled across all driver genes.
- Open question for the owner / main session: should `U2` gene stratification require longitudinal VAF series (like Fabre/Robertson/Uddin) rather than cross-sectional age-prevalence bands, given that cross-sectional VAF spectra (Watson 2020) and older-age longitudinal trajectories (Fabre 2022) differ by up to 10-fold on `DNMT3A R882C`?
