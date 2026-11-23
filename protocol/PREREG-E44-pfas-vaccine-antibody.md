# Pre-registration — E44, serum PFAS against vaccine- and infection-derived antibody in NHANES (link b, FUNCTION, not counts)

**Prepared 2026-11-23, before any antibody value was set against any PFAS
in this test.** Loop iteration 70. Written by a language model; not
reviewed by a human. No clinical claim. Script: `sim/pfas_antibody.py`;
log: `results/pfas_antibody_log.txt`; power preflight: `power_preflight.txt`
and self-test: `selftest.txt` (beside this file in the loop folder).
Origin: `docs/IMMUNITE-FACTEURS.md`, sections 5 bis and 6 (E43 found that no
factor lowers lymphocyte COUNTS; immune FUNCTION was not tested);
`docs/LITTERATURE-FACTEURS-IMMUNITE.md`, family 4; rule P0 of
`protocol/POWER-PREFLIGHT.md`.

**The question.** In NHANES people aged 12 to 49, does a higher serum
concentration of PFAS (the sum of PFOS, PFOA, PFHxS and PFNA, the four of
the EFSA 2020 group) go with a **lower antibody level to vaccine- or
infection-derived antigens**: rubella IgG (titre, among seropositive
people) and hepatitis B surface antibody (anti-HBs, seropositive yes/no)?
Cohort studies elsewhere report this for diphtheria and tetanus in children;
NHANES studies report it for rubella and mumps in adolescents.

This test can show that PFAS **goes with** a lower antibody in these
people. It cannot show a cause, and an antibody level mixes response to
vaccination, waning, natural infection and birth cohort. No death, no cancer
and no person-level statement is involved. It is one link (b, function) of
the chain "factor → weaker immunity → cancer"; it says nothing on the last
link.

Tiers: the computation is tier C; the literature is tier L (each DOI below
checked in PubMed on 2026-11-23).

## 0. What has been seen (this test is not blind)

**Literature read before this design (abstracts, PubMed, DOIs verified).**

| Study | Result | DOI |
|---|---|---|
| Stein et al. 2016, NHANES 1999-2000 and 2003-2004, aged 12-19, n = 1,191 | A doubling of PFOS among **seropositive** children: **−13.3 %** [−19.9, −6.2] rubella antibody; −5.9 % [−9.9, −1.6] mumps antibody; adjusted, survey-weighted | 10.1038/pr.2015.213 |
| Pilkerton et al. 2018, NHANES 1999-2000 and 2003-2004, ≥ 12 y, 581 women, 621 men, 1,012 youth | No PFAS effect on rubella IgG in youth; a significant effect of PFOA and PFOS in adults, with a PFOA × sex interaction (men, not women). Effect sizes not in the abstract | 10.1371/journal.pone.0203330 |
| Bulka et al. 2021, NHANES 1999-2016, 8,778 people | Each of PFOS, PFOA, PFHxS, PFNA went with a higher burden of persistent infections (PFOS doubling: +30 % [25, 36] in adolescents) | 10.1016/j.envpol.2021.116619 |
| Grandjean et al. 2012, Faroe Islands birth cohort, n = 587 | Child PFAS doubling: −49 % [−67, −23] overall vaccine antibody; maternal PFOS doubling: −39 % [−55, −17] diphtheria antibody at 5 y; odds of falling under 0.1 IU/mL at 7 y: 2.38 [0.89, 6.35] to 4.20 [1.54, 11.44] per doubling | 10.1001/jama.2011.2034 |
| EFSA CONTAM 2020 | Sum of PFOA, PFNA, PFHxS and PFOS; critical effect: lower vaccine response; BMDL10 17.5 ng/mL serum; TWI 4.4 ng/kg bw/week | 10.2903/j.efsa.2020.6223 |

A PubMed search for PFAS and anti-HBs (or hepatitis B antibody) in NHANES
returned **nothing**; no published NHANES answer exists for the anti-HBs line,
so that line has no known answer and no published size. I did not find a
NHANES paper on PFAS with tetanus or diphtheria antibody; no such antibody is
listed on the CDC laboratory pages of the cycles 1999-2000 to 2013-2014 that
were scanned.

