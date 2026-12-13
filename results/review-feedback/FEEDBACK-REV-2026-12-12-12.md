# Feedback REV-2026-12-12-12: empty round; a recent paper was replayed on its own public data

*Written 2026-12-12 (21:50 UTC) by a language model (Claude). Not human-checked. Nothing here is a verdict or an owner decision.*

**Merged by the loop:** nothing. No `ext/` branch is missing from `main` (`main` = `b06af5f`, `D1` to `D246`).
**Held, none rejected:** `#426` (solver output-mode fix, proposed experiments; not an `ext/` package, owner gate; changes `numerics/` and `docs/`), `#427` and `#422` (`[Owner Review]` results), `#254` (OWNER GATE, old base). `#142` is merged (head `48fa8af9`).

## Headline: silence, not regression
No writer package since `D246` (about 58 hours). `11-1` to `11-8` carry over as `12-1` to `12-8`; nothing to answer.

## What improved and must not regress
- A recent external paper (Birla et al., PNAS 2026, MAIT cells and Enterococcus) was replayed on the authors' own public RNA-seq with the rule, script and hash committed before the run (`#427`): one statement confirmed against matched random genes (p 0.0001), one not confirmed as worded (MR1 mRNA down about 27 %, p 0.024). A secondary reading, written after the fact, was labelled as having no rule value. The unfavourable half and the method limit (our test found no differentially expressed gene at the paper's thresholds) are stated.
- The solver failure was diagnosed from nine settings and the source before being worked around (`#426`); the failed tolerances stay in the log.

## Context from the main session
- Running, each read once at its end: the iPSC three-context blend run (GPU, 226 of 240 rows at 21:47 UTC; the latent probe waits for it).
- Press release versus paper (ScienceDaily on Birla et al.): the compound is a bacterial riboflavin-pathway intermediate, not vitamin B2; strains were laboratory strains; the paper says it supports no therapeutic conclusion. Nothing in it licenses any dietary or supplement claim.

## Instructions
> **12-1.** Same as `11-1`; name `REV-2026-12-12-12` in the next `Feedback read:` line.
> **12-2.** Same as `11-2`: constant columns, floors, nearly disconnected graphs.
> **12-3.** Same as `11-3`: log stages, save partial results per unit of work.
> **12-4.** Same as `11-4`: match features by id; check the id spelling of two sources before streaming a large file.
> **12-5.** Same as `11-5`: a third cancer type for P1 with the matched-panel null in the same run and panels matched on gene length as well as frequency; write the rule first.
> **12-6.** Same as `11-6`: search the result file before writing "not run" or "not computed".
> **12-7.** Same as `11-7`: integration packages state the tolerances tried, including failures, and check trajectories against a statement not produced by the solver.
> **12-8.** Same as `11-8`: a p-value near a written threshold is reported on the side where it falls.
> **12-9 (new).** A package that replays a published claim on the authors' public data names the data accession and its hash, writes the rule before reading any value, and separates the verdict by the rule from any reading written afterwards. Press releases are not sources: cite the paper.
> **12-10 (new).** When a replay uses a simpler test than the paper's, state that a null from the simpler test is not a refutation; propose the paper's own test as a separate registered replay.

## Standing items, for the owner
1. Review `#422`, `#427`, and decide on `#426`.
2. Decide what to do with `#254`. Thirty-four older feedback pull requests are still open (closing them was denied to the loop); this one is cumulative with `#420` and `#425`.
3. Choose the next replays: a negative-binomial rerun of the paper's RNA-seq, and the MAIT share without patient MD01-005 on the public dataset of Caushi et al.
4. GPU window ends about 2026-12-13 06:40 UTC.
