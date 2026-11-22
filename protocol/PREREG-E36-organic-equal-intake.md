# Pre-registration — E36, organic buying and urinary pesticide metabolites at equal intake of a fruit-and-vegetable proxy

**Registered 2026-11-22, before any pesticide measure or any organic
answer was set against any dietary variable.** Loop iteration 62.
Written by a language model; not reviewed by a human. Script:
`sim/organic_equal_intake.py`; log:
`results/organic_equal_intake_log.txt`.

The question comes from an oral remark of the physician co-author
(remark 9c), recorded in `docs/RELECTURE-Dr-Maurin-2026-11-22.md`:
people who eat organic eat more fruit and vegetables, hence more
pesticide in total even if each unit carries less; this would hide a
lower exposure. The remark is an expert opinion, not a source. It
becomes a hypothesis, written here, tested once.

**The intake is a proxy.** The held dietary files give nutrients, not
food groups. No quantity of fruit and vegetables can be built from
them. The test uses a proxy made of three nutrients of one day. Every
verdict line carries the word "proxy". The test bears on exposure
measured in urine. It says nothing about health.

## 0. What has been seen

- **All of E3** (`results/pesticides_organic_log.txt`,
  `protocol/PREREG-E3-pesticides-organic.md`, `sim/pesticides_organic.py`).
  In particular: 8,797 adults answered the organic question (yes 3,105,
  no 5,692); DMTP, buyers 398 against non-buyers 836, medians 0.0255
  against 0.0171, AUC 0.556 [0.521, 0.595] at similar income: buyers
  carry **more**, not less. The three other measures: AUC 0.530, 0.519,
  0.540. Organic buying rises with income (24.8 %, 33.8 %, 47.9 % of
  adults in the three income classes).
- **E4** (`results/autoresearch_income_diet_log.txt`): fibre and
  vitamin C per 1,000 kcal were set against death from cancer and
  against income. They were never set against the organic answer or a
  pesticide measure.
- **Files held, headers read today.** `DR1TOT_E`, `DR1TOT_F` (day-1
  recall, 9,762 and 10,253 rows): total nutrients only (energy, fibre,
  vitamin C, potassium, carotenoids and others). No food-group
  variable. `DR2TOT` (day 2) is held and not used. The files of
  individual foods (`DR1IFF`) and the USDA food-pattern files are not
  held. `CBQPFA_E`, `CBQPFA_F`: the organic question CBD740; the
  questions on fruit and vegetables there (CBD625, CBD630) ask how many
  cups a person **should** eat, not what was eaten.
- **Documentation read today** (CDC, anonymous request):
  https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2007/DataFiles/DR1TOT_E.htm
  — the recall covers "the 24-hour period prior to the interview
  (midnight to midnight)"; the first recall is taken in person in the
  mobile examination centre, the second by telephone 3 to 10 days
  later; status code DR1DRSTZ = 1 means "reliable and met the minimum
  criteria"; the nutrient amounts come from foods and beverages only,
  not from supplements; DR1TFIBE dietary fibre (g), DR1TVC vitamin C
  (mg), DR1TPOTA potassium (mg), DR1TKCAL energy (kcal).
  https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2007/DataFiles/CBQPFA_E.htm
  — CBD740: "In the past 30 days, did you buy any food that was
  labeled 'organic'?".
  https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2007/DataFiles/OPD_E.htm
  — URXOP3 dimethylthiophosphate (DMTP, µg/L), URDOP3LC its comment
  code (1 = below the detection limit).
- **Counts and one-variable spreads read today on the real files**
  (script `peek_marginals.py`, kept with this test; no variable was set
  against another). Adults aged 20 or more with a yes/no organic answer
  and a known income: 8,050; all 8,050 have a reliable day-1 recall
  with the three nutrients. Medians: fibre 14.2 g per day, vitamin C
  54.8 mg per day, potassium 2,424 mg per day, energy 1,899 kcal per
  day. With the measure and creatinine: DMTP 1,234 (cycle 2007–08
  only; 336 below the detection limit, 27 %; 32 sampling units); TCPy
  2,606 (2,246 below, 86 %); 3-PBA 2,538 (725 below, 29 %); 2,4-D
  2,611 (1,144 below, 44 %). Spread (standard deviation) of
  ln(measure over creatinine): DMTP 1.505, TCPy 1.071, 3-PBA 1.403,
  2,4-D 0.878; of ln creatinine among the DMTP people: 0.727.
