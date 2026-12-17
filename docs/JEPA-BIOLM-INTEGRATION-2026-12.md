# JEPA-X BioLM in this project: what it is, where it lives, and how we use it (2026-12-13)

*Written 2026-12-13 by a language model (Claude). Not human-checked. A reading note, not a result.*

**En bref.**
- JEPA-BioLM est un modèle qui **écrit du code** de bio-informatique : Qwen2.5-Coder-7B en 4 bits, avec un adaptateur LoRA. Il est noté par des tests automatiques (pytest).
- Il **ne prédit pas** d'effet biologique : il ne peut pas améliorer CellGemma.
- Son usage ici :
  1. écrire et vérifier des fonctions d'analyse de ce projet, toujours jugées par nos propres tests ;
  2. être évalué sur des fonctions de ce dépôt qu'il n'a **jamais vues**.
- Une partie de son entraînement vient déjà de ce dépôt : toute évaluation doit exclure ces fonctions.

## What it is
| Item | Value |
|---|---|
| Owner project | HiveMind, `github.com/xaviercallens/HiveMind`, branch `feat/jepa-x-bio-quantum-audit` |
| Commit read | `8ada4708` (2026-12-13, "BioLM task builder, 12 tasks from the owner's repos") |
| Pre-registration | HiveMind `docs/E_JEPAX_BIO_QUANTUM_RESCORE_PREREGISTRATION.md` (E-JEPAX-BQ) |
| Base model | Qwen2.5-Coder-7B, 4-bit, LoRA adapters |
| Start checkpoint | `hivemind_lean4_jepa/jepa_bio_v2_7b_p0.pt` on the data disk, 40,119,835 bytes, sha256 `abbc6518…` |
| B1 checkpoint | `jepa_bio_b1_7b_p0.pt`, sha256 `f43ac16f…`; **verdict NOT_MET** (composite 78.30 against a gate of 89; start checkpoint 85.48), not promoted. See `results/jepa_biolm_b1_external_20261213_facts.md` |
| Task file (B1) | `biolm_b1_tasks.json`, sha256 `8adc3b97…`: 12 tasks (7 train, 3 validation, 2 external test) |
| Score | composite = 40·turn-1 pass + 30·turn-2 pass + 15·Sym R@5 + 15·local project pass, on 8 held-out bio tasks |

The HiveMind pre-registration's own audit finds that two parts of the composite are weaker than they look:
- the local-project term was hard-coded to 1.0 in an earlier loop;
- the bio train and test tasks are templated near-duplicates.

This project quotes only BioLM's registered scorings, with those caveats. It does not quote validation numbers from an unfinished run.

## Functions of this repository that BioLM has already seen (contamination list)
All of them are taken from this repository at `d3e0aeb` (v2.4.0):

| split | function |
|---|---|
| train | `callens_maurin/kal.py::frailty_log` |
| train | `callens_maurin/lia.py::weight` |
| train | `callens_maurin/res.py::gamma` |
| train | `callens_maurin/res.py::sensitivity` |
| train | `cellmodel/clones.py::cells_for_fraction` |
| train | `cellmodel/dual.py::shrunk_factor` |
| train | `cellmodel/exposures.py::from_biology` |
| validation | `aureliadb/aureliadb/cal_lens.py::bh_fdr` |
| validation | `cellmodel/exposures.py::initiation_from_tissue` |
| validation | `sim/run_d234_phase2.py::bh_fdr` |
| external test | `cellmodel/dual.py::observed_expected` |

The twelfth task comes from the Genetic repository.

**Rule for any evaluation in this project:** only functions added after `d3e0aeb` count as held-out, and none of the functions above. Near-duplicates of them are also excluded (for example another `bh_fdr`).

## How we use it here
1. **Read-only bridge (now).**
   - This note.
   - BioLM's registered scorings are recorded in AureliaDB as external experiments, each with its own verdict label.
   - The code stays in the HiveMind repository; this project cites commits and sha256.
2. **Held-out evaluation (draft, not registered).**
   - BioLM writes this project's `sim/` helper functions from their signature and docstring. The project's own self-tests judge them.
   - Primary contrast: the B1 checkpoint against its start checkpoint, paired on the same functions.
   - Held-out source: functions added after `d3e0aeb`, for example the paper-replay scripts of PRs #467–#471 once merged.
   - Before registration, a P0 preflight must show enough functions for the test. With a handful of functions it would have little power.
3. **Workflow use, separate from any claim.** BioLM may propose code in the review loop. Its output is accepted only if the project's tests pass and a reviewer reads it. It is never counted as a result.

## GPU
- The T4 GPU experiments of this project were closed on 2026-12-13.
- Evaluation step 2 needs the owner's explicit word for a GPU run, and a pre-registration committed alone. The run is about 1–2 hours in 4-bit, which stays above the 4,300 MiB floor.
- The T4 is shared with the HiveMind session, which holds the lease while BioLM trains.

## Agreed with the HiveMind session (2026-12-13, evening)
1. **B1's registered scoring.** It runs once: 5 seeds on the 8 historical tests, with a gate of a mean composite ≥ 89. The HiveMind session will send its verdict, the B1 checkpoint's sha256 and the HiveMind commit. Only that scoring goes into AureliaDB, under the HiveMind verdict label.
2. **The held-out evaluation is run by the HiveMind session**, from a pinned commit of its harness. It will gain a `--tasks-file` option (prompt / reference / harness / split) and a paired B1-against-start contrast with fixed seeds. This project provides the task file, the preflight and the pre-registration. The owner's GPU word is still needed.
3. **Held-out list.** This project publishes the list (repo, `path::function`, commit) before any run. The HiveMind task miner excludes it, together with any near-duplicate of similarity 0.85 or more on prompt or code.
4. **Not to be quoted:** the BioLM and QuantumLM AUROCs of the HiveMind v2 loop. They rest on 8 tasks, and the HiveMind session's own audit found them uninformative.


