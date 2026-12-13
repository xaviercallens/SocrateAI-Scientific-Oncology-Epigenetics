# Synthesis: how much of a curated panel's gain do matched random panels reproduce? (D226, D235–D245)

*Written 2026-12-10 by a language model (Claude). Descriptive, post hoc, not a registered test, not reviewed by a human. CPU only.*

**Script:** `sim/random_panel_share_synthesis.py` (self-test 5/5). **Input:** the merged `*_summary.psv` files on `main` (`b7f98ec`); it reads the shares each package reported and recomputes nothing from raw data. **Output:** `random_panel_share_synthesis_20261210.json` and `_rows.psv`.

## What is counted
The cell after `matched_null_share_pct` (or `random_share_pct`): the share of the curated panel's gain that matched random panels reproduce. `100` means random panels do as well as the curated one.
- **Family A (pooled): 48 rows in 12 packages** — D226, D235, D236–D245.
- Listed but not pooled, because they measure something else: **B** geometry nulls (D230, D231: 38 rows), **C** OrgaGemma hypothesis screen (D228: 21 rows).

## Result (family A)
| Quantity | Value |
|---|---|
| Median share over 48 rows | **59.9 %** (quartiles 28.7 % and 89.3 %) |
| Rows with share ≥ 50 % (the repository's flag) | **25 of 48 (52 %)** |
| Rows with share < 35 % | 16 of 48 (33 %) |
| Rows outside 0–100 % | 10 of 48 (21 %) |
| Median of the 12 package medians | 57.8 % |
| Packages whose median is ≥ 50 % | **7 of 12** |

Package medians: D226 100.9, D235 26.7, D236 101.7, D237 49.3, D238 38.4, D239 41.3, D240 50.5, D241 100.0, D242 82.8, D243 109.5, D244 65.1, D245 5.4.

## Reading
- **On average, matched random panels reproduce about 60 % of the curated panels' gain, and in half the rows at least half of it.** The curation adds something, but usually less than half of what is credited to it.
- **The spread is the finding.** Shares run from 5 % (D245) to over 100 % (D226, D236, D243). In six packages the median is at or above 80 % or 100 %; in D235 and D245 it is under 30 %. Whether a curated panel beats random ones depends on the endpoint, not on a general rule.
- **Correction to my own brainstorm:** I wrote "77 to 96 %" from memory of a few packages. The pooled figure is 60 %, with a wide spread.
- **Shares outside 0–100 %** (21 % of rows) occur when the curated gain is close to zero or the random mean beats the curated panel. Medians and fractions are used for that reason; the clipped median is identical (59.9 %).

## Limits
1. **Post hoc and descriptive.** No threshold was fixed in advance; the 50 % line is the repository's earlier flag, used as a reference only.
2. **Rows are not independent.** They share cohorts, panels and endpoints within a package; the package-level figures are the safer reading, and 12 packages are few.
3. **Different panels, endpoints and nulls.** The random-panel matching differs by package (expression, frequency, quintile, frequency and variance), and D244/D245 call the share `random_share_pct`. I did not harmonise them.
4. **Inclusion rule.** Only rows with a metric named as above; a share reported under another name is missing. D235 includes its `delta_…` variants.
5. **Selection:** the packages exist because someone chose to test a curated panel; a missing negative result would not appear here.

## Not done
No recomputation from raw matrices; no weighting by sample size; no check of the packages' own values (each was reviewed in its merge round).
