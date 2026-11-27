# Reproduction index, interpretation and leads for adaptation (release v1.4.0)

*26 November 2026. Prepared by a language model (Claude) at the request of the repository owner; **not read line by line by any person, not peer-reviewed**. The authors' declarations about
their own reading are in `docs/CONTRIBUTION-HUMAINE.md`. Nothing here is medical advice, a treatment recommendation or a clinical claim. Associations in observational data and
model-structure statements are not statements about any person.*

## 1. What this release adds

Since version 3 of the Zenodo record: tests E47 (the cell model with the measured clone growth), the power preflights (E47, weight loss), the **treatment track G-T1 to G-T7**
(what the models can and cannot say about treatments, with known-answer comparisons against published trials), checkpointing and a resilient launcher for long runs, and the ledger
now at 71 computed claims. Read `program/TREATMENT-GOAL.md` first for the treatment track: it states what the models **cannot** do (they cannot rank treatments or say what is best for anyone).

## 2. How to reproduce, in order of cost

1. **Ledger and self-tests (minutes, no data).** `python3 sim/check_ledger.py` must print `VERDICT: ACCEPTED`; every script has `--selftest` (`python3 -P sim/<script>.py --selftest`), for example
   `sim/checkpoint.py`, `sim/gt2_prediction.py`, `sim/gt2_power_preflight.py`, `sim/gt3_aspirin_prediction.py`, `sim/gt7_*.py`, `sim/measured_growth.py`. Levels and environment: `REPRODUCE.md`
   (Python 3.12, `repro/requirements-lock.txt`).
2. **Deterministic model calculations (seconds, no data).** The treatment track: `python3 -P sim/gt2_prediction.py`, `python3 -P sim/gt3_aspirin_prediction.py`, `python3 -P sim/gt7_<key>.py`
   print the logs committed in `results/`. Compare with `diff`.
3. **Real-data analyses (2 min to several hours).** They need the public NHANES files (1999-2014, linked mortality to 2019), and for other tests the files listed in
   `docs/DONNEES-CONSERVEES.md` (GWAS Catalog summary statistics, I-SPY2, clone tables). **Data are not in the repository** (licences, size); the pre-registration of each test and the
   `README.txt` of each data folder give the source address and the fingerprints to compare. Pass the data folder as the first argument, for example
   `OMP_NUM_THREADS=1 PYTHONPATH=<local libs> python3 -P sim/measured_growth.py <NHANES pool folder>` (E47, 192 minutes on 7 processes).
4. **One run only for pre-registered tests.** A registered test runs once; to reproduce it, work on a copy of the repository with the log removed (`docs/TRANSCRIPTS-ET-REPRODUCTIBILITE.md`).
   The E47 log exists twice by disclosure: `results/measured_growth_log_interrupted.txt` (session lost before the ratio was printed) and `results/measured_growth_log.txt` (amendment of iteration 81).
5. **Long runs.** Use `sim/checkpoint.py` (per-world resumable cache, same seeds give the same numbers) and `sim/run_resilient.sh NAME MAX_RESTARTS -- command` (lesson LL-7 in `LL.md`).

Order of the repository's own procedure: `program/LOOP.md`, `program/LOOP-TREATMENT.md`, `program/LOOP-GT7.md`; each test: pre-registration (`protocol/PREREG-*.md`, committed alone) before script,
script with self-test, independent audit, one run, amendments in `protocol/AMENDMENTS.md`, ledger rows. The commit order is the evidence.

## 3. Headline results and how to read them

- **Cell-level model C2 (two-stage clonal expansion; smoking multiplies clonal growth g by about 1.25).** Fitted g is 0.088 per year (1999-2004) and 0.0906 on the pooled sample (E47, C-068). It predicts later waves
  within about 6 % (observed/expected 0.937 [0.853, 1.018], E21). **E47: the growth of blood clones measured in two public tables (0.069 per year) cannot replace the fitted g** (likelihood ratio 18.64 against 3.84; values of g not rejected 0.081 to 0.102).
  Reading: the two quantities differ; this says nothing about whether either measurement is wrong, since blood-clone growth need not apply to precursors of solid tumours.
- **Immune control.** Lymphopenia carries a cancer-death excess in the tail, not along a line (E42, 1.59); genetically higher lymphocyte counts are not protective (E46, refuted); depressive symptoms move lymphocytes very little (E45).
  Tissue topology of T cells adds nothing beyond density (E50, refuted for HR of 1.25 per SD or more).
- **Many candidate factors fail.** Epigenetic measures, disruptor mixtures, gamma-GT, the 32-marker panel and several others did not pass their pre-registered bars (E11, E18, E34, E35, E37). Refuted means "no effect as large as the registered one", not "no effect".
- **Treatment track (G-T1 to G-T7).** A growth-only reading with a fixed 5-year lag predicts that about 80 % of the smoking excess remains 10 years after stopping (published 36.9 %, C-069) and an aspirin cancer-death OR of 0.925 from year 5 (published 0.63, C-070).
  Ten extensions with at most two extra numbers (seven in rounds 1-2, three in round 3) were fitted to six calibration targets and read once on three held-out targets: **none survives** (C-071, C-072). One round-3 form (`logage`, decay rate falling with attained age) lands inside all three held-out targets but is a descriptive curve chosen after the earlier failures were known (see `docs/GT7-SYNTHESIS.md`). The published curves seem to want a longer tail that grows with age at stopping and a deepening of the aspirin
  effect over time, which none of these single-pool forms produces. This is a statement about model structure, not about any drug or person.
- **Honesty limits.** Many logs were produced by scripts and critiqued by language-model agents only; held-out targets in G-T7 are few and partly declared after seeing earlier failures; E17's years-since-quitting readout was already seen; the NHANES outcome is cause-of-death group, with no cancer site and no treatment variable.
