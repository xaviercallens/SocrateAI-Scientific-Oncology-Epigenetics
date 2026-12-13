# Pre-registration (DRAFT): matched-random-panel null of the D234 P1 difference, in the two replication cohorts

Written 2026-12-12 by a language model (Claude), before this null was computed. Not human-checked.
**Status: drafted for owner review, not registered, not run.** Registered when the owner merges the pull request.

## Why this test (chosen by the main session as the best CPU test, owner's « choisis le meilleur »)
The replication of P1 (#412, result #414) passes in SYSUCC (+0.343) and TCGA (+0.034). Its panel is the 30 most frequently mutated genes, dominated by very large genes (TTN, MUC16, SYNE1, RYR2). The descriptive P2c null of the same run (connectivity drop of the curated panel against 200 frequency-matched random panels) gave SYSUCC p 0.005 but TCGA p 0.18. Neither null touches the **P1 difference itself** (curvature minus betweenness drop). This test does, so that the replication is read against a chance baseline of the same kind (LL-16), not left as a graph statement alone.

## Design (fixed now)
- **Cohorts:** `crc_sysucc_2022`, `coadread_tcga_pan_can_atlas_2018` (same data, same fetch as #412; no new data).
- **Observed:** the registered P1 difference on the curated top-30 panel selected on half A (reproduces +0.3427 and +0.0340; if it does not, the run stops and reports the mismatch).
- **Null:** B = 200 frequency-matched random 30-gene panels per cohort (the phase-2 sampler `_sample_ll16_matched_panel`, disjoint from the curated panel, zero duplicates), each scored by the same P1 function (edges selected on half A, difference measured on half B). Seed `20261212` plus the sum of the cohort name's character codes.
- **Statistic:** empirical one-sided p = (1 + number of null differences at least as large as the observed) / (B + 1). Also reported: null mean, sd, max, share above observed.
- **Reading rule, written now (descriptive, no pass/fail):** p at most 0.05 in a cohort = the curated panel's P1 difference exceeds what frequency-matched random panels give; above 0.05 = the replication in that cohort is not distinguishable from a generic property of frequent-gene graphs. The result qualifies the reading of #414; it does not change #414's registered verdict.
- **Limits:** frequency matching only (not gene length or burden); the top frequency bin has about 100 donor genes, so random panels are the next most frequent genes, not matched to the very top; one run, never repeated.

## Run (after merge)
`python3 -I -B sim/run_d234_p1_panel_null.py --run --out-json OUT.json` from a frozen copy of `main`; CPU only; expected about 12 s per panel, about 80 minutes in total; partial save per cohort.
