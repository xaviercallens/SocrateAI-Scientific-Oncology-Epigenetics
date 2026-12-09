# Pre-registration: enhancer methylation versus random CpGs on two GEO EPIC cohorts (from D219)

*Committed under `protocol/` by the owner's decision of 2026-12-09 ("oui D219 devient un protocole sous protocol/"). Text written by a language model (Claude) from the merged package `D219` (`results/ext_d219_preregistration_geo_epic_n400_enhancer_01_2.json`), which was drafted by a writer model. Not reviewed by a human beyond the owner's decision to adopt it.*

## Status

- **Run on 2026-12-09 by `D226` (merged, PR #325).** Before the run, no beta matrix had been read for any outcome; the sample lists and probe lists were fixed from GEO metadata and the GPL21145 annotation only (`D215`, `D219`). Result: meningioma `GSE183647` FAIL (`p_emp = 0.942`); paediatric AML `GSE190931` meets the sole primary criterion (`p_emp = 0.000999`, the floor) with a matched-null share of `96.7 %`. The question, threshold and frozen core below were not changed by the run. The run took place without a recorded owner word on its window (see `protocol/AMENDMENTS.md`, 2026-12-09).
- The question, the threshold and the matched null below are frozen. Any change is an amendment in `protocol/AMENDMENTS.md`, dated, made before the data are read.
- Before the run, the preflight rule (`protocol/POWER-PREFLIGHT.md`) applies: power was simulated in `D215` and `D219` under assumptions (paired correlation `0.70`, random-CpG baseline AUROC `0.70`); that is a calibration, not a result.
- The two cohorts are two different tumours: no pooling, no joint test.

## Question (primary)

Within each single-tumor cohort separately (zero pooling), do autosomal EPIC probes annotated to regulatory enhancers/DMRs (Phantom5_Enhancers OR 450k_Enhancer==TRUE OR DMR) achieve higher held-out biological-class AUROC than 1:1 CpG-island-stratum-matched random non-enhancer autosomal CpG sets under identical L2 logistic regression (C=1.0, training-only standardization, zero test tuning)?

## Decision rule (sole primary criterion)

- One-sided empirical permutation `p_emp = (1 + count(AUROC(Rand_b) >= AUROC(Enh))) / (B + 1) <= 0.01`, `B = 1,000`, floor `1/1001 = 0.000999`, per cohort.
- Two cohorts: Bonferroni family-wise `0.02`.
- Classifier: L2 logistic regression, `C = 1.0`, standardisation on the training fold only, no tuning on the test set.
- Diagnostic required by instruction `12-4` (descriptive, not a second primary): matched-null share in percent, `100 * (mean AUROC of the random sets - 0.5) / (AUROC of the enhancer set - 0.5)`, **flagged when `50.0` or above** (the random sets reproduce at least half of the enhancer advantage). *Corrected on 2026-12-09, after the run: the text had said "below `50.0`", a transcription error from `D219`; low is the favourable reading, as in `D214`, `D222`, `D223`, `D228`. See `protocol/AMENDMENTS.md`.*
- A cohort whose design cannot be run as written is reported "not evaluable", not as a pass or a fail.

## Frozen specification

The specification below is the canonical core of `D219`; its SHA-256 over `json.dumps(core, sort_keys=True, separators=(",", ":"))` is `819996ad253c5dac72ebdb3adb212bfb1b7e98dffdd5d0f267a9bbe87e7414c4` (checked against the package: equal).

```json
{
  "classifier": {
    "C": 1.0,
    "model": "L2_LogisticRegression",
    "standardization": "train_fold_only",
    "test_tuning": 0
  },
  "cohort_split_hashes": {
    "gse183647_hku_train_sha256": "d78cd9b30f94527a384e43cb89e9a040b0609eab37c518c7428ad4a8064ab66d",
    "gse183647_ucsf_test_sha256": "3e2d57cd408c06726d84585cd1c88e5eded851d5121e51fcd395b309fa83b022",
    "gse190931_cv5_seed20261209_sha256": "86bd9b70f6c9ab5c91d61a25663515d008db8aa026d647e33a08bb30092a0f40",
    "gse190931_diag_sha256": "01ffca4371e8c226b18f6f7505eec958124504ecb5182959b97776d686ed08d5",
    "gse190931_relapse_excluded_sha256": "9c3ae4ecebfba1bde53231c7776ce1e3d4bb5b49b3e82428444e1baf02b383de"
  },
  "cohorts_separate_zero_pooling": [
    "GSE183647_meningioma",
    "GSE190931_pediatric_AML"
  ],
  "gpl21145_probe_hashes": {
    "autosomal_cg_sha256": "4b9b1cdcc53463a8d6965f46b3816f4640e4f9127d2c86fb7ea7583b76f945d7",
    "enhancer_dmr_union_sha256": "5ef19129f63b6621688cd60e0a35e1f9db78316a3b05cbbcd2bb9aaae32aebda",
    "non_enhancer_control_sha256": "fff49732b71ec3f7455e9df6bea48c8461aa3a8715dc84133721eed918e3f760"
  },
  "platform": "GPL21145",
  "primary_question": "Within each single-tumor cohort separately (zero pooling), do autosomal EPIC probes annotated to regulatory enhancers/DMRs (Phantom5_Enhancers OR 450k_Enhancer==TRUE OR DMR) achieve higher held-out biological-class AUROC than 1:1 CpG-island-stratum-matched random non-enhancer autosomal CpG sets under identical L2 logistic regression (C=1.0, training-only standardization, zero test tuning)?",
  "primary_threshold": {
    "alpha_per_cohort_one_sided_p_emp": 0.01,
    "b_permutations": 1000,
    "bonferroni_fwer_across_2_cohorts": 0.02,
    "perm_floor": 0.000999000999000999,
    "sole_primary_pass_criterion": "one-sided empirical permutation p_emp = (1 + count(AUROC(Rand_b) >= AUROC(Enh))) / (B + 1) <= 0.01"
  }
}
```

## Where the numbers come from

- GEO series matrices `GSE183647` (565 samples) and `GSE190931` (1,048 samples; 854 diagnosis, 194 relapse excluded), recounted at source by round `REV-2026-12-09-03`.
- Annotation `GPL21145`: 845,327 autosomal cg probes; 82,737 enhancer or DMR, 762,590 non-enhancer (`D219`, verifier PASS, live).
- Calibration: `D219` simulated null Type-I rates `1.5%` and `1.0%`.

## What this protocol cannot show

Association between methylation at enhancers and a class label in these two cohorts, nothing causal and nothing clinical. A pass would justify a replication on a third cohort, not a claim.