- **Not seen:** any relation between the organic answer, a pesticide
  measure and a dietary variable. The loader of the script was run
  once on the real files to check that it runs; it printed only the
  counts above and the E3 numbers of safeguard K1 (K1 passes on the real files: the E3 numbers are found again).
- **Literature (tier L).** Curl et al. 2015, Environ Health Perspect
  (doi 10.1289/ehp.1408197; abstract read on Crossref today): dietary
  exposure estimated for 4,466 adults; in a subgroup with urine
  measures (n = 240), "DAP concentrations were also significantly
  lower in groups reporting more frequent consumption of organic
  produce (p < 0.02)"; no size of the difference is given in the
  abstract. Oates et al. 2014, Environ Res
  (doi 10.1016/j.envres.2014.03.021; abstract read on PubMed today):
  crossover trial, 13 adults, one week of a diet at least 80 % organic;
  "the mean total DAP results in the organic phase were 89% lower".
  These are not the same exposure as "bought any organic food in the
  past 30 days". That fruit and vegetable intake raises urinary DMTP is
  **from memory, unverified**.

## 1. Harness (fixed)

**People, organic answer, measures, creatinine, strata: those of E3,
built by its code.** The script imports `load` of
`sim/exposure_work_income.py` and `add` of `sim/pesticides_organic.py`
and repeats the lines of E3 that define the groups. Adults aged 20 or
more, cycles 2007–08 and 2009–10. Buyer: CBD740 = 1; non-buyer:
CBD740 = 2; income known. Measures: DMTP (URXOP3, the main measure of
E3), TCPy (URXTCC), 3-PBA (URXOPM), 2,4-D (URX24D), urinary creatinine
from `ALB_CR`. Strata: cycle × sex × age band (20–34, 35–49, 50–64,
65 and over) × income class (ratio below 1.3; 1.3 to 3.5; 3.5 and
above). Sampling units: cycle × stratum × PSU. Unweighted, as E3.

**Added: the proxy.** Day-1 recall (`DR1TOT_E`, `DR1TOT_F`), status
DR1DRSTZ = 1. Proxy = mean of the standardised values of ln(1 + dietary
fibre in g), ln(1 + vitamin C in mg) and ln(1 + potassium in mg), then
standardised (mean 0, standard deviation 1) among the adults of the
organic contrast. Absolute amounts, not divided by energy: the remark
is about the total quantity eaten. Day 1 is the day before the urine
sample.

**Model.** E3 compared ranks within strata (AUC). Holding the proxy
equal inside the strata of E3 leaves too few people per stratum (in a
simulated sample of the real size, 500 to 620 of 1,234 people are in
strata with at least 10 buyers and 10 non-buyers once the strata are
split in two halves of the proxy). The test therefore uses a linear
regression of the logarithm of the measure with **one level per
stratum of E3** (the same adjustment for cycle, sex, age band and
income class), fitted without and with the proxy:

- b0 = coefficient of the organic answer, without the proxy (E3
  written as a regression);
- b1 = the same at equal proxy; d = b1 − b0;
- c = coefficient of the proxy (per standard deviation), organic
  answer in the model.

**Two ways of handling creatinine**, because 27 % of the DMTP values
are below the detection limit and are filled with a constant: divided
by creatinine, such a value says only how dilute the urine was.
Form R: ln(measure / creatinine), as E3. Form C: ln(measure) with ln
creatinine as a covariate. A verdict needs the two forms to agree.

**Intervals.** The sampling units are drawn with replacement 1,000
times (seed 36), as in E3; 2.5th and 97.5th percentiles.

## 2. Predictions and exact verdict rules

All on DMTP except A1. Negative = buyers lower.

- **A1 — organic buyers have a higher fruit-and-vegetable proxy at
  similar income.** Regression of the proxy on the organic answer with
  one level per stratum, the 8,050 adults. CONFIRMED if the coefficient
  is above 0 and its lower bound is above 0. REFUTED otherwise.
  Predicted CONFIRMED.
- **A2 — a higher fruit-and-vegetable proxy goes with more DMTP.**
  CONFIRMED if the lower bound of c is above 0 in form R and in form C.
  REFUTED if in neither. UNINFORMATIVE if the two forms disagree.
  Predicted CONFIRMED, weakly.
