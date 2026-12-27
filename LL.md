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
---

*Entries `LL-23` through `LL-36` added 2026-12-10 from Waves 40–63 (`D150`–`D241`, review rounds `REV-2026-12-06-02` through `REV-2026-12-10-03`, `#334`, `#335`, `#346`) and synchronized with portable cross-agent skills (`.agents/skills/` and `.claude/skills/`). Procedure and empirical methodology only: no clinical claims.*

## LL-23. Test every proposed method directly against its plain baseline on the same units

**What happened (2026-12-09, Waves 61–62: `D230`–`D233`, `D235`, `REV-2026-12-09-10` `10-1`).** Four `OrgaSim-Topo` packages (`D230`–`D233`) cleared shuffled-label nulls while beating plain baselines (`ExprDissim_Cut`, 30-gene Ridge, binary driver indicators) in `0/4` packages. In `D235` (`n_train = 10,655` MSK-MET), zero-gene `Instability_Only_H20` (`+0.04200` AUROC, `-0.001185` Brier) strictly dominated `Curated_65_H20` (`+0.03870`, `-0.000704`), proving that testing `Curated_65_H20` only against zero-covariate `H00` would have hidden a dominated model.

**Rule.** The plain baseline is the null for a method. Make `Delta = Proposed_Method - Plain_Baseline` on the exact same held-out units the primary test and state that comparison in the first paragraph.

**Verification.** `methodological-rigor-and-baselines` Law 1; `elephant-goldfish-critic` Lens 1; `loop_preflight.py`.

**Transferable to.** `Universal (all ML and empirical benchmarking projects)`

## LL-24. State the selection rule explicitly, then split independent units 50/50

**What happened (2026-12-09, Waves 61–62: `D232`, `D234`, `REV-2026-12-09-10` `10-2`).** `D232` removed the 3 most negatively curved edges on the full colorectal graph (`4/4` passes on `delta_lam2` vs random edges, `0/8` on surviving edges). `D234`'s synthetic calibration proved that selecting and evaluating on the same graph yields a `1.000` (100 %) circular false-positive rate under pure null graphs (`n = 300, 600, 1000`), whereas splitting patients `50/50` and comparing against unweighted edge-betweenness brings Type-I error to `0.020–0.045`.

**Rule.** Write the exact selection rule in prose. Split independent units `50/50`: select target nodes, edges, or features strictly on Half A, and evaluate downstream effects strictly on Half B against a plain baseline selection rule chosen on Half A.

**Verification.** `methodological-rigor-and-baselines` Law 2; `topological-organ-simulator` Phase-2 Split Gate.

**Transferable to.** `Universal (graph ML, counterfactual interventions, feature selection)`

## LL-25. Stop repeating null lines; require a pre-registered baseline-as-null protocol before resuming

**What happened (2026-12-08/09, `D211`, `D220`, `D227`, `D230`–`D234`, `REV-2026-12-09-10` `10-3`).** Repeating small cBioPortal methylation cohorts (`D211`), re-evaluating the same `1,088` non-MSK patients (`D220`), adding un-preregistered GeoMx slides (`05-3`), or running a 5th empirical `OrgaSim-Topo` cohort after `4/4` baseline nulls (`D230`–`D233`) consumes budget without adding discriminating evidence.

**Rule.** After 3–4 consecutive nulls on the same line or sample, file a written line closure and halt empirical sweeps. Resume only after an owner-approved pre-registration in `protocol/` with adequate power (`>= 0.80`) and the plain baseline as null.

**Verification.** `closed-loop-peer-review` Stage 1; `topological-organ-simulator` Step 5.

**Transferable to.** `Universal (R&D portfolio governance and autonomous research loops)`

## LL-26. Flag matched random-panel null shares >= 50 % and state shares near 50 % plainly

**What happened (2026-12-09/10, `D226`, `#335`, `D235`–`D239`, `REV-2026-12-09-10` `10-4`, `REV-2026-12-09-11` `11-4`).** In `D226` pediatric AML, matched random CpGs reproduced `96.7 %` of enhancer AUROC (`+0.0137` margin), and the original protocol flag read reversed (`< 50 %`, corrected in `#335`). Across Waves 62–63, matched random gene panels retained `72.8 %` (`D235`), `88.1 %` / `115.3 %` (`D236`), `49.7 %` / `49.0 %` (`D237`), `48.2 %` (`D238`), and `81.2 %` / `41.3 %` (`D239`).

