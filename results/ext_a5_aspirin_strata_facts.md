Written 2026-11-30 by Antigravity (Gemini); not human-checked.

# Hand-Back Facts: Package A5 (Aspirin Trials: WHS and ASPREE Counts by Age Stratum)

Research infrastructure and hypothesis generation only (`layers/POLICY.md`). No clinical claim, no treatment guidance, no personal risk figure, no instruction to a person. Zero models fitted and zero verdicts rendered.

## Rule commit seen

Rule commit seen: b5f3c61932a133953b6396b734eaea081327118c

## Files opened

Package A5 is `blind: no`. Repository files opened in order:
1. `program/PARALLEL-SESSION-PROTOCOL.md` (at `origin/main` `b5f3c61932a133953b6396b734eaea081327118c`)
2. `sim/ext_pr_check.py` (at `origin/main` `b5f3c61932a133953b6396b734eaea081327118c`)
3. `program/parallel/A5.md` (on branch `ext/A5-aspirin-age-strata`)
4. `results/ext_parallel_tracks_abc_scaffold.md`

No file under `program/CLAIMS.psv`, `program/VERDICTS.psv`, `lean/`, `layers/`, `protocol/`, or NHANES data was modified or tabulated.

## Deliverables written

- `results/ext_a5_aspirin_strata.json` — Verbatim overall, trial-period, and post-trial randomized counts from open-access PMC XMLs of WHS 2013 (`PMC3713531`, Tables 2 & 3) and ASPREE 2018 (`PMC6433466`, Tables 1 & 2), together with transparent `BLOCKED_ACCESS` records for the age-stratified WHS Appendix Table 2 and ASPREE Figure 3 targets.
- `results/ext_a5_aspirin_strata_facts.md` — This hand-back provenance, search, and counter-evidence log.

## Provenance table (`source | where | value | access | [V]/[M]`)

All primary PMC XMLs were retrieved on `2026-11-30`. Every value has `from_figure=no`.

| Source ID | Where (Table / Locator) | Value(s) | Access Path | Status |
|---|---|---|---|---|
| PMID:23856681 / PMC3713531 / DOI:10.7326/0003-4819-159-2-201307160-00002 (Cook 2013 WHS, N=39,876 women >=45y: 19,934 aspirin vs 19,942 placebo) | Table 2 (`OVERALL`, `TRIAL`, `POST-TRIAL`) | Colorectal cancer: Overall `202` vs `249` (`HR 0.80 [0.67-0.97], p=0.021`); Trial `144` vs `150` (`HR 0.96 [0.76-1.20], p=0.70`); Post-Trial `58` vs `99` (`HR 0.58 [0.42-0.80], p<0.001`, `p_int=0.012`). Total cancer: Trial `1,568` vs `1,568` (`HR 1.00`), Post-Trial `941` vs `995` (`HR 0.93, p=0.113`). Lung cancer: Post-Trial `104` vs `76` (`HR 1.34 [1.00-1.80], p=0.052`) | NCBI PMC OA XML (`PMC3713531`) | `[V]` from_figure=no (verbatim table) |
| PMID:23856681 / PMC3713531 (Cook 2013 WHS) | Table 3 | GI bleed Overall `1,645` vs `1,452` (`HR 1.14 [1.06-1.22], p<0.001`; Trial `1,489` vs `1,301`, Post-Trial `156` vs `151` `HR 1.03`); Colon polyp Overall `5,187` vs `5,151` (`HR 1.00 [0.96-1.04], p=0.94`) | NCBI PMC OA XML (`PMC3713531`) | `[V]` from_figure=no (verbatim table) |
| PMID:30221595 / PMC6433466 / DOI:10.1056/NEJMoa1803955 (McNeil 2018 ASPREE Mortality, N=19,114 healthy adults >=70y [>=65y US Black/Hispanic]: 9,525 aspirin vs 9,589 placebo, median 4.7y) | Table 1, Table 2, Results text | All-cause death `558 (5.9%)` vs `494 (5.2%)` (`HR 1.14 [1.01-1.29]`); Cancer death `295 (3.1%)` vs `227 (2.3%)` (`HR 1.31 [1.10-1.56]`); Colorectal cancer death `35` vs `20` (`HR 1.77 [1.02-3.06]`); Incident cancer (excl. NMSC) `981` vs `952`; CVD death `91` vs `112` (`HR 0.82 [0.62-1.08]`) | NCBI PMC OA XML (`PMC6433466`) | `[V]` from_figure=no (verbatim tables/text) |
| PMID:41609798 / PMC12856742 / DOI:10.1001/jamaoncol.2025.6196 (ASPREE 10-year extended follow-up, median 8.6y) | Abstract only (`body=False`) | Through median 8.6y follow-up of `19,114` older adults, no association between aspirin exposure and overall cancer incidence was observed (full text & figures `BLOCKED_ACCESS`) | NCBI PMC XML Abstract (`PMC12856742`) | `[V]` from_figure=no |

