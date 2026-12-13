# D234 P1 on a third cancer type (breast, `brca_tcga_gdc`): **FAIL** (2026-12-13)

*Written 2026-12-13 by a language model (Claude), not human-checked. Research only, no clinical statement. Numbers are the script's output, read once after the run ended.*

**Post-hoc check script:** `sim/posthoc_d234_p1_third_cancer_edges.py`.

**Rule:** `protocol/D234-P1-THIRD-CANCER-PREREG.md` (sha256 `f2114d3d…`), `AMENDMENTS` entry of 2026-12-13, both committed and pushed (`a2d2bf0`) before the run. **Run:** `python3 -I -B sim/run_d234_p1_third_cancer.py --run …` from a frozen copy of `a2d2bf0` (script sha256 `577dc038…`, phase-2 script unchanged `b2d3dd31…`), 06:28 to 07:04 UTC, exit 0, **one run, one analysis**. Inline reproduction gate passed (the simulated values equal those of the colorectal replication log). Integer-cost fallbacks in the curvature computation: 0. Result file sha256 `a439cf20…`. Cohort: 965 sequenced patients x 500 genes, data sha256 `46c075d8…`.

## Verdict under the registered rule: **FAIL**
Rule: one-sided bootstrap p at most 0.05 and 95 % interval above 0 (10,000 draws, seed 20261210234).

| Cohort | Patients | Difference (curvature minus betweenness drop) | 95 % interval | p | Result |
|---|---|---|---|---|---|
| `brca_tcga_gdc` | 965 | **0.000** (drop 0.000 vs 0.000; half-B connectivity 0.237) | [0.000, 0.000] | 1.0 | **FAIL** |

Colorectal, for comparison (same rule): SYSUCC +0.343, TCGA +0.034, both PASS.

## Matched random-panel null (descriptive, rule written before the run)
200 random 30-gene panels matched on half-A mutation frequency (5 quintile bins) and coding length (3 tertiles; Ensembl REST release 116, canonical translation; 500/500 genes with a length): null mean -0.0003 (sd 0.0050, max 0.014); 139 of 200 at least as large as the observed 0.000; **empirical p 0.70 -> NOT_DISTINGUISHABLE_FROM_MATCHED_PANELS**. Match: 4,800 genes in the exact cell, 1,200 from the nearest cell (fallback share 0.20, under the 0.5 "matching weak" flag). Mean log length: curated 7.86, null 7.90 (matched). Mean half-A frequency: curated 0.079, null 0.028 (**not** matched at the top: as stated in advance, the top bin holds the next most frequent genes, not genes as frequent as PIK3CA or TP53).

## Reading (written after the verdict; not part of it)
- **Why the difference is exactly zero.** Both cut rules pick edges on half A, then measure the connectivity drop on half B. In this cohort, **none of the 5 distinct edges selected on half A (curvature: TP53-USH2A, TBX3-CUBN, PIK3CA-TTN; betweenness: PIK3CA-TTN, ABCA13-MAP2K4, MAP3K1-ADGRV1) is an edge of the half-B graph** (checked post hoc by recomputing both half graphs from a re-fetch with the same data sha256; half A has 119 edges, half B 205). Removing absent edges changes nothing, so both drops are 0, every bootstrap difference is 0, and p = 10,001 / 10,001 = 1.0. The FAIL is a failure of the half-A edge choice to carry over to half B, not a measured reversal of the colorectal direction.
- Breast tumours carry fewer mutations: outside PIK3CA (0.35) and TP53, the panel genes are mutated in 3.5 % to 5 % of half A (median 4.6 %), so the co-occurrence edges at threshold 0.08 rest on a few patients and are not stable between halves. This was named as a limit in advance ("part of what is tested, not a reason to change the rule").
- The degree-matched random-edge secondary is consistent: random 3-edge cuts of half-B edges drop connectivity by 0.034 on average, the selected cuts by 0 (p 1.0).
- So P1, replicated in two colorectal cohorts, **does not transfer to this breast cohort** under the registered test. Whether it would hold in another high-mutation-burden cancer (lung, melanoma) is untested; that would be a new registered test, not a re-run of this one.

## Limits
- One cohort of one other cancer type; one run; no threshold, seed, gene count or cohort changed or tried afterwards.
- Statement about graph structure in mutation data only; nothing on survival, treatment or any clinical use.
- The post-hoc edge check above was not in the rules; it explains the zero, it does not change the verdict.
- Interpreter: system `python3` (numpy 2.3.5), the one used for the colorectal runs, chosen for comparability (stated in the rules file).
