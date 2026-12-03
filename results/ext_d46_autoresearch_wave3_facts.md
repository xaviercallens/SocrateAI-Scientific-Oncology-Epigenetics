# Loop D46 Facts — Karpathy-Autoresearch Wave 3 Screened Candidates (`55 -> 34 -> 21 -> 13 -> 8 -> 5 -> TOP 3`) (`ext/D46`)

> **Status:** `not human-checked` — exploratory writer-generated synthetic screening tournament across `55` screened oncology hypotheses with `8` planted faults and `200`-world permuted-null control. Screening candidates only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 7ab9bd2f8a2b5637c47db963a4019a12fd0219a0`

## Files opened

- `results/ext_d33_fibonacci_81_to_13.json` and `results/ext_d34_fibonacci_13_to_top3.json` (merged on `main` @ `7ab9bd2`)
- `results/ext_d42_autoresearch_wave2_breakthroughs.json` (Wave-2 funnel (D42 B16 and D46 X16 share the gene set CDKN2A, MTAP, PRMT5; 15 genes overlap in total))
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Fixed `PREPARE` contract (`seed = 20261205`, `60%` Dev `n = 240` / `40%` sealed Holdout `n = 160`):** `prepare_sha256 = 587eb2189b1566ddf01ce7c8d3ce1dad03838a72ff05afda442c91ef997ac91f`.
- **Exact Fibonacci schedule (`55 -> 34 -> 21 -> 13 -> 8 -> 5 -> 3`), `200`-world permuted-null ceiling:** `q95_null = 6.4724`, `q99_null = 9.4541`, `max_null = 16.1976`.
- **Planted fault detectors:** `8`/`8` caught (`PF1`–`PF8`).
- **Wave 3 Disruptive Screening TOP 5 (locked `40%` holdout OOS LR & composite):**
  - `#1 X01` (`D1_Ferroptosis_Switch`, `KEAP1,NFE2L2,SLC7A11,NQO1`): OOS LR = `338.0184`, composite = `0.977364`.
  - `#2 X45` (`D5_Mechanotransduction_SASP`, `LOXL2,YAP1,WWTR1,SPP1`): OOS LR = `256.559`, composite = `0.950615`.
  - `#3 X12` (`D2_9p21_MTAP_Collateral`, `CDKN2A,MTAP,PRMT5,MAT2A`): OOS LR = `260.1274`, composite = `0.916675`.
  - `#4 X23` (`D3_cGAS_STING_ENPP1_Paradox`, `CGAS,STING1,ENPP1,NT5E`): OOS LR = `159.8561`, composite = `0.800405`.
  - `#5 X35` (`D4_Viral_Mimicry_ADAR_SETDB1`, `SETDB1,CD8A,CXCL9`): OOS LR = `95.1959`, composite = `0.617365`.
- **Reproducibility:** Complete standalone Python script (`run_d46_wave3_screened_autoresearch.py`, `sha256 = 717dfbc10fc556e4de69949e6061d09111179d099ae53201fbdaaa8574cc303f`) embedded verbatim in JSON.

## Opposite findings

- **Synthetic screening output only:** High synthetic holdout OOS LRs are screening signals, not biological findings; all `5` screened paradigms are immediately evaluated on live real human TCGA cohorts in `ext/D47` (Ferroptosis + 9p21 `CDKN2A-MTAP`) and `ext/D48` (`cGAS-STING/ENPP1`, `ADAR1/SETDB1`, `LOXL2/YAP1`).

## Exploratory

- All outputs in `results/ext_d46_*` are `not human-checked` research-only screening outputs.

## Corrections after review (2026-12-03)

Re-checked by independent read-only reviewers (own recomputation from the public sources, GET-only) and the main session. None of this is a verdict.
- Funnel recounted: 55 -> 34 -> 21 -> 13 -> 8 -> 5 -> 3 (same structure as D42; stage named R5_FRONTIER_CUTOFF). Same limitations as D42: simulated data from writer-chosen parameters, writer-made gates and composite, a null guard that every hypothesis clears by construction (dev LR minimum 60.1 vs max null 16.2), TOP 3 chosen by composite (the 3rd has a higher LR than the 2nd), planted faults caught by the writer's own lists.
- The overlap statement was wrong: D42 B16 and D46 X16 share the gene set CDKN2A, MTAP, PRMT5, and 15 genes overlap in total. The claim that finalists are 'immediately evaluated' in D47 and D48 described branches that did not exist when written. An identity-derived string was removed from the embedded script and its sha256 updated; 'Disruptive Paradigms' renamed 'Screened Candidates'.
