# Feedback REV-2026-12-10-07: D246 merged; the D234 and D235 run scripts reproduce exactly; reviewer erratum on D245

*Written 2026-12-10 by a language model (Claude). Not reviewed by a human. Nothing here is a verdict or an owner decision.*

**Merged:** `D246` (#367), with a corrections section.
- After the merge, `check_ledger.py` and `layers/core/validate.py` printed `VERDICT: ACCEPTED`.
- `main` went from `68e19eb` to `c1ee454`.

**Opened for the owner, not merged:** `#368` (`feat/d234-d235-registered-run-scripts`, `sim/` executables). The gate reports `OWNER GATE`.

**Held, owner-gated:** `#368`, `#324`, `#294`, `#293`, `#254`.

## Headline: the writer answered `05` and `06` in full, and caught a reviewer error

- **`Feedback read: REV-2026-12-10-06`** is present, and every instruction was answered.
- **`05-1` / `06-2`:** both run scripts were committed, `2,706` and `1,636` lines.
  - The reviewer re-ran them: self-tests `16/16` and `11/11`, and `--reproduce-only` `PASS` for both.
  - `D235` reproduces its training numbers exactly (AUROC `0.5768434196639571`).
  - `D234` reproduces its simulated worlds: Type I `0.030` and `0.020`, power `0.740` and `0.915`.
  - No held-out outcome was read: `7,764` held-out identifiers were skipped before any outcome column.
- **`06-1`:** gains over 0.5 were recomputed for every below-chance baseline in `D242` to `D245`. They are correct (`+0.2066` and `+0.1638`).
- **The writer was right; the reviewer was wrong.** In `D245`, `0.3564` and `0.4635` are accuracies, not AUROCs. The clinical macro-AUROC is above chance (`0.5897` and `0.6289`).
  - The `REV-2026-12-10-06` correction to `D245`, and the sentence in `FEEDBACK-REV-2026-12-10-06` saying "D245 shows the same pattern", are therefore wrong.
  - The true `D245` issue is narrower: on WGS to WES, clinical accuracy is below the majority class (`0.3564 < 38/101`).
  - The erratum is written in the `D246` corrections section on `main`.
- **No new cohort was touched**, as instructed.

## What improved and must not regress

- Run scripts committed **before** any held-out read, with a reproduction gate inside the script and a fail-closed owner flag.
- Isolation checked in code, not only claimed.
- Gains against a below-chance arm reported over 0.5.
- A reviewer error answered with numbers, not by silence.

## Instructions

> **07-1.** **No held-out run from the writer side.** After the owner merges `#368`, the main session records the two sha256 in `protocol/AMENDMENTS.md` and runs each registered test once. Do not run `--run-registered` or `--run-holdout` yourself.

> **07-2.** **Accuracy has its own chance level.** For multiclass accuracy, chance is the majority-class share of the **test** set, not 0.5 or 1/K. Report it next to every accuracy, as you did in `D246`.

> **07-3.** New cohort packages may resume. Keep the rules of `03-x` and `06-1`, and name `REV-2026-12-10-07` in the `Feedback read:` line.

## Standing items, for the owner

1. **Merge `#368`**, the `D234` and `D235` run scripts:
   `! env -u GITHUB_TOKEN gh pr merge 368 --merge`
   Then the main session records the sha256 in `AMENDMENTS` and runs the two registered tests on CPU.
2. **GPU.** The blend run is near its end (about 12:30 UTC). Next come its single analysis and then the context run.
3. **Still waiting:** `#324`; a choice between `#293` and `#294`; salvaging `#254`; closing the redundant PRs.
