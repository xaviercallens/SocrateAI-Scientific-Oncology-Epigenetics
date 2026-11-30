Written 2026-11-30 by Antigravity (Gemini); not human-checked.

# Hand-Back Facts: Package A6 (Published Non-NHANES C-Reactive Protein Tables by Age and Sex)

Research infrastructure and hypothesis generation only (`layers/POLICY.md`). No clinical claim, no treatment guidance, no personal risk figure, no instruction to a person. Zero NHANES files were read or tabulated; zero models fitted and zero verdicts rendered.

## Rule commit seen

Rule commit seen: b5f3c61932a133953b6396b734eaea081327118c

## Files opened

Package A6 is `blind: no`. Repository files opened in order:
1. `program/PARALLEL-SESSION-PROTOCOL.md` (at `origin/main` `b5f3c61932a133953b6396b734eaea081327118c`)
2. `sim/ext_pr_check.py` (at `origin/main` `b5f3c61932a133953b6396b734eaea081327118c`)
3. `program/parallel/A6.md` (on branch `ext/A6-crp-reference-tables`)
4. `results/ext_parallel_tracks_abc_scaffold.md`
5. `results/unitval_design_screen.md` (used to verify candidate CRP PMIDs)

No NHANES file on disk and no file under `program/CLAIMS.psv`, `program/VERDICTS.psv`, `lean/`, `layers/`, or `protocol/` was read, modified, or tabulated.

## Deliverables written

- `results/ext_a6_crp_tables.json` — Verbatim non-NHANES high-sensitivity CRP tables from Puzianowska-Kuznicka 2016 (`PMC4891873`, PolSenior Poland, `N = 3,632` seniors `>= 65y`, including the chronic-disease-excluded `Successfully aging` subgroup `n = 1,312` across six 5-year bands `65-69` to `90+`, sex comparison, and BMI stratification), plus honest `BLOCKED_ACCESS` records for the six paywalled/abstract-only named references (`Woloshin 2005`, `Ferrucci 2005`, `Wener 2000`, `Rifai & Ridker 2003`, `Wong 2001`, `Hutchinson 2000`).
- `results/ext_a6_crp_tables_facts.md` — This hand-back provenance, search, and counter-evidence log.

## Provenance table (`source | where | value | access | [V]/[M]`)

All primary PMC XMLs were retrieved on `2026-11-30`. Every value has `from_figure=no`.

| Source ID | Where (Table / Locator) | Value(s) | Access Path | Status |
|---|---|---|---|---|
| PMID:27274758 / PMC4891873 / DOI:10.1186/s12979-016-0076-x (Puzianowska-Kuznicka 2016, PolSenior Poland, hs-CRP Roche Modular PPE, sensitivity 0.11 mg/L) | Table 1 (`CRP [mg/L]`, median `[Q1, Q3]`, chronic-disease-excluded `Successfully aging`, n=1,312) | `65-69` (n=311): `2.0 [1.0, 4.1]`; `70-74` (n=321): `1.9 [1.0, 3.9]`; `75-79` (n=245): `1.9 [1.0, 3.8]`; `80-84` (n=169): `2.4 [1.0, 5.3]`; `85-89` (n=177): `2.8 [1.2, 4.6]`; `90+` (n=89): `2.6 [1.3, 5.3]`; age-trend `p=0.09` | NCBI PMC OA XML (`PMC4891873`) | `[V]` from_figure=no (verbatim table) |
| PMID:27274758 / PMC4891873 (PolSenior 2016) | Table 1 (`CRP [mg/L]`, All seniors n=3,632) & Results text | Overall median `2.3 [1.1, 4.7]` (`Successfully aging` `2.1 [1.0, 4.3]` vs `Others` `2.5 [1.1, 5.1]`, `p<0.001`); Women (n=1,735) `2.4 [1.2, 4.7]` vs Men (n=1,897) `2.2 [1.0, 4.9]` (`p=0.25`) | NCBI PMC OA XML (`PMC4891873`) | `[V]` from_figure=no (verbatim table & text) |
| PMID:27274758 / PMC4891873 (PolSenior 2016) | Table 2 (`BMI`, chronic-disease-excluded `Successfully aging`) | BMI `<18.5` (n=21): `1.8 [0.7, 7.5]`; `18.5-24.9` (n=336): `1.5 [0.8, 3.0]`; `25-29.9` (n=569): `2.0 [1.0, 4.0]`; `30-39.9` (n=354): `2.9 [1.6, 5.4]`; `>=40` (n=17): `4.3 [2.5, 7.8]` (`p<0.001`) | NCBI PMC OA XML (`PMC4891873`) | `[V]` from_figure=no (verbatim table) |
| PMID:15572589 / PMC9828256 / DOI:10.1182/blood-2004-07-2599 (Ferrucci 2005, InCHIANTI Italy) | Abstract only (`body=False`) | `595` men and `748` women aged `20-102y` (general population); older age associated with higher IL-6, IL-1ra, IL-18, CRP, fibrinogen; tables `BLOCKED_ACCESS` | NCBI PMC XML Abstract (`PMC9828256`) | `[V]` from_figure=no |

