# Auto-research round on the CellGemma blend: three candidate improvements, short budget (EXPLORATORY, not registered)

*Written 2026-12-12 by a language model (Claude). Not human-checked. **Exploratory: these numbers are hypotheses for the next registered test, not verdicts.** Owner's brief (2026-12-12): try the three ideas for a short time in the auto-research style, then select the best; a small gain counts; models will evolve; even general knowledge from the model has value as a quickly available data source.*

**Method (fixed before the run, one pass):** arrays captured from the registered analyses on COPIES of the run folders (`sim/blend_autoresearch_capture.py`; nothing in a run folder was touched), then variants explored on CPU (`sim/blend_autoresearch_explore.py`). One metric: per knockdown, gain = r(blend, measured) - r(leave-one-out mean, measured), mean over knockdowns, bootstrap 95 %. The blend weight is chosen by **2-fold cross-validation over knockdowns** and the gain reported is the held-out one. Datasets with stored arrays: HepG2 (152 knockdowns) and Jurkat context run (152). K562, CD4+ and iPSC were not re-captured (different analysis code); their registered results are quoted.

## Candidate 2: blend on HepG2
- Held-out gain **+0.0016** [+0.0003, +0.0030], chosen w about 0.1. In-sample by weight: 0.05 +0.0012; 0.1 +0.0016; 0.2 +0.0010; **0.3 -0.0005**; 0.5 -0.0043. So the idea of w = 0.3 is **not** supported on HepG2 (it was the K562 optimum); 0.1 to 0.2 is. A real but very small gain, on a screen the model has probably seen.

## Candidate 1: condition on several control cells (existing data, no new GPU)
- Jurkat context run, held-out gain with the model built from **3 contexts**: **+0.0144** [+0.0072, +0.0218] (w 0.3 to 0.5); from **1 context**: +0.0110 [+0.0052, +0.0170]; with the first-run decodes: +0.0142. Three contexts beat one by about +0.003, consistent with the registered finding (+0.0145 model vs mean shift). In-sample by weight on Jurkat: 0.1 +0.0084; 0.2 +0.0129; 0.3 +0.0149; 0.5 +0.0150; 0.7 +0.0129.
- Not tested on unseen cells (CD4+, iPSC): that needs a new GPU run (about 2.8 h for 40 knockdowns at 2 extra control cells each).

## Other levers tried on the same arrays (cheap)
- Amplitude calibration of the model signature, and removing its part aligned with the observed mean: **no gain over the raw blend** (HepG2 +0.0016 each; Jurkat +0.0145 and +0.0136).

## Candidate 3: replicate the D234 colorectal hint
- Feasibility only (no run): independent colorectal cohorts exist on cBioPortal (e.g. `coadread_tcga_pan_can_atlas_2018` 594 samples, `crc_sysucc_2022` 1,015, `coadread_cass_2020` 146, `crc_msk_2017` 1,134 on a targeted panel). The most natural independent exome-wide replication is TCGA PanCancer Atlas. It needs the D234 script to accept the new cohort and a registration first (days, CPU only).

## Selection (a hypothesis to register, not a result)
**Validation-gated blend with several control contexts.** Use 3 control contexts per knockdown, and set the weight by cross-validation on the knockdowns of the target dataset; where the model does not help on the validation half (the CD4+ and iPSC pattern), the rule picks w = 0 and does no harm; where it helps (Jurkat, K562, HepG2), it gives +0.002 to +0.015. A fixed w = 0.2 is positive on both datasets here (HepG2 +0.0010, Jurkat +0.0129) as a default when there is no validation set.
Why this one: it is the only candidate that is positive on both datasets, it needs no new data, and it protects against the failure seen on unseen cells. Its claim on unseen cells (does 3 contexts help there?) is **untested**.

## Limits
- Same knockdowns used to choose and to evaluate the variant family; the cross-validation protects the weight, not the choice among five variants. A registered confirmation on new knockdowns is needed before any claim.
- HepG2 and Jurkat are lines the model has probably seen. On CD4+ and iPSC (registered), the blend lost; the gain is not shown to be knowledge about unseen cells.
- Selection among three candidates with partial data; candidate 1 untested on unseen data; candidate 3 not run.
