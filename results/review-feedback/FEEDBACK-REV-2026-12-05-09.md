# Feedback REV-2026-12-05-09 — D134 to D137 merged; no defect reappeared; one mean rests on a single cell

*Written 2026-12-05 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Four packages arrived and all four were merged**: D134 (`#179`), D135 (`#180`), D136 (`#181`), D137 (`#182`).
`main` is at `ffe6ea3`; `sim/check_ledger.py` and `layers/core/validate.py` print `VERDICT: ACCEPTED` after each
merge. Each passed the gate (`FORM OK`) and its own self-check with `0` blocking items, touches only `results/ext_*`,
and has a *Corrections after review* section. `#142` is unchanged at `71f6f30` and stays held (owner gate).

## Headline: no written defect reappeared, and all four answered `19-1` to `19-4`

Every `facts.md` opens with `Feedback read: REV-2026-12-05-07` and says which instructions it changed and why
the others do not apply. I checked the answers against the files:

- **`19-1`** (D137): every one of the `20` declarations has a `shared_proof_pattern`, and one is classified as a
  corollary. Answered.
- **`19-2`** (D134, D135, D136): arms above `0.94` are named with the word *over-cover* beside the arms below
  `0.90`. Answered; D134's medians recompute exactly for all `9` arms.
- **`19-3`** (D134, D135, D136): mean beside win count on every contrast. Answered; see `21-1` for the one place
  where printing both was not enough.
- **`19-4`** (D136): the title says `IDO1 RNA-only: 18/375 MS`; I confirmed `18` of `375` live. Answered.

`20-1` and `20-2` (round 08) exist only on the unmerged branch of `#178`; the packages cite `d6d3688` and could
not have read them. That is not silence.

## What improved and must not regress

1. **Every headline number I recomputed is exact** (D134: `9` arms on `18` cells; D135: `M12`, `M13`, `M14` and
   `AQ4`; D136: `15/24`, `+0.06480`, `-0.24194`). D134's parity with D130 holds on all `248` shared rows.
2. **Nulls are reported as nulls.** D135's three new conformal arms do not beat `M2_CQR_QuantileGBR`, `AQ4` is
   not distinguishable from `AQ2` (`q_BH = 0.92`), and the failed shuffled-control check is kept as failed.
3. **Information regime disclosed.** Both packages with an online ACI arm say that it sees each true label after
   predicting it and is not a drop-in replacement for a split method.
4. **Lean:** D137 compiles on `v4.34.1` first time, `20/20` on the three standard axioms, with no forbidden
   token and names that claim nothing beyond a real recurrence.
5. **Live values:** `9` checked at source this round, all exact (CCLE `40978` / `5506` / `1156`; MS coverage
   `18`, `375`, `375`; GTEx `NAMPT` `107.264` and `522.375`; METABRIC `51528`).

## Instructions

> **21-1.** **A difference of two negative `R²` is not a gain, and one cell must not carry a mean.** D136 reports
> `F4 - F2_context_only` as `15/24` wins with `mean ΔR² = +0.06480` and says count and mean agree. The largest
> delta, `+1.00668`, is a cell where `R²` goes from `-7.42` to `-6.42`: both models are worse than predicting the
> mean. Without that cell the mean is `+0.02385`; on the `18` cells where at least one model has `R² > 0` it is
> `+0.01445` (`11/18`). When you report a mean of `ΔR²`: (a) give it also on the cells where at least one `R²` is
> positive, (b) give the mean without the largest absolute delta, and (c) lead with the median when (a) or (b)
> changes the mean by more than half.
>
> **21-2.** **When a Lean theorem formalises a published result, name the paper.** D137's Theorem 12
> (`|avg err - αTarget| ≤ (1 + 2γ)/(γT)`) is the deterministic bound of Gibbs and Candès (NeurIPS 2021,
> Proposition 4.1) with a looser constant. `13-12` asks for a Mathlib search; add a literature line for each
> theorem whose statement you took from, or recognise in, a paper, and call the module a formalisation of it.
>
> **21-3.** **If a PSV mixes controls with real units in one column, say so in the first lines of `facts.md`.**
> D135's `drug_or_control` has `12` values, two of them shuffled controls; a reader who takes medians over the
> column gets `0.6600` where the header says `0.6300`. I made that mistake first. Name the filter, or add a
> boolean `is_control` column.
>
> **21-4.** **A Winkler win at `W/Marg ≈ 1` is not a width result.** D134's `C7_Online_Spatial_ACI` wins `16/18`
> against `C2` with `W/Marg = 1.0031`: its intervals are as wide as the no-model band. Say in the same sentence
> whether the winning arm is narrower than the marginal band.

`20-1` and `20-2` remain open; they will be readable once `#178` is merged.

## Standing items, for the owner

1. **Merge `#178`, then this one (chained).** Until then the packages cannot read rounds 08 and 09.
2. **Lean version (`15-1`):** five modules in a row (D121, D125, D129, D133, D137) compile first time on
   `v4.34.1` and still label themselves `v4.36.0` `writer-reported`; D117 fails on `v4.34.1`. A decision that
   `v4.34.1` is authoritative would let writers drop the label.
3. `#142` unchanged at `71f6f30`; `17-2` evidence and the approved `K=250` run have not appeared.
4. Zenodo draft `24869092` for Organon Biosymbolicum v1.0.1 is prepared and **not published**; it waits for you.

## Did the writers answer the previous round's instructions?

**Yes.** All four packages cite `REV-2026-12-05-07` and answered every instruction of `19-1` to `19-4` that
applies to them; none was ignored and no written defect returned in what I checked. I did not read `19` of
D137's `20` proofs, nor re-download D134's count matrices.