## Search record

All queries were run via NCBI PubMed & PMC E-utilities (`<= 2 req/s`, `2026-11-30`, terms of use `https://pubmed.ncbi.nlm.nih.gov/disclaimer/`).

- **Verified open-access non-NHANES full text retrieved:**
  1. `27274758[PMID]` (Puzianowska-Kuznicka 2016, `PMC4891873`, `body=True`, Tables 1–2 verbatim).
- **Broader PMC OA searches inspected & excluded (no age x sex chronic-disease-excluded CRP median table):**
  1. `("C-reactive protein"[Title] OR "hs-CRP"[Title]) AND ("reference"[Title] OR "distribution"[Title] OR "healthy"[Title]) AND ("50–59" OR "50-59" OR "40-49" OR "40–49") AND ("men" OR "male") AND ("women" OR "female") AND open access[filter]` -> `PMC7446961` (Korean healthy adults 40-69y, reports binary `>3 mg/L` ORs by sleep duration rather than age-band CRP medians) and `PMC3833416` (`tables=0`, no tabular CRP age x sex breakdown).
  2. `("high-sensitivity C-reactive protein"[TIAB] OR "hs-CRP"[TIAB] OR "C-reactive protein"[TI]) AND ("reference intervals" OR "reference values" OR "reference range") AND ("age" AND "sex") AND "healthy" NOT "NHANES" AND open access[filter]` -> 6 hits, none containing a healthy adult age-band x sex CRP median/geometric-mean reference table.
- **`BLOCKED_ACCESS` entries (zero paywall bypass):**
  1. `Woloshin & Schwartz 2005` (`PMID:15829550`, `DOI:10.1056/NEJM200504143521525`) — No PMC, paywalled (also NHANES-derived).
  2. `Ferrucci et al. 2005` (`PMID:15572589`, `PMC9828256`, `DOI:10.1182/blood-2004-07-2599`) — `body=False` in NCBI PMC efetch (`BLOCKED_ACCESS` for full-text age x sex tables).
  3. `Wener et al. 2000` (`PMID:11036829`) — No PMC, paywalled (also NHANES III-derived).
  4. `Rifai & Ridker 2003` (`PMID:12651826`), `Wong et al. 2001` (`PMID:11828186`), `Hutchinson et al. 2000` (`PMID:10894836`) — No PMC, paywalled.

## Opposite findings

Contrary and null findings retrieved directly from the open-access PolSenior dataset (`PMC4891873`, `N = 3,632`):
1. **Non-significant and non-monotonic age trend for CRP in chronic-disease-excluded seniors:** In the `Successfully aging` subgroup (`n = 1,312`, chronic disease excluded), median hs-CRP did **not** rise monotonically across 5-year age bands (`2.0 -> 1.9 -> 1.9 -> 2.4 -> 2.8 -> 2.6 mg/L`) and did **not** reach statistical significance (`p = 0.09`), while in seniors with aging-related diseases/disability (`n = 2,320`) median CRP was **not** associated with age (`p = 0.25`). By contrast, paired `IL-6` rose monotonically (`1.8 -> 1.7 -> 1.9 -> 2.4 -> 2.7 -> 3.3 pg/mL`, `p < 0.001`).
2. **Between-person dispersion and adiposity dwarf age:** Across every age band in `PMC4891873` Table 1, the interquartile range of CRP (`~3.0 to 4.4 mg/L`) is roughly 4- to 6-fold wider than the entire 25-year shift in median CRP (`+0.6 to +0.8 mg/L` from `65-69` to `90+`). Meanwhile, BMI alone shifts chronic-disease-excluded median CRP from `1.5 mg/L` (`BMI 18.5-24.9`) to `4.3 mg/L` (`BMI >= 40`, `p < 0.001`)—nearly a 3-fold swing, far exceeding the age effect.
3. **Null sex difference in older adults (`>= 65y`):** Median CRP did not differ significantly between women (`2.4 [1.2, 4.7] mg/L`, n=1,735) and men (`2.2 [1.0, 4.9] mg/L`, n=1,897, `p = 0.25`), whereas IL-6 was modestly higher in men (`p = 0.006`).

## Exploratory

Not requested, exploratory (cannot change any frozen rule):
- In `PMC4891873` Table 1, `IL-6` exhibits a much cleaner monotonic age gradient (`1.8 -> 3.3 pg/mL` in chronic-disease-excluded seniors, `p < 0.001`) and smaller BMI distortion (`1.9 -> 2.5 pg/mL`) than `hs-CRP`, suggesting that if a future inflammation observable replaces single-marker CRP, paired `IL-6` plus mandatory BMI and sex covariates will behave very differently from CRP alone.
- Open question for the owner / main session: obtaining adult age `20-64` non-NHANES CRP reference tables by age band and sex from Ferrucci 2005 (`PMID:15572589`, InCHIANTI) or Hutchinson 2000 (`PMID:10894836`) requires institutional publisher access; alternatively, NHANES 2015–2020 public `HSCRP` files await a frozen rule from the main session.