**Rule.** Compare every curated panel against `B >= 200` frequency/expression-matched random panels of identical size (`is_control = true`). Compute `matched_null_share_pct = 100 * (null_mean - chance) / (obs - chance)` and flag whenever `>= 50.0 %`. Never describe a `35 %–50 %` share as "below the flag" or "passing": explicitly write *"random panels reproduce about half (XX.X %) of the gain"*. Never call a `>= 60 %` flagged share "about half".

**Verification.** `methodological-rigor-and-baselines` Law 3; embedded `verifier_script` recomputation from PSV control rows.

**Transferable to.** `Universal (feature selection, biomarker panels, ablation studies)`

## LL-27. Never trust a noise-diluted residual permutation null; use paired unit-level bootstrap

**What happened (2026-12-09, `D237`, `REV-2026-12-09-11` `11-3`).** Adding `30` permuted binary `Mut30` noise columns to Ridge/RBF diluted regularization relative to the `30`-feature `Plain_RNA30_Linear_Ridge` baseline, pushing Freedman-Lane permutation `null_mean_delta_r2` negative (`-0.0161` to `-0.0214`) so all `4/4` contrasts cleared `q_4 <= 0.05` while `3/4` paired cell-line bootstrap 95 % CIs straddled zero.

**Rule.** A biased null is not a test. For unequal-dimension model comparisons on the same units, report `10,000`-draw paired unit-level bootstrap (`95 % CI`, two-sided `p_boot`) as the primary test and omit biased permutation p-values from headlines. When computing cross-fold OOF metrics with tied baselines (`D228`, `D235`), evaluate pairs strictly within `(fold, stratum)` to avoid leave-fold-out anti-correlation bias.

**Verification.** `methodological-rigor-and-baselines` Law 4; `elephant-goldfish-critic` Lens 1.

**Transferable to.** `Universal (tabular ML, model comparison, cross-validation)`

## LL-28. Evaluate conformal intervals at exact matched coverage using C0's matched width

**What happened (2026-12-09/10, `D232`, `D233`, `D236`, `D240`, `D241`, `REV-2026-12-06-02` `24-4`).** Interpolating `width(arm, alpha)/width(C0, alpha)` at a shared grid `alpha` caused width-to-ratio anti-monotonicity in `D233`. A narrow `[0.03..0.18]` grid failed to bracket `0.900` on left-floored targets (`-4.5`). Symmetric split-conformal intervals lost to asymmetric `C0` quantiles on `matched_winkler` in `D233`, `D236`, and `D240`, and cross-assay LOSO shift in `D241` collapsed nominal `0.10` coverage to `0.34–0.56`.

**Rule.** Sweep a wide grid (`[0.01..0.48]`), interpolate each arm independently to exact `cov = 0.900`, compute `matched_w_over_marg = matched_width(arm at 0.900) / matched_width(C0 at 0.900)`, and assert strict pairwise monotonicity. If domain shift prevents bracketing `0.900`, record `bracket_ok = 0` without extrapolating. Always report `Coverage`, `Width`, `Winkler`, and `W/Marg` together, and disclose any `Winkler > C0` or `W/Marg >= 0.90`.

**Verification.** Embedded `verifier_script` ratio & monotonicity assertions; `neurosymbolic-ml-rigor` & `methodological-rigor-and-baselines` Law 8.

**Transferable to.** `Universal (uncertainty quantification and conformal prediction)`

## LL-29. Generate Paragraph 1 and every two-arm contrast programmatically from saved JSON

**What happened (2026-12-09, `D235`, `REV-2026-12-09-11` `11-1`, `24-2`).** Paragraph 1 of `D235` stated that `Curated_65_H20` beat `IMPACT468` by `+0.02358` AUROC, which was `IMPACT468`'s own gain over `H00`; the true contrast `Curated_65 - IMPACT468` was `+0.01511`, as recorded in the JSON and table.

