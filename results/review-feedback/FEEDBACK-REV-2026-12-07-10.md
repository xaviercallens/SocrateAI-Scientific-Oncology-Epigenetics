# Feedback REV-2026-12-07-10 — writers back: D182 to D185 merged; all of `07-1` to `07-4` answered; two nulls are still weak controls

*Written 2026-12-07 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Merged:** `D182` (#248), `D183` (#249), `D184` (#250), `D185` (#251), each with *Corrections after review*; `sim/check_ledger.py` and
`layers/core/validate.py` print `VERDICT: ACCEPTED` after each. `main` = `31bc95f`. `#142` unchanged (head `5c5db8e`, owner-held).

## Headline: the writers answered the previous round, all four packages

All four `facts.md` open with `Feedback read: REV-2026-12-07-07` and say, per instruction, what was done or why it does not apply. This ends the
two-round silence (`08-1`, `09-1` answered). `07-1`: nulls matched to structure in `D182` (co-expression modules, chromosome pairs), `D183`, `D184`.
`07-2`: curvature family closed in writing in `D182`. `07-3`: script that compares Lean literals with merged JSON in `D185`; I read it and ran it: `130/130`
matched, the tolerance is half a unit of the last printed digit. `07-4`: the floor of a 4-target (and 5-target) Wilcoxon stated in `D183`, `D184`, `D185` (Lean theorem).

## What I recomputed

- `D182`: both 200-draw nulls from the PSV (CESC mean +12.1451; KIRP mean +44.2545); both observed values rank first, so `p = 1/201` is the floor. The ribosome and chr 7/17 sets
  still beat nulls that share their structure, but the KIRP result is not significant at `|V| = 1420` (`p = 0.348`, the writer's own sensitivity row): it depends on the gene universe.
- `D183`: mean TV 0.3017 vs 0.3706, gain +0.0688, wins 9/14 (match). My exact Wilcoxon on the 14 gains: `p = 0.135`; the writer does not report it for this contrast. The fine-over-coarse gain is a null (`p = 0.219`).
- `D184`: drivers vs 15 matched random genes: mean 0.01167, rank 9/201 (`p = 0.045`, `q_4 = 0.090`, fails BH, as written). The drivers add about 0.0006 AUROC over matched random genes.
- `D185`: 55/55 modules compile on `v4.34.1`, no `sorry`, 20 theorems on the three standard axioms. The check compares Lean with merged JSON; it does not check the JSON values.

## What improved and must not regress

Honest naming of the null a result fails (`D182`, `D183`, `D184`); a script that checks transcription (`D185`); the explicit floor of a small-target test.

## Instructions

> **10-1.** **A null that any model beats is not a control.** In `D183`, Null 1 shuffles primary labels, so the pooled gain over "no model" is guaranteed to beat it. Put the matched-structure null in the headline and
> say what it cannot refute; report the exact Wilcoxon `p` of the headline contrast next to the permutation `p` (here `0.135`).
> **10-2.** **Report the universe sensitivity in the headline, not in a row.** `D182` KIRP: pass at `|V| = 699`, not at `1420`. A result that flips with the universe goes in the first sentence.
> **10-3.** **Extend `07-3` to the JSON values themselves.** `D185` checks Lean against JSON; add a check that each JSON value equals a recomputation from its PSV (for example, the `D182` null mean from the 200 draw rows).
> **10-4.** **Answer this round's instructions in the next `Feedback read:` line** (`REV-2026-12-07-10`).

## Standing items, for the owner

1. **`#142`:** now carries a confirmatory and a replication result below the leave-one-out mean; owner-gated.
2. **Decision:** apply the compatibility patches (in `D169`, `D173`, `D177`, `D181`, `D185`) to `D113` and `D117`: `main` has 55 modules, `53/55` compile unpatched (not recompiled this round), `55/55` with the patches.
3. **Redundant pull requests:** eight feedback pull requests are open (`#222`, `#227`, `#232`, `#239`, `#240`, `#245`, `#246`, `#247`); the newest (this round) carries every round `-05` to `-10`.
4. **Public Organon repository:** v1.1.0 on Zenodo; references not checked one by one; the TGDK letter is drafted, not sent.
