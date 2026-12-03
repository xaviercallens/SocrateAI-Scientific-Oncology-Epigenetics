# Loop D42 Facts — Karpathy-Autoresearch Wave 2 candidate Funnel (`55 -> 34 -> 21 -> 13 -> 8 -> 5 -> TOP 3`) (`ext/D42`)

> **Status:** `not human-checked` — exploratory writer-generated synthetic screening tournament across `55` frontier candidate hypotheses with `8` planted faults and `200`-world permuted-null control. Screening candidates only; zero clinical guidance; zero NHANES access.

## Rule commit seen

`Rule commit seen: 7ab9bd2f8a2b5637c47db963a4019a12fd0219a0`

## Files opened

- `results/ext_d33_fibonacci_81_to_13.json` and `results/ext_d34_fibonacci_13_to_top3.json` (merged on `main` @ `7ab9bd2`)
- `results/ext_d39_6organ_hm450_compass.json` and `results/ext_d40_6organ_stroma_immune_atlas.json` (on `ext/D39`–`D40`, motivating Wave-2 probe-harmonized MCED and macrophage polarity frontiers)
- `sim/ext_pr_check.py` and `sim/check_ledger.py`

## Search record

- **Fixed `PREPARE` contract (`seed = 20261204`, `60%` Dev `n = 240` / `40%` sealed Holdout `n = 160`):** `prepare_sha256 = 8e27e027a28fd0c9e3ad7173b54187f323c40c9ce7dffddba62450e5ab9ddaaa`.
- **Exact Fibonacci schedule (`55 -> 34 -> 21 -> 13 -> 8 -> 5 -> 3`):**
  - `55 -> 34` (R1): hard gates (`k <= 2`, zero pan-essentials, zero `DE-09` Firehose unharmonized probes) + prior grounding cutoff.
  - `34 -> 21` (R2): live SymPy Jacobian rank (`== 2`) + live Z3 boundedness/monotonicity (`Z3_UNSAT_WRITER_REPORTED`).
  - `21 -> 13` (R3): `60%` Dev-only likelihood ratio ranking.
  - `13 -> 8` (R4): `200`-world Karpathy permuted-null max-selected ceiling (`q95_null = 5.2311`, `q99_null = 8.0186`, `max_null = 13.9496`).
  - `8 -> 5` (R5): `-30%` adversarial sweep + strict frontier diversity (`1` finalist per candidate frontier).
  - `5 -> 3` (R6): single-shot unsealing of locked `40%` holdout ONLY for the `5` finalists (`50` hypotheses remained permanently sealed).
- **Planted fault detector audit:** `8`/`8` planted faults caught (`PF1`–`PF8`).
- **Wave 2 Screening TOP 3 & Runners-Up (locked `40%` holdout OOS LR & composite):**
  - `#1 B45` (`F5_CHIP_And_Immune_Escape`, `DNMT3A,TET2,ASXL1`): OOS LR = `283.6201`, composite = `0.968009`.
  - `#2 B01` (`F1_Macrophage_Polarity`, `CXCL9,SPP1,CD68`): OOS LR = `209.5849`, composite = `0.8404`.
  - `#3 B13` (`F2_Synthetic_Lethality`, `WRN,MLH1,MSH2`): OOS LR = `168.9526`, composite = `0.810481`.
  - `#4 B46` (`F5_CHIP_And_Immune_Escape`, `HLA-A,B2M,JAK1`): OOS LR = `173.3811`, composite = `0.750223`.
  - `#5 B23` (`F3_Metabolic_Epigenetic`, `IDH1,IDH2,TET2`): OOS LR = `123.1961`, composite = `0.716203`.
- **Reproducibility:** Complete standalone Python script (`run_d42_wave2_breakthrough_autoresearch.py`, `sha256 = 6c4f724b7f45bc2db054703e65a3604b8a444a87ea6ec2d48fd4065811377a79`) is embedded verbatim in `results/ext_d42_autoresearch_wave2_breakthroughs.json`.

## Opposite findings

- **Synthetic screening output only:** As demonstrated in `ext/D36`–`D37`, high synthetic holdout OOS LRs do NOT establish real-tumor validity. All `5` finalists (`B45`, `B01`, `B13`, `B46`, `B23`) are strictly exploratory screening candidates that require live external human cohort testing (`ext/D43` GDC probe-harmonized HM450 and `ext/D44` TCGA real tumors).
- **Two runners-up remain strong empirical priorities:** Frontier diversity ensured all `5` distinct candidate frontiers reached Round 6, and runners-up `#4 B46` and `#5 B23` are carried forward alongside TOP 3 into real-cohort evaluation.

## Exploratory

- All outputs in `results/ext_d42_*` are `not human-checked` research-only screening outputs.

## Corrections after review (2026-12-03)

Re-checked by independent read-only reviewers (own recomputation from the public sources, GET-only) and the main session. None of this is a verdict.
- Funnel recounted from the JSON and PSV: 55 -> 34 -> 21 -> 13 -> 8 -> 5 -> 3; these agree. Every data point is simulated from writer-chosen `theta_true` and noise; there is no real data. The hypotheses, gates, `prior_grounding` scores (0.62-0.96) and composite weights (0.50 x min(LR/250, 1) + 0.25 x (1 - drift/1.5) + 0.25 x prior_grounding) are writer-made. The TOP 3 follows that composite, not the LR (the 4th has a higher LR than the 3rd). All dev LRs (>= 76.1) exceed the max-selected null (13.9) by construction, so the null guard filters nothing; R4 is a rank cut. 'Sealed' and 'single-shot unsealing' are bookkeeping on one seeded generator. '8/8 planted faults' are planted and caught by the writer's own script. The words 'frozen' and 'Pre-register' remain in script comments as the writer's labels.
- An identity-derived string (`host_tok`) and its assertion were removed from the embedded script; the script and its sha256 were updated accordingly. 'Breakthrough' in titles and keys is renamed 'candidate'; file names keep the writer's labels. The 'strong empirical priorities' line is the writer's opinion, not advice.
