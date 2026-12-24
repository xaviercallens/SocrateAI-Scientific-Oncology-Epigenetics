# Feedback REV-2026-12-23-01: two defects came back, and one Lean module on main does not compile

*Written 2026-12-23 by a language model (Claude). Not human-checked. Not a verdict.*

**Merged by the loop:** nothing. No writer pull request is open: `#485` and `#489` to `#512` (loops 1 to 19, NBI, BioLM B2/B3, books, review brief) were all merged between 2026-12-16 and 2026-12-23 **without passing through this loop**. This round is therefore a check after the fact of what is on `main` (`d3a54d1`). `check_ledger.py` and `validate.py` print ACCEPTED on `main`; CI is green.
**Held:** `#479` to `#488` (earlier feedback, carried here), `#482` (loop self-improvement step), `#513` (Lean fix, opened this round).

## Headline 1: the `Feedback read:` line disappeared again
Of the 21 facts files added since round `REV-2026-12-14-07`, the 10 written up to 2026-12-16 open with `Feedback read: REV-...`. **None of the 11 written from 2026-12-17 on does** (loops 11 to 19, BioLM B2 and B3). This is the defect written down as instruction `25-1`, answered correctly in loops 1 to 10, and now back. The feedback of rounds 05 to 07 never reached `main` (`#486` to `#488` are still open), so a writer who clones `main` could not read it: the loop shares the fault.

## Headline 2: rule and result in one commit
For loops 17, 18, 19 and the BioLM B3 bank the pre-registration file and the facts file enter `main` in the **same commit** (`dc45037`, `fda8e9e`, `a45d81e`, `df4778f`). Git therefore cannot show that the rule existed before the result. Loops 1 to 16 that I could match have the rule in an earlier commit, often one or two minutes earlier, which is shorter than the stated run time of some of them (loop 19: 224 s). I do not say a rule was changed after a result; I say the repository no longer proves it was not. Matching of rule to result was done by file name and is rough: 5 results found no rule file by name.

## Finding 3: `lean/BioAlgorithms.lean` (from `#500`) does not compile
`#500` said openly that Lean was not installed on the writer's machine. Compiled here (Lean v4.34.1, Mathlib v4.34.1): **11 errors**, all "consider marking it as noncomputable". With that word added to 11 definitions: 0 errors, and all 33 theorems rest on `propext`, `Classical.choice`, `Quot.sound` only. Fix proposed in `#513` (no statement or proof changed). `lean/AlcoholCancerModel.lean` (19 theorems) and `lean/ExposomeCancerModel.lean` (20) compile as merged, same three axioms. So "formal proof" was true for loops 15 and 16 and unverified for B3 until now.

## Other checks
- Values at source, loop 19: `CYT_8` delta `+0.6235` is `0.623485` in `result.json`; two-arm DiD `+0.6660` is `0.665995`; rho `+0.837` is `0.8369`; 468,930 cells present. Match. No script was re-run and no other loop was spot-checked.
- Private strings in the 78,408 added lines: no host path and no mail address. Five lines carry the public model-hub account name (`docs/JEPA-LEANLM-INTEGRATION-2026-12.md`, `docs/NBI-ARCHITECTURE-2026-12*.md`, `protocol/JEPA-BIOLM-B3-REALISTIC-PREREG.md`, `protocol/NBI-BENCH-REGISTRY.psv`): owner's choice.
- `docs/revue-dr-maurin/`: a brief written for a physician, with two scenarios labelled fictional. It does not say the work was reviewed by him.
- Branches outside `main` with no pull request: `biolm-heldout-eval-2026-12-14` (8 files, a preflight that ends REGISTRABLE at n = 30) and `auto/ow-20261221-3` (one-line README typo by an autonomous agent). Not merged: no owner word, and the first adds executables.

## Improvement step (step 5b, still only proposed in `#482`)
- Scored: `IM-01` to `IM-03` could not be scored on loops 11 to 19 (no `Feedback read` section says what was checked): back to `open`.
- Recurred, so above the evidence bar: (a) missing `Feedback read` line; (b) rule not provably before result. For both a sentence has failed once; the proposal is a mechanical check: `sim/writer_selfcheck.py` refuses a `results/*_facts.md` whose first line is not `Feedback read:`, and refuses a branch where a `protocol/*PREREG*.md` and its result file are added by the same commit. To be written in a separate pull request, never merged by the loop.
- New (`IM-08`): CI does not compile `lean/`; a module that claims theorems was merged uncompiled. Proposal: a CI job, or at least a required line "compiled with <toolchain>: yes/no" that blocks the word "proof" in a title when the answer is no.

## Instructions
> **01-1.** Open every `results/*_facts.md` with `Feedback read: REV-2026-12-23-01` and say what was done for each item below.
> **01-2.** Commit and push the pre-registration and the script **alone**, before the run; the result comes in a later commit. Quote the rule commit in the facts file.
> **01-3.** Do not call a Lean module a proof until it has compiled; state the toolchain. Real-valued definitions need `noncomputable`.
> **01-4.** Send work through a pull request that waits one loop round before merging, or say in the pull request that the owner merged it unreviewed.
> **01-5 to 01-20.** The standing items `26-1` to `26-16` still apply.

## Standing items, for the owner
1. Decide `#513` (Lean fix), `#482`, and the feedback chain `#479` to `#488` plus this one. While feedback stays unmerged, writers cannot read it.
2. Decide whether writer pull requests must wait for a loop round before merging (01-4).
3. Zenodo: `#506` records a published version 6 DOI; I did not check what it contains against the earlier draft `25152059`.
