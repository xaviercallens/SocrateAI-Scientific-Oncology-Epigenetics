# Unit validations, round 3: units U3, U4, U5, U6, U9 (plan and rules, frozen before any value is retrieved)

Written 2026-11-29 by a language model, not reviewed by a human. Owner: "continue a et b et c après" (option c). Sources were listed without values in `results/unitval_design_screen.md`; that screen says headline values of about 18 sources were visible in abstracts, so these are consistency reads with frozen rules, not blind tests. Script `sim/unitval_round3.py` (self-test first). No clinical claim.

**What these units can and cannot say.** The mechanisms behind U4, U5 and U9 (epigenetic drift, immune clearance, inflammation) are named in layer 1 but are not equations in the engine. Their units therefore test the **assumption of shape** each slot declares (direction and monotonicity with age), on healthy people. A SUPPORTED assumption does not validate a mechanism; it says the shape a future equation must have is not contradicted. U3 and U6 test an equation and numbers that exist.

## U3 (form, normal epithelium): does clonal growth, not neutral accumulation, describe the share of mutant cells by age
- Data: share of cells (or of sampled tissue) carrying a mutation in positively selected genes, by age band in healthy donors, at least 4 bands, numeric (table or text; a figure is not read). Primary tissue = the one with the most healthy donors. Oral epithelium is accepted as a stand-in and declared outside the registry's organ list (the owner may strike it).
- Growth form: share(T) = A (exp(sT) - 1) / s, clones arising at a constant rate and growing at s per year (A and s free, s between 0.001 and 0.5). Rival, neutral accumulation: share(T) = A T.
- **Rule:** the form holds if the growth form's maximum |log error| over bands is under 0.69. PASS if it holds and the neutral rival's maximum |log error| is 0.69 or more; INCONCLUSIVE if both are under 0.69; FAIL if the growth form is not; NOT ASSESSABLE without banded numeric data. s is reported.
- Limit: two free numbers against one; no detection threshold in the form; share saturates in old tissue.

## U4 (assumption, literature): methylation at Polycomb-target promoters rises with age in healthy tissue
- Clock rates are not used (a clock is trained on age: circular).
- **Rule:** SUPPORTED if at least 2 independent sources on healthy tissue report a rise with age at Polycomb-target or bivalent-promoter sites and none reports no change or a fall; CONTRADICTED if a source reports the opposite in healthy tissue (named); NOT ASSESSABLE otherwise.

## U5 (assumption, immune ageing): the naive T-cell pool falls monotonically with adult age
- Data: naive CD8 and naive CD4 T cells (absolute counts; percentages if counts are absent, said so) by adult age band in healthy people, at least 4 bands. Primary = the largest cohort.
- **Rule:** SUPPORTED if each of the two series is lower in the oldest band than in the youngest and has at most one upward step, of at most 10 %; CONTRADICTED if a series is higher in the oldest band or has a larger or a second upward step; NOT ASSESSABLE with fewer than 4 bands. Reported, not a verdict: fold change; which of an exponential or a linear decline fits the band values better.
- Limit: the naive pool is a proxy for clearance, not a measure of it.

## U9 (assumption, inflammation): C-reactive protein rises with adult age in healthy people
- Data: median or geometric mean of C-reactive protein (interleukin-6 as a second marker) by adult age band, at least 4 bands per source, in people as healthy as the source allows.
- **Rule:** SUPPORTED if in each of at least 2 sources the value is higher in the oldest band than in the youngest with at most one downward step, of at most 10 %; CONTRADICTED if a source is lower in the oldest band; NOT ASSESSABLE with fewer than 2 sources. A source that fails only the step condition makes the unit INCONCLUSIVE.

## U6 (parameter): the stem-cell numbers and division rates behind the intrinsic-risk table against independent human measurements
- Table: Tomasetti and Vogelstein 2015, supplementary table (on the owner's disk). Measurement: a human measurement of the same quantity that the table does not cite.
- **Rule:** per organ, ratio table / measured for the number of stem cells and for divisions per stem cell per year (the geometric mean of a measured range stands for the range). An organ is CONSISTENT if every available ratio is within a factor 3, DISCREPANT if one is beyond a factor 10, BORDERLINE otherwise. Unit: PASS if at least 2 organs and all consistent; FAIL if any organ is discrepant; INCONCLUSIVE otherwise; NOT ASSESSABLE with fewer than 2 organs.
- Declared: I expect the blood entry to be far above recent measurements (known in outline).

## Agents
They retrieve values into `results/unitval_r3_*.json` with source, place in the source, access level and a retrieval log. They run no model, do not read this plan and judge nothing.
