# D234 registered run: OrgaSim-Topo phase 2 on three cohorts (2026-12-10)

*Written 2026-12-10 by a language model (Claude). Not reviewed by a human. The numbers are the script's output, read once after all three cohorts finished.*

**Run:** `python3 -I -B sim/run_d234_phase2.py --run-registered --repro-passed --confirm-owner-authorized-holdout` from a frozen copy of `main` (`368cfcb`), script sha256 `b2d3dd31c1122f42701cd8dc4bb36663aac69a65a974162136c36d1028e7f98b`, started 19:59 UTC, exit code 0, about 17 minutes of computing after the reproduction gate. Run once. The first attempt (script `81a08ebf…`) hung and produced nothing (`protocol/AMENDMENTS.md`, "D234: the first registered run did not finish"). Result file `orgasim_topo_phase2_d234_20261210_result.json` (sha256 prefix `299c55eb74ac3fb3`), log `…_log.txt`.

## Verdict under the registered rule
**0 of 6 primary tests pass** (rule: one-sided half-B bootstrap p ≤ 0.05 with a 95 % interval above 0, **and** BH-FDR q ≤ 0.05, over P1 and P3 in the three cohorts). The reproduction gate passed inline (type I 0.03 and 0.02; power 0.74 and 0.915 against 0.74 and 0.92).

| Test | p (one-sided) | Interval above 0 | BH q | Pass |
|---|---|---|---|---|
| bll_target_gdc P1 | 0.542 | no | 1.000 | no |
| bll_target_gdc P3 | 1.000 | no | 1.000 | no |
| coadread_dfci_2016 P1 | **0.0116** | yes | **0.070** | no |
| coadread_dfci_2016 P3 | 1.000 | no | 1.000 | no |
| ccrcc_sjuh_2023 P1 | 1.000 | no | 1.000 | no |
| ccrcc_sjuh_2023 P3 | 1.000 | no | 1.000 | no |

## Reading, by cohort
- **coadread_dfci_2016 (the one signal).** Cutting the weakest curvature edges drops the algebraic connectivity λ2 by 0.217 with Ricci curvature (ORC) against 0.0008 with unweighted edge betweenness (difference 0.216, bootstrap SE 0.061, p = 0.0116, interval above 0). After correction for six tests q = 0.070, above the registered 0.05. **It does not pass.** The rule is not changed after the result.
- **bll_target_gdc.** Half B has λ2 = 0.0002: the graph is almost disconnected, and both drops are of the order 1e-9. P1 carries no information here (p = 0.54). P3: the width ratio is 0.0014 above the marginal, the Winkler score improves, but no test of the width gain is significant (p = 1.0).
- **ccrcc_sjuh_2023: panel of 12 genes, not 30**, as recorded in `AMENDMENTS` (#380). ORC and betweenness give exactly the same drop (difference 0.0), so P1 cannot separate them; P3's bracket check fails (`bracket_ok` false, no estimate). P2c is skipped (`SKIPPED_INSUFFICIENT_DONOR_GENES`), as written. Reading rule followed: reported as obtained, nothing dropped or re-run.
- **P3 in all three cohorts:** the bootstrap p is 1.0 (the matched-width effect is on the wrong side of zero); the model does not narrow the intervals in any cohort under the registered test.
- **P2 (descriptive):** P2a and P2b have no data modality in these cohorts (`NO_SAMPLE_EXPRESSION_MODALITY`, `NO_MULTIOMIC_STALK_MATRIX`); P2c is run only where it can be, and skipped in ccrcc.

## The correction in use
Integer-cost fallbacks in the flow computation: **2 in bll_target_gdc, both on edge 0-25** (two evaluations of the same edge, with 15 and 13 sources), 0 in the other cohorts. This is the edge found in the diagnosis; no other edge needed it. The fallbacks are recorded in the result file.

## Limits
- One signal in one cohort (P1 in coadread) with q = 0.070: a hint, not a finding; it would need a replication on a new cohort, registered first.
- Two of the three cohorts are degenerate for these tests (nearly disconnected graph; 12-gene panel). The family has 6 tests, but the informative ones are fewer.
- Nothing was re-run, and no threshold or panel rule was changed after seeing the result.