**Rule.** Keep Paragraph 1 to `<= 2` short sentences (`<= 45` words, zero semicolons), render it programmatically from the saved JSON artifact, verify every two-arm contrast equals exact `A - B`, store every cited number in `_summary.psv`, and assert `100 %` primary PSV-to-JSON parity inside an embedded `<= 115`-line verifier.

**Verification.** `build_facts_markdown(json.loads(...)) == saved_md` assertion; `verifier_script --offline`; `writer_selfcheck.py`.

**Transferable to.** `Universal (automated scientific reporting and audit pipelines)`

## LL-30. Protocol proposals in `results/` are not pre-registrations; read zero target outcomes

**What happened (2026-12-09, `D219`/`D226`, `D234`, `D235`, `REV-2026-12-09-11` `11-2`).** `D234` (3 fresh cohorts) and `D235` (`4,675` held-out MSK-MET patients) proposed locked protocols inside `results/`, while `D226` executed before a recorded owner window word.

**Rule.** Read zero outcomes from any proposed cohort or hold-out split until the owner moves the protocol into `protocol/` and approves the execution window. Explicitly record `0` outcome overlap in JSON, PSV, and Paragraph 1.

**Verification.** `karpathy-autoresearch-and-external-discovery`; `elephant-goldfish-critic` Lens 2 & 4.

**Transferable to.** `Universal (pre-registered testing and hold-out governance)`

## LL-31. Name every transductive batch-alignment step in Paragraph 1 alongside the inductive baseline

**What happened (2026-12-10, `D240`, `REV-2026-12-10-03` `03-1`).** Across disjoint `aml_stjude_2024` (CPM) and `aml_target_gdc` (TPM) cohorts, `Target_ZScore_Aligned` rescued external `AGE` `R^2` (`+0.2339` / `+0.2991`) by standardizing target features using the target cohort's own unlabeled means and SDs, while strictly inductive source-only `Plain_Log1p_TrainZ` failed (`-0.059` / `-0.115`). Calling the arm zero-shot obscured the transductive batch step.

**Rule.** Whenever a model uses target-cohort feature distributions (means, SDs, quantiles) before prediction, explicitly name it **transductive batch alignment** in Paragraph 1 and report the strictly inductive (source-only statistics) result right beside it.

**Verification.** `methodological-rigor-and-baselines` Law 5; `elephant-goldfish-critic` Lens 1.

**Transferable to.** `Universal (domain adaptation, cross-hospital/cross-batch ML)`

## LL-32. Circular and part-whole targets are not results

**What happened (2026-12-10, `D241`, `REV-2026-12-10-03` `03-2`).** On `acc_2019`, predicting `log1p(TMB_NONSYNONYMOUS)` from `Mut30` (30 frequently mutated genes) placed predictors inside the target's own numerator once `Study_Only` absorbed assay panel size; removing `Mut30` (`CNA30_Only`) collapsed `R^2` to `+0.0332` (trailing random panels at `246.7 %`).

**Rule.** Never report a panel's prediction of a quantity whose definition counts its own features as a gain. Remove every overlapping predictor from the panel, or drop the circular target entirely.

**Verification.** `methodological-rigor-and-baselines` Law 6; `elephant-goldfish-critic` Lens 1.

**Transferable to.** `Universal (tabular ML, bioinformatics, risk/index modeling)`

## LL-33. Open known-property reproductions with "recovers" and a citation in Sentence 1

**What happened (2026-12-10, `D238`, `REV-2026-12-10-03` `03-3`).** On `pancan_pcawg_2020`, `93` whole-genome mutational signatures (`SBS/DBS/ID`) reached `0.977` tissue macro-AUROC (`+0.1304` over 30 driver genes), reproducing a well-established property of whole-genome signatures rather than a novel methodological gain (and nothing beat cancer type alone on age).

**Rule.** When a benchmark reproduces a known domain property, write `"recovers [property]"` in the first sentence with a citation to the primary literature, and reserve novelty framing strictly for incremental gains above known baselines.

**Verification.** `methodological-rigor-and-baselines` Law 7; `elephant-goldfish-critic` Lens 2.

