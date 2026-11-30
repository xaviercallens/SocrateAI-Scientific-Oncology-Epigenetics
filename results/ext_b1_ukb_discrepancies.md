Written 2026-11-30 by Antigravity (Gemini); not human-checked.
Package B1 (blind: yes) — Discrepancy audit comparing our blind recalculation frozen at commit `31f98ce4baf7cb2712c9f803c5c2c98e8c680421` against `results/unitval_chip_young_facts.md` (opened ONLY AFTER commit `31f98ce4baf7cb2712c9f803c5c2c98e8c680421`).

# Discrepancy Report: Blind UK Biobank CHIP Back-Calculation vs `results/unitval_chip_young_facts.md`

## 1. Executive Summary

- **Primary verbatim inputs (Yu et al., BMC Medicine 2026, `PMID:41709299`, `PMC13019851`, Supplementary Table 7):** **100% MATCH** on all 9 numeric cells (`Overall`, `Non-CHIP`, `Any CHIP` counts and percentages across `40-49`, `50-59`, `60-69`) and all 3 Table 1 cohort totals (`360,451`, `346,849`, `13,602`).
- **Primary point estimates (`N_nonchip`, `N_chip`, prevalence):** **100% MATCH** at the reported precision (`82,667 / 1,180 / 1.408% [1.41%]`, `116,081 / 3,463 / 2.897% [2.90%]`, `148,208 / 8,960 / 5.701% [5.70%]`).
- **Differences identified (6 explicit rounding, arithmetic, or source-transcription discrepancies listed below; zero silent edits made):**
  1. **Sum-of-rounded vs round-of-sum carrier count (`13,603` vs `13,604`)** on lines 44 and 117 of `results/unitval_chip_young_facts.md`.
  2. **Continuous rounded endpoints vs exact integer-feasible endpoints** on all 5 rounded denominator intervals in lines 40–42 (notably `40-49` CHIP `1,180-1,181` vs exact unique integer `1,180`; `50-59` CHIP `3,462-3,465` vs exact integer-feasible `3,463-3,464`).
  3. **Source-prose arithmetic discrepancy transcribed verbatim (`3.6 %` vs `3.77 %`)** on lines 28 and 88 (`13,602 / 360,451 = 3.7736%`, whereas Yu et al. 2026 Results prose prints `"13,602 (3.6%)"`).
  4. **Pooled under-60 denominator rounding convention (`203,392` vs `203,391`)** on line 88 (`round(N_tot)` sum vs `round(N_0) + round(N_1)` sum; both round to `2.28%`).
  5. **Stratum-total `40-49` (`83,848` vs `83,847`) and `60-69` (`157,169` vs `157,168`)** depending on whether `N_total` is rounded after summing floats (`83,847.562 -> 83,848`, `157,168.545 -> 157,169`) or computed by summing rounded integers (`82,667 + 1,180 = 83,847`, `148,208 + 8,960 = 157,168`).
  6. **Source label discrepancy inside Yu 2026 MOESM2 (`60-69` vs `60-70 years old`)** not previously flagged in `results/unitval_chip_young_facts.md`.

## 2. Cell-by-Cell Comparison Table

