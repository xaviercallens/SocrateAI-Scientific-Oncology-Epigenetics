# CellGemma gates, version 3 — in force for the run of 2026-12-05

Written 2026-12-05 by a language model (Claude), not human-checked. Committed **alone, before any
version-3 model call**, on the owner's answers of 2026-12-05 to questions put in plain words
(appendix). The owner may reread it before 21:00 UTC and cancel the run. After the first call
nothing in it changes; a later change means a new version and new draws.

Hypothesis generation only. No clinical statement. Model outputs are **MODEL PREDICTIONS**.

It replaces sections 1 to 4b of `GATES-T4-CELLGEMMA-V2-PROPOSAL.md` for this run. Earlier outputs are
not re-scored. The 19 rows of 2026-12-04/05 are **drafts** used to write these rules; they enter no
number of this run.

## 1. What is generated

- `google/cellgemma-e4b` at the pinned commit, **16-bit**, `k562` control cell 0 (DMSO: `tahoe`),
  temperature 0.7, **at most 700 new tokens**.
- Seeds: `row_seed(row_id, repeat, base=20261205)`.
- **20 null rows**: 12 olfactory receptors, 4 scrambled knowledge-graph sentences, 1 DMSO, 3 further
  repeats of the first receptor. Receptors: full match of `OR<n><letters><n>[P]`, zero in the control
  cell, sentence present, ordered by the hash tag `null-or-v3`. Scrambled donors and recipients:
  tags `scramble-donor-v3` and `scramble-recipient-v3`, otherwise the rules of the draft run.
  **Excluded from every null draw**: `OR1A1`, and the 12 receptors and 4 donor and 4 recipient
  symbols of the draft run.
- **3 known-answer rows**: knockdown of `KLF1`, `TAL1`, `OR1A1`.

## 2. What is scored: the first 250 genes

The first **250 distinct** in-vocabulary genes of an answer, in the order written; a repeated gene
counts once, at its first mention. That kept text is decoded again, so the decoder sees ranks and
list lengths of the kept list only.

- A **known-answer row** with fewer than **240** distinct genes is `TOO_SHORT` and is not graded.
- A **null row** stays in the ensemble whatever its length; short ones are counted and reported.
- The 10 % gene cap of version 2 can no longer trigger: a scored list is at most 1.4 % of genes. Full
  lengths are not measured beyond 700 tokens.

Every quantity below is computed on these truncated residual vectors.

## 3. Null calibration and abandonment

On the 19 `k562` null rows: `p` = mean residual; `rho_null` = median Pearson correlation over pairs of
the 16 distinct inputs; `rho_repeat` = median over the pairs of the 4 draws of one receptor.

**Abandonment, unchanged:** if `rho_null >= 0.9 * rho_repeat`, no known-answer row is graded. If any
of the 19 rows is missing, or `rho_repeat <= 0`, the criterion is `NOT_EVALUABLE` and nothing is
graded.

## 4. Gates on a known-answer row

- **R3.** `T` = norm of the row's residual after projecting out `p`. Pass if `T` is above the 0.95
  quantile (linear) of the 19 leave-one-out null `T` values.
- **R1-signs, mandatory, as written in version 2.** Required: `HBG1`, `HBG2`, `GYPB`, `HEMGN`
  **down** (`KLF1`, `TAL1`). Add-one empirical p-value against 10,000 random lists matched on count
  and magnitude, base seed 0; pass if `p <= 0.05`.
- **R4, paired contrast** `r(OR1A1) - r(knockdown)`. All four required genes strictly higher in
  `OR1A1`, and the norm of the contrast after projecting out `p` above the 0.95 quantile of the same
  statistic over all pairs of the 16 distinct nulls (`p` of each pair leaving both out).

| known answer | informative if |
|---|---|
| `KA2-01` (`KLF1`) | R3 and R1-signs and R4 against `KLF1` |
| `KA2-01b` (`TAL1`) | R3 and R1-signs and R4 against `TAL1` |
| `KA2-02` (contrast `OR1A1` - `KLF1`) | R4 against `KLF1` |

A gate that cannot be computed (row missing or `TOO_SHORT`) makes the answer `NOT_TESTABLE`, never a
pass. **Run passes if at least 2 of these 3 are informative and `KA2-02` is among them** (version 2's
"2 of 3" fallback, applied because `KA2-03` and `KA2-04` are not run). `KA2-01` and `KA2-02` share
R4, so this pass rule is less demanding than three separate tests would be.

## 5. Reported, not gates

R0, R1, R2; **the share of null rows that would pass R1-signs**; the null `T` distribution against
list length; `p`'s largest genes.

## 6. Known weaknesses, stated before the run

- **R1-signs passes with one correct gene of four** at 250 genes, even if the other three are wrong.
  The owner was told and kept it as written. On the 19 draft rows, **3 (16 %)** name at least one
  required gene down: meaningless inputs would pass it far more often than the 2.7 % of uniform chance.
- The draft rows name `GYPB` up in 15 of 19, `HBG2` in 11, `HEMGN` in 10: R4's sign condition may be
  met by what `OR1A1` says about any input.
- `T` does not read which genes are named. At 250 genes its correlation with list length was 0.17 on
  the drafts (0.98 on full answers).
- The 0.95 quantile at 19 values has a false-positive rate near 0.09, not 0.05.
- The required change of `GYPB` lies inside the non-targeting range in the observed K562 data, and
  `TAL1` is zero in control cell 0.
- The 16-bit precision was not the owner's original choice; these rules adopt it for this run.

## 7. Operations

Window **21:00 to 04:00 UTC**, finished before 01:45 because another project's job runs at 02:00.
The shared GPU lease is held for the whole run. `llama-server` (port 8294) is stopped inside the
window only and restored on any exit. The `AGENTS.md` 4,300 MiB floor is lowered to 1,000 MiB with a
12,000 MiB PyTorch cap, through the named suspension; the run refuses to start if any other compute
process than that `llama-server` holds the GPU. A headroom breach stops the run; no resume.

## Appendix: the owner's answers, 2026-12-05

| question, in short | answer |
|---|---|
| how to fix a score that grows with length | keep only the top genes, same formula |
| status of the 19 rows | draft; then measure again |
| GPU window | nights, 21:00 to 04:00 UTC |
| how many genes, after the pilot | 250 |
| apply the direction check | yes, mandatory |
| tighten it, given that one gene suffices | keep as written |
| tonight | null measurement, then `KLF1`, `TAL1`, `OR1A1` |

Choices in this file that were **not** put to the owner: the 240 threshold's use for null rows, the
700-token limit, the definition of R4's null contrast, the per-answer table and the pass rule of
section 4, and the 12,000 MiB cap.
