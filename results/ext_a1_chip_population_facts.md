Written 2026-11-30 by Antigravity (Gemini); not human-checked.

# Hand-Back Facts: Package A1 (Clonal Haematopoiesis Prevalence in Population Cohorts Outside UK Biobank)

Research infrastructure and hypothesis generation only (`layers/POLICY.md`). No clinical claim, no treatment guidance, no personal risk figure, no instruction to a person. Blind retrieval only: zero model fits and zero verdicts rendered.

## Rule commit seen

Rule commit seen: b5f3c61932a133953b6396b734eaea081327118c

## Files opened

Package A1 is `blind: yes`. Repository files opened in order (strictly zero plan files, zero reading scripts, zero run logs, zero ledgers):
1. `program/PARALLEL-SESSION-PROTOCOL.md` (at `origin/main` `b5f3c61932a133953b6396b734eaea081327118c`)
2. `sim/ext_pr_check.py` (at `origin/main` `b5f3c61932a133953b6396b734eaea081327118c`)
3. `program/parallel/A1.md` (on branch `ext/A1-chip-population-cohorts`)
4. `results/ext_parallel_tracks_abc_scaffold.md`

No plan file, no reading script, no run log, no claim or verdict ledger, and no NHANES file was opened or touched.

## Deliverables written

- `results/ext_a1_chip_population.json` — Verbatim aggregate clonal haematopoiesis prevalence records across 7 non-UKB general-population cohorts (`Jaiswal 2014`, `Genovese 2014`, `Tohoku TMM 2026`, `TOPMed Bick 2020`, `Iceland deCODE 2023` + `Zink 2017` abstract, `All of Us 2025`, `ARIC Uddin 2024`), with one non-UKB stroke-patient 6-band table (`CNSR-III 2023`) strictly segregated under `patient_cohorts_kept_apart`.
- `results/ext_a1_chip_population_facts.md` — This hand-back provenance, search, and counter-evidence log.

## Provenance table (`source | where | value | access | [V]/[M]`)

All primary files were retrieved on `2026-11-30`. Every value has `from_figure=no`.

| Source ID | Where (Table / Locator) | Value(s) | Access Path | Status |
|---|---|---|---|---|
| PMID:25426837 / PMC4306669 / DOI:10.1056/NEJMoa1408617 (Jaiswal 2014, N=17,182, WES 84x, SNV LOD 3.5%, 160 genes) | Abstract & Results text | `746/17,182` (`4.34%`) overall; `60-69y`: `5.6% (5.0-6.3)`; `70-79y`: `9.5%` (`219/2,300`, `8.4-10.8`); `80-89y`: `11.7%` (`37/317`, `8.6-15.7`); `90-108y`: `18.4%` (`19/103`, `12.1-27.0`); `<40y`: very rare | NCBI PMC OA XML (`PMC4306669`) | `[V]` from_figure=no |
| PMID:25426838 / PMC4290021 / DOI:10.1056/NEJMoa1409405 (Genovese 2014, N=12,380 Sweden, WES) | Abstract & Results text (citing Fig. 2D) | Candidate-driver CH (`308/12,380 = 2.49%`): `<50y`: `0.7%`, `>65y`: `5.7%`. All detectable CH (with/without driver): `<50y`: `1%`, `>65y`: `10%` | NCBI PMC OA XML (`PMC4290021`) | `[V]` from_figure=no |
| PMID:42053152 / PMC13327082 / DOI:10.1111/cas.70406 (Tohoku TMM 2026, N=49,982 Japan, WGS, VAF>=2%, 91 genes) | Table 1 & Results text | `1,234/49,982` (`2.47%`, printed `2.5%` crude; `3.2%` age-standardized to Oct 2024 Japan pop); `>=70y`: `>5%`; GLM `~3.4%/y`; median age `43 [32-64]`, `29%` male | NCBI PMC OA XML (`PMC13327082`) | `[V]` from_figure=no |
| PMID:33057201 / PMC7944936 / DOI:10.1038/s41586-020-2819-2 (TOPMed Bick 2020, N=97,691, WGS >35x, 74 genes) | Results text | `4,229/97,691` (`4.33%`, `4,938` mutations, median VAF `16%`); age `p<1e-300`; smoking `OR 1.18 (p=5e-5)`; East Asian `OR 0.56 (p=0.001)`; Hispanic `OR 0.50 (p=0.008)`; CRP null (`AUC 0.55`) | NCBI PMC OA XML (`PMC7944936`) | `[V]` from_figure=no |
| PMID:37932435 / PMC10703693 / DOI:10.1038/s41588-023-01555-z (Iceland deCODE 2023, N=45,510 ISL, WGS 38x) | Results text + `Iceland2023_MOESM3.xlsx` Sheets S1, S8 + Table 2 | ISL barcode-CH `5,075/45,510` (`11.15%`; `3,606` assessed for CPLD-CH, `1,179` CPLD-CH, `807` both); approaching `50%` by age 80; Sheet S1 logistic age `beta = +0.109783 +/- 0.001676/y (p<2e-16)`; CVD HR `1.01 (p=0.88-0.92)` | NCBI PMC OA XML (`PMC10703693`) + CC-BY Springer ESM | `[V]` from_figure=no |
| PMID:28483762 / PMC5553576 / DOI:10.1182/blood-2017-02-769869 (Zink 2017 Iceland) | Abstract only (`body=False`) | `1,403/11,262` (`12.46%`) barcode-CH cases in Icelanders (most without known candidate driver) | NCBI PMC XML Abstract (`PMC5553576`) | `[V]` from_figure=no |
| PMID:41137150 / PMC12551241 / DOI:10.1186/s13045-025-01740-z (All of Us 2025, N=245,388, WGS, 55 genes) | Results text + `AllOfUs2025_MOESM3.xlsx` Sheet S1 | `9,476/245,388` (`3.86%`, `10,446` mutations); CHIP median age `67 [58,74]` vs Non-CHIP `53 [37,65]`; White `6,024/129,525` (`4.65%`), Black `1,694/50,969` (`3.32%`), Other `1,758/64,894` (`2.71%`) | NCBI PMC OA XML (`PMC12551241`) + CC-BY Springer ESM | `[V]` from_figure=no |
| PMID:39251642 / PMC11385577 / DOI:10.1038/s41467-024-52302-9 (ARIC Uddin 2024, N=4,187, WES, VAF>=2%) | Table 1 & Discussion text | Baseline (age 44-84, mean `57.3`): `457/4,187` (`10.91%`, printed `11%`); follow-up (~20.3y later): `25%` | NCBI PMC OA XML (`PMC11385577`) | `[V]` from_figure=no |
| PMID:36137598 / PMC10176982 / DOI:10.1136/svn-2022-001756 (CNSR-III Qiu 2023, **PATIENT COHORT KEPT APART**, N=6,016 AIS, WGS, VAF>=2%) | Table 1 | `<40`: `1/171 (0.58%)`; `40-49`: `13/700 (1.86%)`; `50-59`: `35/1,613 (2.17%)`; `60-69`: `71/2,017 (3.52%)`; `70-79`: `64/1,186 (5.40%)`; `>=80`: `36/329 (10.94%)` | NCBI PMC OA XML (`PMC10176982`) | `[V]` from_figure=no |

