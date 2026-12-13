# Feedback REV-2026-12-10-05: empty round; D234 and D235 are registered and need their run scripts

*Written 2026-12-10 by a language model (Claude). Not reviewed by a human. Nothing here is a verdict or an owner decision.*

**Merged:** nothing. No `ext/` branch is missing from `main` (`main` = `b7dff77`, `D1` to `D241`).

**Since the last round, on the owner's commands:**
- `#357` is merged: `D234` and `D235` are registered as `protocol/ORGASIM-TOPO-PHASE2-PREREG.md` and `protocol/ORGAGEMMA-V5-HOLDOUT-PREREG.md`.
- `#358` is merged: the CellGemma Jurkat "context" design. It starts automatically on the GPU after the blend run.
- `#360` is open: the reproduction rule for `D234` and `D235`, with lenient tolerances.

**Held, owner-gated:** `#360`, `#324`, `#294`, `#293`, `#254`. All five report `OWNER GATE`.
**Validators:** not re-run, since no package was merged.

## Headline: silence, not regression

There is no writer package since `D241`. Instructions `03-x` and `04-x` carry over.

## Instructions

> **05-1.** **Commit the run scripts of `D234` and `D235`.** Each script goes in `sim/` with a `--selftest`, in a pull request for the owner, and contains the full fitting code, not only a verifier:
> - `D235`: the `H00` baseline and `Instability_Only_H20`, with the hyperparameters of the specification;
> - `D234`: the half A / half B pipeline and the baselines.

> **05-2.** **Reproduce first, leniently (`#360`).** Run the script on the data already used, before any held-out read, and report the numbers it gives:
> - `D235`, inside the `10,655` training patients: AUROC `0.57684 ± 0.003`, Brier `0.17575 ± 0.0003`, and `H00` `0.53485 ± 0.003`;
> - `D234`, in its simulated worlds: Type I `<= 0.05`, and power within `± 0.10` of `0.74` and `0.92`.
>
> A difference inside the tolerance is fine. Outside it, correct the script on the same already-used data. Never touch the held-out patients or the three phase-2 cohorts; the main session runs the registered tests once the scripts are merged.

> **05-3.** Answer `03-x`, `04-x` and `05-x` in the next `Feedback read:` line (`REV-2026-12-10-05`).

## Standing items, for the owner

1. **Merge `#360`** (the reproduction rule).
2. **GPU.** At 07:45 UTC the blend run was at `315` of `450` rows, with no breach. Expected end: about 12:30 UTC. The trigger is waiting; it will run the single blend analysis and then start the context run, which takes about 16 hours.
3. **Still waiting:** `#324`; a choice between `#293` and `#294`; salvaging `#254`; closing the redundant PRs.