**Transferable to.** `Universal (scientific ML and benchmark reporting)`

## LL-34. Isolate pre-push review in a zero-context Goldfish Critic before pushing any wave

**What happened (2026-12-09/10, Waves 61–63: `D232`, `D233`, `D235`, `D241`).** Full-context builder sessions ("Elephants") missed critical defects — `24-4` conformal ratio non-monotonicity (`D232`/`D233`), `D235` cross-fold pooling inflation (`+0.05026` vs `+0.03870`) and dominated candidate selection, and `D241` `Mut30->TMB` overlap — all caught pre-push by an isolated read-only zero-context critic ("Goldfish").

**Rule.** Before pushing any wave or major PR, spawn a fresh zero-context critic reading only the committed diff and `origin/main`. Fix every `[CRITICAL]` finding, re-run all CI gates, and obtain `GOLDFISH_VERDICT: CLEAR` before pushing.

**Verification.** `elephant-goldfish-critic`; `organon_ci.py --audit-branch`.

**Transferable to.** `Universal (all multi-agent coding and research workflows)`

## LL-35. Separate foundation-model cell recall from tissue transfer; test low-weight priors honestly

**What happened (2026-12-07/10, `#334`, `#346`, `#316`).** Averaging 3 decodes of 16-bit `CellGemma` passed the mean-shift gate on `K562` (`+0.0108`) and `Jurkat` (`+0.0207`, `#334`), failed on `HepG2` (`+0.0019`), and trailed leave-one-out measured means on all three. In `OrgaCell` spatial sections, measured lab perturbations carried strong tissue signal (thymus `z = +12.0`, liver `z = +8.9`), whereas CellGemma's predicted `Jurkat` (`p = 0.975`) and `HepG2` (`p = 0.25`) signatures showed no tissue signal (`#346`).

**Rule.** Never extrapolate single-cell benchmark passes to tissue transfer, never present unvalidated model signatures as confirmed, and never cite an unfinished or unrun blend test (`#316`) as mechanistic evidence. Test foundation models strictly as low-weight priors (`w ~ 0.1`) against strong empirical baselines on unseen targets.

**Verification.** `closed-loop-peer-review`; `karpathy-autoresearch-and-external-discovery`.

**Transferable to.** `Foundation models, transfer learning, and bio-AI integration`

## LL-36. Enforce strict arithmetic naming, byte-identical prior chains, and demand-driven Lean 4 additions

**What happened (2026-12-05/09, `65` merged Lean 4 modules, `1,110` public theorems, `REV-2026-12-05-05` `17-1`, `REV-2026-12-09-05` `05-4`).** Earlier Lean modules drew defects when theorem titles claimed matrices, eigenvalues, or cohomology while proving `Finset` sums over `R`, or when `def`s were counted alongside `theorem`s. After module `#65` (`D225`), new modules were paused until an empirical package explicitly needs one.

**Rule.** Name every Lean 4 theorem and title strictly after the exact objects defined in code (`17-1`), count public `theorem`/`lemma` separately from `def` (`15-4`), keep `< 0.40` statement/proof similarity against Mathlib4, keep prior modules byte-identical, and add module `#66+` only when a data package states a concrete formal requirement (`05-4`).

**Verification.** `lean4-formal-hygiene`; `organon_ci.py --run-evals` (`eval_d125_catches_17_1_weyl_overclaim`).

**Transferable to.** `Formal verification (Lean 4 / Coq / Isabelle) and neuro-symbolic proofs`

## LL-37. Commit reproduction-checked run scripts in `sim/` before any held-out execution

**What happened (2026-12-10, Wave 64, `#360`, `REV-2026-12-10-05` `05-1`..`05-2`, `feat/d234-d235-registered-run-scripts`).** Registered proposals (`D234`, `D235`) originally shipped only short embedded verifiers while the full fitting code lived in session scratch files. Reimplementing from prose risked testing a different estimator than the one whose power was measured. Furthermore, zero-context Goldfish review of the first draft of `sim/run_d234_phase2.py` caught five latent defects in the unexecuted `--run-registered` path (unsequenced sample contamination, flat conformal clamping, fold-external graph construction, `B = 2,000` bootstrap, and missing `P2a`/`P2b` components) before a single held-out cohort was touched.