## Search record

All queries were run via NCBI PubMed & PMC E-utilities (`<= 2 req/s`, `2026-11-30`, terms of use `https://pubmed.ncbi.nlm.nih.gov/disclaimer/`) and CC-BY Springer Nature ESM URLs (`static-content.springer.com/esm/`).

- **Queries with verified OA full texts / CC-BY spreadsheets:**
  1. `Jaiswal[AU] AND "Age-related clonal hematopoiesis"[TI] AND 2014[DP]` -> `PMID:25426837` (`PMC4306669`, `body=True`)
  2. `Genovese[AU] AND clonal hematopoiesis AND 2014[DP]` -> `PMID:25426838` (`PMC4290021`, `body=True`)
  3. `33057201[PMID]` (Bick 2020 TOPMed) -> `PMC7944936` (`body=True`, 0 spreadsheet ESMs embedded)
  4. Tohoku TMM 2026 (`PMC13327082`, `PMID:42053152`, `body=True`), Iceland deCODE 2023 (`PMC10703693`, `PMID:37932435`, `body=True` + `MOESM3.xlsx`), All of Us 2025 (`PMC12551241`, `PMID:41137150`, `body=True` + `MOESM3.xlsx`), ARIC Uddin 2024 (`PMC11385577`, `PMID:39251642`, `body=True`)
  5. `("clonal hematopoiesis"[Title] OR "clonal haematopoiesis"[Title]) AND ("50-59" OR "50–59") AND ("60-69" OR "60–69") AND ("40-49" OR "40–49") AND open access[filter]` -> 6 hits, including `PMC10176982` (CNSR-III stroke patients, kept apart) and `PMC11973521` (CNSR-III subset, overlap disclosed).
