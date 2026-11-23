# Pre-registration — E43, candidate immune-weakening factors against measured immune markers, and model R against the cancer-death associations already printed

**Prepared 2026-11-23, before any immune marker was set against any
factor in this test, and before any death was read (none is read in this
test).** Loop iteration 69. Written by a language model; not reviewed by
a human. Script: `sim/factors_immune_markers.py`; log:
`results/factors_immune_markers_log.txt`; power preflight:
`power_preflight.txt` and the two `preflight_step*.py` scripts (beside
this file in the loop folder). Origin: proposal E43 of
`docs/IMMUNITE-FACTEURS.md`, section 5; rule P0 of
`protocol/POWER-PREFLIGHT.md`.

**The question.** In NHANES adults, do candidate immune-weakening factors
(PFOS, PFOA, blood cadmium, blood lead, C-reactive protein, hepatitis C)
go with **lower measured immune markers** (link (b) of
`IMMUNITE-FACTEURS.md`: the lymphocyte count, lymphopenia, and the
methylation-estimated CD8 T, CD4 T, NK and B cell fractions)? And for a
factor that does, does model R (`callens_maurin/res.py`), composed with
that effect, predict an effect on death from cancer that stays **under the
upper limit already printed** for that factor in this programme's logs?

This test can show that a factor **goes with** a lower immune marker in
these people. It cannot show a cause. **No death is read here**: the
cancer-death side is made only of numbers already printed. Nothing here is
about a person, a diagnosis, a screening, a prevention or a treatment.

Tiers: the computation is tier C; the logged numbers it borrows are tier C
(this programme); the literature is tier L; the mapping from a marker to
the immune control E of R is a **declared assumption** (no tier).

## 0. What has been seen (this test is not blind)

**Logs of this programme read before this design (the R side).**

| Factor | Logged association with death from cancer | Where | Upper limit U used |
|---|---|---|---|
| PFOS (serum, per SD of log) | 0.987 [0.819, 1.189], 6,024 adults, 155 deaths, 2005–2012, at fixed tobacco | E11 Part A, `disruptors_epigenome_models_log.txt` | 1.189 |
| PFOA (serum, per SD of log) | 1.018 [0.846, 1.223], same people | E11 Part A | 1.223 |
| Blood lead (per SD of log) | 1.071 [0.960, 1.194], 20,948 adults, 510 deaths | E11 Part A | 1.194 |
| Blood cadmium (the "tobacco dose" term of S, per SD) | log rate ratio +0.197 [+0.093, +0.289], 1999–2004; label SHARED with other deaths | E27 F10, `specificity_log.txt` | exp(0.289) = 1.335 (audit: per SD of log(1 + Cd/Cd₀), Cd₀ the median of never-smokers, at fixed current/former smoking and years smoked — not per SD of log Cd as in E43) |
| C-reactive protein (per SD of log) | 1.167 [1.059, 1.287], six waves | E9, `pooled_risk_factors_b_log.txt` | 1.287 |
| Hepatitis C (antibody or RNA) | a = +0.395 (×1.48), likelihood ratio 4.81, 36 deaths among 581 positive | E20 Part B, `cell_leads_model_log.txt` | **derived here**: se = 0.395/√4.81 = 0.180, interval [1.043, 2.113]; E20 printed no interval (audit: E20's "likelihood ratio" is the statistic 2(ℓ₁ − ℓ₀), checked in `sim/cell_leads_model.py`; the derivation is the test-based SE, exact only where the Wald and likelihood-ratio statistics agree; E20's a is a rate multiplier in the cell model, and E20 judged it "does not pass" its corrected bar 7.24) |