---

## 2026-12-17 — Closed-Loop Cross-Repo PR-Queue Integration (GCP Tesla T4)

*Added 2026-12-17 by a language model (Antigravity / Gemini). Not human-checked. Feedback read: `REV-2026-12-14-07`. All 2026-12-13 constraints remain unchanged: BioLM is a **code model**, not a biology predictor; the 11 `d3e0aeb` functions stay permanently excluded; B1 (`78.30`, `NOT_MET`) remains unpromoted.*

To integrate `JEPA-BioLM` cleanly into our ongoing oncology improvement loops **and** contribute back to improving the model on the shared GCP Tesla T4 PR queue (without ever mixing GPU code into this repository), the bridge now spans **three companion PRs** pinned to a single sealed task-bank digest (`tasks_sha256 = c3d6ea49770c994c1d6215a44e1ccf27958436c5dce22a94b5c420d0b6fcc3eb`):

| Repository | PR | What It Contributes |
|---|---|---|
| `xaviercallens/HiveMind` | **PR `#1183`** | `scripts/biolm_b2_task_bank.py` (**36** pure-stdlib, post-`d3e0aeb` oncology tasks: `12 train` + `12 validation` + `12 test_ext`, subtle single-bug semantic negatives replacing `return None` stubs, `AUROC_len` `0.518–0.520`, `129` oracle-labelled held-out candidates), `artifacts/experiments/T4_biolm_b2_oncology_queue.json` (5-step queue for `scripts/run_t4_benchmark_queue.py`, `<= 9,000 s`, `>= 11,800 MiB` free VRAM / `>= 4,300 MiB` headroom floor), `docs/JEPA_BIOLM_B2_ONCOLOGY_DISPATCH_2026_12_17.md`, and pytest suite (`4 passed`, `PRSecurityScanner` `0` findings). |
| `xaviercallens/AgoraSwarmHermes` | **PR `#11`** | `src/agora_control/integrations/oncology_biolm_catalog.py` (36-pair mirror, 100% coverage, dual-path AUROC, Elenchus E5 gate, strict **train-only** Lesson-I4 Dream exporter), `scripts/build_oncology_biolm_dream_and_auroc.py`, and backward-compatible `dream-job-5-jepa-biolm-7b-ker-v0` hook in `t4_gpu_execution.py`, `cli.py` (`--job biolm --oncology-repo`), and `workflows/gcp_t4_gpu_execution_workflow.yaml`. |
| `xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics` | **this PR** | Published pre-run held-out & split registry (`protocol/JEPA-BIOLM-B2-HELDOUT-LIST-2026-12-17.md`) and bidirectional loop bridge (`sim/jepa_biolm_loop_bridge.py`, `--selftest` `11/11` in `-I -B` and normal modes). |

### Recurring 4-Step Loop Procedure (Starting at Loop 11+)
At the end of every new oncology improvement loop (`Loop N`):
1. **Screen new pure helper functions (CPU, zero leakage):**
   ```bash
   python3 sim/jepa_biolm_loop_bridge.py --extract-candidate --script sim/<loop_n>.py --fn <helper_name>
   ```
   Confirm `<helper_name>` is post-`d3e0aeb`, not in `CONTAMINATED_D3E0AEB_FUNCTIONS`, and not already listed in `protocol/JEPA-BIOLM-B2-HELDOUT-LIST-*.md`. Pair each accepted `reference_code` with a **length-matched, realistic single-bug `wrong_code`** (never `return None`) and deterministic `test_harness`.
2. **Verify contamination & stage train-only shards locally:**
   ```bash
   python3 sim/jepa_biolm_loop_bridge.py --verify-and-stage --b2-json <exported_b2.json> --out-dir results/jepa_biolm
   ```
   Confirm `validation` and `test_ext` never leak into `lora_sft_biolm.jsonl` or `rl_dpo_biolm_pairs.jsonl`, and update the published held-out registry before pushing.
3. **Open a disjoint PR into the GCP Tesla T4 queue (`HiveMind` + `AgoraSwarmHermes`):**
   Update `scripts/biolm_b2_task_bank.py` + `T4_biolm_b2_oncology_queue.json` (and mirror into `AgoraSwarmHermes`'s `oncology_biolm_catalog.py`), keeping zero overlap with active T4 PRs. Do **not** count any validation score or CPU fallback as a result.
4. **Ingest the sealed T4 receipt back into AureliaDB:**
   Once the owner runs `scripts/run_t4_benchmark_queue.py --queue artifacts/experiments/T4_biolm_b2_oncology_queue.json` on the T4 and commits the sealed receipt in `HiveMind`:
   ```bash
   python3 sim/jepa_biolm_loop_bridge.py --ingest-t4-receipt \
     --receipt E_JEPAX_BQ_B2_ONCOLOGY_RESCORE_YYYY-MM-DD.json \
     --auroc-receipt E_JEPAX2_BIO_HONEST_AUROC_YYYY-MM-DD.json \
     --hivemind-commit <sha> \
     --out-facts results/jepa_biolm_b2_external_YYYYMMDD_facts.md
   uv run --project aureliadb lia --data-dir aureliadb/data ingest-results --repo .
   uv run --project aureliadb lia --data-dir aureliadb/data export-parquet
   ```
   Record both `PASS` and `FAIL` / `NOT_MET` verdicts honestly under the HiveMind external verdict label.