## Search record

All queries were run via NCBI PubMed & PMC E-utilities (`<= 2 req/s`, `2026-11-30`, terms of use `https://pubmed.ncbi.nlm.nih.gov/disclaimer/`).

- **Verified open-access full texts retrieved:**
  1. Cook 2013 WHS (`PMID:23856681`, `PMC3713531`, `body=True`, Tables 1–3 verbatim).
  2. McNeil 2018 ASPREE All-Cause Mortality (`PMID:30221595`, `PMC6433466`, `body=True`, Tables 1–2 verbatim), Disability-Free Survival (`PMID:30221596`, `PMC6426126`, `body=True`), and Cardiovascular/Bleeding (`PMID:30221597`, `PMC6289056`, `body=True`).
- **`BLOCKED_ACCESS` entries (strictly zero paywall/login/anti-bot bypass):**
  1. **WHS Appendix Table 2 (Cook 2005, `PMID:15998890`, `DOI:10.1001/jama.294.1.47`)**: No PMC ID; JAMA article and supplement are paywalled -> `BLOCKED_ACCESS`.
  2. **WHS 2013 Appendix (`NIHMS471658-supplement-Appendix.doc` under `PMC3713531`)**: PMC `/bin/` attachment route returned a ~1.8 KB HTML anti-bot challenge -> immediately stopped and logged as `BLOCKED_ACCESS`.
  3. **ASPREE Figure 3 / subgroup forest plot counts**: `PMC6433466` Figure 2 image files sit behind the same PMC `/bin/` anti-bot challenge; ASPREE 2025 (`PMID:40996732`, `PMC12464852`) and ASPREE 2026 extended follow-up (`PMID:41609798`, `PMC12856742`) returned `body=False` from NCBI efetch (embargoed/non-OA subset) -> `BLOCKED_ACCESS`. No figure values were reconstructed from memory.

## Opposite findings

Directly opposing findings across the two primary randomized trials (searched and documented with equal weight):
1. **Delayed colorectal cancer reduction in middle-aged women (WHS) vs excess colorectal and overall cancer mortality in older adults (ASPREE):** In WHS (`PMC3713531`, women `>= 45y`), randomized aspirin showed a null colorectal cancer hazard during the 10-year trial (`HR 0.96 [0.76-1.20]`) followed by a reduction in the post-trial period (`HR 0.58 [0.42-0.80], p < 0.001`), with no reduction in total cancer (`HR 0.97 [0.92-1.03]`), no reduction in colon polyps (`HR 1.00 [0.96-1.04]`), and a borderline post-trial increase in lung cancer (`HR 1.34 [1.00-1.80], p = 0.052`). Conversely, in ASPREE (`PMC6433466`, adults `>= 70y`), randomized aspirin over 4.7 years was associated with **higher** cancer mortality (`HR 1.31 [1.10-1.56]`), including higher colorectal cancer mortality (`35` vs `20` deaths, `HR 1.77 [1.02-3.06]`), and higher all-cause mortality (`HR 1.14 [1.01-1.29]`).
2. **Null long-term incidence in ASPREE extended follow-up:** In `PMC12856742` (JAMA Oncol 2026 abstract, median `8.6y` follow-up of `19,114` ASPREE elders), no protective association with overall cancer incidence emerged even after 4.5 years post-trial discontinuation.
3. **Null polyp effect & GI bleeding harm in WHS:** WHS Table 3 shows zero difference in reported colon polyps (`5,187` vs `5,151`, `HR 1.00`) alongside elevated GI bleeding (`HR 1.14, p < 0.001`) and peptic ulcer (`HR 1.17, p < 0.001`), arguing against a simple early-adenoma-prevention explanation alone.

## Exploratory

Not requested, exploratory (cannot change any frozen rule):
- Notice in `PMC12464852` (JAMA Oncol 2025 abstract, `N = 9,350` ASPREE participants): clonal haematopoiesis (`CHIP` at `VAF >= 10%`) and non-smoking status appeared as heterogeneity modifiers in a secondary individualized-effect score model for 5-year cancer incidence — a notable cross-link between the aspirin track and layer-1 clonal haematopoiesis (`U2`), though full text is `BLOCKED_ACCESS` and this observation is purely exploratory.
- Open question for the owner / main session: obtaining exact age-stratum event counts from Cook 2005 JAMA Appendix Table 2 and ASPREE Figure 3 requires institutional library / publisher PDF access rather than open PMC XML.
