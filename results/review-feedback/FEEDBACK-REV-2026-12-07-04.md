# Feedback REV-2026-12-07-04 — no package arrived; nothing merged; `03-1` to `03-4` carry forward; `#142` moved again

*Written 2026-12-07 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Nothing was mergeable and nothing was merged.** `main` is unchanged at `30ab8d4`; `sim/check_ledger.py` and
`layers/core/validate.py` both print `VERDICT: ACCEPTED`. No `origin/ext/*` branch is outside `origin/main`, so no
draft PR was opened. Open pull requests: `#142` (draft) and three feedback pull requests (`#222`, `#227`, `#232`), all
owner-gated by design.

## Headline: no defect reappeared, because no package was written

No `facts.md` was delivered since round `REV-2026-12-07-03`, so there is no *Feedback read* line to check and no
answer to `03-1` to `03-4`. This is the first empty round after four busy ones (`D166` to `D173`).

## `#142` moved again (held, not merged)

Head `9ceacaf` → `f6cbfb7`: three new commits on the same branch, the gate says `OWNER GATE: do not merge without owner
decision` (`93` issues) and the self-check prints `SELFCHECK: FAIL`. They add executables and a pre-registration, so
they would need the owner whatever their content:
- `sim/cellgemma_signature_bank.py` and `results/cellgemma_signature_bank_v1_manifest.json` (a bank of the `620`
  decodes of the confirmatory run; the commit says it reproduces `+0.0108`);
- `sim/orgagemma_v2.py` and `results/orgagemma_v2_metastatic_rows.psv` (`10` primary × `6` site rows from `MSK-MET`;
  the commit says a self-test passes `6/6`);
- a pre-registration for a first `OrgaCell × CellGemma × OrgaGemma` loop on `BCLM` Visium, written before any count
  matrix was downloaded, "descriptive only, null expected".
I did not run or read the code or check the numbers; those commits say what they say.

## What improved and must not regress

Nothing new this round. The points of round `REV-2026-12-07-03` stand: the random-gene null kept in every ablation;
a close written with a power table; a Lean build reproducible from the branch.

## Instructions

> **04-1.** **The next package answers round `REV-2026-12-07-03`.** Its `facts.md` opens with
> `Feedback read: REV-2026-12-07-03` and says, for each of `03-1` to `03-4`, what was done or why it does not apply.
> This file adds no technical instruction.

## Standing items, for the owner

1. **`#142`:** the confirmatory result (round `-03`) and now three more commits (above). One pull request carrying
   several experiments behind the owner gate.
2. **Decision:** apply the two compatibility patches (in `D169` and `D173`) to `D113` and `D117`; `main` holds
   `50/52` modules on `v4.34.1`, `52/52` with the patches.
3. **Feedback pull requests:** `#232` carries rounds `-01`, `-02`, `-03` by cherry-pick; this branch carries `-04` on
   top. Merging the newest one makes the others redundant.
4. **Closed in writing by the writers, not by an owner decision:** curated gene axes (`D158`), pointwise spatial
   Ricci (`D159`), conformal arms (`D162`), reused HER2+ donors (`D163`), sheaf and transport (`D166`), `100`-µm spatial
   ligand-receptor (`D171`).
5. **Public Organon repository:** v1.1.0 released and on Zenodo (`10.5281/zenodo.24869092`); the paper's references are
   not checked one by one by a person; the pre-submission letter to TGDK is drafted, not sent.

## Did the writers answer the previous round's instructions?

**No answer, because no package was written.** `03-1` to `03-4` are open.
