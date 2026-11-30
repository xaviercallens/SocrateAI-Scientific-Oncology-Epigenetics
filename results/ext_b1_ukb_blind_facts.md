Written 2026-11-30 by Antigravity (Gemini); not human-checked.
Package B1 (blind: yes) — Hand-back facts and provenance record for independent blind UK Biobank CHIP recalculation.

# Package B1 Hand-Back Facts: Blind UK Biobank CHIP Back-Calculation (Yu 2026)

## Rule commit seen: `b5f3c61932a133953b6396b734eaea081327118c`
Output of `git rev-parse origin/main` at start of package B1: `b5f3c61932a133953b6396b734eaea081327118c`.

## Files opened
Listed in exact chronological order, strictly enforcing the blind protocol:

**Phase 1 — BEFORE blind freeze commit `31f98ce4baf7cb2712c9f803c5c2c98e8c680421` (`ext(B1): freeze blind UKB CHIP back-calculation from Yu 2026 Table S7 before reading prior extraction`):**
1. `program/PARALLEL-SESSION-PROTOCOL.md` (binding protocol)
2. `.claude/skills/parallel-data-audit/SKILL.md` (binding skill)
3. `results/ext_parallel_tracks_abc_scaffold.md` (row B1: primary PMID `41709299`)
4. `program/parallel/B1.md` (task brief for package B1)
5. External primary sources only (saved outside repository tree in scratch): `PMC13019851.xml` (NCBI E-utilities JATS XML) and `12916_2026_4720_MOESM2_ESM.docx` (Springer Nature CC-BY Additional file 2).

No prior extraction file, no ledger file, no analysis script, and no design document in the repository was opened during Phase 1.

**Phase 2 — ONLY AFTER blind freeze commit `31f98ce4baf7cb2712c9f803c5c2c98e8c680421`:**
6. `results/unitval_chip_young_facts.md` (opened solely to compile the line-by-line discrepancy report `results/ext_b1_ukb_discrepancies.md`, per `program/parallel/B1.md`).

