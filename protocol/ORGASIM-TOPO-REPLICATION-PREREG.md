# Pre-registration (DRAFT): replication of the D234 colorectal P1 hint on two independent cohorts

Written 2026-12-12 by a language model (Claude), before any test statistic of these cohorts was computed. Not human-checked.
**Status: drafted for owner review, not registered, not run.** Registered when the owner merges the pull request.

## Owner's words
2026-12-12: « Fais les 2 » (the GPU test and the D234 colorectal replication); earlier: small gains count, lenient first step, never loosen a rule after a result.

## Question
The registered phase 2 (`ORGASIM-TOPO-PHASE2-PREREG.md`, result PR #382) had 0 of 6 primary tests pass. One hint: **P1 in `coadread_dfci_2016`** (cutting the weakest-curvature edges drops the algebraic connectivity more with Ricci curvature than with unweighted edge betweenness), one-sided p 0.0116, BH q 0.070. A hint needs a replication on new cohorts, registered first.

## Cohorts (fixed now)
- `crc_sysucc_2022` (cBioPortal, Colorectal Cancer, SYSUCC ChangKang Project, Nat Commun 2022): 1,015 patients with mutation data.
- `coadread_tcga_pan_can_atlas_2018` (TCGA PanCancer Atlas colorectal): 534 sequenced patients.
Both are independent of `coadread_dfci_2016`, `bll_target_gdc` and `ccrcc_sjuh_2023`. Only counts and matrix sizes were looked at (to check that the fetch works): no test statistic, no gene-level value read. (`crc_msk_2017`, 1,099 patients, median 7 non-synonymous mutations, a targeted panel, is **not** used.)

## Test (one family of two)
**P1 only**, exactly the phase-2 definition and code (`sim/run_d234_phase2.py`, sha256 `b2d3dd31c1122f42701cd8dc4bb36663aac69a65a974162136c36d1028e7f98b`, unchanged; 10,000 bootstrap draws; seeds as in the script: cohort order gives seeds SEED+1000 and SEED+2000). A cohort **replicates** if the one-sided bootstrap p is at most 0.05, the 95 % interval is above 0, and the BH q over the two P1 p-values is at most 0.05. P3 is computed by the same code and reported as descriptive; it is **not** tested.
- The inline reproduction gate of phase 2 runs first (same tolerances); if it fails nothing is queried.
- Panel rule, graph rule, split: unchanged from phase 2. If a cohort has under 30 genes with enough mutations, it is reported NOT_EVALUABLE for P1 (as ccrcc was), without changing the rule.

## Power (stated, not a planning value from data)
Phase-2 simulation, planted effects chosen by the writer: power 0.92 at n 1,000, 0.74 at n 600. SYSUCC is in the strong range; TCGA (534) is a bit below the weak one: a null there is weak evidence. The effect size of the hint is itself an estimate from one cohort and likely inflated (winner's curse).

## Run (after merge)
`python3 -I -B sim/run_d234_replication.py --run-replication --confirm-owner-authorized-holdout --repro-passed --out-json OUT.json` from a frozen copy of `main`, timeout 8 h, stage lines and per-cohort partial saves as in phase 2. One run, never re-run, reported as obtained.
