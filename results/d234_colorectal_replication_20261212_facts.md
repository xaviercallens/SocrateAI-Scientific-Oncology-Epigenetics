# D234 colorectal replication of P1: PASS in both independent cohorts (2026-12-12)

*Written 2026-12-12 by a language model (Claude). Not human-checked. Research only, no clinical statement. The numbers are the script's output, read once after both cohorts finished.*

**Rule:** `protocol/ORGASIM-TOPO-REPLICATION-PREREG.md` (merged, #412), `AMENDMENTS` entry of 2026-12-12. **Run:** `python3 -I -B sim/run_d234_replication.py --run-replication --confirm-owner-authorized-holdout --repro-passed` from a frozen copy of `main` (`df1afdc`), script sha256 `348b5f96…`, phase-2 script unchanged (`b2d3dd31…`), 14:07 to 14:51 UTC, exit 0, **one run**. The inline reproduction gate passed. Integer-cost fallbacks in the flow computation: 0 in both cohorts.

## Verdict under the registered rule: **2 of 2 replicate**
Rule: one-sided bootstrap p at most 0.05, 95 % interval above 0, BH q over the two P1 p-values at most 0.05 (10,000 draws).

| Cohort | Patients | Drop difference (curvature minus betweenness) | 95 % interval | p | q | Result |
|---|---|---|---|---|---|---|
| `crc_sysucc_2022` | 1,015 | **+0.343** (algebraic connectivity drop 0.485 vs 0.142) | [+0.227, +0.442] | 0.0001 | 0.0002 | **PASS** |
| `coadread_tcga_pan_can_atlas_2018` | 534 | **+0.034** (0.214 vs 0.180) | [+0.004, +0.118] | 0.0002 | 0.0002 | **PASS** |

Original hint (`coadread_dfci_2016`, phase 2): difference +0.216, p 0.0116, q 0.070.

## Reading
- The direction of the phase-2 hint **holds in two new cohorts**, under a rule written before the run. A hint became a replicated pattern for P1.
- **Effect size is very uneven**: large in SYSUCC (+0.343), small in TCGA (+0.034, the interval's lower end is +0.004, just above 0). The TCGA cohort was the underpowered one (n 534); its pass is real under the rule but fragile.
- Degree-matched random-edge null (secondary, descriptive): the curvature-selected cut drops connectivity far more than random cuts of matched degree (null mean about 0.004 to 0.009 against 0.485 and 0.214; empirical p 0.005 in both).
- **Random-panel null (P2c, descriptive, already inside this run; this paragraph corrects my first draft, which said it was not run).** The curated 30-gene panel's connectivity drop under curvature cuts, against 200 frequency-matched random 30-gene panels: **SYSUCC 0.485 against a null mean 0.097 (sd 0.089), empirical p 0.005, matched-null share 20 % (below the 50 % flag)**; **TCGA 0.214 against 0.075 (sd 0.115), empirical p 0.18, share 35 %**. So in TCGA the curated panel is **not** distinguishable from matched random panels on this quantity: the TCGA replication of P1 is a statement about this graph under the registered test, not evidence that the curated genes matter.
- **What this does not say.** P1 compares two ways to choose edges to cut in a 30-gene mutation co-occurrence graph (the most frequently mutated genes, e.g. TP53, APC, TTN, KRAS, MUC16). It is a statement about graph structure, not about survival or treatment: the secondary survival-type quantity is about 0.003 and -0.0001. The panel is dominated by very large genes (TTN, MUC16, SYNE1, RYR2), so part of the structure may reflect mutation burden and gene length. P2c matches panels by frequency only; a null of the **P1 difference itself** (curvature minus betweenness) over matched random panels has not been computed.
- **P3 (descriptive, not tested):** SYSUCC p 0.0 with all bracket conditions met; TCGA p 1.0 (no gain). Not part of the verdict.

## Limits
- Two colorectal cohorts of the same cancer type; a different cancer type is the next step. The cohorts are public and were unseen by this analysis, but they overlap in genes with the phase-2 panel by construction.
- One test of the family (P1); no threshold or rule was changed; nothing was re-run.

## Corrections after review
Written 2026-12-12 by the main session. First draft said the random-panel null had not been run; it had (P2c, above, in the same result file). The reading of TCGA is weaker than first written. No number of the run changed.