**Rule.** For every registered experiment, commit the complete standalone run script in `sim/` with both an offline `--selftest` and a `--reproduce-only` gate that reproduces the writer's already-used data within registered tolerances before reading any held-out outcome. Gate held-out execution behind an explicit owner-authorization CLI flag PLUS an automatic inline reproduction check that fails closed on any tolerance breach.

**Verification.** `sim/run_d234_phase2.py --selftest` (`16/16`), `sim/run_d235_holdout.py --selftest` (`11/11`), `--reproduce-only` (`REPRO_GATE: PASS`), `closed-loop-peer-review`, `elephant-goldfish-critic`.

**Transferable to.** `Universal (all pre-registered experiments, clinical/ML benchmarks, and reproducible pipelines)`

## LL-38. Pull study provenance (first author, year, PMID, sequenced lists) directly from live APIs, never from memory

**What happened (2026-12-10, Wave 64, `D242` `hcc_clca_2024`, Goldfish pre-push audit).** When citing `hcc_clca_2024` under `03-3` ("cite the source"), the draft attributed the cohort to `Gao et al. Nature 2024` (conflating the 2019 *Cell* CHCC-HBV first author) instead of the live cBioPortal study record `Chen L et al. Nature 2024` (`PMID 38355797`). Similarly, `D245` prose miscounted unique SV-positive samples per subgroup (`8 Group 3, 6 SHH` instead of `9 Group 3, 5 SHH` across `19` SV rows) because two patients carried `2` SV rows each.

**Rule.** Query study metadata (`citation`, `pmid`, `sequenced` sample lists, and unique-sample vs row-level subgroup counts) programmatically from the live source API, serialize them into `*_results.json` and `*_summary.psv`, assert them in `verifier_script`, and render all provenance citations and counts in prose directly from JSON.

**Verification.** `methodological-rigor-and-baselines`; `elephant-goldfish-critic`; embedded live + `--offline` `verifier_script`.

**Transferable to.** `Universal (all empirical research, literature synthesis, and data-provenance pipelines)`

## LL-39. Decompose transductive shifts counterfactually and audit hidden clinical-endpoint circularity

**What happened (2026-12-10, Wave 64, `D243` `coad_silu_2022`, `D244` `mbn_mdacc_2013`, `D245` `mbl_dkfz_2017`).** First, across real multi-center shifts (`03-1`), transductive target scaling cut both ways: it degraded cross-hospital B-cell transfer (`D244`, `-0.0202`, `p = 0.0040` under case-mix/FFPE shift) yet lifted `WGS -> WES` medulloblastoma transfer (`D245`, `+0.0700`, `p = 0.0002`). A hand-waved explanation blaming `TERT` promoter centering was falsified by direct counterfactual ablation: `center_only` hurt (`-0.0029`) and `tert_centered_only` was flat (`+0.0001`), whereas target SD rescaling (`scale_only = 1 / sd_te` across shared genes) explained `99%` (`+0.0692`). Second, in `D243`, `AJCC_PATH_STAGE == 4` (synchronous `M1` metastasis) overlapped `DISTANT_RECURRENCE_STATUS == 'Yes'` (`29/45` tri-omic Stage IV coded positive), creating hidden clinical-baseline circularity (`03-2`) until restricted to non-metastatic `M0` (`Stage I–III`).

**Rule.** Never hand-wave why a transductive or batch step helps or hurts: compute and save `center_only`, `scale_only`, and key single-feature counterfactual ablations in JSON/PSV and write the mechanistic explanation strictly from those numbers. For clinical endpoints, cross-tabulate every baseline covariate against the target before modeling to exclude synchronous/tautological overlap (`M1` inside distant recurrence).

**Verification.** `methodological-rigor-and-baselines`; `elephant-goldfish-critic`; `neurosymbolic-ml-rigor`.

**Transferable to.** `Universal (cross-site transfer learning, clinical epidemiology, and domain adaptation)`

## LL-40. A baseline below chance (`0.50` AUROC or majority class) is not a reference

