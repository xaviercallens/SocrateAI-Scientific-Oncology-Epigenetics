Written 2026-11-30 by Antigravity (Gemini); not human-checked.

# Hand-Back Facts: Package A3 (Naive CD4 and CD8 T-Cell Counts by Age and CMV Status)

Research infrastructure and hypothesis generation only (`layers/POLICY.md`). No clinical claim, no treatment guidance, no personal risk figure, no instruction to a person. Blind retrieval only: zero model fits and zero verdicts rendered.

## Rule commit seen

Rule commit seen: b5f3c61932a133953b6396b734eaea081327118c

## Files opened

Package A3 is `blind: yes`. Repository files opened in order (strictly zero plan files, zero reading scripts, zero log files, zero ledgers):
1. `program/PARALLEL-SESSION-PROTOCOL.md` (at `origin/main` `b5f3c61932a133953b6396b734eaea081327118c`)
2. `sim/ext_pr_check.py` (at `origin/main` `b5f3c61932a133953b6396b734eaea081327118c`)
3. `program/parallel/A3.md` (on branch `ext/A3-naive-t-cmv`)
4. `results/ext_parallel_tracks_abc_scaffold.md`

No plan file, no reading script, no run log, no claim or verdict ledger, and no NHANES file was opened or touched.

## Deliverables written

- `results/ext_a3_naive_t.json` — Verbatim absolute counts of naive CD4+ and CD8+ T cells stratified by CMV status and age from open-access primary PMC sources (`PMC3024293`, `PMC3989163`, `PMC4039262`), plus an explicitly separated CMV-unstratified comparator (`PMC4931839`).
- `results/ext_a3_naive_t_facts.md` — This hand-back provenance, search, and counter-evidence log.

## Provenance table (`source | where | value | access | [V]/[M]`)

All primary PMC OA XMLs were retrieved on `2026-11-30`. Every value has `from_figure=no`.

| Source ID | Where (Table / Locator) | Value(s) | Access Path | Status |
|---|---|---|---|---|
| PMID:21214947 / PMC3024293 / DOI:10.1186/1742-4933-8-2 (Litjens/Betjes 2011, healthy donors) | Table 2 (`CD4+ T lymphocytes -> Tnaive`, mean +/- SEM, `x10^9/L`) | CMV- `20-40y` (n=15): `0.17 +/- 0.02` (`170 +/- 20 cells/uL`); CMV- `>60y` (n=21): `0.25 +/- 0.05` (`250 +/- 50`); CMV+ `20-40y` (n=17): `0.36 +/- 0.05` (`360 +/- 50`); CMV+ `>60y` (n=23): `0.21 +/- 0.03` (`210 +/- 30`) | NCBI PMC OA XML (`PMC3024293`) | `[V]` from_figure=no (verbatim table) |
| PMID:21214947 / PMC3024293 (Litjens/Betjes 2011) | Table 2 (`CD8+ T lymphocytes -> Tnaive`, mean +/- SEM, `x10^9/L`) | CMV- `20-40y` (n=15): `0.15 +/- 0.03` (`150 +/- 30 cells/uL`); CMV- `>60y` (n=21): `0.06 +/- 0.01` (`60 +/- 10`); CMV+ `20-40y` (n=17): `0.22 +/- 0.04` (`220 +/- 40`); CMV+ `>60y` (n=23): `0.06 +/- 0.01` (`60 +/- 10`) | NCBI PMC OA XML (`PMC3024293`) | `[V]` from_figure=no (verbatim table) |
| PMID:24501199 / PMC3989163 / DOI:10.4049/jimmunol.1301721 (Wertheimer 2014, N=391 healthy US adults, 21-101y) | Table 1 & Results text (citing Figs. 2B & 3B) | Naive CD8+ (`CD28intCD95lo`, regression estimated means): CMV- (n=152) `199.8 (200) cells/uL` at 21y -> `24.3 (24) cells/uL` at 80y; CMV+ (n=239) `238.1 (238)` at 21y -> `21.1 (21)` at 80y; slope diff `p=0.14`. Naive CD4+: no significant age decline in CMV- (`p=0.1196` %); mild loss with aging in CMV+ (`p=0.028`) | NCBI PMC OA XML (`PMC3989163`) | `[V]` from_figure=no (verbatim text/Table 1) |
| PMID:24318918 / PMC4039262 / DOI:10.1007/s11357-013-9594-z (Vescovini 2014, N=131 healthy CMV+ elders 60-100y) | Table 1 & Table 2 | Median Naive CD8+ `18.4 cells/uL` (`0.13-140.7`, `6%` of CD8+); regression Age `beta = -1.4 cells/uL/y` (`95% CI -1.829 to -0.972, p=0.0001`), anti-CMV CD8+ `beta = -0.018` (`-0.287 to 0.251, p=0.8953`) | NCBI PMC OA XML (`PMC4039262`) | `[V]` from_figure=no (verbatim tables) |
| PMID:26886066 / PMC4931839 / DOI:10.18632/aging.100894 (Qin 2016, N=1,068 healthy Chinese adults 19-80y, CMV unmeasured) | Table 1, Table 3, Table 4 (`CD4+CD45RA+CD62L+`, mean +/- SD, `cells/uL`) | `19-44y` (n=781): `247 +/- 125` (95% CI `239-256`); `45-64y` (n=246): `221 +/- 132` (`204-237`); `65-80y` (n=41): `206 +/- 160` (`156-256`), `p=0.004`; Male `242.8 +/- 124.86` vs Female `240.0 +/- 126.47` (`p=0.160`) | NCBI PMC OA XML (`PMC4931839`) | `[V]` from_figure=no (verbatim tables; kept apart as CMV-unstratified) |

