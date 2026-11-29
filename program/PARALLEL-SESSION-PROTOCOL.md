# Protocol for a parallel session (another tool, more medical-data access, genetics skills)

Written 2026-11-29 by a language model at the owner's request; not reviewed by a human. Purpose: let a second session work at the same time as the main one without weakening the procedure of this repository. Hypothesis generation only: no clinical claim, advice, dose or personal risk.

## 1. Roles
- **Main session:** freezes rules, writes scripts, runs reads, writes `program/CLAIMS.psv`, `layers/unit_validation/UNITS.json`, `protocol/AMENDMENTS.md`, manifests.
- **Parallel session:** retrieves, checks and audits. It **judges nothing**: no verdict, no model fit on the retrieved values, no ledger row, no status change, no edit of the files above or of `layers/POLICY.md`.
- The owner decides registrations, pushes, releases and anything in section 5.

## 2. Rules that protect the tests
1. **Order is the evidence.** A work package is taken only when its rule is committed on `main`. The hand-back states the commit hash the session saw. For blind packages (marked B) the session does **not** open the `*plan.md` file nor the reading script: it gets only the data request below.
2. **Disjoint files (LL-9).** Write only new files: `results/ext_<package>_<date>.json` and `results/ext_<package>_<date>_facts.md`, on a branch `ext/<package>`, delivered as a pull request. Never commit to `main`.
3. **Provenance for every number:** source identifier (PMID or DOI, dataset accession and version), table and row, access route, date; `[V]` seen in this run, `[M]` from memory (not usable by a rule). Numbers from tables or text; a value read from a figure is delivered in a separate field and flagged.
4. **Report the search, not only the hits:** queries, what was opened, what failed and why, sources that say the opposite. Search both directions with equal effort.
5. **No outcome before registration (rule P0).** While a cancer test is being prepared on the pooled NHANES 1999-2014 sample, do not tabulate its mortality or cancer outcomes against any exposure, age-growth included.
6. **Access:** no paywall, login or anti-bot bypass. Restricted individual-level data (UK Biobank, All of Us, dbGaP, TOPMed) stay in their approved environment; only aggregate tables allowed by the data-use agreement leave it (minimum cell size respected), with the application number and the export date.
7. **Independence of checks:** a check of an extraction is done from the source, without reading the earlier transcription first; differences are listed, not reconciled silently.
8. **After the fact is exploratory.** Anything the session notices beyond the request goes under a heading "Not requested, exploratory"; it cannot change a frozen rule.
9. First line of every file: who wrote it (tool, model), date, "not human-checked" unless a named person checked it with a date.

## 3. Work packages (priority order)
**A. Data the main session could not reach (retrieval)**
- A1 (B). Clonal haematopoiesis prevalence by age band in **population** cohorts outside UK Biobank, bands on both sides of 60, with threshold, gene list and n per band: TOPMed (Bick 2020 supplement), Tohoku Medical Megabank, Iceland (Zink 2017), All of Us, Geisinger, China-PAR, BioVU. Format: `results/unitval_chip_inputs_indep.json`. Serves a new replication read (rule to be frozen by the main session first; C-098 used patient cohorts).
- A2. Tomasetti and Vogelstein 2015 supplement: the reference cited for each organ's stem-cell number and division rate (U6, C-096).
- A3 (B). Naive CD4 and CD8 T-cell **counts** by decade in healthy adults, split by CMV status (U5, C-095).
- A4. Per-donor share of mutant epithelium with donor age: Lawson 2025 oral epithelium, oesophagus supplements (U3, C-094).
- A5. Aspirin track: WHS Appendix Table 2 and ASPREE Figure 3 counts by age stratum (`results/s3i_age_stratified_facts.md`).
- A6. C-reactive protein tables by age and sex with chronic disease excluded (Woloshin 2005, Ferrucci 2005); NHANES 2015-2020 high-sensitivity files only after the main session freezes a rule.

**B. Independent checks (need a human or a second tool)**
- B1. UK Biobank back-calculation used in C-093 (`results/unitval_chip_young_facts.md`).
- B2. Provisional PMIDs and extracted values of the aspirin track (X-008 to X-016) and of round 3 (`results/unitval_r3_*.json`): sample or full, list of discrepancies.
- B3. Audit with planted faults of `sim/agegrowth_preflight.py` and, if a test is registered, of its script (the writer may not audit: skill `registered-test`, step 3).

**C. Genetics (design input; at most status PRIOR, through an update file the main session merges)**
- C1. Growth of blood clones **by gene** (DNMT3A, TET2, splicing genes) and by age, from published fitness estimates and longitudinal studies: values, intervals, cohort, method. Input for a gene-specific version of unit U2, which today uses one growth number.
- C2. Unit designs, without values, for the untested layer-1 slots `l1_germline_susceptibility`, `l1_polygenic_score_input`, `l1_pharmacogenomic_modifiers`, `l1_mutational_signatures`: which healthy-population observable, which public source, which form of data, what outcome would refute (format of `results/unitval_design_screen.md`).
- C3. Selection in normal tissue by gene (dN/dS by tissue and age group) as a second observable for U3.

## 4. Hand-back (one per package)
Package, commit hash of the rule seen, blind or not and what was opened; files written; table "source | where | value | access | [V]/[M]"; what failed; opposite findings; exploratory notes; open questions for the owner. The main session then runs the frozen read once and records the verdict, whatever it is.

## 5. Not for the parallel session
Registering or running a registered test; changing a rule, threshold or status; writing claims; clinical interpretation; pushing to `main` or releasing; contacting authors or data holders without the owner.