**What happened (2026-12-10, Wave 64–65, `REV-2026-12-10-06` `06-1`, `D242`, `D245`, `D246`).** In `D242` (`hcc_clca_2024`), `Plain_Clinical` scored `0.4885` on Half B MVI and `0.4132` on Half B BCLC (`0.2523` in inner CV). Reporting `Plain_RNA_TopK - Plain_Clinical = +0.2933` inflated the headline gain by `+0.0868` over the true gain above chance (`0.7066 - 0.5000 = +0.2066`). Similarly, in `D245` (`mbl_dkfz_2017` `WGS -> WES`), `Plain_Clinical` achieved `0.5897` macro-AUROC (`> 0.50`) yet `0.3564` accuracy — below the `38/101 = 0.3762` WES majority-class chance accuracy.

**Rule.** Whenever any baseline arm scores below `0.50` AUROC on the evaluation split OR in inner CV (or below majority-class accuracy for multiclass accuracy), compute and report each model's **primary** gain over chance (`max(0.50, baseline_auroc)` / majority class), including in Paragraph 1. Any gain over the below-chance arm may be printed only as a secondary value explicitly labeled `"baseline below chance"`.

**Verification.** `methodological-rigor-and-baselines`; `elephant-goldfish-critic`; `ext/D246` Part B retrospective audit (`06-1`).

**Transferable to.** `Universal (all classification benchmarks, medical ML, and model evaluation suites)`

## LL-41. Keep non-standard script branches visible to PR-driven review loops

**What happened (2026-12-10, Wave 64–65, `REV-2026-12-10-05` `05-1`..`05-2`, `REV-2026-12-10-06` `06-2`, `D246`).** The writer committed and pushed `sim/run_d234_phase2.py` and `sim/run_d235_holdout.py` onto `origin/feat/d234-d235-registered-run-scripts` before `REV-2026-12-10-06`, but because the automated integrating loop tracks only open GitHub PRs and `ext/` branches, the `feat/` branch went unseen in `REV-06` and triggered `06-2` ("This comes before any new cohort package").

**Rule.** Whenever a required code deliverable lives on a non-`ext/` owner-gated branch (e.g., `feat/*` or `sim/*`) and `gh` cannot open a PR directly, immediately pair it with an indexed `ext/D##` reproduction-receipt package (referencing the exact commit SHA, script SHA-256s, `--selftest`, `--reproduce-only` outputs, and PR compare URL) and hold new cohort packages until the prerequisite is received.

**Verification.** `closed-loop-peer-review`; `ext/D246` (`git_verified` verifier checking `origin/feat/d234-d235-registered-run-scripts` SHA-256 hashes).

**Transferable to.** `Universal (automated multi-agent git workflows and CI/PR review loops)`

## LL-42. Multiclass accuracy has its own chance level: the test-set majority-class share

**What happened (2026-12-10, Wave 65, `REV-2026-12-10-07` `07-2`, `REV-2026-12-10-08` `08-1`, `D245`, `D246`).** In `D245` (`mbl_dkfz_2017` `WGS -> WES`, 4 subgroups, `n = 101`), `Plain_Clinical` achieved `0.5897` macro-AUROC (above `0.50`) yet `0.3564` accuracy — below the WES test-set majority-class share (`Group 3 = 38/101 = 0.3762`), not `0.50` or `1/K = 0.25`.

**Rule.** Whenever reporting multiclass accuracy on any split or external transfer set, compute and report the exact **test-set majority-class share** (`max_c count(y_test == c) / n_test`) directly beside the accuracy, and use `max(majority_share, baseline_acc)` as the primary reference whenever a baseline falls below majority-class chance.

**Verification.** `methodological-rigor-and-baselines`; `elephant-goldfish-critic`; `ext/D246` Table B2.

**Transferable to.** `Universal (all multiclass classification benchmarks and imbalanced-class evaluations)`

## LL-43. Maintain a persistent multimodal memory (`AureliaDB` / `lia` / MCP) across autonomous waves