- **A3 — at equal fruit-and-vegetable proxy the organic coefficient
  moves lower and is negative with an interval excluding zero. The one
  verdict counted by the loop.** A form "holds" if d < 0 and the upper
  bound of b1 is below 0. CONFIRMED if both forms hold. REFUTED if
  neither holds. UNINFORMATIVE if exactly one holds. Predicted
  REFUTED: E3 found buyers higher, and no plausible size of A1 × A2
  turns that into lower.
- A step whose **power gate** (section 4) fails is UNINFORMATIVE and
  its real estimates are not printed (see section 8, point 4).

A last line, "READING", says in words which case holds. It is not a
fourth verdict.

**Read-outs without verdict** (printed only if the three gates pass):
detected yes/no for DMTP (in points, creatinine as a covariate);
b1 on DMTP with the three nutrients entered one by one, with the
logarithm of energy added, with five classes of the proxy; the AUC of
E3 within strata and halves of the proxy, with the number of people
kept; the same b0, b1, d, c for TCPy, 3-PBA and 2,4-D. TCPy is below
the detection limit in 86 % of people: its line is close to empty.

## 3. Null loops

The organic answer is permuted within strata among the DMTP people,
200 times; the whole rule of A3 is replayed (200 resamples of the
sampling units per loop). Safeguard K3: A3 is CONFIRMED in at most 18
of 200 loops (the 99th percentile of a count at a rate of 5 %).

## 4. Power gates (binding)

Simulated worlds of the real sizes: 8,050 adults, organic buying by
income class as in E3, 64 sampling units; DMTP for 1,234 people of one
cycle, 32 sampling units, 27 % below the detection limit and filled
with the limit over √2, within-strata spread of ln(DMTP over
creatinine) 1.50 (the real overall spread is 1.505; the within-strata
spread can only be equal or smaller, and K2 checks it).

**Declared world of the gates (assumed, not measured):** buyers eat
0.3 standard deviation more; one standard deviation of true intake
goes with +0.3 in the logarithm of DMTP (+35 %); buyers carry **35 %
less** at equal true intake; the proxy correlates 0.7 with the true
intake.

- G1, G2, G3: A1, A2, A3 are CONFIRMED in at least 80 % of 200
  simulated worlds. A gate below 0.80 makes its step UNINFORMATIVE.
- The gates are computed in the self-test and again, same seed, at the
  head of the real run, on simulated people only, before any real
  number is read.

**Read in the self-test of 2026-11-22:** the three gates pass. In 200
simulated worlds A1 is CONFIRMED in 100 %, A2 in 95 % and A3 in 91 %
(simulated within-strata spread 1.488; mean organic coefficient at
equal proxy −0.300). In the simulated null loops and null worlds A3 is
CONFIRMED in 0 % to 2 %.

Share of worlds with A3 CONFIRMED (100 worlds per cell):

| Proxy–truth correlation | 0 % lower | 20 % | 30 % | 35 % | 40 % | 50 % |
|---|---|---|---|---|---|---|
| 1.0 | 0.02 | 0.60 | 0.89 | 0.91 | 1.00 | 1.00 |
| 0.7 | 0.02 | 0.30 | 0.75 | 0.93 | 0.99 | 1.00 |
| 0.5 | 0.01 | 0.39 | 0.65 | 0.86 | 0.92 | 1.00 |

What this means, stated beforehand. The test can see a reduction of
about a third or more. It cannot see a reduction of 20 %. A REFUTED
does not rule out a smaller reduction. With a strong link between
intake and DMTP and a poor proxy, part of the intake stays
uncontrolled and pushes the organic coefficient up: in worlds where
buyers eat 0.6 standard deviation more, intake counts +0.6 per standard
deviation and buyers carry 35 % less, A3 is CONFIRMED in 93 %, 55 % and 23 % of
worlds for a proxy–truth correlation of 1.0, 0.7 and 0.5. The quality
of the proxy is not known. A REFUTED therefore reads "not seen with
this proxy", not "remark 9c is false".

## 5. Limits stated beforehand