**Read on the real files (power preflight, blind).** The loader was called
with `blind=True`: each antibody value was replaced by a "known" flag at
load, and only the marginal summaries of each antibody alone were kept. Read:
- Rubella (12-49 y, covariates known): 8,387 people with a titre; 93.1 %
  seropositive (≥ 10 IU/mL); SD of ln titre among seropositive 0.723 (12-19 y:
  95.9 %, 0.659; 20-49 y: 90.5 %, 0.772).
- Anti-HBs (12-49 y): 24,162 people; 37.2 % seropositive (12-19 y: 55.6 %;
  20-49 y: 25.5 %). These marginals show the era pattern that known answer
  KA2 checks; they were seen before registration.
- Line sizes (counts of people with the covariates, the exposure and the
  antibody known; rubella: seropositive only): see section 4. A count of
  people is not an antibody value set against an exposure. (The rubella
  count does depend on the outcome, since it counts seropositive people
  among those with a PFAS measure; it carries no information on the PFAS
  level, and the audit judged it compatible with P0, section 9.)
- PFAS concentrations: the exposure side was already seen in E11 and E43
  (PFOS, PFOA marginals, 2005-2012); the sum and PFHxS and PFNA were not
  summarised before.

**NOT read.** No antibody value (not a correlation, not a group mean, not a
seropositivity rate by PFAS level) was set against any PFAS. The real run is
the first time.

## 1. Data, definitions, adjustment (defined before looking)

**Files** (NHANES public CDC files; the folder `nhanes_e44/` holds the ones
that were not on disk, see section 8):

| Wave | PFAS | Rubella IgG | Anti-HBs |
|---|---|---|---|
| 1999-2000 | `SSPFC_A` (surplus, 1,456 aged ≥ 12) | `LAB19` | `L02HBS` |
| 2003-2004 | `L24PFC_C` | `L19_C` | `L02HBS_C` |
| 2005-2006 | `PFC_D` | — | `HEPB_S_D` |
| 2007-2008 | `PFC_E` | — | `HEPB_S_E` |
| 2009-2010 | `PFC_F` | — | `HEPB_S_F` |
| 2011-2012 | `PFC_G` | — | `HEPB_S_G` |

Plus `DEMO`, `BMX` and the cotinine file of each wave (the same files as E43).

**People.** Aged 12 to 49 (rubella was tested at 6-49 only; PFAS measured
from 12), examined (`RIDSTATR = 2`), with age, sex, race/ethnicity, body-mass
index and serum cotinine known. Unweighted, as E43. No cancer exclusion (the
outcome is not a cancer).

**Exposure.** log of the sum of PFOS + PFOA + PFHxS + PFNA (ng/mL), the four of
the EFSA 2020 group, equal potency assumed there; the person needs all four.
Entered as a standardised log (per SD); reported **per doubling**
(coefficient × ln 2 / SD). PFOS, PFOA, PFHxS and PFNA alone are read-outs.
Values below the detection limit are the survey's own substituted values
(LOD/√2 in the files). Checked by the audit on the exposure files only: the
share below the limit is at most 0.4 % for PFOS and PFOA in any wave, and at most
4.1 % for PFHxS (2005-2006) and PFNA (1999-2000), so the sum, dominated by
PFOS and PFOA, is hardly moved by the substitution.

