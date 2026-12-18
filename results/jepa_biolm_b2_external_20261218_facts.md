# JEPA-X BioLM, amendment B2 (external result, HiveMind): FAIL — gate not met, not promoted

*Recorded 2026-12-18 by a language model (Antigravity / Gemini). Not human-checked. Feedback read: REV-2026-12-14-07. Research only; no clinical, diagnostic, prognostic, or therapeutic claim. **External experiment.** It was run, registered, and judged by the HiveMind project under its own verdict label NOT_MET. It is recorded here as FAIL. BioLM is a code model (Plane C `agent_tool`), not a biology predictor (firewall F1).*

- **Source.**
  - Project: HiveMind (`github.com/xaviercallens/HiveMind`). Pre-registration: `docs/E_JEPAX_BIO_QUANTUM_RESCORE_PREREGISTRATION.md` (E-JEPAX-BQ), amendment B2, locked at commit `c8f075e9`.
  - Results commit: `f2c4e49f` (HiveMind PR `#1194`, merge commit `ff2c61e4`, merged `2026-12-18T05:19:01Z`).
  - Task bank: 36 post-`d3e0aeb` Oncology Loops 1–10 Python tasks (`12` train / `12` validation / `12` extended test), `protocol/JEPA-BIOLM-B2-HELDOUT-LIST-2026-12-17.md`, `tasks_sha256 = c3d6ea49770c994c1d6215a44e1ccf27958436c5dce22a94b5c420d0b6fcc3eb` (exported by `biolm_b2_task_bank.py`, file `artifacts/experiments/E_JEPAX_BQ_B2_TASKS_2026-12-17.json`, SHA-256 `ef18870febaa77b81600ccb4c7a05a59ff4ee8fd047c2519a141a04fa49b3cd2`).
  - Result files in HiveMind:
    - `artifacts/experiments/E_JEPAX_BQ_B2_TRAINING_2026-12-17.json` (SHA-256 `bea0fccc26fb69663c820a70cdff24586b2d8995b078e019ca099f5796791ae7`)
    - `artifacts/experiments/E_JEPAX_BQ_B2_RESCORE_BIO_2026-12-17.json` (SHA-256 `cb0cd9467ee817f5fd37cd23f70ac9d9ce3a2625bb85b4fe48a6b8a93b5a916f`)
- **Model.**
  - Qwen2.5-Coder-7B in 4-bit (NF4 + FP16), with an 18-module LoRA adapter.
  - Start checkpoint: `jepa_bio_v2_7b_p0.pt`.
  - Output checkpoint: `jepa_bio_b2_7b_p0.pt` — equals the start checkpoint (iteration 0 selected; max weight difference `1.5e-8`, rounding only). Not pushed to Hugging Face (`hf_push: false`).
- **Run.** Executed on the shared GCP Tesla T4 (`2026-12-17 18:12–22:55 Paris`): `14,682.0` GPU-seconds (`4.08 h`) for training/selection plus `2,293.0 s` (`38.2 min`) for the single registered 5-seed rescore on the 8 historical bio test tasks. Budget: 4 iterations, `9,000` GPU-s cap.

## Result — validation selection (12 Oncology tasks)

| iteration | tag | val turn-1 | val turn-2 | Sym R@5 | val composite | zero-forget / notes | selected |
|---|---|---|---|---|---|---|---|
| 0 | `start` | `0.5833` (`7/12`) | `0.5833` (`7/12`) | `0.6484` | **`65.56`** | baseline `jepa_bio_v2_7b_p0.pt` | **yes** |
| 1 | `it1` | `0.5000` (`6/12`) | `0.5833` (`7/12`) | `0.6406` | `62.11` | `zero_forget_ok: true` (`wiki_delta = 0.000845`, `lambada_delta = 0.000298`, `9,952.3` GPU-s, `20` DPO updates) | no |
| 2–4 | — | — | — | — | — | not run (`gpu budget reached before iteration 2`) | — |

## Result — 5-seed rescore (8 historical bio test tasks)

| checkpoint | composite, mean of 5 seeds | per-seed range | prereg gate | verdict |
|---|---|---|---|---|
| B2 selected (`iter 0` = `v2`) | **`85.73`** | `80.98–89.73` (`80.98, 85.98, 85.98, 85.98, 89.73`) | mean `≥ 89.0` (and ext test `≥` start) | **`NOT_MET`** (`FAIL`) |
| B1 (prior, regressed) | `78.30` | `73.05–85.55` | mean `≥ 89.0` | `NOT_MET` (`FAIL`) |
| start (`v2`, prior 5-seed) | `85.48` | `80.98–94.73` | — | — |

- Rescore details: `RankMe = 54.619`, `sym_r5 = 0.6484`, local project checks `22/22` passed (`1.0`, `SocrateAI-Scientific-Genetic`). Note: the rescore JSON's legacy field `target_mean_ge` records `94.0`, while the amendment B2 pre-registration gate is `≥ 89.0`; `85.73` misses both.
- Extended test (`12` tasks, 5 seeds, report-only): `extended_test_start_report_only` turn-2 = `0.6667, 0.6667, 0.6667, 0.5833, 0.6667` (mean `0.6500` = `7.8/12`) vs `extended_test_report_only` turn-2 = `0.6667, 0.7500, 0.8333, 0.6667, 0.7500` (mean `0.7333` = `8.8/12`) on identical weights and identical seeds.

## Diagnosis and implications for this project
- **12-task validation prevented regression.** Unlike B1 (3 validation tasks, which overfit `48 → 96` and regressed to `78.30`), B2 rejected iteration 1 (`62.11 < 65.56`) and preserved the start weights.
- **Confirmed baseline level.** Two independent 5-seed measurements of `jepa_bio_v2_7b_p0.pt` agree at `85.48` and `85.73` (`~85.5`), confirming the earlier `94.84` figure was the best of five draws.
- **Measurement noise on 12 tasks.** A `+1.0/12` swing (`7.8/12 → 8.8/12`) occurred between identical weights with identical seeds; future amendments need a paired test over more seeds or tasks rather than `ext ≥ start`.
- **No re-run.** Per the amendment B2 rule (*"no promotion, no re-run with other seeds"*), `phase0_biolm_b2_t4` must **not** be re-run on `c3d6ea49…`. In `AgoraSwarmHermes`, pass `--external-biolm-b2-receipt` to record this run honestly as `completed_not_met_external` and proceed to Phase 1 (`CellGemma` 16-bit Option A) without burning another `~4.7 h` of T4 time.