| Item | Blind frozen (`ext_b1_ukb_blind.md`, commit `31f98ce`) | Prior extraction (`unitval_chip_young_facts.md`) | Exact status / difference |
|---|---|---|---|
| Table S7 `40-49` verbatim | `10,296` \| `10,135 (12.26%)` \| `161 (13.64%)` \| `P=0.17` | `10,296` \| `10,135 (12.26%)` \| `161 (13.64%)` (P omitted) | **EXACT MATCH** on all counts & percentages (`P` column omitted in prior table) |
| Table S7 `50-59` verbatim | `14,615` \| `14,127 (12.17%)` \| `488 (14.09%)` \| `P<0.001` | `14,615` \| `14,127 (12.17%)` \| `488 (14.09%)` (P omitted) | **EXACT MATCH** on all counts & percentages |
| Table S7 `60-69` verbatim | `25,163` \| `23,491 (15.85%)` \| `1,672 (18.66%)` \| `P<0.001` | `25,163` \| `23,491 (15.85%)` \| `1,672 (18.66%)` (P omitted) | **EXACT MATCH** on all counts & percentages |
| Table 1 totals | `360,451` / `346,849` / `13,602` | `360,451` / `346,849` / `13,602` | **EXACT MATCH** |
| Overall CHIP % (`13,602 / 360,451`) | `3.773606%` (`3.77%`, rounds to `3.8%`) | `"13,602 (3.6 %)"` (L28); `"3.1 % against 3.6 %"` (L88) | **DISCREPANCY (`-0.17` pp):** Yu 2026 Results prose (`PMC13019851.xml`) literally prints `"13,602 (3.6%)"`, an author arithmetic/transcription error relative to `13,602 / 360,451 = 3.7736%`; prior file transcribed `3.6 %` without flagging the ratio mismatch. |
| `40-49` `N_nonchip` point | `82,667.210` (round `82,667`) | `82,667` (L40) | **EXACT MATCH** |
| `40-49` `N_nonchip` range | float `[82,633.51, 82,700.94]`; integer-feasible `[82,634, 82,700]` | `82,634-82,701` (L40) | **ROUNDING DIFF (`+1` upper):** prior rounded `82,700.94 -> 82,701`, but `10,135 / 82,701 = 12.254991%` rounds to `12.25%` (not `12.26%`). |
| `40-49` `N_chip` point | `1,180.352` (round `1,180`) | `1,180` (L40, L117) | **EXACT MATCH** |
| `40-49` `N_chip` range | float `[1,179.92, 1,180.78]`; integer-feasible `[1,180, 1,180]` (unique) | `1,180-1,181` (L40) | **ROUNDING DIFF (`+1` upper):** prior rounded `1,180.78 -> 1,181`, but `161 / 1,181 = 13.6325%` rounds to `13.63%` (not `13.64%`). Only `1,180` (`13.6441%`) is integer-feasible. |
| `40-49` `N_total` | float `83,847.562`; `round_0 + round_1 = 83,847`; `round(float) = 83,848` | Not tabulated separately; implied `83,848` in L88 (`203,392 - 119,544`) | **1-UNIT ROUNDING CONVENTION:** `round(N_0 + N_1) = 83,848` vs `round(N_0) + round(N_1) = 83,847`. |
| `40-49` prevalence | float `1.407736%` (`1.408%`, `1.41%`); from rounded ints `1.407325%`; bounds `[1.406661%, 1.408811%]` | `1.41 %` (L10), `0.01408 (0.01407-0.01409)` (L40), `1.408 %` (L117) | **EXACT MATCH** (note: `from_rounded_ints = 1.4073%` rounds to `1.407%`, whereas float `1.4077%` rounds to `1.408%`; both round to `1.41%`). |
| `50-59` `N_nonchip` point | `116,080.526` (round `116,081`) | `116,081` (L41) | **EXACT MATCH** |
| `50-59` `N_nonchip` range | float `[116,032.85, 116,128.24]`; integer-feasible `[116,033, 116,128]` | `116,033-116,128` (L41) | **EXACT MATCH** |
| `50-59` `N_chip` point | `3,463.449` (round `3,463`) | `3,463` (L41, L117) | **EXACT MATCH** |
| `50-59` `N_chip` range | float `[3,462.22, 3,464.68]`; integer-feasible `[3,463, 3,464]` | `3,462-3,465` (L41) | **ROUNDING DIFF (`-1` lower, `+1` upper):** prior rounded continuous endpoints (`3,462.22 -> 3,462` gives `488/3,462 = 14.0959% -> 14.10%`; `3,464.68 -> 3,465` gives `488/3,465 = 14.0837% -> 14.08%`). |
| `50-59` `N_total` | float `119,543.975`; `round_0 + round_1 = 119,544`; `round(float) = 119,544` | Implied `119,544` in L88 | **EXACT MATCH** |
| `50-59` prevalence | float `2.897218%` (`2.897%`, `2.90%`); from rounded ints `2.896841%`; bounds `[2.895064%, 2.899373%]` | `2.90 %` (L10), `0.02897 (0.02895-0.02899)` (L41), `2.897 %` (L117) | **EXACT MATCH** |
| `60-69` `N_nonchip` point | `148,208.202` (round `148,208`) | `148,208` (L42) | **EXACT MATCH** |
| `60-69` `N_nonchip` range | float `[148,161.46, 148,254.97]`; integer-feasible `[148,162, 148,254]` | `148,161-148,255` (L42) | **ROUNDING DIFF (`-1` lower, `+1` upper):** `23,491 / 148,161 = 15.85505% -> 15.86%`; `23,491 / 148,255 = 15.84500% -> 15.84%`. |
| `60-69` `N_chip` point | `8,960.343` (round `8,960`) | `8,960` (L42, L117) | **EXACT MATCH** |
| `60-69` `N_chip` range | float `[8,957.94, 8,962.74]`; integer-feasible `[8,958, 8,962]` | `8,958-8,963` (L42) | **ROUNDING DIFF (`+1` upper):** `1,672 / 8,963 = 18.65447% -> 18.65%` (not `18.66%`). |
| `60-69` `N_total` | float `157,168.545`; `round_0 + round_1 = 157,168`; `round(float) = 157,169` | Not printed separately | **1-UNIT ROUNDING CONVENTION** (informational). |
| `60-69` prevalence | float `5.701104%` (`5.701%`, `5.70%`); from rounded ints `5.700906%`; bounds `[5.697969%, 5.704242%]` | `5.70 %` (L10), `0.05701 (0.05698-0.05704)` (L42), `5.701 %` (L117) | **EXACT MATCH** |
| Sum of `N_chip` across 3 bands | float sum `13,604.144` (rounds to `13,604`); **sum of rounded ints `1,180 + 3,463 + 8,960 = 13,603`**; Table 1 = `13,602` | `"CHIP strata sum to 13,604 against 13,602 stated"` (L44); `"carriers 1,180, 3,463, 8,960 (sum 13,604 against 13,602 stated)"` (L117) | **ARITHMETIC PRESENTATION DIFF (`13,603` vs `13,604`):** The three displayed integers `1,180 + 3,463 + 8,960` sum to **`13,603`**, not `13,604`; `13,604` is `round(sum_floats) = round(13,604.144)`. Both are within the `±0.005%` tolerance `[13,600.08, 13,608.21]`. |
| Sum of `N_nonchip` across 3 bands | float sum `346,955.938`; sum of rounded ints `346,956`; bounds `[346,827.83, 347,084.15]` vs Table 1 `346,849` | `346,956 (range 346,828 to 347,084) against 346,849 stated` (L44) | **EXACT MATCH** |
| Pooled under-60 CHIP (`<60`) | float `4,643.801 / 203,391.537 = 2.28318%` (`2.28%`); int sum `4,643 / 203,391 = 2.28280%` | `4,643 / 203,392 = 2.28 %` (L88) | **1-PERSON DENOMINATOR DIFF (`203,392` vs `203,391`):** prior used `round(N_tot_40_49) + round(N_tot_50_59) = 83,848 + 119,544 = 203,392` with `round(N_chip_40_49) + round(N_chip_50_59) = 4,643`; prevalence agrees to `2.28%`. |
| Stratum label consistency inside Yu 2026 | Table S7 says `60-69`; Tables S8 and S9 say `60-70 years old` | Only `60-69` noted | **ADDITIONAL SOURCE NOTE:** Table S8/S9's `60-70 years old` label explains why no age-70 participants are omitted relative to Table 1 (`360,451`). |

## 3. Conclusion of Discrepancy Audit (Descriptive; No Verdict or Status Change)

- Every primary back-calculated prevalence (`1.408%`, `2.897%`, `5.701%`) and rounded stratum count (`82,667 / 1,180`, `116,081 / 3,463`, `148,208 / 8,960`) in `results/unitval_chip_young_facts.md` reproduces independently from the primary `.docx` and XML sources to all reported digits.
- The 6 differences listed above are minor rounding-convention or source-transcription discrepancies (most notably Yu 2026's own `"13,602 (3.6%)"` prose typo vs exact `3.77%`, the `1,180 + 3,463 + 8,960 = 13,603` vs float-sum `13,604` display note, and integer-feasible vs continuous-rounded interval endpoints) and do not alter any of the three age-band prevalence point estimates (`1.41%`, `2.90%`, `5.70%`).
