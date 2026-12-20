# JEPA-BioLM Amendment B3 — Modest, SFT-Anchored Training & Realistic Generation Target Pre-Registration (2026-12-20)

*Written 2026-12-20 by a language model (Antigravity / Gemini). Not human-checked. `Feedback read: REV-2026-12-14-07`. Published **before** any Amendment B3 T4 GPU run, with zero Amendment B3 results read or produced. Research only; no clinical, diagnostic, prognostic, or therapeutic claim. **Firewall F1:** JEPA-BioLM is a bioinformatics Python code model (Plane C `agent_tool`), NOT a biological predictor.*

---

## 1. Context, Verified Baselines & Bar Revision Ledger

Two prior JEPA-BioLM amendments on `Qwen2.5-Coder-7B` (4-bit NF4 + FP16, 18-module LoRA, start checkpoint `jepa_bio_v2_7b_p0.pt`) missed the original `≥ 89.0` bar and were **not promoted**:

| Amendment | Validation set | Selected iter | 5-seed composite (8 historical tasks) | Verdict | Key diagnosis |
| :--- | :--- | :--- | ---: | :--- | :--- |
| **Start (`v2`)** | — | `0` | `85.48` (`80.98–94.73`) | baseline | Earlier `94.84` was best-of-draws; true baseline is `~85.5` |
| **B1** | 3 tasks | `iter 3` (`48 → 96`) | `78.30` (SD `5.5`) | `NOT_MET` (`FAIL`) | Overfit on 3 validation tasks |
| **B2** (`HiveMind#1194`) | 12 Oncology tasks | `iter 0` (`65.56` vs `it1 62.11`) | `85.73` (SD `3.1`, `80.98–89.73`) | `NOT_MET` (`FAIL`) | 12-task validation prevented regression; `it1` cost `9,952.3` GPU-s (`> 9,000 s` cap) |
| **AUROC-DPO** (`HiveMind#1203`) | 12 tasks | DPO ranking | Bio generation `70.48 → 58.59` (`−11.9`) | `FAIL` (generation) | Ranking AUROC `+0.127` collapsed code generation |
| **Wave-2B** (`HiveMind#1220`) | 2–3 clusters | — | not evaluated on held-out | `INCONCLUSIVE` | Empty prompts across all train/val pairs |

- **Archived B1/B2 unpromoted bundles (owner-confirmed 2026-12-19, read-only pointers):**
  - GCP Datalake: `gs://socrateai-datalake-gen-lang-client-0625573011/hivemind_la_ruche_vault/jepa_x/biolm_b1_b2_2026-12-19/` (`80` MB: B1 & B2 checkpoints, receipts, logs, `analysis.md`, `analysis.json`, `SHA256SUMS`).
  - Hugging Face (**private**, not promoted): `callensxavier/jepa-biolm-b1-b2-not-promoted`.
- **Bar revision ledger (per `HiveMind/docs/MODEL_TARGETS_PROTOCOL.md` — original bar preserved, never silently overwritten):**

| Date | Model | Original bar | Revised Amendment B3 bar | Reason | Owner approved |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 2026-12-20 | JEPA-BioLM (`7B` NF4 LoRA) | `≥ 89.0` absolute (5 seeds, 8 tasks) | **Gate 1 (safety):** 10-seed generation `≥ start − 2.0` & zero-forget pass. **Gate 2 (promotion):** 10-seed 8-task composite `≥ 87.0` with paired 95% CI lower bound `> 0`, AND `≥ 24`-task Oncology `test_ext_b3` 10-seed pass-rate paired task-cluster 95% CI lower bound `> 0`. (`≥ 89.0` retained as exploratory only.) | Two independent 5-seed runs establish true start level `~85.5` (SD `3.1`, SE `~1.4` on 5 seeds). A `+3.5` jump to `89.0` is unrealistic for a single `< 9,000 s` gentle LoRA step, whereas 10 seeds × `≥ 24` tasks enables honest detection of a modest `+1.5` to `+2.0` generation gain without regression. | yes (2026-12-19 / 2026-12-20) |

---

## 2. Frozen Starting Point & Pre-Flight Integrity Guards (Fail-Closed)