## Search record

All queries were run via NCBI PubMed & PMC E-utilities (`<= 2 req/s`, `2026-11-30`, terms of use `https://pubmed.ncbi.nlm.nih.gov/disclaimer/`).

- **Queries with verified open-access full text:**
  1. Wertheimer 2014 (`PMC3989163`, `PMID:24501199`) — full XML retrieved (`body=True`, 2 tables).
  2. Litjens/Betjes 2011 (`PMC3024293`, `PMID:21214947`) — full XML retrieved (`body=True`, 3 tables; ESRD Table 3 excluded).
  3. `("cytomegalovirus"[Title/Abstract] OR "CMV"[Title/Abstract]) AND ("naive CD8" OR "naive CD4" OR "naïve CD8" OR "naïve CD4") AND ("40–49" OR "50–59" OR "40-49" OR "50-59" OR "decade") AND "healthy" AND open access[filter]` -> 6 hits including Vescovini 2014 (`PMC4039262`, `body=True`, 3 tables) and `PMC7554308` (small patient/control TCR repertoire cohort, no decade count table).
  4. `Qin[AU] AND "naive"[TIAB] AND "CD4"[TIAB] AND "reference"[TIAB] AND 2016[DP]` -> `PMID:26886066` (`PMC4931839`, `body=True`, 5 tables, CMV unmeasured — kept apart).
- **BLOCKED_ACCESS / unavailable decade-by-decade CMV tables (zero paywall/anti-bot bypass):**
  1. Wertheimer 2014 `Supplementary Table ST1` (`PMC3989163`) is referenced in Results text but is not embedded in PMC OA XML; PMC `/bin/` attachment endpoint serves an anti-bot challenge page -> logged honestly as `BLOCKED_ACCESS`.
  2. Chidrawar et al. 2009 (`PMID:19220832`, `PMC2669518`, `DOI:10.1111/j.1365-2249.2008.03785.x`) returned `body=False` from NCBI PMC efetch (`BLOCKED_ACCESS`, publisher non-OA XML subset).
  3. Looney et al. 1999 (`PMID:10080833`, `DOI:10.1006/clim.1998.4638`) has no PMC ID (`BLOCKED_ACCESS`, paywalled).
  4. Patin et al. 2018 Milieu Intérieur (`PMID:29476184`, `DOI:10.1038/s41590-018-0049-7`) has no PMC ID (`BLOCKED_ACCESS`, subscription Nature Immunology).
  5. **Gap statement:** Decade-by-decade (6+ decade bands) tabular naive CD4 and CD8 absolute counts split by CMV status were not present in any open-access PMC full-text table retrieved in this run; the available CMV-split open-access primary data consist of two-band comparisons (`PMC3024293`) and continuous age regressions (`PMC3989163`, `PMC4039262`).

