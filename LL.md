# Lessons learnt

*Started 24 November 2026. Written by a language model (Claude) at the owner's request, from the owner's review of
the E47 preflight session; not reviewed by another person. Procedure only: no clinical claim. The matching working
procedures are the skills in `.claude/skills/`.*

## LL-1. Keep every preflight script in the repository

**What happened.** The first P0 study of E47 was run from a session scratch folder. The session was lost, the
script went with it, and only a paragraph in `docs/PROPOSITIONS-MODELES.md` §8 remained. The study had to be
rebuilt from that paragraph, so its numbers cannot be compared line by line with the first ones.

**Rule.** A preflight script is written in `sim/` from its first line. Script, self-test output and log are
committed whatever the outcome, including when the test is not registered. `protocol/POWER-PREFLIGHT.md` point 4
already says so; it now applies to unregistered tests too.

## LL-2. Use cheaper fits for preflights

**What happened.** One simulated world took 25 to 45 minutes, nearly all of it in Nelder-Mead and BFGS with
finite-difference gradients: about 11 000 likelihood calls of 0.12 second each. Sixty worlds took about four and a half hours
on seven processes, and 40 null worlds give only a coarse 95th percentile.

**Rule.** Time one likelihood call and one fit before launching. Then, in order of preference: analytic gradients
of the closed form; a profile over the tested parameter with the other parameters warm-started from the
neighbouring point; BFGS started at the true values. The aim is several times more worlds for the same time.
Not yet done for model M: it is the first task before any further preflight on `sim/cell_level_model.py`.

## LL-3. Calibrate the threshold by simulation when parameters are weakly identified

**What happened.** In model M, g, r and rho trade off against each other. The first preflight read a mean null
likelihood ratio of 1.9 and 2 of 11 null worlds above 3.84, against 1.0 and 5 % for a chi-square with one degree
of freedom. Whether that came from the statistic or from fits stopping short could not be told without null worlds. The rebuilt
study, with each fit restarted from the other's optimum, found a mean of 0.77 and 1 of 40.

**Rule.** For a parameter near a bound or weakly identified, a simulated null is standard. The threshold is the
larger of the empirical 95th percentile and the mean null ratio times 3.84. The restricted fit is restarted from
the free optimum and back, and a negative ratio is treated as a failed fit, not as a result.

## LL-4. Put the threshold, the optimiser and the restart rule in the pre-registration

**Rule.** If a test depends on a fit, its pre-registration states the calibrated threshold, the optimiser
(methods, tolerances, maximum evaluations), the starting points and the restart rule. A fit that stops short then
cannot move the verdict, and a reader can check that the run used what was registered. This applies to E47 if it
is registered.

## LL-5. Leave a trail a new session can follow

**What happened.** After the loss, the state was recovered from the last commit, the tail of
`protocol/AMENDMENTS.md` and `docs/PROPOSITIONS-MODELES.md`; the memory directory was empty.

**Rule.** At each owner decision and before each run longer than an hour, write a memory note: what was decided,
what is running, where the output goes, what to do when it ends. Procedure: skill `resume-lost-session`.

## LL-6. Estimate the duration from a timed fit, then say it

**What happened.** The run was announced at about three hours and took about four and a half: the estimate came from one
likelihood call, not from a timed world under seven parallel processes.

**Rule.** Time one whole world under the planned load before giving a duration.

## LL-7. Checkpoint every long run; launch it detached

**What happened.** The E47 real run died with its session after about three hours of gates; the exclusive-log guard
then blocked a rerun, and a disclosed amendment was needed to repeat it. Nothing was saved in between.

**Rule.** Any run over about 30 minutes (1) stores each finished unit (world, fit, draw) in a checkpoint with
`sim/checkpoint.py` (deterministic seeds, one writer, fsync, torn last line ignored, meta must match), so a rerun
resumes and is not "a second run"; (2) writes the verdict log only at the end, from the full set; (3) is launched
with `sim/run_resilient.sh NAME MAX_RESTARTS -- cmd` (setsid, restarts, status and heartbeat files); (4) has a
memory note before it starts. A pre-registration or pre-run amendment says that resuming from a checkpoint with the
same seeds is part of the one run. Checkpoints hold raw per-unit results only; they never hold a verdict.

## LL-8. Write down the inconclusive tests with what they leave open

**What happened.** The aspirin track (S3, S3c, S3d) ended with nine steps that were neither a confirmation nor a refutation:
power too low, base fit rejected, endpoint wrong, compartment failing its control check. Each was committed, but the
reasons were spread over amendments and claims.

**Rule.** When a line stops without a verdict on the question, write one table of: the step, the result, why it is
inconclusive and not a refutation, and the reusable parts (script, input, design table); then list the angles not tried.
`docs/ASPIRINE-NON-CONCLUANT.md` is the model. A frozen rule that blocks the next step is a result: record it, do not
change the rule to pass.