Also read: E13 (`mechanistic_backtest_log.txt`; PFOS 0.989 [0.836,
1.169], PFOA 1.039 [0.879, 1.228] beside the model's own score; not
used, E11 is the reference named by `IMMUNITE-FACTEURS.md`), E34 (lead by
class), E10 (cadmium carries 42 % of smoking's coefficient), E38
(`immune_known_answer_log.txt`: Γ specific 0.802 [0.761, 0.857]; Γ
non-haematological 0.536 [0.495, 0.591]; line W, deficit of E of Warny's
lymphopenic group 1.250 [0.769, 1.804]; B1 refuted, B2 survives), E37
(lymphocytes in S, −0.018 [−0.101, +0.065]) and the pre-registration and
preflight of E42 (lymphopenia 2.60 % of the E37 base sample). Γ values
match `callens_maurin/immunity.json` (safeguard K5 checks both).

**Read on the real files (power preflight, step 1, blind).** The loader
of the script was called with `blind=True`: every marker value was
replaced by a "known" flag at load, and only the marginal summaries of
each marker alone were kept. Read:
- 37,825 people aged 20 or more, examined, never told they had a cancer
  (`MCQ220 = 2`); 34,903 with age, sex, body-mass index, cotinine and
  wave (2,313 have no cotinine; none is stored as zero).
- **Blood-count sample** (covariates and a lymphocyte count): **34,718**;
  by wave 3,683, 4,031, 3,952, 4,020, 4,720, 5,074, 4,452, 4,786.
- **Methylation sample** (covariates and the four fractions; 1999–2002,
  aged 50 or more by design of the survey file): **2,053** (1,016 and
  1,037).
- People of each line (marker sample with the factor measured): count and
  lymphopenia — PFOS 5,937, PFOA 5,937, cadmium 32,297, lead 32,297, CRP
  25,475, hepatitis C 30,012 (644 positive); methylation fractions —
  cadmium 2,052, lead 2,052, CRP 2,053, hepatitis C 2,052 (**37
  positive**). 8,992 adults with cotinine of 10 ng/mL or more; 2,041 in
  the methylation sample with a counted lymphocyte percentage.
- Factor distributions (log scale, mean, SD): PFOS 2.375, 0.901; PFOA
  1.106, 0.738; cadmium −0.948, 0.776; lead 0.354, 0.704; CRP −1.586,
  1.280; hepatitis C 2.1 % positive; log cotinine −0.938, 3.823. Share
  of each factor explained by the covariates (R²): count sample PFOS
  0.277, PFOA 0.193, cadmium 0.442, lead 0.369, CRP 0.229, hepatitis C
  0.074; methylation sample cadmium 0.318, lead 0.191, CRP 0.145,
  hepatitis C 0.011.
- Marker marginals (each alone, over the file): log lymphocyte count mean
  0.704, SD 0.331 (n 35,862); **lymphopenia (under 1.1 × 10⁹/L) 2.73 %**;
  log white cells 1.941, SD 0.291; lymphocyte percentage 30.3, SD 8.5;
  CD8 T 0.094, SD 0.045; CD4 T 0.167, SD 0.064; NK 0.060, SD 0.028; B
  0.068, SD 0.033 (n 2,186 each).
- **No marker was set against any factor or covariate, not even as a
  mean by group or a correlation. No mortality file was opened.**

**Literature (tier L), read today through the PubMed tools, with DOI.**
The known answers of section 3:
- Tollerud DJ et al., Am Rev Respir Dis 1989;139:1446, PMID 2786361,
  doi [10.1164/ajrccm/139.6.1446](https://doi.org/10.1164/ajrccm/139.6.1446):
  282 healthy adults; smoking "associated with a nonspecific increase in
  the leukocyte count involving all major cell types (smokers 8.50 ± 0.15
  versus nonsmokers 7.33 ± 0.12)".
- Higuchi T et al., Prev Med Rep 2016;4:417, PMID 27583199, doi
  [10.1016/j.pmedr.2016.08.009](https://doi.org/10.1016/j.pmedr.2016.08.009):
  37,972 adults; current smoking had the strongest association with an
  elevated white-cell count, and "smoking was significantly associated
  with elevated counts of neutrophils, lymphocytes, monocytes,
  eosinophils, and basophils"; the count falls within a year of quitting.
- Koestler DC et al., Epigenetics 2013;8:816, PMID 23903776, doi
  [10.4161/epi.25430](https://doi.org/10.4161/epi.25430): methylation
  predictions of the lymphocyte share against the blood count, correlation
  0.61 (94 people; 27k array).
- Warny M et al., CMAJ 2020;192:E25, PMID 31932337, doi
  [10.1503/cmaj.191024](https://doi.org/10.1503/cmaj.191024): the
  threshold 1.1 × 10⁹/L and HR 1.67 (1.42–1.97), as transcribed in E38
  (re-read in PubMed by the audit: 108,135 people, median age 68).
- The two literature reviews of 23 November 2026
  (`docs/LITTERATURE-FACTEURS-IMMUNITE.md`, blocks A, B, C) were read.
  The CMV known answer of the review (doi
  10.1111/j.1365-2249.2008.03785.x, verified there, not re-opened here)
  is **not used** (CMV dropped, section 7).

**CDC pages read** (no file downloaded): the documentation of `SSCMV_A`
(1999–2000) says the CMV IgG testing was done on stored sera of
participants **aged 6 to 49**; `SSCMV_B` and `SSCMV_C` exist for
2001–2004; `SSCMVG_A` is urine genotyping.

## 1. Model R and the two mappings (derivations; checked in the self-test)

R-pop: hazard of cancer = M's hazard × [1 + Γ(1 − E)], E = 1 in the
reference. A factor that lowers E by ΔE per unit multiplies the
all-cancer hazard by **HR = 1 + Γ·ΔE** (E38, section 1). So R needs
**ΔE = (HR − 1)/Γ** to explain an HR (`IMMUNITE-FACTEURS.md`, section 4).
Γ = 0.802 [0.761, 0.857] (specific, transplant recipients, all cancer
deaths; the logged HRs are on all cancer deaths). A marker is not E; two
mappings are declared:

- **B-T, tail mapping (R's surviving link, E38 B2; `link_lymphocytes_tail`
  status "survives").** E is lower by min(ΔE_L, 1) only in the
  lymphopenic, ΔE_L = (1.67 − 1)/0.536 = 1.250. A factor that changes the
  share of lymphopenia by Δp predicts HR = 1 + Γ·min(ΔE_L, 1)·Δp. **Bound
  (corrected by the audit):** Δp is the slope **at fixed covariates**,
  cov(L, z_res)/var(z_res), z_res the part of the factor not explained by
  the covariates; so |Δp| ≤ √(p_l(1 − p_l)) / SD(z_res), p_l the share of
  lymphopenia in the line. The draft's √(p₀(1 − p₀)) holds only without
  covariates (the self-test shows an adjusted slope above it). With the
  preflight's R² (SD(z_res) = √(1 − R²)), p_l = 2.73 % and Γ at its upper
  limit 0.857, the largest HR is 1.164 (PFOS), 1.155 (PFOA), 1.187
  (cadmium), 1.176 (lead), 1.159 (CRP), 2.00 (hepatitis C); every U is
  larger (1.189, 1.223, 1.335, 1.194, 1.287, 2.113). **So under R's own
  surviving link no factor of this test can refute R** unless the share of
  lymphopenia in a line exceeds about 3.3 % (lead, the tightest); the run
  prints the bound with each line's own p_l and SD(z_res). B-T is a
  read-out, said here before the run.
- **B-P, proportional mapping (an assumption, uncalibrated, the most
  severe one we can state).** E falls in proportion to the marker:
  ΔE = relative loss of the marker per unit of the factor (count:
  1 − exp(b) with b on the log count; fraction: −b/mean). Predicted
  **HR = 1 + Γ·max(ΔE, 0)**. It reaches U when the relative loss is
  **r\* = (U − 1)/Γ**: PFOS 0.236, PFOA 0.278, cadmium 0.418, lead 0.242,
  CRP 0.358, hepatitis C **1.387 (above 100 %: unreachable; B-P cannot
  refute R for hepatitis C either)**. In marker SD per SD of factor,
  r\* is 0.81 to 1.63 SD of the log count, and 0.49 to 1.09 SD of a
  methylation fraction (preflight, section A). E = 0 would mean no such
  cell at all; transplant recipients (Γ's calibration) are not known to
  have lost a quarter of their lymphocytes per SD of anything: the
  mapping is a modelling choice, stated so that the R line can fail.
  **What a B-P verdict means (audit).** The scale factor between "relative
  loss of the marker" and "loss of E" is set to 1 with no calibration; any
  other factor k would move every threshold to r\*/k. A B-P verdict is
  therefore a verdict on the **conjunction** "R and k = 1", never on R
  alone. A REFUTED would need a loss of 24 % to 42 % of the lymphocyte
  count per SD of a factor (0.8 to 1.6 SD of the log count), far beyond
  any effect expected for these exposures; it would refute R-with-this-
  mapping for that factor, and the mapping is the likelier culprit. A
  SURVIVES is almost guaranteed once maillon b is CONFIRMED at a plausible
  size (preflight: not SURVIVES in 0.00 of worlds at the small effect); it
  says only that, under k = 1, the measured count effect is too small to
  carry the logged association. Neither outcome is support for R.
  **Fractions (audit): B-P is a read-out on the four methylation
  fractions.** They are shares of all leukocytes; a factor that raises
  neutrophils (smoking, inflammation) lowers them without any loss of
  lymphocytes, and B-P would read that as a loss of E. B-P is confirmatory
  on the lymphocyte count only (five lines; hepatitis C cannot refute).

## 2. Harness (fixed)

**People.** NHANES 1999–2014, examined (`RIDSTATR = 2`), aged 20 or more,
never told they had a cancer (`MCQ220 = 2`), with age, sex, body-mass
index, serum cotinine (positive) and wave. Unweighted, as in the rest of
the programme. No mortality file is opened.

**Markers.**
- `lym`: natural log of the lymphocyte count (`LBDLYMNO`; `LAB25`,
  `L25_B`, `L25_C`, `CBC_D`–`CBC_H`), all waves.
- `low`: lymphopenia, count under 1.1 × 10⁹/L (on the 0.1 grid: 1.0 or
  less), Warny's threshold.
- `cd8`, `cd4`, `nk`, `bc`: the methylation estimates `CD8TPP`,
  `CD4TPP`, `Nkcell`, `Bcell` of `dnam/dnmepi.sas7bdat` (1999–2002, aged
  50+), as fractions of leukocytes, raw.

**Factors.** Natural log, then standardised over the line's people:
PFOS and PFOA (`LBXPFOS`, `LBXPFOA`; `PFC_D`–`PFC_G`, 2005–2012, E11's
files); cadmium and lead (`LBXBCD`, `LBXBPB`; `LAB06`, `L06_B`,
`L06BMT_C`, `PBCD_D`–`PBCD_H`); CRP (`LBXCRP`; `LAB11`, `L11_B`,
`L11_C`, `CRP_D`–`CRP_F`; none for 2011–2014). Hepatitis C: antibody
(`LBDHCV`) or RNA (`LBXHCR`) positive, E20's definition (`LAB02`,
`L02_B`, `L02_C`, `HEPC_D`–`HEPC_H`), entered as 1/0. A stored zero is
missing.

**Adjustment** (every line): age and age squared, sex, log serum
cotinine (standardised), body-mass index, wave indicators. Why: age and
sex shape leukocyte counts and every methylation fraction and go with
most factors (cadmium, lead, PFAS rise with age); **smoking** raises the
white-cell and lymphocyte counts (the known answer) and is the main
source of blood cadmium, so without cotinine the cadmium line would read
tobacco; **body-mass index** raises CRP and white cells and goes with
PFAS; **wave** absorbs laboratory and assay changes (CRP, PFAS, the
blood-count analyser). Not in the model, by choice: ethnicity, income,
alcohol, kidney function, medicines (section 5).

**Model.** Least squares with an HC1 standard error for `lym` and the
fractions; logistic regression (model-based SE) for `low`. b = the
coefficient of the factor: log units of the count, fraction units, or log
odds of lymphopenia, per SD of the log factor (or for a positive).
**Direction of weakening:** a lower count or fraction, **more**
lymphopenia. Test: one-sided, in that direction.

## 3. Predictions and verdict rules

α = 0.05 one-sided, **Holm across the confirmatory factors of each
marker** (six markers, six Holm families). A registered line whose gate
fails in the run keeps its place in its Holm family with p = 1 and reads
UNINFORMATIVE.

### Known answers (safeguards; any FAIL → "E43: UNINFORMATIVE", no verdict line)

- **KA1** — cotinine raises the white-cell count (log `LBXWBCSI`), blood-
  count sample, age, age², sex, body-mass index, wave. PASS if b > 0 with
  one-sided p < 0.001.
- **KA2** — cotinine raises the lymphocyte count (log). Same rule.
- **KA3** — the methylation lymphocyte share (CD8 T + CD4 T + NK + B)
  rises with the counted lymphocyte percentage (`LBXLYPCT`), methylation
  sample, standardised slope (a correlation). Same rule. This checks that
  the four fractions measure lymphocytes in these people.
- Each has its gate (power ≥ 0.80 at the literature size; section 4). A
  failed known-answer gate is a failed safeguard.

*Predicted: PASS, PASS, PASS* (KA2 is the weakest: Higuchi gives no size).

### Maillon b — 28 lines; 21 confirmatory (P0)

| Marker | Confirmatory factors (power ≥ 0.80) | Read-outs (gate not reachable, said in advance) |
|---|---|---|
| lymphocyte count (log) | PFOS, PFOA, cadmium, lead, CRP, hepatitis C | — |
| lymphopenia | cadmium, lead, CRP | PFOS, PFOA, hepatitis C |
| CD8 T, CD4 T, NK, B fractions (each) | cadmium, lead, CRP | hepatitis C (37 positive) |

For a confirmatory line: **CONFIRMED** (the factor goes with a weaker
marker) if it passes Holm; **REFUTED** (not shown) otherwise;
**UNINFORMATIVE** if its gate fails in the run. Read-outs print the same
numbers with the label READ-OUT. The opposite direction is printed as a
read-out p beside each line.

*Predictions (written before any look; confidence low):*
- count: PFOS, PFOA REFUTED (the PFAS immune effect in the literature is
  on antibody response, not on cell numbers); cadmium REFUTED (at fixed
  cotinine; smoking raises counts); lead REFUTED; **CRP even odds**
  (inflammation can lower lymphocytes, obesity raises all counts);
  **hepatitis C CONFIRMED, weakly** (chronic liver disease and spleen
  enlargement lower counts).
- lymphopenia: as the count.
- methylation fractions: **CRP CONFIRMED for CD8 T and CD4 T** — but
  read the limit "fractions are shares" (section 5): a factor that raises
  neutrophils lowers every lymphoid share without lowering any lymphocyte;
  cadmium and lead REFUTED.

### The R chain — B-P verdicts and B-T read-outs

For each line of the count and the four fractions:
- **B-P**, read only if the maillon-b line is CONFIRMED (otherwise "NOT
  READ (maillon b not CONFIRMED)"); **confirmatory on the count only**, a
  read-out on the fractions, printed "READ-OUT (the rule would give: …)"
  (audit). Predicted HR from 20,000 draws of the coefficient (normal, its
  SE) and of Γ (normal from its interval), seed 44. **REFUTED** (R with the
  proportional mapping is refuted for this factor) if the 2.5th percentile
  of the predicted HR is above U; **SURVIVES** if the 97.5th percentile is
  at or below U; **UNINFORMATIVE** otherwise, or if its gate fails. For
  hepatitis C the line prints "CANNOT REFUTE" (r\* > 1). For a read-out
  line, READ-OUT.
- **B-T**, every factor, a read-out: Δp from least squares of the
  lymphopenia indicator; predicted HR; the largest HR the mapping can
  predict (adjusted bound of section 1, with the line's p_l and SD(z_res));
  "cannot refute" (section 1).
- **Estimated counts (audit, read-out, no verdict):** for each fraction and
  factor, the fraction × the white-cell count of the same visit (an
  estimated number of CD8 T, CD4 T, NK or B cells per litre), same
  adjustment, coefficient, relative loss and one-sided p. A rise of
  neutrophils does not lower these; a fraction line CONFIRMED whose
  estimated-count line shows no loss is read as composition, not loss.

*Predicted:* every B-P line of the count that is read SURVIVES (effects of a few
percent per SD against thresholds of 24 to 42 %). A SURVIVES is **not**
support for R: it says that the factor's immune effect, if any, is too
small for R to explain the logged association through it — the reading
of `IMMUNITE-FACTEURS.md`, section 4, now with a measured link (b).
A REFUTED would mean: a factor lowers a marker by more than a quarter per
SD, and R with this mapping then predicts more cancer deaths than the logs
allow — R (or the mapping) is wrong for that factor.

## 4. Power (rule P0) and gates

**Preflight, quoted (`power_preflight.txt`).** Simulated markers on the
real people, factors and covariates; the marker in SD units with a
residual SD of 1 (conservative: covariates and real residual variance
lower it); lymphopenia from a latent count below the 2.73 % quantile.

**The effect planted.** No verified estimate of any of these factors on
a lymphocyte count or a methylation fraction was found in the session.
The PFAS figure of the review (−49 % of vaccine antibodies per doubling,
doi 10.1001/jama.2011.2034) is an antibody **response**, not a number of
cells, and is not transferred. The effect at which R would reach U
(section 1: 0.5 to 1.6 SD) is far too large to be the bar for link (b).
So the bar is the **smallest effect worth knowing, stated beforehand**:
**−0.10 marker SD per SD of the log factor** (a correlation of about 0.1)
and **−0.20 SD for a hepatitis C positive** (a standardised difference of
about 0.2). Half of it is printed as a read-out.

| Line | People | Power at −0.10 SD (−0.20 for a positive), Holm, 200 worlds | Read-out at half |
|---|---|---|---|
| count: PFOS, PFOA | 5,937 | 1.00, 1.00 | 0.85, 0.84 |
| count: cadmium, lead, CRP | 32,297; 32,297; 25,475 | 1.00 each | 1.00 each |
| count: hepatitis C | 30,012 (644 +) | 1.00 | 0.56 |
| lymphopenia: cadmium, lead, CRP | as the count | 1.00 each | 0.59, 0.76, 0.71 |
| lymphopenia: PFOS, PFOA, hepatitis C (read-outs) | | 0.48, 0.58, 0.51 | |
| CD8 T: cadmium, lead, CRP | 2,052–2,053 | 0.96, 0.98, 1.00 | 0.42, 0.44, 0.49 |
| CD4 T: cadmium, lead, CRP | | 0.95, 0.99, 0.99 | 0.39, 0.45, 0.51 |
| NK: cadmium, lead, CRP | | 0.94, 0.97, 0.99 | 0.36, 0.50, 0.51 |
| B: cadmium, lead, CRP | | 0.96, 0.96, 0.99 | 0.45, 0.40, 0.48 |
| fractions: hepatitis C (read-outs) | 2,052 (37 +) | 0.15–0.17 | |

Nothing planted, 1,000 worlds: share with any CONFIRMED line, per Holm
family, count 0.057, lymphopenia 0.051, CD8 0.050, CD4 0.046, NK 0.056,
B 0.058 (at the nominal 0.05; six families, so about 0.3 false CONFIRMED
lines expected over the test if nothing is there).

B-P on the real design (100 worlds per line): at the threshold loss r\*,
the share of worlds that do **not** print SURVIVES is 0.98 to 1.00 for
every one of the 17 B-P lines the preflight treated as confirmatory (five
on the count, twelve on the fractions; hepatitis C cannot refute); at
1.5 × r\*, REFUTED in 1.00 of worlds; at the small effect (0.10 SD),
SURVIVES in 0.93 to 1.00. So the B-P lines can fail and can pass in
simulation. **After the audit only the five count lines are confirmatory**
(section 1: the fractions are shares); their gates are unchanged (1.00).

Known answers at the literature sizes (200 worlds): KA1 1.00, KA2 1.00,
KA3 1.00.

The preflight's first pass used every line in its Holm family; lines
under 0.80 were then dropped (lymphopenia: PFOS 0.46, PFOA 0.60,
hepatitis C 0.45; fractions: hepatitis C 0.16 to 0.20) and the call was
repeated with the final families and the run's seed (the table).

**Gates in the run** (binding; computed before any real marker is read,
same functions, seed 43): each maillon-b line at the effect above, 200
worlds, Holm over its family (floor 0.80); each B-P line at r\* (the
share of worlds that do **not** print SURVIVES, floor 0.80; REFUTED at
1.5 × r\* printed; count lines only, after the audit); KA1 at +0.148 log units for cotinine ≥ 10 ng/mL
(Tollerud: ln(8.50/7.33)), KA2 at half of it (+0.074), KA3 at r = 0.30
(half of Koestler's 0.61), 200 worlds each, floor 0.80.

**Null loops (K4).** The block of factors of each person is exchanged
with that of another person of the same wave, sex and ten-year age band,
200 times; markers and covariates stay. For each marker with confirmatory
lines, the number of loops with at least one CONFIRMED line must be at
most 18 (99th percentile of a count at 5 %). Otherwise no verdict.

## 5. Limits stated beforehand

- **Cross-sectional, one blood sample.** An association of a factor and a
  marker on the same day; no direction. Inflammation and a low count can
  both come from an acute illness; a hidden disease can raise CRP and lower
  lymphocytes together.
- **Fractions are shares.** The methylation estimates are fractions of all
  leukocytes. A factor that raises neutrophils (smoking, inflammation)
  lowers every lymphoid share with no loss of lymphocytes. A CONFIRMED on a
  fraction is not a loss of cells; the count lines are the cell-number
  lines. The algorithm behind the NHANES fractions was not checked here.
  **Handled in part by the audit:** B-P is a read-out on the fractions,
  and every fraction line has a read-out on the estimated count (fraction
  × white-cell count). The maillon-b verdicts on the fractions stay
  verdicts on **shares**. Not done: an adjustment for the methylation
  neutrophil share (`NeuPP` is in the file), which would condition on a
  part of the same closed composition.
- **The logged associations come from other people and other models**
  (E9, E11, E20, E27: different samples, waves, adjustments, units of SD).
  The cadmium U is the "tobacco dose" term of S, read at fixed smoking, not
  a free cadmium HR; the hepatitis C interval is derived, not printed.
- **The mappings are assumptions.** B-T is R's surviving link and cannot
  refute; B-P is a declared, uncalibrated choice. A SURVIVES under B-P says
  nothing about other mappings; a REFUTED may refute the mapping rather
  than R.
- **Not adjusted:** ethnicity (lymphocyte and neutrophil counts differ by
  ancestry; hepatitis C, cadmium and lead too), income, alcohol, kidney
  function (PFAS, CRP), medicines (steroids lower lymphocytes),
  pregnancy. Residual confounding by tobacco is likely for cadmium.
- **Methylation sample:** aged 50+, 1999–2002, 2,053 people; PFAS were not
  measured with it in any file held; 37 hepatitis C positive.
- **Unweighted** NHANES; associations describe these participants.
- **Not untouched:** CRP, cadmium, lead, PFAS and hepatitis C were set
  against cancer death before (section 0); the marker side is new in this
  programme (E25, E37 and E42 read the count against death, never against
  these factors).
- Written by a language model; **no statement on prevention, diagnosis,
  screening, follow-up or treatment**.

## 6. Safeguards and order of the run

- `--selftest` on simulated people and made-up tables only; writes no log.
  It covers every printed comparison line with a positive and a negative
  control: the estimators (sandwich SE by hand, logistic recovery), Holm
  and every verdict rule on hand-made numbers, the borrowed numbers and the
  R arithmetic by hand, K5 on made-up result folders (found, missing,
  changed Γ), the loader on made-up survey tables (exclusions, hepatitis C
  definition, PFAS and CRP waves, stored zeros, lymphopenia coding, the
  methylation join, the blind mode), the gates (planted seen, nothing
  planted not seen, the opposite direction not seen, lymphopenia),
  family-wise error of the gate machinery, B-P gate at r\*, 1.5 r\*,
  0.2 r\*; whole runs on simulated worlds (a world with planted lowering
  effects: the right CONFIRMED, REFUTED, B-P REFUTED/SURVIVES/NOT
  READ/CANNOT REFUTE, every kind of printed line, the order of the run;
  worlds where KA1 or KA3 fails, K5 fails, K1 fails, K2 fails, the null
  loops exchange nothing (K4 fails), a gate fails → UNINFORMATIVE); strict
  arguments (exit 2, nothing written), the error path (log ends with "E43:
  UNINFORMATIVE (the run stopped on an error …)", no directory printed),
  the one-run guard (exit 3, log unchanged); a world where smoking does not
  raise lymphocytes (KA2 fails). Output: `selftest.txt`, **SELFTEST PASS
  (77 of 77 checks)**, 4.1 minutes of processor time (after the audit; the
  draft had 64 checks; section 9 lists those added).
- K5 was run alone on the real `results/` and `immunity.json` before
  registration (it reads logs only): every borrowed number found.
- **K1** sample sizes: the blood-count sample 34,718, the methylation sample
  2,053 and each of the 28 lines (section 0) within 1 %.
- **K2** coding: lymphopenia between 0.5 and 8 % of the blood-count sample;
  methylation fractions within [0, 1].
- **K5** every borrowed number of section 0 is found verbatim in its log
  (spaces normalised); Γ and Γ_nh equal `immunity.json`.
- Order: K1, K2, K5, gates (simulated markers), known answers KA1–KA3
  (the first real markers read), K4 null loops, maillon b, the R chain,
  the estimated-count read-outs (audit). The self-test checks this order
  from the run's own record and from the order of the printed lines.
- **K4 by chance (audit):** with the preflight's family-wise errors (0.046
  to 0.058 per marker), the chance that at least one marker exceeds 18 of
  200 loops with no effect anywhere is about 7.6 % (3.4 % at exactly
  0.05). Such a run ends "E43: UNINFORMATIVE", as registered.
- **One run:** the log is created at the start ("THE RUN HAS STARTED") and
  rewritten at the end; a second launch stops with exit code 3. Strict
  arguments: exactly `POOL DNAM` (an existing directory and file) or
  `--selftest`; anything else exits with code 2 and writes nothing. A run
  that stops on an error prints "E43: UNINFORMATIVE (the run stopped on an
  error …)" with no directory, and its earlier verdict lines are void.
- Command, from the repository root: `python3 -P
  sim/factors_immune_markers.py POOL DNAM`, in this installation
  `PYTHONPATH=/mnt/data/xdev-cache/pylib-net python3 -P
  sim/factors_immune_markers.py /mnt/data/xdev-cache/elenchus-geo/nhanes/pool
  /mnt/data/xdev-cache/elenchus-geo/nhanes/dnam/dnmepi.sas7bdat`. **About 7
  minutes of processor time on one core** (audit: the whole machinery of
  the run — gates, known answers, 200 null loops, 28 lines, R chain,
  read-outs — took 6.9 minutes on the blind design with simulated markers,
  plus about 10 seconds to read the survey files; the draft's "about 50
  minutes" was the preflight's time, which ran each gate several times).

## 7. Design changes made before registration, with reasons

1. **CMV dropped; nothing downloaded.** The CDC documentation of `SSCMV_A`
   says CMV IgG was tested in participants aged 6 to 49; the methylation
   file holds people aged 50 or more: **no overlap**, so the known answer
   "CMV lowers naive/CD8 fractions" cannot be read. No log of this
   programme prints a CMV association with cancer death, so no R line can
   be written. And CMV *expands* memory CD8 cells (review, block B): the
   total lymphocyte count is not a marker it is expected to lower.
2. **Depression dropped; nothing downloaded.** PHQ-9 (`DPQ_D`–`DPQ_H`)
   covers 2005–2014: no overlap with the methylation sample; and
   `IMMUNITE-FACTEURS.md`, section 3, says depression was **never** set
   against cancer death here, so the R chain has no logged upper limit.
   Under the brief's condition ("if the preflight shows it can matter") it
   cannot matter for E43's question. A link-(b)-only test of depression
   against the count is possible (about 25,000 adults) and is proposed as a
   separate test; it would need the five DPQ files.
3. **PFAS against the count only** (2005–2012, E11's files): no PFAS file
   for 1999–2002 is held (and none may be downloaded for this test).
4. **Lymphopenia: three confirmatory lines (cadmium, lead, CRP)**; PFOS,
   PFOA (5,937 people) and hepatitis C have power 0.45 to 0.60 and are
   read-outs.
5. **Hepatitis C against the methylation fractions: read-outs** (37
   positive; power 0.16 to 0.20).
6. **The R chain under R's surviving link (B-T) cannot refute any factor**
   (section 1, a bound, not a simulation): read-outs, said here. To give
   the R chain a form that can fail, **B-P (proportional mapping) was
   added as a declared assumption**; it cannot refute R for hepatitis C
   either.
7. **The cadmium U is E27's F10** (the only per-SD cancer-death coefficient
   of blood cadmium printed in the logs); **the hepatitis C U is derived**
   from E20's likelihood ratio.
8. **The bar of link (b) is a smallest effect worth knowing** (−0.10 SD;
   −0.20 SD for a positive), not an external estimate (section 4).
9. **Holm per marker**, as asked ("across factors"); six families. If
   nothing is there, about 0.3 families (six at about 0.05 each) are
   expected to show a CONFIRMED line by chance (section 4, family-wise
   errors; corrected by the audit from "about one").
10. **A coding error found in the preflight (reported in
   `power_preflight.txt`, added here by the audit).** The first step-2 run
   tested the lymphopenia lines in the wrong direction (a lower latent
   count gives more lymphopenia, a positive coefficient); it was stopped
   before printing anything, the direction was fixed (`WEAK` per marker)
   and step 2 was rerun once. Simulated markers only; no real marker was
   involved. The preflight's lymphopenia lines used 100 worlds (step 2
   caps them), not the 200 of the table header.

## 8. Downloads

None. The new folder `/mnt/data/xdev-cache/elenchus-geo/nhanes_e43/` was
not created, because no file was needed (section 7, points 1 and 2).

## 9. Changes made by the audit (2026-11-23, before the run)

An independent audit (a language model, not a human) read the draft, the
script, the preflight and the logs that supply U, with no immune marker set
against any factor (it read logs, factor distributions, blind design files
and marker marginals only; its timing run used the blind design with
simulated markers). Originals are kept beside this file as
`*_before_audit.*`.

**Checked and found right.** Every U is found verbatim in its log and is
the upper limit of a two-sided 95 % interval (E11 lines 12–14, E9 "CRP
(log)", E27 F10, E20 Part B); K5 passes on the real `results/` and
`immunity.json`; Γ, Γ_nh and ΔE_L match E38 and `immunity.json`. E20's
"likelihood ratio" is 2(ℓ₁ − ℓ₀) (`sim/cell_leads_model.py`), so
se = |a|/√LR is the test-based standard error; the derived interval
[1.043, 2.113] is right. One-sided directions (lower count or fraction,
more lymphopenia), Holm per marker over the registered confirmatory
lines, gate floors, sample filters (20+, examined, `MCQ220 = 2`), the
lymphopenia coding (≤ 1.0 on the 0.1 grid), the hepatitis C definition
(2003–2004 has no RNA column, 2013–2014 no antibody column: as in E20) and
the order of the run match the text. The preflight is P0-compliant: the
saved blind design holds only "known" flags for every marker (checked), and
only marker marginals and factor-on-covariate R² were computed. The four
literature citations (Tollerud 1989, PMID 2786361; Higuchi 2016, PMID
27583199; Koestler 2013, PMID 23903776; Warny 2020, PMID 31932337) and the
two review DOIs (Grandjean 2012, JAMA, PMID 22274686, children of the
Faroe Islands; the CMV paper, Clin Exp Immunol 2009, PMID 19220832) were
re-read in PubMed by the audit; the quoted numbers match the abstracts.

**Changed.**
1. **B-T bound corrected** (section 1). The draft bounded the slope by
   √(p₀(1 − p₀)), true only without covariates; the slope at fixed
   covariates is bounded by √(p_l(1 − p_l))/SD(z_res). The conclusion
   "B-T cannot refute" still holds at the preflight's numbers but is now
   conditional (lymphopenia under about 3.3 % in the lead line); the run
   prints the bound per line, with Γ at its upper limit.
2. **B-P is confirmatory on the count only**; on the four methylation
   fractions it is a read-out (they are shares of leukocytes; section 1).
   B-P gates are computed for the count only.
3. **Read-out added: estimated cell counts** (fraction × white-cell count)
   for the 16 fraction lines, after the R chain, no verdict.
4. **Wording**: a B-P verdict is on "R and k = 1" jointly; REFUTED needs an
   implausibly large loss, SURVIVES is near-certain; neither supports R
   (section 1). The printed B-P line says "R AND the proportional mapping,
   jointly". "NOT READ (maillon b not shown)" became "NOT READ (maillon b
   not CONFIRMED)".
5. **Declared**: the cadmium U is per SD of log(1 + Cd/Cd₀) at fixed
   smoking status and years, not per SD of log Cd (section 0); the
   hepatitis C derivation is test-based and E20 judged that lead "does not
   pass"; the chance that K4 fails with nothing there (about 7.6 %); the
   preflight's lymphopenia direction error and its 100-world cap (section
   7, point 10); the expected number of chance CONFIRMED families (0.3,
   not one).
6. **Run time** corrected from about 50 to about 7 minutes of processor
   time (measured on the blind design with simulated markers).
7. **Self-test**: from 64 to 77 checks. Added: Holm family excludes
   read-outs; gate floor at exactly 0.80; known-answer bar at p 0.00089
   and 0.00135; the printed B-P label (gate binds, read-outs, NOT READ and
   CANNOT kept); the adjusted B-T bound reached in the most adverse case
   and the draft's bound exceeded; B-T cannot refute at the preflight's
   R²; the design matrix column by column; hepatitis C enters as 1/0;
   cotinine adjustment separates tobacco from cadmium; K1 tolerance at
   1.5 % and 0.5 %; B-P fraction lines are read-outs and B-P gates are on
   the count only; the estimated-count read-out sees a planted loss;
   the order of the run from its record (gates first) and from the
   printed lines. Changed: the B-T hand check, the CD8 B-P check.
8. **Mutation testing**: 31 planted faults (direction of the one-sided
   tests, Holm family and Holm itself, U and Γ entries, the hepatitis C
   derivation, lymphopenia threshold, cotinine and wave adjustment, gate
   floors (maillon b, known answers, B-P), K1 tolerance, null loops not
   wired or not exchanging, known-answer bar and direction, KA2 marker,
   sample filters (cancer history, age), hepatitis C definition, stored
   zeros, B-T bound, B-P rule and fraction status, relative-loss formula,
   markers read before the gates, one-run guard, strict arguments, paths
   in the error message). Every one makes the self-test FAIL
   (`work/mut2/summary.txt`). One mutant (the B-P gate ignored) survived
   the first round; the B-P label was moved into a tested function and
   the mutant is now caught.

**Not changed (judgement left to the programme).** The B-P mapping itself
(k = 1) and its place as a confirmatory line on the count; the bar of
link (b) (−0.10 SD); the K4 limit of 18; the absence of adjustment for
ethnicity, kidney function and medicines (declared in section 5).
