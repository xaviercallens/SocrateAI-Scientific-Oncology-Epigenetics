# Estimates written before the version-3 run (2026-12-05, about 07:00 UTC)

Written by a language model (Claude). Not human-checked. No model call and no GPU:
computed on CPU from the 19 K562 rows of the DRAFT calibration (`calib_993b01b`),
cut to 250 genes, with the frozen `6082d7c` code. The rules are unchanged.
Scripts: `t4_v3_pre_run_estimates_20261205.py`, `t4_v3_pre_run_checks_20261205.py` (paths local to the T4 machine).

## Computed
- Meaningless rows relabelled as OR1A1 / knockdown (16 distinct rows, 240 ordered
  pairs): R4 passes 0.8% (2 pairs), R3 12.5%, R1-signs 18.8% (3 of 16 distinct rows;
  3 of 19 rows), all three 0.4%. All four required genes higher in the first row: 12.5%.
- Whole-run pass over 3,360 relabelled triples: 15 (0.45%). The triples are not
  independent and rest on 2 R4 passes; read it as roughly 0.1% to 3%.
  Quantiles used 14-17 rows, not 19, and the third row of a triple stays inside p.
- It does not cover passing by echoing the prompt: the KLF1 sentence names HBG1 and GYPB.
- Speed 6.6 tokens/s on long generations: 23 rows x 700 tokens is about 41 min plus loading.
- Rows reaching 250 distinct genes: 19 of 19.
- The 6 correlations between 4 repeats: 0.325 to 0.522; draft rho_null 0.089.
- Draft lowest free memory outside the 05:00 intrusion by the other job: 2,815 MiB
  (1,097 MiB once that job had started).

## Judgement, not measured
- Run completes cleanly: about 85%.
- Abandonment criterion not triggered, given completion: above 90%.
- Run verdict PASS: about 15% (could reasonably be 5% to 30%).