- **A proxy, not a quantity of fruit and vegetables.** Fibre also
  comes from cereals and pulses; potassium from milk, meat, potatoes
  and coffee; vitamin C from juices and fortified drinks. The proxy is
  not validated here against food groups. K4 is a weak check.
- **One day.** One recall, one urine sample. The recall is declared,
  not measured. These metabolites reflect the last days.
- **Purchase declared, not eating measured.** "Bought any food
  labeled organic in the past 30 days" says nothing of how much, of
  which foods, or of who ate them.
- **Cross-sectional.** No cause can be shown. Buyers differ in many
  other ways (smoking, housing, home pest control, region, season).
- Remark 9c also names pesticides that do not come from food and
  organic food that is not free of pesticides. These are not tested.
- DMTP is one metabolite of several organophosphate insecticides and
  can be taken in already formed. 27 % of values are below the
  detection limit. Only 1,234 people and 32 sampling units: intervals
  from 32 units are approximate.
- Values below the detection limit divided by creatinine carry the
  dilution of the urine, not the pesticide. This also touches the E3
  number (AUC 0.556). Form C and the detected yes/no read-out are
  there for that reason. In an exaggerated simulated world (buyers'
  urine much more concentrated) the two forms disagree in opposite
  directions: neither is free of bias.
- Linear in the proxy; age in four bands; income in three classes.
  Unweighted: the people examined, not the US population. United
  States, 2007–2008 for DMTP. Not France.
- The model was chosen by a language model. Three verdict lines; A3
  is the one to count.
- **No statement on health, cancer, prevention or diet.** A lower or
  higher urinary metabolite is not a health outcome.

## 6. Safeguards

- `--selftest` on simulated people only, of the real sizes: a planted
  chain (buyers eat more, intake raises DMTP, buyers 40 % lower) gives
  three CONFIRMED and the planted values are recovered; with a perfect
  proxy the planted reduction is found again; a null world is not
  flagged; the world E3 seemed to show (buyers higher for another
  reason) is REFUTED; a creatinine artefact gives UNINFORMATIVE, never
  CONFIRMED; the regression is checked against a hand case and against
  plain dummies; every rule on hand-made cases; every stop path (K1,
  K2, K3, K4, failed gates). Every line printed in the real run comes
  from a function exercised in the self-test.
- **K1 — reproduces E3.** Built by the code of E3: 8,797 adults
  answered, yes 3,105, no 5,692; DMTP buyers 398, non-buyers 836;
  medians 0.0255 against 0.0171; AUC 0.556; and the ratio rebuilt here
  equals the column of E3.
- **K2 — the power applies.** Reliable day-1 recall for at least 95 %
  of the adults of the organic contrast; DMTP people, buyers and
  non-buyers at least 90 % of 1,234, 398 and 836; within-strata spread
  of ln(DMTP over creatinine) at most 1.575; at most 32 % below the
  detection limit.
- **K3** null loops (section 3). **K4** the three nutrients of the
  proxy correlate at least 0.20 two by two.
- If K1, K2, K3 or K4 fails, the script prints "E36: UNINFORMATIVE"
  and no verdict line.
- If the run stops on an error, the lines printed so far are written
  to the log with a line saying so, and no verdict is printed.
- One run, one core. About 10 minutes of processor time (the self-test takes about 15). The log is not edited. Any
  change after the run goes to `protocol/AMENDMENTS.md` with its
  direction. Tier C; literature tier L. Downloaded files are not
  redistributed. Nothing was downloaded for this test except three
  documentation pages and two abstracts.

## 7. Choices made while building, before any real result

1. **Proxy instead of a quantity.** The plan
   (`docs/RELECTURE-Dr-Maurin-2026-11-22.md`, test D) said the dietary
   recalls were held. They are, but as nutrient totals. A quantity of
   fruit and vegetables would need the individual-foods files
   (`DR1IFF_E`, public, not held) and a verified table of food codes,
   or the USDA food-pattern files. Neither was downloaded. This is the
   natural next test if E36 is REFUTED or UNINFORMATIVE.
2. **Regression instead of the AUC of E3** (section 1). K1 ties the
   two: same people, same strata, same E3 number found again.
3. **"Moves lower" is read as d < 0, without an interval on d;** the
   interval is asked of b1. The interval of d is printed.
4. **Two creatinine forms** and the rule that they must agree: added
   after reading that 27 % of DMTP values are below the detection
   limit.