1. **Start checkpoint:** `jepa_bio_b2_7b_p0.pt` (weight-identical to `jepa_bio_v2_7b_p0.pt`, max diff `1.5e-8`).
2. **Non-empty prompt guard (closes Wave-2B `#1220`):** Before training starts, assert `len(prompt.strip()) >= 80` for **100%** of train, validation, and test examples, and verify every prompt contains the target function signature, docstring, and input/output contract. Fail closed on a single empty or stub prompt.
3. **Contamination & deduplication guard:** Zero overlap with the `10` unique / `11` `d3e0aeb` BioLM-seen functions; zero overlap across `train`, `validation`, and `test_ext_b3`; max `difflib.SequenceMatcher` ratio `< 0.85` against any held-out reference implementation (verified via `sim/jepa_biolm_loop_bridge.py --check-contamination`).
4. **Length deconfounding guard (for any preference pairs):** `|AUROC_len - 0.50| <= 0.08` across char, line, and token counts (`sim/jepa_biolm_loop_bridge.py --verify-and-stage`).
5. **T4 VRAM & lease guard:** Respect `>= 4,300 MiB` free VRAM floor (`HiveMind/AGENTS.md`) and `AgoraSwarmHermes` GPU lease (`>= 11,800 MiB` free on 2 consecutive probes when running standalone; respect `PAUSE` file).

---

## 3. Task Bank Splits (`12` Train / `12` Validation / `≥ 24` Held-Out External Test)

All splits are sealed and SHA-256 hashed in `E_JEPAX_BQ_B3_TASKS.json` **before** training begins:

- **`train` (`12` tasks, or expanded strictly from new Loops 11–13 non-test functions):** starts from the `12` `train` tasks of `protocol/JEPA-BIOLM-B2-HELDOUT-LIST-2026-12-17.md` (`c3d6ea49…`). Only `train` tasks may enter SFT or SFT-anchored preference updates.
- **`validation` (`12` tasks, strictly held out from training):** the `12` `validation` tasks of `protocol/JEPA-BIOLM-B2-HELDOUT-LIST-2026-12-17.md` (`biob2_val_*`). Used strictly for checkpoint acceptance vs iteration 0.
- **`test_ext_b3` (`24` tasks, scored ONCE after selection):**
  - **Block A (`12` tasks):** existing B2 `test_ext` tasks (`biob2_test_*`, Loops 1–10) from `protocol/JEPA-BIOLM-B2-HELDOUT-LIST-2026-12-17.md`.
  - **Block B (`12` fresh post-Loop-10 tasks, zero prior exposure):** extracted from pure stdlib/numpy/scipy functions in Loops 11–13 (`sim/nb_sting_plasticity_replay.py`, `sim/frustrated_protein_geometry_replay.py`, and Loop 13 `sim/nsclc_pembro_vorinostat_rct_replay.py`), passing `--extract-candidate` (`<= 80` lines, docstring, no banned I/O, `difflib < 0.85`):
    1. `biob3_test_bh_fdr` (`nb_sting_plasticity_replay.py::bh_fdr`)
    2. `biob3_test_moderated_t_4v4` (`nb_sting_plasticity_replay.py::moderated_t_4v4`)
    3. `biob3_test_exact_perm_diff` (`nb_sting_plasticity_replay.py::exact_perm_diff`)
    4. `biob3_test_exact_perm_interaction` (`nb_sting_plasticity_replay.py::exact_perm_interaction`)
    5. `biob3_test_boot_ci_diff` (`nb_sting_plasticity_replay.py::boot_ci_diff`)
    6. `biob3_test_matched_random_panels` (`nb_sting_plasticity_replay.py::build_matched_random_panels`)
    7. `biob3_test_steinhardt_q_batch` (`frustrated_protein_geometry_replay.py::steinhardt_q_batch`)
    8. `biob3_test_shell_features` (`frustrated_protein_geometry_replay.py::compute_shell_features`)
    9. `biob3_test_safe_spearman` (`frustrated_protein_geometry_replay.py::safe_spearman`)
    10. `biob3_test_partial_spearman` (`frustrated_protein_geometry_replay.py::partial_spearman`)
    11. `biob3_test_paired_abs_compare` (`frustrated_protein_geometry_replay.py::paired_abs_compare`)
    12. `biob3_test_z_matched_site_contrast` (`frustrated_protein_geometry_replay.py::z_matched_site_contrast`, with deterministic sampling-without-replacement contract)
- **Historical reference bank (`8` tasks):** the 8 historical bio test tasks used by `rescore_jepa_x_bio_quantum.py`, evaluated over **`10` fixed seeds** (`seed_0 .. seed_9`, frozen before run) on identical hardware for both `start` (`iter 0`) and `candidate` (`iter 1`).