## Search record
All queries executed via NCBI E-utilities (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/`, NCBI disclaimer `https://pubmed.ncbi.nlm.nih.gov/disclaimer/`) and Springer Nature open-access ESM on `2026-11-30` (zero paywall or anti-bot bypasses):

| Date | Endpoint / Source | Query or URL | Outcome |
|---|---|---|---|
| 2026-11-30 | NCBI E-utilities `efetch` (`db=pubmed`) | `id=41709299` | Retrieved full PubMed XML metadata (`PMID:41709299`, `PMC13019851`, `DOI:10.1186/s12916-026-04720-3`, Yu et al., BMC Medicine 2026). |
| 2026-11-30 | NCBI E-utilities `efetch` (`db=pmc`) | `id=PMC13019851` | Retrieved full CC-BY JATS XML (`110,013` bytes); extracted Table 1 (`360,451` / `346,849` / `13,602`), Results prose (`"13,602 (3.6%)"`), and ESM link `12916_2026_4720_MOESM2_ESM.docx`. |
| 2026-11-30 | Springer Nature CC-BY ESM host | `https://static-content.springer.com/esm/art%3A10.1186%2Fs12916-026-04720-3/MediaObjects/12916_2026_4720_MOESM2_ESM.docx` | HTTP 200 (`165,293` bytes); parsed `word/document.xml` table #5 (Supplementary Table 7) and table #6/#7 (Supplementary Tables 8 and 9). |
| 2026-11-30 | NCBI E-utilities `esearch` (`db=pubmed`) | `("UK Biobank"[Title/Abstract]) AND ("clonal hematopoiesis"[Title/Abstract] OR "clonal haematopoiesis"[Title/Abstract]) AND (prevalence[Title/Abstract] OR Vlasschaert[Author] OR Kessler[Author] OR Kar[Author])` | 50 hits; inspected top 12 records for alternative UKB CHIP prevalence comparators. |
| 2026-11-30 | NCBI E-utilities `esearch` + `efetch` (`db=pubmed`) | `Vlasschaert[Author] AND Blood[Journal] AND 2023[dp]`; `Kessler[Author] AND "UK Biobank" AND "clonal hematopoiesis" AND Nature[Journal] AND 2022[dp]`; `Kar[Author] AND "Nature genetics"[Journal] AND 2022[dp] AND clonal` | Retrieved verified abstracts and DOIs for `PMID:36652671` (`PMC10273159`, `DOI:10.1182/blood.2022018825`), `PMID:36450978` (`PMC9713173`, `DOI:10.1038/s41586-022-05448-9`), and `PMID:35835912` (`PMC9355874`, `DOI:10.1038/s41588-022-01121-z`). |
| 2026-11-30 | NCBI E-utilities `esearch` (`db=pubmed`) | `"A practical approach to curate clonal hematopoiesis"[Title]`; `"Genome-wide analyses of 200,453 individuals"[Title]` | Dead end (0 hits due to exact-phrase quoting/punctuation); resolved cleanly via author+journal+year queries above. |

No `BLOCKED_ACCESS` events occurred for the primary Yu 2026 source (fully CC-BY open access). Note: direct UK Biobank participant-level individual data remain restricted in UK Biobank RAP and were never accessed.

## Opposite findings
Searched with equal effort for evidence that UK Biobank CHIP prevalence estimates disagree with Yu 2026's back-calculated values (`1.41%`, `2.90%`, `5.70%`; overall `3.77%`) or undermine the back-calculation assumption:

1. **Calling-pipeline and curation heterogeneity inside the same UK Biobank cohort:**
   - **Vlasschaert et al., Blood 2023** (`PMID:36652671`, `PMC10273159`, `DOI:10.1182/blood.2022018825`, abstract retrieved `2026-11-30`, `from_figure=no`): demonstrates across ~550,000 sequenced individuals (including UK Biobank) that raw Mutect2 WES CHIP calling admits substantial sequencing artifacts and germline false positives; stepwise filtering changes overall CHIP prevalence markedly relative to unfiltered calls.
   - **Kessler et al., Nature 2022** (`PMID:36450978`, `PMC9713173`, `DOI:10.1038/s41586-022-05448-9`, abstract retrieved `2026-11-30`, `from_figure=no`): identified `40,208` CHIP carriers among `628,388` exome-sequenced individuals across UK Biobank and Geisinger (`6.40%` pooled, substantially higher than Yu 2026's `3.77%`), illustrating sensitivity to cohort age tail and variant-calling filters.
   - **Kar et al., Nature Genetics 2022** (`PMID:35835912`, `PMC9355874`, `DOI:10.1038/s41588-022-01121-z`, abstract retrieved `2026-11-30`, `from_figure=no`): analyzed `200,453` UK Biobank participants using an earlier WES tranche and distinct calling pipeline.
   - **Baseline psychiatric exclusion & healthy-volunteer selection in Yu 2026:** Yu 2026 excludes `96,757` baseline psychiatric-disorder participants (`PMC13019851.xml` Methods, retrieved `2026-11-30`) on top of UK Biobank's known healthy-volunteer recruitment bias, and uses a psychiatric-incidence table rather than a direct demographic table to back-calculate denominators.
2. **Internal author-prose inconsistency inside Yu 2026:**
   - Yu 2026 Results prose (`PMC13019851.xml`, retrieved `2026-11-30`) states `"13,602 (3.6%)"` out of `360,451`, whereas `13,602 / 360,451 = 3.7736%` (`3.8%`), and Supplementary Table 7 labels the top age band `60-69` whereas Supplementary Tables 8 and 9 in the exact same `.docx` label it `60-70 years old`. While the Table 1 sum-check (`346,956` vs `346,849` and `13,603` vs `13,602`, both inside `±0.005%` rounding bounds) strongly supports interpreting Table S7 percentages as `events / stratum N`, the internal prose error (`3.6%` vs `3.77%`) is a concrete reminder that published summary percentages can contain manual transcription errors.

## Exploratory
Observations beyond the package B1 request (cannot change any frozen rule):
- **Diophantine constraint across Table 1 and Table S7:** Combining Table 1's exact carrier total (`13,602`) with Table S7's 2-decimal percentages uniquely pins `N_chip(40-49) = 1,180` (`161 / 1,180 = 13.644%`, the sole integer rounding to `13.64%`) and leaves only two integer-feasible carrier triples across the three age bands: `(1,180, 3,463, 8,959)` and `(1,180, 3,464, 8,958)`.
- **Adjacent-decade prevalence ratios (descriptive only; no model fit):** `prev(50-59) / prev(40-49) = 2.058`, `prev(60-69) / prev(50-59) = 1.968`, `prev(60-69) / prev(40-49) = 4.050`.
- **Supplementary Table 8 interaction signal:** In Yu 2026 `MOESM2_ESM.docx` Table S8, the incident psychiatric-disorder HR for Any CHIP vs Non-CHIP is `1.04 (0.89, 1.21)` (`P=0.64`) in `40-49`, `1.14 (1.04, 1.25)` (`P=0.0045`) in `50-59`, and `1.14 (1.09, 1.20)` (`P<0.001`) in `60-70` (`P_interaction = 0.0074`).
