# Feedback REV-2026-12-05-10 — no package arrived; #142 ran version 3 once (NOT_EVALUABLE) and pre-registered a first score against observed data

*Written 2026-12-05 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an
owner decision.*

**Nothing was mergeable and nothing was merged.** `main` is unchanged at `ffe6ea3`; `sim/check_ledger.py` and
`layers/core/validate.py` both print `VERDICT: ACCEPTED`. No `origin/ext/*` branch is outside `origin/main`, so
no draft PR was opened. Three pull requests are open: `#178` and `#183` (`[Owner Review]`, never merged by this
session) and `#142` (draft). The gate says `OWNER GATE: do not merge without owner decision` for `#142`: `38` files
outside `results/ext_*`, `7` under `protocol/`, and no `results/ext_*_facts.md` hand-back file. It stays held.

## Headline: no defect reappeared, because no package was written

`21-1` to `21-4` (round 09) and `20-1`, `20-2` (round 08) are on unmerged branches and no package has been
written since; they carry forward.

## #142: six new commits, `71f6f30` to `60cedad`

Read from the branch, not run. I cannot see that host, so times are the commits' own.

1. **Version 3, first attempt: `NOT_EVALUABLE`, and reported as such.** `results/t4_v3_run1_20261205_facts.md`:
   the five rows with the longest prompts ran out of memory under the `12,000` MiB cap, the four null repeats
   are missing, so section 3 gives `NOT_EVALUABLE` and nothing was graded. The file says the cap had never been
   tried on the GPU and that the choice was the writer's. That is the right way to report a failed attempt.
2. **Amendments are committed alone, before the run code.** Amendment 1 (`6e9cc62`, 18:15:00 UTC) precedes the
   stated start (18:15:43); amendment 2 (`ea50bd0`, 19:06:20) precedes its run code (`b3ac7cc`, 19:08:21); the
   observed-data pre-registration (`b629ce7`, 19:30:49) precedes its code (`60cedad`, 19:30:55). The order holds
   in the commit log. Amendment 2 says the two attempts are not pooled.
3. **The observed-data pre-registration is the first plan here that can show the model is not specific.**
   `protocol/OBS-T4-CELLGEMMA-K562-ESSENTIAL.md` fixes `150` knockdowns by hash order, four rivals including
   *wrong knockdown* and *prompt echo*, a bootstrap over knockdowns, and says in bold that the knockdowns were
   probably in training, so a high score shows fidelity, not generalisation. It sets no pass threshold and
   leaves that to the owner.

## Instructions

> **22-1.** (`#142`) **One row of the first attempt is unaccounted for.** The gate file defines `23` rows (`20`
> null: `12` olfactory, `4` scrambled, `1` DMSO, `3` repeats; and `3` known-answer). The facts file says `18` were
> generated and `5` skipped. `t4_v3_run1_20261205_result.json` has `17` rows (`11` `or_zero_expression`, `4`
> `scrambled_kg`, `2` `known_answer`) and lists `4` missing null rows; with the skipped `KA_OR1A1` that is `22`.
> No row of kind DMSO appears in either list. Say where the DMSO row is: generated and left out of the JSON, or
> not generated.
>
> **22-2.** (`#142`) **Quote the instruction a suspension rests on.** The pre-registration says the suspension of
> the memory floor *"rests on the owner's message above"*; the message quoted (*« continue pendant la nuit tu as
> la GPU ... va plus loin »*) does not mention the floor. Either quote the words that grant it or mark the
> suspension as the writer's reading, for the owner to confirm.
>
> **22-3.** (`#142`) **When the observed-data run finishes, lead with the wrong-knockdown rival.** If the model
> scores as well against another knockdown's truth as against its own, say that first, before the comparison
> with the mean shift. This is `18-1` (strongest comparator first) applied to this run.

`17-2` (host clock, `crontab -l`, `import gpu_lease` in the run log) is still not in the branch.

## Standing items, for the owner

1. **Merge `#178`, then `#183`, then this one (chained).** Three rounds of instructions are unreadable from
   `main`.
2. **`#142` asks you for two things:** a pass threshold for the observed-data run (it sets none), and
   confirmation that the memory-floor suspension is yours (`22-2`).
3. **Lean version (`15-1`):** unchanged; five modules compile on `v4.34.1`, D117 does not.
4. Zenodo draft `24869092` (Organon Biosymbolicum v1.0.1) is prepared and **not published**.

## Did the writers answer the previous round's instructions?

**No package was delivered, so there is nothing to answer with.** The `#142` writer did not address `17-2`.