---

## 4. Modest Training Recipe & GPU Budget (`< 9,000 s` Cap)

To prevent B2's `9,952.3 s` single-iteration budget overrun and `#1203`'s DPO generation collapse (`−11.9`):

1. **Single gentle iteration (`max_iters = 1`):** start from `jepa_bio_b2_7b_p0.pt` (`iter 0`) and produce exactly one candidate (`iter 1`).
2. **SFT-anchored objective (generation-preserving):** combine verified-solution SFT anchor (`--sft-anchor 1.0`) with gentle oracle-verified preference updates (if DPO pairs are included, every pair MUST pass the non-empty prompt and length-deconfounding guards; `lr = 1e-5`, max `20` gradient steps, LoRA dropout/rank unchanged from B2). Pure unanchored AUROC-DPO is **forbidden**.
3. **Lightweight validation selection inside budget:** score `iter 0` and `iter 1` on the `12` `validation` tasks with `1` fixed deterministic seed (`turn-1` + `turn-2` execution pass-rate, not AUROC), plus zero-forget probes (`WikiText`, `LAMBADA`). Target wall time for training + validation selection: **`≤ 5,400 s` (`1.5 h`)**, leaving `≥ 3,600 s` margin inside the `9,000 s` training budget.
4. **Selection rule:** advance `iter 1` to the final 10-seed test evaluation **only** if `val_pass_rate(iter 1) >= val_pass_rate(iter 0)` AND `zero_forget_ok == True`. Otherwise retain `iter 0`, log `NOT_MET (no iteration beat start on validation)`, and **stop immediately** without burning test-set GPU hours.

---

## 5. Pre-Registered Evaluation & Decision Rule (Generation Pass-Rate Primary)

Aligned with `HiveMind/docs/MODEL_TARGETS_PROTOCOL.md` and `scripts/evaluate_model_target.py` (`10,000`-draw task-level paired bootstrap, fixed seed `20261219`):

- **Primary metric:** executable unit-test **generation pass-rate** (composite on the 8 historical bio tasks + execution pass-rate on `test_ext_b3`), measured on the **same `10` seeds** for both `start` and `candidate`. Ranking AUROC is **secondary/diagnostic only** and can never promote a checkpoint.
- **Gate 1 — Non-regression & zero-forget (mandatory):**
  - Historical 8-task 10-seed composite mean `>= start_mean − 2.0`, AND
  - `test_ext_b3` (`24` tasks) 10-seed pass-rate `>= start_pass_rate − 0.020`, AND
  - `zero_forget_ok == True` (`WikiText` and `LAMBADA` deltas within HiveMind zero-forget limits).
- **Gate 2 — Realistic Promotion Bar:**
  - Historical 8-task 10-seed composite mean **`>= 87.0`** with `10,000`-draw paired bootstrap lower 95% CI bound of `(candidate − start) > 0`, **AND**
  - `test_ext_b3` (`24` tasks) 10-seed pass-rate `10,000`-draw task-cluster paired bootstrap (`seed = 20261219`) lower 95% CI bound of `(candidate − start) > 0`.
- **Gate 3 — Exploratory stretch reference:** historical 8-task 10-seed composite `>= 89.0` (reported only; does not change verdict).
- **Verdicts:**
  - **`MET`:** Gate 1 PASS **and** Gate 2 PASS → eligible for owner-approved local promotion (still never pushed publicly without explicit owner authorization).
  - **`NOT_MET`:** Gate 1 FAIL (regression), **or** `iter 1` rejected at validation, **or** Gate 2 upper 95% CI bound below bar / `<= 0`.
  - **`UNCERTAIN`:** Gate 1 PASS, point estimates positive, but either Gate 2 95% CI straddles its threshold (`0` or `87.0`). Treated as **do not promote**.
  - **`HOLD`:** fewer than `10` seeds or fewer than `24` test tasks executed, or any pre-flight guard fails.
- **Zero-peeking & anti-p-hacking rule:** Score `test_ext_b3` and the 10-seed historical bank **once**. On `NOT_MET` or `UNCERTAIN`, **no re-run with different seeds**, no promotion, and archive any unpromoted weights strictly to private storage (`gs://...` / private HF repo) with SHA-256 receipts (`E_JEPAX_BQ_B3_TRAINING.json`, `E_JEPAX_BQ_B3_RESCORE.json`).
