# Unit validations of the general model on non-cancer biology (plan and rules, frozen before any data is retrieved)

Written 2026-11-29 by a language model, not reviewed by a human. Owner request (2026-11-29): validate each part outside cancer, with biological data on how organs and mechanisms work, as unit tests, so that a cancer use case can be integrated on tested parts. Registry: `layers/unit_validation/UNITS.json`. Scripts: `sim/unitval_*.py` (self-test first). No clinical claim.

## Principle
A cancer model is an assembly of mechanisms (initiation, clonal growth, clearance, epigenetic drift, tissue turnover). Each mechanism that has an observable in healthy tissue gets a unit: the observable, the data, the model prediction, a rule and a refuting outcome, all written before the data are read. Three kinds: **form** (does the mechanism's equation reproduce a healthy-tissue pattern), **parameter** (is a number fitted on cancer data compatible with the same quantity measured in healthy tissue), **assumption** (is an assumption of the model reported to hold in healthy tissue; literature unit, no computation).

**Declared before the run:** the author (a language model) knows the published numbers in outline (clonal haematopoiesis rises from about 1 % to above 10 % between 40 and 80; crypt fission of the order of 1 % per year). These units are therefore consistency reads with frozen rules, not blind tests. No rule is changed after the numbers are seen; a failure is recorded as a result.

**Integration gate.** For each layer-1 mechanism the gate reads TESTED-PASS, TESTED-FAIL or UNTESTED from its units. A cancer use case may call a mechanism a tested component only if TESTED-PASS; a TESTED-FAIL mechanism may be used only with the failure stated next to it; UNTESTED is said as such. Conversion (rho) and lag have no healthy-tissue observable: they stay UNTESTED outside cancer by construction.

## Units run in this round

### U0 (parameter, blood): fitted all-cancer growth g against measured growth of blood clones. Already done.
E22 and E47 (C-042, C-068): measured 0.069 per year cannot replace the fitted 0.088 (likelihood ratio 18.64 against a bar of 3.84). Recorded as FAIL. Nothing rerun.

### U2 (form and parameter, blood): the birth-death clone equation against the prevalence of clonal haematopoiesis by age
- Model: `cellmodel/clones.py`, `prevalence(age, theta, alpha, beta = alpha - s, min_cells = ceil(2 x VAF x N))`. One fitness class, constant growth s, driver clones arising at rate theta per year.
- Fixed: N = 100,000 stem cells (sensitivity 25,000 and 200,000), alpha = 1 per year (sensitivity 0.5 and 2), VAF threshold as stated by the source (0.02 if not stated; sensitivity 0.01 and 0.05).
- Data: prevalence by age band in people without blood cancer. Primary cohort = the retrieved cohort with the largest sample among those with at least 4 adult age bands and a stated detection threshold; the others are sensitivity. Age of a band = its midpoint (open top band: lower bound + 5).
- **Test A (measured growth):** s fixed at 0.069 and at 0.040 per year (C-042). theta calibrated on the band containing age 65 (nearest if none). Hold-out: every other band. Passes if all hold-out bands are within |log error| < 0.69 for at least one of the two s.
- **Test B (implied growth):** grid s from 0.02 to 0.40 step 0.005; for each s, theta minimising the maximum |log error| over all bands. Acceptable set = s with maximum |log error| < 0.69. Consistent if the acceptable set meets the measured interval 0.033 to 0.076 (union of the two E22 intervals).
- **Verdict:** PASS if A passes. FAIL (form holds, parameter differs) if A fails and the acceptable set of B is not empty: the implied s is reported. FAIL (form) if the acceptable set is empty in the primary setting. Sensitivity settings are reported and do not change the verdict.
- Self-tests: planted theta and s recovered from noise-free synthetic prevalence; prevalence rises with age; larger s gives a flatter log-prevalence slope ratio between old and young bands; `prob_size_at_least` agrees with `simulate_clone`.
- Limits: one fitness class for all driver genes; growth constant over life; detection depends on depth; cohorts differ.

### U7 (parameter, colon): fitted colorectal growth g against measured expansion of mutant crypts in normal colon
- Fitted (C-085, not refitted): variant a g 0.0739 (men), 0.0668 (women); variant b values as printed in `results/s3c_colon_round3b_log.txt`.
- Data: measured rates per year of crypt fission in normal human colon, wild-type and mutant, with intervals.
- **Rule:** PLAUSIBLE if every fitted g lies inside [smallest lower bound, largest upper bound] of the retrieved rates for mutant crypts; IMPLAUSIBLE if a fitted g is outside that range by more than a factor 2 from the nearest bound; BORDERLINE otherwise; NOT ASSESSABLE if no mutant-crypt rate with an interval (or a range across genotypes) is retrieved. The wild-type rate is reported as a floor.
- Limits: g is net growth in cells, fission is growth in crypts (equal only at constant crypt size); the fitted g comes from incidence under screening.

### U1 (assumption, several organs): constant mutation rate per cell and year
- Data: sources that regressed the mutation burden of normal cells on donor age in healthy tissue.
- **Rule:** SUPPORTED if at least 3 tissues report a linear rise with age and no healthy adult tissue reports a significant departure from linearity; CONTRADICTED if at least one healthy adult tissue reports significant acceleration or saturation (named); NOT ASSESSABLE with fewer than 3 tissues. Rates per year are recorded by tissue.
- Limit: a linear burden supports a constant mutation rate per cell; a constant initiation r also needs a constant number of stem cells and a constant target.

## Units specified only (design-only screen in this round; no value is read, rules frozen later)
U3 clonal selection in normal epithelium by age (oesophagus, skin, endometrium, bladder, liver); U4 epigenetic drift and clocks; U5 immune ageing (thymic output, naive T cells, lymphocyte counts by age); U6 stem-cell numbers and division rates by organ; U9 inflammation markers by age. For these the agents report which observables exist, in which form and where, without values.

## What the agents do and do not do
They retrieve inputs for U2, U7 and U1 (values with source, access level and a retrieval log) into `results/unitval_*_inputs.json` and facts files; for U3 to U9 a design-only screen. They run no model and do not see or change this plan's rules.