## LL-9. Give parallel fill units disjoint file names; merge in a stated order

**What happened.** On 2026-11-28 two units (cancers_a_r2 and l6_r2) wrote the same L6 cards (sarcoma, biliary, anal, skin_non_melanoma) at the same time. The later write used `cat >` with no check, and the directory was untracked, so the first unit's text was lost. Its slot evidence kept PMIDs that no card records. Separately, several updates files rewrite the same `depends_on` and `evidence` lists in full, so the result depends on the merge order.

**Rule.** (1) Each unit owns its file names; a unit never overwrites a file it did not create (test for existence, append a section instead). (2) The orchestrator states a merge order for updates files that replace lists. (3) Every PMID in a slot's evidence must appear in a file listed in that slot, and this is checked after the merge.

## LL-10. A merged update file must not be applied twice; an owner decision needs a lock

**What happened.** On 2026-11-29 the owner decided that 24 slots stay DESIGNED. The next workflow's merge step replayed every earlier update file (the merger was documented as idempotent). The merger refused to lower a status but not to raise one, so 19 of the lowered slots went back to PRIOR and the validator still said ACCEPTED. The run's own record caught it.

**Rule.** (1) After an ACCEPTED merge the main session moves the applied update files to `results/layers_updates/applied/`; a merge step applies only new files. (2) An owner decision on a status is written as `status_cap` in the manifest; `apply_updates.py` refuses to raise above it and `validate.py` rejects a status above its cap. (3) "Idempotent" is a property to test, not to state: the regression test is to replay all old files and count capped slots that moved (must be 0).

## LL-11. Time a preflight world under the load of the real run, null and alternative, before fixing the number of worlds

**What happened (2026-11-29).** The age-growth preflight was timed on one null world alone (21 min) and announced as 8 hours for 160 worlds. Under 7 processes a null world took about an hour and the alternative world 72 min: about 27 hours. The number of worlds was already fixed in the amendment, so the run could only continue.
**Rule.** Before the amendment fixes the worlds: time one null and one alternative world while the other cores are busy (or multiply a solo timing by 3), and write the expected wall time in the amendment. If it exceeds a night, make the fit cheaper first (p0-preflight step 5) rather than launch.

## LL-12. A strict monotonicity rule must be written for the band width of the data

**What happened (2026-11-29).** Units U5 and U9 froze "at most one step against the trend, of at most 10 %" with decade bands in mind; the data came in five-year bands of percentages and the rule failed on noise while the direction was clear. The rule was applied as written.
**Rule.** A frozen shape rule states the band width it applies to (re-banding rule included) or uses a trend statistic with its uncertainty, and names the sex or subgroup split beforehand.

## LL-13. Stacked feedback pull requests collide on the registry; carry the older rounds into the newest branch

**What happened (2026-12-07).** Rounds `REV-2026-12-07-01` to `-04` each opened an owner-gated feedback pull request, and each appended its row to the end of `program/REVIEW-ROUNDS.psv`. Merging any one of them after another would conflict on that last line. Nothing was merged between rounds, so `#222`, `#227`, `#232` and `#233` all branched from different `main` commits.
**Rule.** When an earlier feedback pull request is still open, branch the new round from `origin/main`, cherry-pick the earlier rounds' commits (`git cherry-pick -x`), then add the new row. The newest pull request carries every round, the owner merges one, and the older ones are redundant (close them, with a comment). The older pull requests turn `CONFLICTING` after the merge; that is expected, not a defect.

## LL-14. A gate test in the shell must match the gate's real output, or it refuses good packages

**What happened (2026-12-07).** My merge loop required `FORM OK, READY FOR VALUE SPOT-CHECK` and `blocking: 0` on the same line of `ext_pr_check.py` output. The two are on different lines, so all four passing pull requests were reported `NOT MERGED`. No bad merge happened; the error was in my test.
**Rule.** Read the gate's output once, then test for the exact success line and for the absence of `OWNER GATE`. A pull request that the test refuses while the gate says `FORM OK` is a bug in the test: print the gate's last lines before concluding.

## LL-15. `scipy.stats.nct` returns NaN for large non-centrality; bracket the minimum detectable effect

**What happened (2026-12-07).** Recomputing `MDE_80` for a paired design (`D166`, `D171`) with `brentq` over a wide interval failed with "function value is NaN": `nct.cdf` is unreliable beyond a non-centrality of about 6.
**Rule.** For `MDE_80`, with `k = sqrt(n)/sd`, bracket `delta` between `0.5/k` and `5.5/k` (non-centrality 0.5 to 5.5); 80 % power at two-sided 0.05 sits near 3 to 4. Recomputed values then agree with the writers' to the last digit. If the root is outside the bracket the design has an unusual `n` or `sd`: check them before widening.

## LL-16. An "X adds over Y" result needs the random same-size set in its first sentence

