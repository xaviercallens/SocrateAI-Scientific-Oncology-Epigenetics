# JEPA-X BioLM, amendment B1 (external result, HiveMind): FAIL — gate not met, below the start checkpoint

*Recorded 2026-12-14 by a language model (Claude). Not human-checked. **External experiment.** It was run,
registered and judged by the HiveMind project, under its own verdict label NOT_MET. It is recorded here as FAIL.
BioLM is a code model, not a biology predictor.*

- **Source.**
  - Project: HiveMind (`github.com/xaviercallens/HiveMind`). Pre-registration: `docs/E_JEPAX_BIO_QUANTUM_RESCORE_PREREGISTRATION.md` (E-JEPAX-BQ), amendment B1.
  - Training commit `8ada4708`; results commit `3b04d81d` (HiveMind PR #1158).
  - Result files there: `artifacts/experiments/E_JEPAX_BQ_B1_TRAINING_2026-12-13.json` and `E_JEPAX_BQ_B1_RESCORE_BIO_2026-12-13.json`.
- **Model.**
  - Qwen2.5-Coder-7B in 4-bit, with a LoRA adapter.
  - B1 checkpoint `jepa_bio_b1_7b_p0.pt`, sha256 `f43ac16f…` (full: `f43ac16fd604e08cfd022758f5c5761c752b1757ac670f0f4052f1c5043a57ff`).
  - Start checkpoint `jepa_bio_v2_7b_p0.pt`, sha256 `abbc6518…`.
- **Run.** Training ended 2026-12-13 22:31 UTC. The single registered scoring ran on the T4 until 23:12 UTC, on the 8 historical bio test tasks with 5 seeds.

## Result
| checkpoint | composite, mean of 5 seeds | range | gate | verdict |
|---|---|---|---|---|
| B1 (trained) | **78.30** | 73.05–85.55 | mean ≥ 89 | **NOT_MET** |
| start (before B1), for comparison | 85.48 | 80.98–94.73 | — | — |

- The composite combines 40·turn-1 pass, 30·turn-2 pass, 15·Sym R@5 and 15·local project checks.
- B1 is **below** the checkpoint it started from. It is not promoted; the published BioLM stays the start checkpoint.

## Diagnosis, as recorded by the HiveMind session
- The checkpoint was selected on 3 validation tasks, and that selection overfitted.
  - The validation composite rose from 48 to 96.
  - The 2 extended-test tasks stayed at 0 of 2 on all 5 seeds.
- Per the amendment, there are no further B1 runs.

## For this project
- BioLM's training tasks include 11 functions of this repository, taken at `d3e0aeb` (`docs/JEPA-BIOLM-INTEGRATION-2026-12.md`).
- The held-out evaluation on this repository's functions (owner: « oui eval BioLM ») can still use B1 against the start checkpoint as its paired contrast. Its pre-registration must state that B1 is a regressed checkpoint.
- Do not quote the validation composites (they rest on 3 tasks) or the v2-loop AUROCs (they rest on 8 tasks and are uninformative).