5. **The gate effect was 30 % in the first draft.** With the simulated
   spread still too small (1.37, against 1.505 real) its power was
   0.82. With the spread set to 1.50 the gate effect was fixed at 35 %,
   before any real result. The power for 30 % is printed in the grid.
6. Verdicts on DMTP only, the main measure of E3. The three other
   measures are read-outs.

## 8. Changes made by the audit (2026-11-22, before any real result)

A second language model audited the test before the run. No verdict
rule, bar, seed or order was changed. The simulated numbers of
section 4 did not move (the added checks use their own random stream).

1. **A citation corrected (section 0).** The abstract of Curl et al.
   2015 gives 4,466 adults for the dietary estimate, and n = 240 for
   the comparison of urinary DAP by organic habit. The first text gave
   4,466 for both.
2. **Checks added to the self-test,** after copies of the script with
   one line changed had passed it: the coefficients of form C in
   worlds A and B; the proxy against its formula written a second way;
   the permutation keeps the buyers of each stratum; whole sampling
   units are drawn; the 2.5th and 97.5th percentiles; each bar of K2
   alone; the 0.80 bar of the gates.
3. **The body of the real run is now a function (`run`)** exercised in
   the self-test with simulated people: a loader that fails (the error
   line, no verdict), a failed gate, a failed K1. Only the writing of
   the log is not exercised. A call without a directory prints the
   usage and writes nothing.
4. **Wording of section 2.** When the gate of A3 fails and the gate of
   A2 passes, the two are fitted together: the organic coefficients
   are computed inside the fit but never printed or logged. The text
   said "neither computed nor printed".
5. **A limit of the power gate G3, found by the audit and stated
   beforehand. It binds the reading.** The declared world of the gates
   does not agree with what E3 already printed. In that world the
   number of E3 (stratified AUC of buyers against non-buyers, without
   the proxy) is about 0.45; in 0 of 80 simulated worlds it reaches
   0.521, the lower bound E3 printed (0.556 [0.521, 0.595]). Simulated
   worlds that give back the E3 number **and** hold buyers 35 % lower
   at equal true intake need a very large confounding by intake
   (buyers eat about 1 standard deviation more and the intake counts
   about +1.0 per standard deviation). In those worlds, with 40 worlds
   per cell and 200 resamples (script `e3_compat.py` of the audit,
   simulated people only):

   | Buyers eat more (sd) | Intake per sd | AUC of E3 form | A3 CONFIRMED, proxy–truth 1.0 | proxy–truth 0.7 |
   |---|---|---|---|---|
   | 0.3 (the gate world) | +0.3 | 0.45 | 0.97 | 0.90 |
   | 0.6 | +0.6 | 0.49 | 0.95 | 0.60 |
   | 0.8 | +0.8 | 0.53 | 0.90 | 0.12 |
   | 1.0 | +1.0 | 0.56 | 0.90 | 0.00 |
   | 1.2 | +1.0 | 0.58 | 0.85 | 0.00 |

   What follows, fixed before the run:
   - The sentence of section 4 "the test can see a reduction of about
     a third or more" holds only in worlds that E3 has already made
     unlikely. Given E3, the test can see such a reduction only if the
     proxy is close to perfect. Nothing shows that it is.
   - **A3 CONFIRMED** keeps its meaning (2 % or less of simulated null
     worlds).
   - **A3 REFUTED adds almost nothing to E3 about remark 9c.** It must
     be reported as "this test could not have seen it with this
     proxy", never as "remark 9c is refuted" and never as a second
     independent result against it. Whether the loop counts such a
     REFUTED as a verdict or as UNINFORMATIVE is left to the main
     session; the audit recommends UNINFORMATIVE for the loop count.
   - A1 and A2 are not touched by this limit (gates 1.00 and 0.95).
   - The sizes above (1 standard deviation, +1.0 per standard
     deviation) are not plausible for a nutrient proxy of one day;
     this is why the registered prediction is REFUTED. They are
     simulated, not measured.
6. Files left in the directory of the test and not to be copied:
   `try1.txt`, `try2.txt`, `try3.txt`, `peek_marginals.py`,
   `check_loader.py`, `docs_fetched/`. The audit read them: they hold
   simulated output, marginal counts and the numbers E3 had printed,
   and no relation between the registered variables.