**Outcomes.**
- Rubella: ln of `LBDRUIU` (IU/mL), **among seropositive** people only
  (≥ 10 IU/mL, the assay's own cut-off standard), as Stein 2016. Linear model,
  HC1 standard error.
- Anti-HBs: `LBXHBS` positive (1) versus negative (2); indeterminate (3)
  dropped. The survey gives only a yes/no, as coded by CDC (the quantitative value is not in the file). Logistic model.
Both outcomes were defined before any outcome-exposure look.

**Assays, as read on the CDC documentation pages by the audit (2026-11-23).**
Rubella IgG: the same in-house indirect enzyme immunoassay of the California
State Department of Health Services in both cycles (2003-2004 page: no change of
equipment, methods or site from the previous two years); both pages state "an
International Unit value of 10 (or greater) is considered significant", so the
same cut-off of 10 IU/mL applies to 1999-2000 and 2003-2004. Anti-HBs: the AUSAB
EIA in 1999-2000, 2003-2004 and 2005-2006, the VITROS Anti-HBs Quantitative assay
from 2007-2008 (the 2007-2008 page says the equipment and lab methods changed).
The pages read do not state the positive cut-off; the yes/no is CDC's coding of
`LBXHBS`, taken as given. The wave indicators absorb a change of overall level;
they do not absorb a change of sensitivity that differs between people, which is a
limit (section 5).

**Adjustment (justified).** Age and age squared (both outcomes and PFAS move
with age and cohort); sex (PFAS and immunity differ by sex; Pilkerton found a
PFOA × sex interaction, tested here only as a read-out by the strata, not
modelled); race/ethnicity (five categories; differs in PFAS levels,
vaccination coverage and hepatitis B exposure); body-mass index; serum
cotinine in log (smoking is a plausible determinant of both vaccine response and PFAS level, not verified here; same covariate as E43); survey wave (PFAS fell strongly from 1999 to
2012; vaccination and assays also changed); **vaccination-era indicators**
(birth year = mid-year of the wave − age − 0.5): rubella, born 1957 or later
and born 1983 or later (vaccine licensed in 1969; second MMR dose at school
entry from 1989-1990); anti-HBs, born 1991 or later (universal infant
vaccination recommended in 1991). A column with no variation in a sample is
dropped. Not adjusted: income, education, diet, time since vaccination, number
of doses (not available or too incomplete): residual confounding, see section 5.

## 2. Harness (fixed)

One run of `sim/pfas_antibody.py POOL E44DIR`. The script stops with exit 3 if
`results/pfas_antibody_log.txt` exists (one run), with exit 2 on any argument
other than the three forms, and prints `E44: UNINFORMATIVE` on any error with
no directory in the message. Seed 44. Gates: 400 simulated worlds. Null loops:
200 permutations. Nothing is read from `data/verification/*.psv` or the
carnet. All tests one-sided in the direction "PFAS goes with LOWER antibody",
because the published direction is lower; an association in the other
direction is printed (read-out) but cannot confirm anything.

## 3. Predictions and verdict rules

### Known answers (safeguards; any FAIL → "E44: UNINFORMATIVE", no verdict line)

- **KA1 (Stein 2016, doi 10.1038/pr.2015.213).** PFOS (per doubling) goes with
  **lower** rubella titre among seropositive people aged 12-19 (waves 1999-2000 and
  2003-2004): PASS if the coefficient is negative and the one-sided p < 0.01;
  gate: power ≥ 0.80 at the published −13.3 % per doubling (preflight 0.994).
  Stein's −13.3 % [−19.9, −6.2] is printed beside ours; the size is a bar for the
  eye, not a rule (our model is unweighted, with other covariates).
- **KA2 (coding check).** Anti-HBs seropositive more often at 12-19 than at 20-49
  (universal infant vaccination from 1991), one-sided two-proportion z, p < 0.001.
  This is a policy expectation, not a published number; it was checked on the
  marginals before registration (55.6 % vs 25.5 %). It guards the coding of
  `LBXHBS` (1 positive, 2 negative).
- **Null loops.** 200 permutations of the exposure block among people of the
  same wave, sex and five-year age band (outcomes and covariates stay), the
  two-line family run on each: the number of loops with a CONFIRMED line must
  not exceed 18 (99th percentile of Binomial(200, 0.05)); else UNINFORMATIVE.
- **K0.** Every line size must equal the registered size (the files are
  fixed); else UNINFORMATIVE.

### Confirmatory lines (P0: two; Holm at 0.05, one-sided)

| Line | Outcome | Exposure | Sample | Smallest effect worth knowing (gate) |
|---|---|---|---|---|
| C1 | ln rubella titre among seropositive | sum of four PFAS, per doubling | 12-49 y, 1999-2000 and 2003-2004, n = 2,143 | −6.65 % per doubling (half of Stein's −13.3 %) |
| C2 | anti-HBs seropositive | sum of four PFAS, per doubling | 12-49 y, 1999-2012, n = 7,376 | odds × 0.90 per doubling |

Verdicts (per line): **CONFIRMED** if rejected by Holm (p ≤ 0.025 for the smaller
p, 0.05 for the other) and gate ≥ 0.80. **REFUTED** if not rejected, gate ≥ 0.80
and the effect of the size planted in the gate is excluded (one-sided test of
"effect at least that strong", p < 0.05). **INCONCLUSIVE** if neither. **UNINFORMATIVE** if
the gate is under 0.80 (the line keeps its place in the Holm count with p = 1).

**Where the two "smallest effects worth knowing" come from (said plainly).**
C1, −6.65 % per doubling, is half of Stein's −13.3 %, which is a published number
for PFOS alone, in 12-19 year-olds, survey-weighted; it is applied here to the sum
of four compounds at 12-49 years, unweighted, where Pilkerton found no effect in
youth and an effect only in adult men. "Half" is a choice made by the author; no
source says that a smaller drop than that is unimportant. C2, odds × 0.90 per
doubling, **has no published source at all**: no NHANES result on anti-HBs exists
(section 0) and the number was chosen by the author as a modest effect, of the
order of the mumps figure of Stein (−5.9 %) in another scale. Over the 5th to
95th percentile of the sum in the anti-HBs sample (5.2 to 55.5 ng/mL, a factor of
10.7, 3.4 doublings; SD 1.08 doublings; exposure only, computed by the audit) OR
0.90 per doubling is OR 0.70. Rule P0 allows "the smallest effect worth knowing, stated
beforehand"; it does not make the number right. A REFUTED line therefore means
only "an effect as strong as this one is excluded in these data", and another
reader may care about a smaller or a larger effect.

Printed read-outs (no verdict, "READ-OUT"): the four compounds alone in the two
pooled samples, and every line in the strata 12-19 and 20-49, for both
outcomes: 28 lines. They are for description; none is registered as confirmatory.

Prior expectation, said before the run: C1 lower (the published direction in
NHANES, from the same cohorts) — I would put a moderate chance on CONFIRMED;
C2 has no published answer — I have no confident expectation, and the
residual confounding by vaccination history makes a small negative or
positive estimate equally plausible.

## 4. Power (rule P0) and gates

Simulated antibodies on the **real design**: the real PFAS, real covariates,
real sample sizes; rubella seropositive status drawn at random at the marginal
share (independent of every exposure); simulated titre = planted effect ×
(exposure − mean) + noise with the marginal SD (0.723), simulated anti-HBs =
Bernoulli with the marginal share (0.372). The outcome of the real people was
never read against any exposure. The planted effects carry no covariate effects
(an approximation: with the covariates adjusted, a covariate–outcome relation
changes power little). 1,000 worlds per case; Holm over the two lines, both
planted at once. Output: `power_preflight.txt`.

| Case | C1 rubella | C2 anti-HBs |
|---|---|---|
| Registered effect (−6.65 % titre; OR 0.90 per doubling) | **0.946** | **0.980** |
| Twice that | 1.000 | 1.000 |
| Stein −13.3 % / OR 0.80 | 1.000 | 1.000 |
| No effect: rejection rate under Holm | 0.030 | 0.029 |
| Null worlds (1,000), any line rejected | 63 (6.3 %; 99th percentile 67) | |

KA1: power 0.994 at −13.3 % per doubling, one-sided p < 0.01 (floor 0.80).
Line sizes (K0): rubella 12-49: 2,143 (12-19: 1,082; 20-49: 1,061); anti-HBs
12-49: 7,376 (12-19: 2,807; 20-49: 4,569), the same for the sum and for each
compound.

**Both confirmatory lines reach the floor, so both are registered as
confirmatory with an expected verdict that can be CONFIRMED or REFUTED.** The
gate is computed again in the run on the same design (P0 does not replace it).
The gate is the power at the **registered** effect, stated before the run; a smaller effect was not tried.

## 5. Limits stated beforehand

- Anti-HBs below the seroprotective level is not the same as unvaccinated: a
  person vaccinated in infancy can have an undetectable titre and an intact
  memory response. A lower seropositive share is a statement on titre, not on
  protection.
- Cross-sectional: PFAS and the antibody are measured the same day. Reverse
  causation is unlikely for the antibody, but **infection can change PFAS
  clearance** (literature note).
- An antibody level is not a vaccine response. Anti-HBs mixes vaccination (most
  of those under 40), natural infection and waning with time since vaccination;
  rubella IgG mixes vaccination and natural infection. The time since
  vaccination and the number of doses are not in the files. PFAS tracks
  socioeconomic status and diet, which also track vaccination.
  Residual confounding can push either way.
- **Residual confounding probably leans toward CONFIRMED on C2.** PFAS
  (PFOS and PFHxS above all) rise with age, and anti-HBs seropositivity falls
  steeply with age (waning, and the 1991 cohort step: 55.6 % at 12-19 against
  25.5 % at 20-49, seen on the marginals). The adjustment is age, age squared and
  one birth-era indicator; a cohort step is not a smooth quadratic, and
  PFAS also fell from wave to wave while the assay changed. Any age or cohort
  structure left in the residual makes higher PFAS go with lower anti-HBs, which
  is the registered direction. A CONFIRMED C2 is therefore weak evidence
  ("consistent with"), and a REFUTED C2 would be the stronger statement. The
  self-test's negative control checks the adjustment for a linear age
  confounder only.
- **Assay change in anti-HBs** (AUSAB EIA to VITROS at 2007-2008, section 1): the
  seropositive share can shift with the assay, and the shift is confounded with
  wave and so with the PFAS level; wave indicators absorb the average, not a
  sensitivity that differs by antibody level.
- Unweighted: the result describes these people, not the US population.
- The sum of four PFAS assumes equal potency (EFSA's). PFOS dominates the
  sum in 1999-2004; its share fell by 2012; the wave adjustment absorbs level but
  not the changing mix.
- Pooling 12-49 mixes the age strata in which Stein (12-19) and Pilkerton (adults) found
  different things; the strata are read-outs. A sex interaction (Pilkerton)
  is not tested.
- The anti-HBs line is a yes/no of low information: its power rests on the
  7,376 people. The 12-19 stratum alone is under the floor for PFOS and PFOA
  (power 0.68 and 0.59 at the registered effect, preflight); read-outs only.
- The preflight power ignores the clustering and weights of the survey.
- A CONFIRMED line says "lower antibody with higher PFAS in these people at
  this size"; it does not say how much lower immune defence is, nor anything on
  cancer. A REFUTED line says the size of the smallest effect worth knowing is
  excluded here, not that PFAS has no effect on vaccine response in other designs
  (Faroe cohorts, infants, prospective titres after a booster).
- Not included, by choice: mumps (surplus, an index without a cut-off in the
  documentation read), measles and varicella (no published NHANES PFAS answer to
  hold as a bar), hepatitis A antibody (infection-dominated), HPV antibody
  (females only, vaccination era), 2001-2002 (PFAS pooled only), 2013-2014
  (PFOS and PFOA only as isomers in a surplus file) and 2009-2010 rubella (another
  assay, optical index, not IU/mL).

## 6. Safeguards and order of the run

1. K0: sizes equal the registered ones.
2. KA1: gate, then the fit; PASS required.
3. KA2: coding check; PASS required.
4. Null loops: within the limit.
5. Gates of C1, C2 (400 worlds each, Holm, both planted).
6. Fits of C1, C2; verdicts; then the 28 read-outs.
7. The final lines: the two verdicts and the caution sentence. Any error:
   `E44: UNINFORMATIVE (the run stopped on an error ...)`, earlier lines void.

The self-test (`selftest.txt`, 65 checks, PASS; 41 before the audit, see section 9) covers: each estimator, Holm by
hand, the verdict rules including the gate floor (0.80 passes, 0.7999 fails)
and a gate that fails but keeps its place in the Holm count, KA1 and KA2 rules,
the null-loop limit, the loader on made-up tables (age and exam limits, the
sum with a missing compound, the 10 IU/mL cut-off, anti-HBs coding,
blind mode), a positive control (planted effect: both lines CONFIRMED), a negative control
(no effect with confounding by age: both REFUTED; the unadjusted slope is
shown negative), a tiny sample (gates under the floor), the permutation
exchange, null loops, the full run on made-up worlds (pass; size mismatch; KA1 reversed; KA2 failed), the
one-run guard (exit 3), strict arguments (exit 2) and the error path (no home
directory in the log).

## 7. Design changes made before registration, with reasons

1. **Split lines → pooled lines.** The first design had three confirmatory lines
   (rubella 20-49, anti-HBs 12-19, anti-HBs 20-49), all on the sum of four
   PFAS. P0 gave power 0.690, 0.563 and 0.819 at the registered effects
   (Holm over three). Two lines were under the floor. Per P0 the design was
   changed before registration: the lines were pooled at 12-49 (powers 0.946
   and 0.980); the age strata became read-outs. The effect sizes were **not**
   changed to reach the floor.
2. Exposure: one summed exposure (EFSA's four) instead of four compounds,
   to keep the Holm family small (two lines instead of up to sixteen).
3. Known answer KA1 on the 12-19 rubella stratum is Stein's own design; the
   confirmatory rubella line pools 12-49 and uses half of Stein's effect.
4. Not run: hepatitis A, HPV, mumps, measles, varicella, 2013-2014 (section 5).
5. Rubella among seropositive people only, as Stein; this conditioning on the
   outcome can bias a titre association if PFAS also changes who is
   seropositive; the seropositive share by PFAS is not examined.

## 8. Downloads

Public CDC NHANES files, into the new folder
`/mnt/data/xdev-cache/elenchus-geo/nhanes_e44/` (User-Agent `elenchus-lit-screen`; URL, size
and sha256 of each in its `README.txt`): `LAB19`, `SSMUMP_A` (unused), `SSPFC_A`,
`L02HBS`, `L19_C`, `SSMUMP_C` (unused), `L24PFC_C`, `L02HBS_C`, `HEPB_S_D` to
`HEPB_S_H` (`HEPB_S_H` unused), `HEPA_E` to `HEPA_H` (unused), `MMRV_F` (unused),
`SSPFAS_H` (unused), `L19_B` and `L19_2_B` (unused). One first request (`L19`) returned an
HTML 404 page and was kept renamed `L19_FAILED_404.html`; the correct file is
`LAB19.xpt`. Files read only with `python3 -P`. No other source.

Script checksum at registration (`sim/pfas_antibody.py`, to be copied unchanged; the script **as audited**, 2026-11-23): sha256 `9f6ddbb20466f5a74fa55e6556c6412bb158bccf2b6d8374cba0979c47cc8486`. (The draft's, before the audit, was `0cd06a0bfbf41a6bf983ddc550b59ee5e556efbc6d091b054f0eaf950778ce6e`; kept as `pfas_antibody_before_audit.py`.)

## 9. Changes made by the audit (2026-11-23, before the run)

An independent audit (a language model, not a human) read the draft, the
script, the preflight, the selftest and the downloads. It read no antibody value
against any PFAS (see "P0 compliance" below). Originals are kept beside this
file as `*_before_audit.*`. The audit's working files (mutants, runner,
blind-design simulations) are outside the loop folder.

**Checked and found right.**
- Every rule of sections 1-3 against the script: one-sided direction "lower"
  (`p_lower`; the other direction is only printed), Holm over the two lines at 0.05
  (0.025 then 0.05), gate floor 0.80 with `>=` (0.80 passes), KA1 (PFOS, 12-19 y,
  negative and p < 0.01, gate on the −13.3 % planted), KA2 (one-sided two-proportion
  z, p < 0.001), null loops (200 permutations inside wave × sex × five-year age band,
  limit 18), K0, one-run guard (exit 3), strict arguments (exit 2), any failed
  safeguard or error giving `E44: UNINFORMATIVE`, no directory path and no personal
  name in any printed text, seed 44, order of the run.
- Sum of the four PFAS: ng/mL in all files (medians of PFOS 26.9, 18.2, 13.8, 11.1, 7.1, 5.3 over the six waves, the known US decline; PFNA rises from 0.5 to 1.2 then falls, so the mix changes), the four needed,
  natural log, standardised per SD, reported per doubling (coefficient × ln 2 / SD);
  the same log-doubling scale in the simulation (planted d / ln 2 × centred ln
  exposure). Checked against the real exposure files only.
- Age 12-49 (`>= 12`, `< 50`), examined only; wave coverage (rubella 1999-2000 and
  2003-2004 only; anti-HBs all six); the cut-off of 10 IU/mL is the one stated in
  the CDC pages of both rubella cycles; anti-HBs 1 = positive, 2 = negative (3 never
  occurs in these files); rubella conditioning on seropositivity (`>= 10`) in the fits;
  birth-era indicators as registered (1957 and 1983 for rubella; 1991 for anti-HBs).
- The registered line sizes (2143, 7376, 1082, 1061, 2807, 4569) were reproduced by
  an independent count written by the audit (people only; no antibody value set
  against an exposure). `--preflight` was rerun: its output is **byte for byte**
  the kept `power_preflight.txt` (2 min 15 s). The first (split-lines) design was
  rerun too: its powers 0.690, 0.563 and 0.819 are those quoted in section 7; its
  script and output are now kept beside this file
  (`pfas_antibody_v1_split_lines.py`,
  `power_preflight_v1_split_lines_rerun_by_audit.txt`), because the draft kept
  only the numbers.
- A 5,000-world null on the blind design (outcomes simulated, no effect): a rejected
  line in 4.76 % of worlds (4.94 % expected for Holm over two one-sided lines at
  0.05). The 6.3 % of the preflight (63 of 1,000, 2 standard errors above 4.94 %) was
  chance, not a sign of anti-conservative tests. Gate timing: 400 worlds of both
  lines in 32 s.
- The five DOIs and the quoted numbers were re-read in PubMed by the audit (PMIDs:
  Stein 26492286; Pilkerton 30248109; Bulka 33578314; Grandjean 22274686; EFSA
  32994824). All match: −13.3 % [−19.9, −6.2] and −5.9 % [−9.9, −1.6]; 581 + 621 + 1,012;
  +30 % [25, 36] pathogen burden in adolescents (8,778 people); −39 % [−55, −17] and
  −49 % [−67, −23], odds 2.38 to 4.20, n = 587; BMDL10 17.5 ng/mL and TWI 4.4. Two
  PubMed searches for PFAS with anti-HBs, or hepatitis B antibody, in NHANES returned
  nothing, as stated; the audit adds that an empty PubMed search does not prove that
  no analysis exists elsewhere.

**P0 compliance (judged by the audit).**
- The preflight ran with `blind=True`; the antibody values are replaced by a
  "known" flag before any exposure is joined, and only the marginals of each
  antibody alone (prevalence, SD of the log titre, by age band) were kept. No
  antibody value was set against any PFAS, in any file or log found.
- **Do the marginals 55.6 % against 25.5 % anti-HBs seropositive by age band leak?**
  Not on the PFAS-antibody link: they are an outcome-by-age table, no exposure is
  in it, and rule P0 itself needs the outcome marginals for the simulation (the
  E43 audit accepted the same). Two consequences are stated rather than hidden:
  KA2 is a coding check that was seen to pass before registration, so its pass is
  not new information; and the steep age gradient tells the author that age is a
  strong confounder of C2 (limit added in section 5).
- **The change from three split lines to two pooled lines after the power study
  is acceptable under P0.** Rule P0 (3) lists pooling as a design change allowed
  before registration; the inputs of the decision were simulated outcomes, sizes
  and outcome marginals; the planted effects were not changed to reach the floor;
  and the audit reran both designs from the kept scripts. Two cautions: (i) the change
  was chosen *because* it passes the floor, which is allowed but means the
  pooled lines answer a broader question (12-49, mixing the strata where Stein and
  Pilkerton disagreed); (ii) the draft did not keep the first design's output, now
  repaired.
- Counts: the registered rubella size counts seropositive people among those with
  a PFAS measure. That depends on the outcome but not on the PFAS level; judged
  compatible with P0 (a count by availability, not by exposure).

**Changed.**
1. **Printed header** of the confirmatory block said "Holm over the three
   lines"; now "two". Nothing else in the run text changed.
2. **Self-test extended from 41 to 65 checks** (before: 42 of 79 planted faults
   caught; after: see item 5). Added: the registered sizes exactly; every registered
   constant (alpha, floor, KA p, 400 worlds, 200 loops, seed, 10 IU/mL, age cuts,
   ln 2, the three planted effects); the registered lines, read-out count, strata
   and wave files; loader boundaries (ages 12 and 49 in, 11 and 50 out; rubella
   10.0 in, 9.99 out; anti-HBs 3 missing and 1 positive); each compound read from
   its own column, natural logs, sex and BMI columns; the design matrix column by
   column for both outcomes; the standardised exposure; the gate floor with a small
   p (CONFIRMED at exactly 0.80); a failed gate not lending its p to Holm; per
   doubling and its limits; the printed effect; the simulated outcomes (slope, noise
   SD, share); the permutation staying inside its cell; the wiring of the run
   (gate worlds, known-answer worlds and null loops are the ones asked for; null
   loops over the limit and a known-answer gate under the floor stop the run; K0
   key set); no directory in the printed text; a third path and a dash-named
   directory refused with exit 2; the KA2 threshold.
3. **Prereg text**: assays and the CDC cut-off (section 1); non-detects (section 1);
   the sources and the arbitrariness of both "smallest effects" (section 3); the
   direction of residual confounding, the anti-HBs assay change and the meaning of
   anti-HBs below the protective level (section 5); this section.
4. **Script checksum** updated (section 8).
5. **Mutation testing**: 91 planted faults, listed by category: direction of the
   one-sided tests (4: lower/upper, fit, REFUTED, simulation); Holm (3 + family
   2 + failed gate p 1); gate floors (`>=` against `>`, 0.70, KA floor, gate not applied,
   gate worlds, gate planted effect); sum of the four (3); doubling and log scale (2);
   age pooling and limits (3); seropositivity (cut 10, `>=`, anti-HBs coding, indeterminate);
   rubella conditioning; birth-era indicators (4); wave coverage (3); KA1 (line, size,
   direction, enforcement); KA2 (threshold, enforcement); K0 (values, enforcement,
   key set); null loops (limit, not permuting, not enforced, count, two cell
   definitions); one-run guard (2); strict arguments (3); path in the error (2);
   error and safeguard text (2); estimator faults (HC1, exposure SD); covariates
   (cotinine, wave, race, age squared, sex, BMI); effects of C1 and C2; verdict map
   and verdict line; seed; alpha; stored zeros. RESULT: **88 of the 91 make `--selftest` FAIL**; the unmutated script passes 65 of 65. The other three are equivalent mutants (item 6). The draft's own 41 checks caught only 42 of the first 79 of these faults (37 survived: loader boundaries, covariates, constants, K0, null-loop wiring, strict arguments), which is why the checks were added.
6. Mutants that no test can catch, because they do not change any result:
   KA1 `b < 0` removed (the one-sided p below 0.01 already implies b < 0); KA2
   `p1 > p2` removed (same reason); the starting value of the logistic Newton step.

**Not changed (judgement left to the programme).**
- The adjustment set. A step-function of age (five-year bands) or a cohort-by-wave
  term would better protect C2 against the age confounding described in section 5; it
  would change the model after the preflight and require rerunning it. Left as a
  stated limit.
- The "smallest effects worth knowing" and their sources (section 3, said plainly).
- Summing four compounds with equal weight (EFSA's assumption): scientifically
  debatable (PFOS dominates 1999-2004 and its share falls to 2012; potency per
  compound differs), but registered, with the four compounds as read-outs. The
  summed exposure should not be read as "PFAS" in general.
- Unweighted analysis, and the model-based (not robust) standard error of the
  logistic line.
- What the verdicts mean. CONFIRMED: in these people, higher summed PFAS goes
  with lower rubella titre (C1) or lower anti-HBs seropositivity (C2), at least by
  chance-adjusted Holm, after the adjustments, with the gate satisfied; nothing about
  cause, vaccine response, protection or cancer; C2 is weak evidence because of
  residual age and cohort confounding in the same direction. REFUTED: an effect as
  strong as the registered "smallest worth knowing" is excluded in these data and
  this model; weaker effects, other populations and other designs are not;
  C2's REFUTED would be the more informative result. UNINFORMATIVE: a failed
  safeguard (K0, KA1, KA2, null loops) or a gate under 0.80, or a program error;
  it says nothing on PFAS and antibody. INCONCLUSIVE: neither.

**Run.** From the repository root, with the script copied unchanged into `sim/`
(`results/pfas_antibody_log.txt` must not exist):
`TMPDIR=/mnt/data/xdev-cache/tmp PYTHONPATH=/mnt/data/xdev-cache/pylib-net python3 -P sim/pfas_antibody.py /mnt/data/xdev-cache/elenchus-geo/nhanes/pool /mnt/data/xdev-cache/elenchus-geo/nhanes_e44`
Expected about 3 to 5 minutes of one processor (gates 32 s per 400 worlds of both
lines, 200 null loops, 30 fits); the self-test takes about 10 s.