**What happened (2026-12-10, Wave 65+, `AureliaDB v1.0.0`).** With 246+ empirical packages, 65+ cohorts, 175,000+ metric/null rows, and 40+ lessons learned, flat markdown folders make it hard for agents and external researchers to search past falsifications, run cross-study meta-analyses, or retrieve and deterministically rerun prior experiments.

**Rule.** Integrate `AureliaDB` (`lia` CLI + `aurelia-mcp` stdio MCP server backed by DuckDB `vss` HNSW + `fts` BM25 + ZSTD Parquet + Kuzu Cypher graph) into every autonomous wave: query prior falsified/null results, cohort saturation, and `cal_lens` audits before designing new packages, and re-ingest + verify reruns + export host-path-free Parquet snapshots after each wave.

**Verification.** `aureliadb-scientific-memory`; `lia ingest`, `lia bootstrap`, `lia rerun --mode offline_verifier`, `tests/test_aureliadb.py`.

**Transferable to.** `Universal (all autonomous research agents, reproducible labs, and multi-agent memory architectures)`

---

## LL-44. Prove a decision threshold is reachable before it is registered

**What happened (2026-12-13, replay `#454`, then `#467`, `#470`, `#471`).** A replay rule fixed a correlation threshold of 0.50 for a claim; a check after the result showed that the same bacterium measured twice on disjoint samples reached only r 0.39 and 0.14, so the threshold could not be met by any true effect and the verdict "not confirmed" said nothing about the claim. The next four replays ran a planted-signal or noise-ceiling check first, and two of them reported a low power in advance (about 53% and 83%).

**Rule.** Before a pre-registration is committed, simulate the test with a planted signal of the claimed size, or measure the noise ceiling of the measure itself, and write the resulting power or ceiling in the rule. A negative verdict is allowed only if the threshold is reachable under that check; otherwise the outcome is "inconclusive by design".

**Verification.** Instruction `16-13` (round 06); `results/*replay_20261213_facts.md` (planted-signal paragraphs).

**Transferable to.** `Universal (any pre-registered test, benchmark or replication)`

---

## LL-45. A random control needs its own ceiling check

**What happened (2026-12-13, replay `#470`).** A matched-random-panel control was beaten by the signature in 3.4% of draws and read "specific", although random panels transferred below chance (mean AUC 0.41) so beating them said little about the 0.54 result. The ceiling of the control had not been checked in advance, unlike the threshold of another claim of the same replay.

**Rule.** For every control (random panel, permutation, baseline) state in the rule what a perfect and a null outcome of the control would look like, and check it on the planted-signal simulation. A control that cannot be beaten by a real signal, or that is beaten by a null one, is declared unusable before the run.

**Verification.** Instruction `19-14`; `results/liquid_biopsy_mirna_lung_replay_20261213_facts.md`.

**Transferable to.** `Universal (matched-control and permutation designs)`

---

## LL-46. Scrub tracebacks and logs before a public commit

**What happened (2026-12-13, G4 result, `#465`).** A committed run log held a Python traceback with the full machine path and the account name of the host, which embeds a mail address. The mechanical self-check flagged an older file but not this log; it was found by reading the diff. The repository is public.

**Rule.** Every added file, including logs and JSON, is scanned for host paths, account names and mail addresses before a push, and tracebacks are reduced to relative paths. The scan covers all added files, not only the known documents.

**Verification.** `#465` (scrub commit); `#453`; instruction `15-12`; proposal `IM-04` in `program/IMPROVEMENT-LEDGER.psv`.

**Transferable to.** `Universal (any public repository fed by automated runs)`

---

## LL-47. A self-improving loop improves the method, never the verdicts, and scores its own changes

**What happened (2026-12-13/14).** The review loop ran eight rounds in two days; five of them found nothing new and only produced a feedback pull request, while four method failures (an unreachable threshold, an unchecked control ceiling, a verdict word never asserted in a self-test, a private string in a log) were each written down as an instruction but not tracked to see whether they recurred.

**Rule.** After each round, sort failures into science (an honest null: never "fixed") and method (rule, control, threshold, script, review, loop); turn method failures into a mechanical check where possible; require the failure twice, or a lost run, before the standing text changes; cap changes at three per round; record each change with a check-by round and score it later as held, ineffective or reverted; never loosen a registered rule after a result.