- **Zero-hit / `BLOCKED_ACCESS` entries (zero paywall/login/anti-bot bypass):**
  1. `"China-PAR" AND (clonal OR CHIP OR hematopoiesis)` -> `0 hits` in PubMed.
  2. `Zink[AU] AND "Clonal hematopoiesis"[TI] AND 2017[DP]` -> `PMID:28483762` (`PMC5553576`) returned `body=False` (`BLOCKED_ACCESS` for Blood full text/supplement; abstract totals transcribed).
  3. `Geisinger[All] AND "clonal hematopoiesis"[TIAB]` -> `PMID:41165061` (AJH 2025, no PMC ID -> `BLOCKED_ACCESS`); `Kessler[AU] AND clonal haematopoiesis AND 2022[DP]` (`PMID:36450978`, `PMC9713173`, UKB + Geisinger) returned `body=False` (`BLOCKED_ACCESS`).
  4. `BioVU[All] AND "clonal hematopoiesis"[TIAB]` -> returned disease-specific patient studies (`PMC12721883` aortic stenosis, `PMC12416945` CKD), no general-population age-band table.
  5. `("Estonian Biobank" OR "FinnGen" OR "BioBank Japan") AND clonal hematopoiesis AND open access[filter]` -> no open-access general-population age-band CHIP prevalence table found.
  6. **TOPMed Bick 2020**, **All of Us 2025**, **Iceland 2023**, **Tohoku TMM 2026**, and **Jaiswal 2014 (<60 bands)**: per-decade numeric tables either reside only in plotted figures (`Fig. 1` / `Extended Data Fig. 1` / `Supp Fig. S1`) or paywalled/unattached supplements -> reported honestly as `BLOCKED_ACCESS` / absent from OA XML rather than eyeballed from figures or reconstructed from memory.

## Opposite findings

Contrary, null, and complicating findings retrieved with equal effort:
1. **Substantial ancestry and assay-depth heterogeneity across non-UKB cohorts:** In TOPMed (`PMC7944936`), East Asian (`OR = 0.56, p = 0.001`) and Hispanic (`OR = 0.50, p = 0.008`) ancestry had roughly half the CHIP odds of European ancestry after age/sex/smoking adjustment; correspondingly, Tohoku TMM Japan (`PMC13327082`) observed `2.5%` crude (`3.2%` age-standardized, `>5%` at `>=70y`) versus `10.9%` at mean age `57.3y` in ARIC WES (`PMC11385577`) and `11.15%` driver-agnostic barcode-CH in Iceland WGS (`PMC10703693`, approaching `50%` by age 80). Thus, cross-cohort prevalence magnitudes depend heavily on sequencing depth, gene-panel size (55 vs 74 vs 91 vs 160 genes vs driver-agnostic barcodes), and ancestry.
2. **Majority of clonal expansions lack known driver mutations in Iceland:** Both Zink 2017 (`PMID:28483762`) and Iceland deCODE 2023 (`PMC10703693`, Sheet S8: `3,606` barcode-CH vs `1,179` CPLD-CH, `807` overlap) show that driver-based CHIP panels capture only a subset of detectable clonal haematopoiesis.
3. **Null cardiovascular and CRP associations in large population cohorts:** Contrary to earlier cardiovascular-risk claims, Iceland deCODE 2023 (`PMC10703693` Table 2 & Sheet S5) found **no association** between CH and incident cardiovascular disease after smoking adjustment (`HR = 1.01, p = 0.88-0.92` across barcode-CH, CPLD-CH, and CHIP), and TOPMed (`PMC7944936`) found **no association** between CHIP and quantitative CRP (`AUC = 0.55`).
4. **Patient cohort caveat:** In the non-UKB Chinese stroke-patient cohort (`PMC10176982`, kept apart), prevalence rises from `0.58%` (`<40`) to `1.86%` (`40-49`), `2.17%` (`50-59`), `3.52%` (`60-69`), `5.40%` (`70-79`), and `10.94%` (`>=80`) — illustrating why patient selection and East Asian baseline levels must never be mixed into a general-population replication table.

## Exploratory

Not requested, exploratory (cannot change any frozen rule):
- **Honest gap for a new non-UKB general-population replication read:** While seven major non-UKB general-population cohorts are documented here with exact provenance, **none** of the open-access PMC XMLs/CC-BY Excel tables retrieved in this run contains a ready-made 5+ decade numeric table (`n` and `n_with_clone` per decade on both sides of age 60) matching the granularity of UK Biobank. Achieving an exact non-UKB population multi-decade table will likely require either (a) authorized enclave aggregate export (e.g., All of Us Researcher Workbench or TOPMed dbGaP, following Protocol Rule 6) or (b) institutional access to the paywalled Nature/NEJM supplementary tables of Bick 2020 (`PMID:33057201`) and Jaiswal 2014 (`PMID:25426837`).
- Open question for the owner / main session: should the main session wait for an authorized aggregate age-decade table from All of Us / TOPMed / Tohoku before freezing a new non-UKB population replication rule, rather than attempting to digitize Figure 1 plots?