**What happened (2026-12-07).** Four packages (`D168`, `D170`, `D172`, `D171`) reported that adding RNA, protein or mutations lifts held-out `ρ`. Each also ran `B = 200` random same-size gene sets. In `D170` the random `40`-gene sets lifted `+0.0725` against `+0.0967` for the named panel; in `D172` random `32`-gene panels beat the named one. The null sat in the second or third paragraph; the headline read as a gain of the panel.
**Rule.** In any ablation, the first sentence of the result states the gain of the named set and the gain of random sets of the same size. If the random sets match or beat the named one, the finding is "this modality helps", not "this panel helps". Instruction `03-4` of round `REV-2026-12-07-03` states it for writers.

## LL-17. One sampled answer of a generative model is not its prediction; average several, and test where the gain comes from

**What happened (2026-12-06/07).** CellGemma was decoded once per knockdown at temperature 0.7, and that single answer did not beat the mean shift: −0.004 on 150 knockdowns, and −0.0006 on cell 0 in the confirm run. The average of 3 decodes did beat it: +0.0108 [+0.0074, +0.0142] on 180 knockdowns. A pre-registered separating arm then compared 3 decodes on the same cell (+0.0112) with 3 different cells (+0.0111). They gain the same, so the gain comes from averaging, not from cell context.
**Rule.** For a sampled model, the unit of prediction is the mean of k ≥ 3 decodes; `sim/cellgemma_signature_bank.py` refuses k < 3 unless asked. When a design changes two things at once (cells and number of samples), add an arm that separates them.

## LL-18. A run of many hours on a Spot VM: checkpoint per row, resume at boot, frozen code, hourly reading

**What happened (2026-12-06/07).** The 620-row confirm run lasted 19.5 h on a preemptible VM.
- Each row was written to `out/rows/*.raw.json` with a fingerprint of its inputs and code.
- An `@reboot` crontab line relaunched the launcher, which skipped finished rows.
- The code ran from a `git archive` copy whose sha was checked.

No preemption happened; a restart would have cost one row. Separately, a `pkill -f <pattern>` matched the writer's own shell and killed it (exit 144).
**Rule.**
1. Checkpoint per row with a fingerprint and skip finished rows.
2. Add the `@reboot` resume line before launching, and remove it when the launcher prints "finished".
3. Run frozen code.
4. Read progress hourly: speed, ETA, free memory, resumes.
5. Stop processes by pid file, never with `pkill -f` on a pattern your own shell matches.

## LL-19. A signature feature must beat random signatures of the same weights

**What happened (2026-12-07).** In the first OrgaCell × CellGemma loop, adding 180 signature scores raised ERBB2's Spearman from about 0.47 to 0.49–0.59. But random permutations of the same weights did as well as CellGemma's signatures or the observed Replogle ones. Without the random arm this would have read as "CellGemma helps".
**Rule.** Any arm that adds projections onto gene signatures is compared first with the same number of random-signature projections (weights permuted, seed fixed). A claim is made only on that contrast. Same principle as LL-16.

## LL-20. Run the power preflight on the metric you will use, before downloading the test source

**What happened (2026-12-06).** The OrgaGemma independent test was first planned with Spearman over 4–5 metastatic sites. The preflight gave power of only 0.34–0.79, so the metric was switched to total-variation distance (power ≥ 0.93). The switch was documented, all before the Riihimäki tables were downloaded. The test then failed narrowly, and that result stands.
**Rule.** If a metric has few ranks per unit, check its power before any outcome data is read. Do not change the metric after download.

## LL-21. A random control for a set of signatures must keep the set's structure: relabel genes once per set

**What happened (2026-12-07).** Loops 1 and 2 of the OrgaCell × CellGemma bridge built "random signatures" by permuting each signature's weights separately. Real knockdown signatures resemble each other, so 180 of them span few directions; permuted one by one they become nearly independent and give a regression more to work with. The random arm was favoured, and "CellGemma does not beat random" was read against too hard a control.
**Rule.** A null set is the real set with gene names permuted **once for the whole set** (`sim/orgacell_tissue_match.py`). This keeps the Gram matrix and every weight distribution and removes only gene identity. Report an exact permutation p from many such sets. Then compare with a real set from a mismatched source, because real sets share generic gene modules.

## LL-22. Before launching parallel worlds, measure one world's memory and multiply by the number of processes

**What happened (2026-12-07).** A preflight of 20 simulated worlds on 7 processes was stopped by the session's memory guard: each world held 200 full relabelled copies of a 180 × 7,631 matrix per section, about 5 GB, on a 29 GB machine. No world had finished. Storing the permutation indices instead of the copies brought one world to 0.95 GB with identical numbers.
**Rule.** Time and measure **one** world first (peak memory, under a `ulimit -v` cap), multiply by the worker count, and write both in the amendment. Store indices or seeds, not copies. Give each world a fresh process (`maxtasksperchild=1`). After a memory stop, do not relaunch without the owner's word.