**Verification.** `.claude/skills/verify-merge-round/SKILL.md` step 5b; `program/IMPROVEMENT-LEDGER.psv`.

**Transferable to.** `Universal (autonomous research and review loops)`

---

## Cross-Project Transferability Index

| Transfer Tier | Lesson IDs | Matching Portable Skills |
| :--- | :--- | :--- |
| **Universal (any software/ML project)** | `LL-1`, `LL-5`, `LL-6`, `LL-7`, `LL-8`, `LL-9`, `LL-10`, `LL-14`, `LL-18`, `LL-22`, `LL-23`, `LL-24`, `LL-25`, `LL-26`, `LL-27`, `LL-28`, `LL-29`, `LL-30`, `LL-31`, `LL-32`, `LL-33`, `LL-34`, `LL-37`, `LL-38`, `LL-39`, `LL-40`, `LL-41`, `LL-42`, `LL-43`, `LL-46`, `LL-47` | `lessons-learned-curator`, `methodological-rigor-and-baselines`, `elephant-goldfish-critic`, `closed-loop-peer-review`, `organon-ci-eval-harness`, `aureliadb-scientific-memory` |
| **Statistical & Foundation-Model Research** | `LL-2`, `LL-3`, `LL-4`, `LL-11`, `LL-12`, `LL-15`, `LL-16`, `LL-17`, `LL-19`, `LL-20`, `LL-21`, `LL-35`, `LL-44`, `LL-45` | `neurosymbolic-ml-rigor`, `karpathy-autoresearch-and-external-discovery`, `topological-organ-simulator` |
| **Formal Verification & Git Review Loops** | `LL-13`, `LL-36` | `lean4-formal-hygiene`, `closed-loop-peer-review` |

---

## Wave Evolution Ledger

*Updated automatically at the close of every wave via `lessons-learned-curator`.*

| Wave | Date (UTC) | Packages / Review Rounds | New LL Entries | Skills Updated | Portability Check |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Baseline (`E47`–`W51`) | 2026-11-24 – 2026-12-07 | `E47`, `K562`, `OrgaCell` L1–L3, `D01`–`D172` | `LL-1`..`LL-22` | Initial `.claude/skills/` & `.agents/skills/` | `baseline` |
| Waves 60–63 | 2026-12-09 – 2026-12-10 | `D226`–`D241`, `#334`, `#335`, `#346`, `REV-2026-12-09-05`..`REV-2026-12-10-03` | `LL-23`..`LL-36` | Added `lessons-learned-curator` & `methodological-rigor-and-baselines`; upgraded all 7 existing skills; exported cross-agent kit | `PASS (9 skills, 3 selftests, 0 err, 0 warn)` |
| Wave 64 | 2026-12-10 | `D242`–`D245`, `feat/d234-d235-registered-run-scripts`, `#360`, `REV-2026-12-10-04`..`REV-2026-12-10-05` | `LL-37`..`LL-39` | Propagated `LL-37`..`LL-39` into `methodological-rigor-and-baselines`, `elephant-goldfish-critic`, `closed-loop-peer-review`, `lessons-learned-curator`; re-exported portable kit | `PASS (9 skills, 3 selftests, 0 err, 0 warn)` |
| Wave 65 | 2026-12-10 | `D246`, `c34eff1`, `#367`–`#373`, `REV-2026-12-10-06`..`REV-2026-12-10-08`, `AureliaDB v1.0.0` | `LL-40`..`LL-43` | Propagated `LL-40`..`LL-43`; added `aureliadb-scientific-memory` skill (10 skills total); integrated `AureliaDB`/`lia`/MCP into autonomous loop & published v1.0.0 snapshot | `PASS (10 skills, 3 selftests, 0 err, 0 warn)` |
| Wave 66 | 2026-12-13 – 2026-12-14 | `#454`, `#467`–`#471`, `#465`, `REV-2026-12-13-05`..`REV-2026-12-14-03` | `LL-44`..`LL-47` | `verify-merge-round` step 5b (self-improvement); `program/IMPROVEMENT-LEDGER.psv` | `proposed` |
