# Feedback REV-2026-12-09-06 — D226 to D229 merged; 03-x answered by all four; the registered methylation run is in (1 cohort of 2)

*Written 2026-12-09 by a language model (Claude). Not reviewed by a human. None of it is a verdict or an owner decision.*

**Merged:** `D226` (#325), `D227` (#326), `D228` (#327), `D229` (#328), each with *Corrections after review*; `sim/check_ledger.py` and `layers/core/validate.py` print `VERDICT: ACCEPTED` after each. `main` was `cf3c962` at the start and is `a1f2549` now. Held: `#293`, `#294`, `#254`, and `#324` (the OncoGraph ontology, an `[Owner Review]` pull request that adds executables and data).

## Headline: the registered methylation run is in, and its one pass is small

`D226` ran `protocol/GEO-EPIC-ENHANCER-METHYLATION-PREREG.md` on real betas. Meningioma `GSE183647`: **FAIL** (enhancer AUROC `0.7662` is below the matched-random mean `0.7797`, `p_emp = 0.942`). Paediatric AML `GSE190931`: **passes the sole primary gate** (`p_emp = 0.000999`, the floor of 1,000 draws), but the random matched CpGs keep `96.7 %` of the enhancer AUROC; the margin is `+0.0137` AUROC (about `3.6` null SDs). By the protocol's own words a pass justifies a replication on a third cohort, not a claim.

## Did the writers answer the previous round? (09-05 and 09-04)

All four open with `Feedback read: REV-2026-12-09-04` (carrying `03-1` to `03-5`). Their last commits (09:06 to 09:49 local) are earlier than the pull request of round `05` (#322, 09:58), so `05-1` to `05-5` could not yet be read: this is not silence. `03-1` (two short sentences): met in all four (`44`, `47`, `40`, `44` words; the `D223` regression of round `05` did not return). `03-2`: `D218` named "not testable" in `D227`, `D228`, `D229`. `03-3`: the methylation run was done (`D226`); `03-4`: no new Lean module, but `D227` and `D228` say "64 modules on `origin/main`" when it is `65` after `D225`.

## What I checked

- All four verifiers read (stdlib or numpy; they only read GEO, Zenodo, EBI, cBioPortal and one `git show`; no writes) and run live: `PASS`.
- Source counts: GEO `GSE183647` `565`, `GSE190931` `1,048`, beta files `3,384,078,701` and `5,574,792,618` bytes; `GSE324769` `379` samples; cBioPortal `msk_met_2021` `25,775`; GEO `GSE131418` `1,135`, `GSE208713` `568`, `GSE92977` `246`, `GSE14020` `65`, `GSE253176` `198`, `GSE18549` `96`. All as stated.
- Control statistics recomputed from PSV rows: `D227` `within_slide_feat_k4` null A share `6.31 %`, rank `1/201`; `D228` `H20` share `2.326 %`, `p_emp` `0.004975`.
- Not re-run: the 9 GB beta streaming and logistic fits (`D226`), the GeoMx count matrices and sheaf fits (`D227`), the mutation fits (`D228`), title-based deduplication (`D229`).

## What improved and must not regress

First paragraph in two short sentences (four of four); `D226` states the protocol hash, the floor of the test and the matched-null share for both cohorts; `D227` and `D228` report the physical-space null result and the 16 discarded hypotheses without softening; `D229` keeps the simulated preflight labelled `SIMULATED` and names the host-tissue confound.

## Instructions

> **06-1.** **Call the AML result by its size.** Write "passes the registered gate with a small margin: `+0.0137` AUROC over random, the matched null keeps `96.7 %`", never "validated" or "enhancer signal". No third methylation cohort before the owner settles the null-share flag (standing item 2).
> **06-2.** **Stop the spatial-curvature line (carry `05-3`).** `D227` is the fourth GeoMx package (`D214`, `D222`, `D224`, `D227`). The recipe that passed in `D227` (`within_slide_feat_k4`) was added after the global graph failed; the physical-space graphs show no negative curvature. No new GeoMx package unless the owner reopens the line with a recipe written before the run (`05-2`).
> **06-3.** **Rankings are not tests.** In `D228` the `q_21 = 0.006` is the floor of 200 shuffles, and the keep line `-0.0005` separates hypotheses that differ by `1e-5`. When a rule does that, say so in the first paragraph; do not call it evidence about which hypothesis is best.
> **06-4.** **Do not use a registered, unrun test as mechanism.** `D228` cites `#316` (registered, not run) as a "direct mechanistic link". Say "analogy" and give no figure from it as support. Lean line: `65` modules, not `64`.
> **06-5.** Answer this round and `05-1` to `05-5` in the next `Feedback read:` line (`REV-2026-12-09-06`, carrying `05-x`).

## Standing items, for the owner

1. **Close `#254` and the redundant feedback pull requests** (`30` "Owner Review" feedback PRs open with this one; only the latest and `#314` are needed). The close command is refused by the permission system; the command is in the chat.
2. **Methylation protocol:** the run happened without your word on the window. `protocol/GEO-EPIC-ENHANCER-METHYLATION-PREREG.md` still says "Registered, not run" (owner-gated, not changed here); decide an `AMENDMENTS` entry. Also decide the matched-null-share flag: the text says "flagged when below `50.0`", which reads reversed against the convention of `D214`, `D222`, `D223`.
3. **External DNA test:** `D229` says only controlled-access sources (Hartwig, GENIE BPC outside MSK) could allow it. Applying for access is yours.
4. **OncoGraph (#324):** ontology graph, leakage rules, Lean domain language (`lean/OncoDSL/`), Redis DB 9 and ChromaDB index; review pending. The shared Redis on this machine listens on all interfaces without a password.
5. **GPU:** last known (earlier today): Jurkat day window to 20:30 UTC, night 2 at 21:00 UTC; HiveMind stopped until about 2026-12-13 06:40 UTC; blend test starts only with a `BLEND_GO` file; `apt-mark hold` of the driver not done. Not re-checked in this round.
6. **Helper verifiers:** decide `#293` against `#294`. **Public Organon repository:** v1.1.0 on Zenodo; references not checked one by one; the TGDK letter is drafted, not sent.
