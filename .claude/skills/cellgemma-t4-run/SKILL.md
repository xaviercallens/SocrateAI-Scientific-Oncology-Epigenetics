---
name: cellgemma-t4-run
description: Plan, launch, monitor and report a CellGemma (google/cellgemma-e4b) GPU measurement on the local Tesla T4, or reuse its stored predictions in OrgaGemma or OrgaCell. Use when asked to run CellGemma, replicate a CellGemma result, or plug CellGemma signatures into another model.
---

# CellGemma on the local T4: measurement procedure

Lessons behind this skill: `LL.md` LL-17 to LL-20. Owner threshold: `protocol/OWNER-THRESHOLD-OBSERVED-DATA.md`.

## Reuse before you compute
- Stored predictions: `sim/cellgemma_signature_bank.py`.
  - Bank v1 is commit `d840ec3`: 180 K562 knockdowns, 620 decodes.
  - Its manifest is `results/cellgemma_signature_bank_v1_manifest.json`.
- Use `prediction(bank, gene)`: it averages at least 3 decodes. One decode does not beat the mean shift (LL-17).
- Label every use "MODEL PREDICTION; probably in training".

## Before any GPU hour
1. **Write the rules first, alone in a commit.** Never change a threshold afterwards. The rules state:
   - the data and the arms;
   - the verdict, by the owner rule: the 95 % paired bootstrap CI of model minus mean shift is above 0
     (10,000 draws, seed 0);
   - the strongest comparators, reported first: the leave-one-out observed mean and the wrong knockdown;
   - the stop times.
2. **Run the preflight** with the `p0-preflight` skill.
   - For a replication, bootstrap the per-knockdown gains of the earlier run
     (`sim/cellgemma_replicate_preflight.py`).
   - Report the false-pass rate, and the power at the observed effect and at half of it.
3. **Write the code with `--selftest`.**
   - Add it to `sim/test_t4_cellgemma_selftests.py` and commit.
   - Then `git archive` it into `cellgemma_runs/<name>_<sha>/frozen` and check the sha.
4. **Follow the GPU rules** (AGENTS.md and memory):
   - Run only in the night window, 21:00–04:00 UTC, unless the owner approves otherwise.
   - Hold `gpu_lease` for the whole run.
   - Keep free VRAM at or above 4,300 MiB. The floor drops to 1,000 MiB only if the owner answers « oui marge »
     for this run; the answer is quoted in `run.log` through an `OWNER_FLOOR_OK` file.
   - Settings: memory cap 12,900 MiB, 700 tokens per answer, about 113 s per row.
   - Leave HiveMind (llama-server) and AutoevolveAI as the owner set them.

## During the run (Spot VM)
- Checkpoint every row with a fingerprint.
- Add an `@reboot` resume line to the crontab; remove it at the end (LL-18).
- Read progress every hour and report it in simple French, with UTC and Paris times:
  - rows done and complete knockdowns;
  - seconds per row and ETA;
  - lowest free memory and number of resumes.
- Do not look at scores before the single analysis.
- Stop processes by pid, never with `pkill -f` on a pattern your own shell matches.

## After
- Report the result file exactly: the verdict first, then the comparators, strongest first, with the mean beside
  the share positive.
- Write `results/<name>_facts.md` and copy the result JSON. Run pytest, commit, push, and update the PR.
- Release the lease, remove the `@reboot` line, tell the other sessions the GPU is free, and update memory.

## Plugging into OrgaGemma / OrgaCell
- Pre-register before downloading.
- Always include a random-signature arm with the same weights, permuted (LL-19).
- Bridge code: `sim/orgacell_cellgemma_bridge.py`. The OrgaCell primitives are vendored from Organon `aea878f`
  (MIT licence).
- OrgaGemma v2 rows: `sim/orgagemma_v2.py` and `results/orgagemma_v2_metastatic_rows.psv`.