## Opposite findings

Contrary and null findings retrieved with equal effort (directly relevant to age-decline and CMV hypotheses):
1. **Naive CD4+ absolute count does NOT decline significantly with age in CMV-negative healthy adults:** Both CMV-stratified primary studies show the opposite of a universal naive T-cell decline for CD4+ cells in CMV- subjects. In Wertheimer 2014 (`PMC3989163`, n=152 CMV-, ages 21-101y), naive CD4+ T cells exhibited **no statistically significant age-related decline** (`p = 0.1196` for relative share; absolute counts showed no consistent age trend), whereas CMV+ subjects showed only a mild decline (`p = 0.028`). In Litjens/Betjes 2011 (`PMC3024293` Table 2), mean naive CD4+ absolute count in healthy CMV- donors was numerically **higher** in `>60y` (`0.25 +/- 0.05 x10^9/L`, n=21) than in `20-40y` (`0.17 +/- 0.02 x10^9/L`, n=15), declining only in the CMV+ subgroup (`0.36 -> 0.21 x10^9/L`).
2. **CMV seropositivity does NOT accelerate naive CD8+ T-cell loss with age:** Contrary to earlier small-cohort claims (e.g., Chidrawar 2009, Looney 1999), Wertheimer 2014 (`N = 391`) demonstrated virtually identical ~10-fold naive CD8+ attrition from age 21 to 80 in CMV- (`199.8 -> 24.3 cells/uL`) and CMV+ (`238.1 -> 21.1 cells/uL`, slope difference `p = 0.14`), and proved by subsampling simulation (Table 2) that cohorts of `N = 80` suffer a `13%` false-positive rate for spurious CMV-driven naive CD8+ slope differences. Independently, Vescovini 2014 (`PMC4039262` Table 2, `N = 131` CMV+ elders 60-100y) found strong age loss (`-1.4 cells/uL/y`, `p = 0.0001`) with a **null** effect of anti-CMV CD8+ T-cell expansion (`beta = -0.018`, `p = 0.8953`).
3. **CMV inflates effector-memory (EM) cells rather than depleting naive CD8+ cells:** Both Wertheimer 2014 and Litjens/Betjes 2011 show that CMV primarily expands absolute CD8+ EM and CD28null/CD57+ populations, which mechanically lowers naive **percentages** even when naive **absolute counts** are unchanged by CMV status—confirming why percentages and absolute counts diverge sharply.

## Exploratory

Not requested, exploratory (cannot change any frozen rule):
- **CD4 vs CD8 asymmetry:** Across all CMV-stratified sources retrieved here, naive CD8+ absolute count drops ~2.5- to 10-fold across adult life independently of CMV, whereas naive CD4+ absolute count is maintained or flat in CMV- adults and declines far more modestly even in CMV+ or unstratified cohorts (`247 -> 206 cells/uL` in Qin 2016). Any future immune-ageing observable that pools naive CD4+ and naive CD8+ or tests strict monotonicity on naive CD4+ in CMV- adults will encounter fundamentally different biological kinetics between the two lineages.
- Open question for the owner / main session: if strict decade-by-decade CMV-stratified absolute count tables are required, obtaining Milieu Intérieur (Patin 2018, `PMID:29476184`) or Wertheimer 2014 `Supplementary Table ST1` through institutional library access would be needed without bypassing access controls.
