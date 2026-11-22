# Pre-registration — E38, immunodeficiency as a known answer for R-pop

**Registered 2026-11-22, before any comparison between the two
immunodeficient populations, and before any prediction of Part B, was
computed on the transcribed tables.** Loop iteration 64. Written by a
language model; not reviewed by a human. Script:
`sim/immune_known_answer.py`; log: `results/immune_known_answer_log.txt`;
input: a transcription of published tables
(`immunodeficiency_sir_transcription.psv`, sha256
`d99cb73948693c71b4e699ebee8822e6da8d7457d0eed6c8318c7e0fc95265a0`).
Origin: row E38 of `docs/MODELE-RESEAU.md`, section 7, and the owner's
request that the test report a GENERIC and a SPECIFIC reading.

This test uses **no new data** and **fits nothing to the deaths of this
programme**. It asks whether the first stage of the network model R
(R-pop) is consistent with two published "known answers" (cancer in
transplant recipients and in people with HIV) and with the null results
of E25 and E37. It can refute R-pop as written. It says nothing about a
person, a diagnosis, a screening or a treatment.

## 0. What has been seen (this test is not blind)

- **The programme's results are known.** E25 (H2, lymphocyte count on
  conversion, cell model: a = −0.026 per SD, likelihood ratio 0.31,
  no interval printed) and E37 (lymphocytes alone in S, development
  1999–2004: a = −0.018 [−0.101, +0.065] per SD, likelihood ratio 0.18;
  power 0.86 at 0.20 per SD and 0.32 at 0.13) were read in
  `results/coupling_loop_log.txt` and `results/biomarker_panel_log.txt`
  before this design was written. Part B is built to be compared with
  numbers already known.
- **Every number of the published tables was seen**, because the
  preparer typed them (section 2). To write honest predictions the
  preparer looked at the two columns side by side and made rough mental
  estimates: a rank correlation of the virus-unrelated sites of about
  +0.3, and a death-weighted transplant excess for the cancers other
  than haematological of about 0.5. **No line of Part A or Part B was
  computed with code on the real tables.**
- **Run on the real transcription before registration:** only
  `--check-table` (safeguards K0 to K3: checksum, arithmetic of the
  transcription, the registered rows exist, the four numbers quoted in
  `docs/MODELE-RESEAU.md` are found). It compares neither population with
  the other. Output, 22 November 2026:
  - K0 PASS; K1 PASS (68 ratios observed/expected, 262 interval ends
    against the exact Poisson interval, 15 sums and totals; 0 failures);
    K2 PASS (26, 10, 2 and 23 sites resolve); K3 PASS (2.10, 7.54, 1.97,
    1.69; Kaposi sarcoma 61.46 and 498).
- `docs/MODELE-RESEAU.md` (section 5) already printed
  s ≈ 0.52 (all cancers), 0.87 (NHL) and 0.49 (lung) from the transplant
  SIRs. These are the published SIRs, not results of this test.

## 1. What R-pop implies (derivations; checked in the self-test)

R-pop: h_k(a) = h_k^M(a)·(1 − s_k·E(a)), E = 1 in an immunocompetent
reference person, E ∈ [0, 1], s_k ∈ [0, 1). An immunodeficient
population P with E = E_P has SIR_P,k = (1 − s_k E_P)/(1 − s_k).

1. **Site by site (SPECIFIC).** SIR_P,k − 1 = s_k(1 − E_P)/(1 − s_k).
   For two populations P (transplant) and Q (HIV):
   SIR_Q,k − 1 = λ·(SIR_P,k − 1), with **one λ = (1 − E_Q)/(1 − E_P)
   for every site**. E_P never needs to be known: "derive s_k with
   E_d ≈ 0, or with one E_transplant" gives the same test. R-pop also
   implies **no SIR below 1** in either population.
2. **With one generic, non-immune factor c_Q** for the HIV population
   (selection, screening, competing deaths, out-migration, tobacco
   prevalence spread evenly over sites): SIR_Q,k = c_Q(1 + λ(SIR_P,k − 1))
   = α + β·SIR_P,k, with β = c_Q λ ≥ 0. This is the weakest form of
   R-pop that can be tested on two tables.
3. **All cancer deaths (Part B).** With w_k the share of cancer deaths
   from site k at E = 1, the all-cancer hazard is proportional to
   1 + Γ(1 − E), with **Γ = Σ_k w_k s_k/(1 − s_k) = Σ_k w_k (SIR_k − 1)**
   when E_d = 0. So:
   - a group with a deficit ΔE has all-cancer hazard ratio 1 + ΔE·Γ
     exactly; the largest immune hazard ratio any group can have is 1 + Γ;
   - the slope of the log hazard on E at E = 1 is −Γ.
   With E_d > 0, Γ is divided by (1 − E_d): **E_d = 0 gives the smallest
   Γ**, the choice most favourable to R-pop's survival in Part B.
4. **GENERIC.** The all-cancer SIR is itself a weighted mean of site
   SIRs (weights: expected cases). Γ_generic = SIR_all − 1 uses incidence
   weights; Γ_specific uses death weights and site SIRs. The owner asked
   for both; both are printed, each with its own verdict lines in Part B.

## 2. The transcribed tables (tier L; transcription, flagged)

All numbers were retrieved on 22 November 2026 through the PubMed tools
and typed into the `.psv` file; none is from memory. Every row was then
matched mechanically against the retrieved text (170 of 172 rows found
by a script; the two "All sites" death-rate rows checked by eye in
Table 2). **This is an unofficial transcription**, as the table of
Tomasetti and Vogelstein was in E24 (`repro/SOURCES.md`): it must be
checked against the articles before reuse, and it is not redistributed
until its terms are settled (section 6).

| Source | Access | What is taken |
|---|---|---|
| Engels et al., JAMA 2011;306:1891, PMID 22045767, doi 10.1001/jama.2011.1592 | PMC full text PMC3310893 (author manuscript) | Table 2: observed, expected, SIR, 95 % CI of 49 cancer rows, the two NHL sub-rows and the total (10,656 cases, 5,080.6 expected, SIR 2.10 [2.06–2.14]; 175,732 transplants); Table 3: NHL, lung, liver and kidney cancer by transplanted organ |
| Hernández-Ramírez et al., Lancet HIV 2017;4:e495, PMID 28803888, doi 10.1016/S2352-3018(17)30125-X | PMC full text PMC5669995 (author manuscript) | Table 2: observed and SIR (95 % CI) of every row (all cancers 21,294, SIR 1.69 [1.67–1.72]; 448,258 people). Expected counts are not printed: the script uses observed/SIR (error up to 1.2 %, for the SIR 0.43 of uterus; under 0.5 % for every SIR of 1 or more) |
| Ward et al., J Natl Cancer Inst 2019;111:1279, PMID 31145458, doi 10.1093/jnci/djz106 (Annual Report to the Nation) | PMC full text PMC6910179 | Table 2: age-standardised cancer death rates per 100,000, 2012–2016, all races, by sex (19 male and 20 female sites; all sites 193.1 and 137.7) |
| Warny et al., CMAJ 2020;192:E25, PMID 31932337, doi 10.1503/cmaj.191024 | PubMed abstract (PMC served no full text) | lymphopenia (< 1.1 × 10⁹/L, below the 2.5th percentile) against the 2.5th–97.5th percentile: HR 1.67 (1.42–1.97) for death from non-haematological cancer; 108,135 people, median age 68 |
| Grulich et al., Lancet 2007;370:59, PMID 17617273, doi 10.1016/S0140-6736(07)61050-2 | PubMed abstract only (no PMC copy) | six pooled SIRs and the sentence "most common epithelial cancers did not occur at increased rates"; **not used in any verdict** (no site table accessible) |

Because the Grulich table could not be read, the sites are restricted to
the two population-based US tables, which share a registry method.

**Rule R1 (registered).** For lung, kidney and liver cancer the
transplant SIR is that of recipients of **another** organ (Table 3:
lung = kidney + liver + heart recipients, O 1,181, E 644.2; kidney =
liver + heart + lung recipients; liver = kidney + heart + lung
recipients). Reason: the authors attribute much of the excess in
recipients of the same organ to the underlying disease or the explanted
organ (liver: "probably an artifact"; 95.4 % of liver cancers in liver
recipients in the first six months). All-recipient rows are printed as a
read-out. Renal pelvis cannot be split by organ: it is left out of the
kidney site of Part A and added, all recipients, to the kidney death site
of Part B.

**Sites of Part A** (fixed here; the brief's virus list, narrowed to the
sites both papers call virus-related):
- **26 virus-unrelated sites:** lung (R1), prostate, colon and rectum
  (HIV: colon + rectum), breast (HIV: female breast; Engels does not
  state the sex), kidney (R1; HIV: kidney/renal pelvis), melanoma,
  thyroid, bladder, pancreas, oral cavity not HPV (Engels "other oral
  cavity and pharynx"), lip, myeloma (Engels "plasma cell neoplasms"),
  larynx, esophagus, uterus, soft tissue, salivary gland, ovary, small
  intestine, brain, testis, intrahepatic bile duct, gallbladder, bones and
  joints, mesothelioma, myeloid leukaemias (Engels AML + CML + acute
  monocytic; HIV "myeloid and monocytic leukemias").
- **10 virus-driven sites:** NHL (HIV: AIDS-defining + other NHL),
  Kaposi sarcoma, Hodgkin lymphoma, liver (R1), anus, cervix, vulva,
  vagina, penis, oropharynx/HPV-related oral cavity.
- **Ambiguous, printed only:** stomach (bacterial; infection-related for
  Engels only) and nasopharynx (EBV for Engels, virus-unrelated for
  Hernández-Ramírez).
- Left out (no matching row in the other table): CLL, ALL, other acute
  leukaemia, eye/conjunctiva, non-epithelial skin, appendageal and skin
  sarcomas, scrotum, nasal cavity, sinuses, thymus, myeloproliferative
  rows, Merkel cell, other biliary/extrahepatic bile duct,
  miscellaneous, poorly specified.

**Death sites of Part B:** the 23 rows of Ward Table 2 mapped to the
two SIR tables (male + female rates; a sex-specific or unlisted row
counts once). Leukaemia uses all six transplant leukaemia rows and, for
HIV, only the myeloid row (the only one printed). Oral cavity and pharynx
= oropharynx + other oral + salivary + nasopharynx (lip left out: lip
cancers rarely kill, so their incidence SIR of 16.8 would inflate a
death weight). Liver = liver (R1) + intrahepatic bile duct. Non-melanoma
skin (1.7 per 100,000, men) and the cancers not listed are **not
mapped**; the weights are renormalised over the mapped sites (read-outs:
unmapped deaths with no excess, or with the all-cancer excess).
Haematological: leukaemia, NHL, myeloma.

## 3. Predictions and verdict rules

Bars are fixed here. α = 0.05 throughout.

### Part A — SPECIFIC (site by site; no programme data)

Model: transplant counts O_T,k ~ Poisson(E_T,k θ_k); HIV counts
O_H,k ~ Poisson(E_H,k (α + βθ_k)); θ_k profiled exactly (a root of a
quadratic); deviances against the saturated model (each site its own two
SIRs).

- **A1 — strict R-pop** (α = 1 − λ, β = λ ≥ 0; no other factor) on the 26
  virus-unrelated sites. CONFIRMED if the deviance on 25 degrees of
  freedom has p > 0.05; REFUTED otherwise. *Predicted: REFUTED,
  confidently.* Reason: R-pop forbids SIR < 1, and the HIV table has
  SIRs well under 1 at sites where the transplant SIR is above 1 (thyroid,
  kidney, melanoma, colon), with thousands of cases.
- **A2 — R-pop with one generic factor:** the transplant table predicts
  the HIV table at all. CONFIRMED if (i) the Spearman correlation of the
  26 site SIRs has a one-sided permutation p < 0.05 (10,000
  permutations), **and** (ii) β > 0, **and** (iii) the quasi-likelihood
  F test of β (deviance with no structure minus deviance of the generic
  model, divided by the dispersion D_generic/24, floored at 1; F on 1 and
  24 degrees of freedom) has p < 0.05. REFUTED otherwise. UNINFORMATIVE if
  gate G1 fails. *Predicted: REFUTED, weakly (about even odds).* Reason:
  the lowest transplant SIRs (brain, breast, uterus, prostate, ovary) go
  with the lowest HIV SIRs, but transplant-specific excesses (kidney,
  thyroid, salivary, small intestine, melanoma: underlying disease,
  surveillance, drugs) and HIV-specific ones (larynx, lung, oral cavity:
  tobacco) break the ranks; the guessed correlation (about +0.3) sits near
  the one-sided bar for 26 sites.
- **V — virus-driven sites follow another λ.** R predicts this because E
  acts on those sites through the control of a virus, and HIV removes a
  specific part of that control. λ̂ (strict model) on the 10 virus-driven
  sites minus λ̂ on the 26 virus-unrelated sites; sites resampled within
  each group 2,000 times. CONFIRMED if the 2.5th percentile of the
  difference is above 0; REFUTED otherwise. *Predicted: CONFIRMED*
  (Kaposi sarcoma, anus, Hodgkin lymphoma, cervix have a larger excess in
  HIV than after transplant; the virus-unrelated sites a smaller one).
- **Read-outs, GENERIC against SPECIFIC:** λ_generic =
  (1.69 − 1)/(2.10 − 1) from the all-cancer rows; λ from the summed
  virus-unrelated and virus-driven sites; λ̂ fitted site by site in each
  group; the deviance cost of using λ_generic on the virus-unrelated
  sites. With all-recipient rows (no R1): A1 and A2 repeated. The two
  ambiguous sites.

### Part B — all cancer deaths, against E25 and E37

From the death weights w_k and the transplant SIRs (E_d = 0, SIR < 1
counted as no excess):
- Γ_all (all cancer deaths) and Γ_nh (deaths other than haematological,
  the outcome of Warny), SPECIFIC; Γ = 1.10 (all-cancer SIR − 1), GENERIC.
- **ΔE_L = (HR_Warny − 1)/Γ_nh**: the deficit of E the lymphopenic group
  must have for Warny's HR to be immune.
- Two **links** between the standardised log lymphocyte count (the scale
  of E37) and E, both stated before the computation:
  - **L1, linear:** E rises linearly with z; the lymphopenic group lies
    2.338 SD below the reference group (normal z, below the 2.5th
    percentile). Predicted a = −(min(ΔE_L, 1)/2.338)·Γ_all per SD
    (linearised at E = 1, the steepest point).
  - **L2, tail:** E is lower only below the 2.5th percentile, by ΔE_L.
    Predicted a = the least-squares slope a straight line on z would
    find = −φ(1.96)·ln(1 + min(ΔE_L, 1)·Γ_all) = −0.0584·ln(…).
- Uncertainty: 20,000 Monte Carlo draws of every observed count
  (Jeffreys gamma) and of Warny's log HR (normal from its interval); seed 38.

Verdict lines:

- **W — Warny's lymphopenia fits under R-pop's immune ceiling** (SPECIFIC).
  CONFIRMED if the 95 % interval of ΔE_L lies below 1; REFUTED if it lies
  above 1; UNINFORMATIVE otherwise. GENERIC printed as a read-out.
  *Predicted: UNINFORMATIVE, leaning REFUTED* (Γ_nh about 0.5 against the
  0.67 that HR 1.67 needs).
- **B1-S, B2-S, B1-G, B2-G** — R-pop (SPECIFIC or GENERIC Γ; link L1 or
  L2) against E37. REFUTED if the 95 % interval of the predicted a lies
  entirely below −0.101 (the lower end of E37's interval); SURVIVES if it
  lies entirely inside [−0.101, +0.065]; UNINFORMATIVE otherwise.
  *Predicted: B1-S REFUTED, B2-S SURVIVES, B1-G REFUTED, B2-G SURVIVES.*
  (Rough expectations: L1 near −0.3 per SD, L2 near −0.03.)
- Read-out: E25 H2 with an interval derived here from its printed
  likelihood ratio (se = |a|/√LR; not printed by E25); HIV Γ (specific and
  generic); Γ with E_T = 0.5.

At most eight verdict lines (A1, A2, V, W, B1-S, B2-S, B1-G, B2-G). If a
safeguard K0–K5 fails the script prints "E38: UNINFORMATIVE" and no
verdict line. One run.

### What the verdicts may be read as (written before the run)

- **A1 REFUTED** means R-pop with one E per population and nothing else
  does not reproduce the site SIRs. It is the expected answer: other
  factors (tobacco, screening, the disease that led to transplant,
  drugs) act site by site.
- **A2** is the real known-answer test of R-pop's structure. REFUTED
  means the transplant table carries no usable information on the HIV
  table across virus-unrelated sites: "one sensitivity s_k per site,
  shared by all forms of immunodeficiency" is then not supported, and
  R-pop's s_k cannot be taken from a single published table.
- **V CONFIRMED** says the virus-driven sites behave differently, as R
  states; it does not show why.
- **Part B with L1 versus L2.** Under the generic route, when ΔE_L < 1,
  Γ cancels from L1 and the prediction is Warny's tail effect stretched
  along a straight line: **B1-G tests the link, not R-pop.** R-pop
  enters through the ceiling ΔE ≤ 1 (B1-S, W) and through L2.
  - If B1 is REFUTED and B2 SURVIVES, R-pop calibrated on Warny is
    compatible with the nulls of E25 and E37 **only if** the immune
    variation that a lymphocyte count carries is confined to a lymphopenic
    tail, or the count is a poor proxy for E.
  - A SURVIVES under L2 is **not** a confirmation: the predicted effect
    (about 0.03) is far below what E37 could see (power 0.32 at 0.13).
    E25 and E37 then simply cannot test R-pop.

## 4. Gate and null loops

- **G1 (for A2, binding).** On the real expected counts and the printed
  transplant SIRs (rule R1), 200 worlds: HIV SIR = 1 + λ_generic·(SIR − 1)
  times a log-normal site factor of SD 0.30 (an assumption: non-immune
  site factors). A2 must hold in at least 80 %. If not, A2 reads
  UNINFORMATIVE; the other lines are read.
- **K4 (null loops).** The 26 HIV rows exchanged at random between the
  virus-unrelated sites, 200 times: A2 holds in at most 18 (the 99th
  percentile of a count at a rate of 5 %). If K4 fails, no verdict.
- The gate and the loops come before any line of Part A on the real
  pairing. They use the real HIV counts only after shuffling.

**Read in the self-test of 2026-11-22 (simulated tables of the schema of
the transcription; worlds of 20 to 40 tables):** strict R-pop with no
site noise: A1 holds 0.95, A2 1.00; R-pop with c = 0.7 and site noise
0.30: A1 0.00, A2 1.00; HIV SIR independent of the transplant SIR: A2
0.07 (40 worlds); inverse relation: A2 0.00; virus-driven λ 2.0 against
0.4: V 1.00; the same λ in both groups: V 0.00. The power on the real
design is computed in the run; these figures are for information.

## 5. Limits stated beforehand

- **Incidence, not death.** Every SIR is an incidence ratio; Part B uses
  it on death weights, which assumes immune control changes how often a
  cancer appears, not how often it kills.
- **Transplant recipients are not "E = 0".** Immunosuppressive drugs
  (some carcinogenic: azathioprine and skin and lip cancer, from memory,
  unverified), the disease that led to transplant, closer surveillance
  and screening before transplant act site by site. HIV adds tobacco,
  alcohol, hepatitis and HPV prevalence. These are why A1 is expected to
  fail; A2 allows only one generic factor.
- **SIRs below 1** (breast, prostate in both; many sites in HIV) cannot be
  produced by R-pop; in Part B they count as no excess. This lowers Γ and
  favours SURVIVES.
- **E_d = 0** gives the smallest Γ (section 1); E_T = 0.5 doubles it
  (read-out).
- **Two tables, two definitions.** Site definitions differ in places
  (breast sex, oral cavity groupings, leukaemia subtypes, kidney with or
  without renal pelvis); the matches are this model's, written above.
  HIV expected counts are derived from rounded SIRs.
- **Warny is Danish**, adjusted, median age 68, non-haematological
  cancer deaths; E37 is American, unweighted, all cancer deaths, one
  blood count. The transfer is an assumption. The tail mean 2.338 SD
  assumes a normal log count.
- **Death weights** are 2012–2016 US age-standardised rates (2000
  standard), not the NHANES deaths, whose sites are not in the public
  file. For the unmapped deaths (non-melanoma skin and the cancers that
  Table 2 does not list) the renormalisation is a choice, bounded by two
  read-outs.
- **Not independent of the result.** Section 0. The predictions are
  informed by having seen every number.
- Written by a language model; **no statement on prevention, diagnosis,
  screening, follow-up or treatment**.

## 6. Safeguards

- `--selftest` on simulated tables only; writes no log. It shows: the
  profiled θ is the maximiser; λ, c recovered exactly on exact data;
  strict R-pop holding is confirmed by A1, and a generic factor with
  site noise is not; A2 holds where R-pop with c holds and rarely where
  the HIV SIR is independent of the transplant SIR (0.07), never where the
  relation is inverse; V holds when virus-driven λ is larger and not when
  it is the same; the identities of section 1 (hazard ratio 1 + ΔE·Γ;
  slope −Γ); the two links by hand and on two million simulated z; every
  verdict rule on hand-made numbers; a mistyped count or SIR caught by K1;
  every stop path (K0, K1, K2, K3, K5, K4, the gate, an error in the
  middle); the one-run guard; `--check-table` writes nothing. Every line
  printed in the real run comes from a function exercised in the
  self-test, on a made-up table of the same schema; the order of the
  lines is checked. Output: `selftest.txt`.
- **K0** sha256 of the transcription equals the registered value.
- **K1** arithmetic of the transcription: observed/expected = SIR within
  the rounding of the print (Engels); every interval end within 1.2 % plus
  rounding of the exact Poisson interval (both tables); Engels rows sum to
  10,656 cases and 5,080.6 expected; HIV groups (AIDS-defining,
  virus-related, virus-unrelated, all cancers) add up; organ rows of
  Table 3 do not exceed their row; listed death rates do not exceed "all
  sites".
- **K2** every registered row exists; 26 and 10 sites.
- **K3** the numbers quoted in `docs/MODELE-RESEAU.md` before this test
  (2.10, 7.54, 1.97, 1.69) are found; Kaposi sarcoma above 10 in both.
- **K5** the E37 and E25 numbers used here are printed, verbatim, in
  their logs.
- Order of the run: K0, K1, K2, K3, K5, G1, K4, then A1, A2, V, the
  read-outs of Part A, then Part B (W, E25 read-out, B1-S, B2-S, B1-G,
  B2-G).
- One run: the log is created at the start ("THE RUN HAS STARTED") and
  rewritten at the end; a launch that finds it stops with exit code 3.
  A run stopped by an error keeps its lines and gives no verdict.
- About 10 minutes on one core. Tier C for the computation; the tables
  tier L; the transcription flagged. **The transcription is not to be
  committed or redistributed until its terms are read** (two author
  manuscripts in PMC, one PMC article, two abstracts); a row for
  `repro/SOURCES.md` is to be added with the status "not established".

## 7. Choices the brief left open, made here

1. **Part A uses only the two US registry tables**; Grulich 2007 could
   not be read beyond its abstract.
2. **Rule R1** (recipients of another organ for lung, kidney, liver).
3. **The virus-driven group** is the intersection of the two papers'
   lists; stomach and nasopharynx are printed apart.
4. **A strict and a generic form** of R-pop (A1, A2), because the strict
   form is expected to fail for reasons outside the model.
5. **The fit criterion**: joint Poisson likelihood with θ profiled;
   deviance against the saturated model (A1) and a quasi-likelihood F
   against a model with no site structure (A2), together with a rank
   correlation that a single site cannot drive.
6. **Death weights** from the 2019 Annual Report (the CDC files could not
   be downloaded: HTTP 403); the NHANES death file has no site.
7. **Two links** (linear, tail) instead of one, each with its verdict:
   the brief asked for "explicit stated assumptions"; the shape is the
   unknown that decides the answer.
8. **E37 is the reference** for Part B (it prints an interval); E25 is a
   read-out (its interval is derived).
9. **SIR < 1 counts as no excess** in Part B.
10. **GENERIC and SPECIFIC both carry verdict lines in Part B**; in Part
    A the generic λ is a read-out beside the fitted ones.

## 8. Changes made by the audit

An independent audit (a language model with no part in the design) was done on 22 November 2026, before
the one run. It ran only `--check-table` and `--selftest` on the real transcription, plus the
self-test and the real-run path on made-up tables. **No rule, bar, seed, site list, loop size or
registered checksum was changed.** The originals are kept as `*_before_audit.*`.

**Transcription (section 2).** The four sources were retrieved again through the PubMed tools on
22 November 2026 (Engels PMC3310893 Tables 2 and 3; Hernández-Ramírez PMC5669995 Table 2; Ward
PMC6910179 Table 2; Warny PMID 31932337 abstract, and PMC6957322, which again served no full text;
Grulich PMID 17617273 abstract). Every one of the 182 rows was compared, number by number, with
the retrieved text: **0 mismatches**, and no row of the three tables was left out of the file. The
extreme values used in verdicts (Kaposi sarcoma 61.46 and 498, liver cancer in liver recipients
43.83, lip 16.78, anus 19.1, NHL in lung recipients 18.73, HIV prostate 0.48, uterus 0.43, thyroid
0.50) were also checked by eye. The notes on the rows match what the authors wrote.

**Text corrected (no effect on any number):**
- the 2019 Annual Report to the Nation has **Ward EM** as first author; "Islami" is not in its
  author list. "Islami/Ward" became "Ward" in section 2 and in the lines the script prints. The
  comment line of the `.psv` still says "Islami/Ward"; it was left unchanged so that the registered
  checksum stays valid;
- Engels Table 2 has 49 cancer rows, two NHL sub-rows and the total, not "50 cancer rows";
- HIV expected counts taken as observed/SIR: the rounding error goes up to 1.2 % (uterus, SIR
  0.43), not 0.5 %; it stays under 0.5 % for every SIR of 1 or more. The `.psv` comment has the same
  slip (left unchanged, for the checksum).

**Algebra (section 1).** Checked by hand. SIR_k = (1 − s_k E_d)/(1 − s_k) gives
SIR_k − 1 = s_k(1 − E_d)/(1 − s_k), so the ratio of excess SIRs between two populations is
(1 − E_Q)/(1 − E_P), the same for every site. The all-cancer hazard is 1 + Γ(1 − E), with
Γ = Σ w_k(SIR_k − 1)/(1 − E_d). The slope of the log hazard at E = 1 is −Γ. The tail link is
cov(x, z)/var(z) = −φ(1.96)·ln(1 + ΔE·Γ), and the linear link uses the distance 2.338 SD. The code
matches section 3 line by line.

**Some verdict lines are fixed by the algebra, not by the SIR tables (noted, rules unchanged).** The
pre-registration notes this for B1-G. It holds for all four lines of Part B:
- **B1-G** and **B2-G**: with the GENERIC Γ (1.097), ΔE_L = (HR − 1)/Γ stays below 1 for every HR
  below 2.10, so Γ cancels from both links: a = −(HR − 1)/2.338 and a = −0.0584·ln HR. Warny's
  interval (1.42–1.97) then gives [−0.415, −0.180] (**REFUTED**) and [−0.040, −0.020]
  (**SURVIVES**). Neither SIR table enters either line;
- **B1-S**: a = −(HR − 1)/2.338 · Γ_all/Γ_nh, or −Γ_all/2.338 when ΔE_L is capped at 1. The
  haematological sites carry about 11 % of the mapped deaths, so Γ_all ≥ 0.89·Γ_nh. The line can
  only fail to be REFUTED if Γ_all is under about 0.24;
- **B2-S**: it can only fail to SURVIVE if min(ΔE_L, 1)·Γ_all is above about 4.6. Its REFUTED
  branch cannot be reached with any plausible table;
- the self-test bears this out: on a made-up table with quite different SIRs (Γ_all 1.30, Γ_GENERIC
  2.93) it printed B1-S −0.289 [−0.415, −0.181], B1-G −0.287 [−0.413, −0.180] and both B2 lines
  −0.030 [−0.040, −0.021]. These are the values Warny's interval alone gives.

So Part B tests the **links** against E37, calibrated on Warny. A1, A2, V and W are the lines that
depend on the transcribed SIRs. This is how Part B should be read; its verdict rules are unchanged.
A self-test check now records the cancellation.

**Rules against code.** Every bar, verdict rule, the gate, the null loop limit (18 of 200), the site
groups (26 and 10; stomach and nasopharynx in neither), rule R1 (Part A and Part B), the 23 death
sites, the haematological set and the order of the run match sections 2 to 6. Small points, not
changed:
- K3 also asks for the male all-sites death rate to be above the female one, a check that section 6
  does not list;
- K3 and K5 sit on one line, so K5 is not printed when K3 fails;
- the all-recipients liver row of `ALL_RECIPIENTS` is not used, because liver is a virus-driven site
  and V is not repeated without R1;
- a stop on a failed safeguard returns exit code 0.

**Script changes** (`immune_known_answer.py`; the computation of the run is unchanged, and so is the
order in which it draws its random numbers):
1. **Arguments.** Before the audit, any word starting with "-" was dropped. A mistyped
   `--check-tabel TABLE.psv` therefore **started the one run**. Unknown, repeated or combined options,
   a second path, or a missing file now stop with exit code 2, and nothing is written.
2. **The checksum is read before the run is claimed.** A wrong file (exit code 2) no longer spends
   the one run. K0 is still printed in the run.
3. **An error during the run** now also prints "E38: UNINFORMATIVE (the run stopped on an error ;
   any verdict line printed above it is void)". Before, verdict lines printed before the error
   stayed in the log without that line. An interruption (Ctrl-C) is handled the same way, and the
   log is written.
4. Small changes so the rules can be tested, with the same logic: `a2_rule` (the three clauses of
   A2), `v_rule` (V), `shuffle_hiv` (K4), and `real_run` (the run path, called by `main`). Part B
   now calls `link_l1` and `link_l2` (the formulas checked by hand) instead of copies of them.
5. **New self-test checks** (`audit_checks`): the site lists, rule R1, the ambiguous sites, the 23
   death sites and the haematological set, typed again from section 2; the order of the two tables
   and HIV expected = observed/SIR; 25 degrees of freedom for A1; dispersion D/24 and F on (1, 24)
   for A2; each clause of A2 by hand; A2 UNINFORMATIVE when the gate fails; V by hand; K4 moves whole
   HIV rows; a K4 failure in the run gives no verdict; the E25 read-out by hand; the Γ cancellation
   above; the cap on the Monte Carlo draws; the argument checks; the real-run path in a directory of
   its own (wrong file refused before the claim; a failed safeguard writes UNINFORMATIVE to the log;
   a second launch stops with exit code 3).

**Mutants.** Faults were planted in copies of the script, and each copy ran `--selftest`. "Before"
is the self-test as registered (46 checks); "after" is the self-test with the audit's checks (64).
A dash means the mutant targets code the audit added.

| # | Planted fault | Before | After |
|---|---|---|---|
| 1 | transplant and HIV columns swapped in `site_data` | caught (by chance, V world) | caught |
| 2 | rule R1 dropped (all recipients for lung, kidney) | caught (by chance, worlds) | caught |
| 3 | sign of the transplant excess reversed in Γ | caught | caught |
| 4 | A1 deviance on 26 degrees of freedom instead of 25 | **missed** | caught |
| 5 | thyroid and anus swapped between the two groups | caught (by chance, gate test) | caught |
| 6 | A2 clause β > 0 dropped | **missed** | caught |
| 7 | A2 clause F test dropped | caught (by chance, gate test) | caught |
| 8 | gate G1 not wired to A2 | caught | caught |
| 9 | null limit at the 95th percentile instead of the 99th | caught | caught |
| 10 | K4 shuffles HIV observed counts but not expected | **missed** | caught |
| 11 | stomach put in the virus-unrelated group (in place of mesothelioma) | **missed** | caught |
| 12 | A2 dispersion D/25 instead of D/24 | **missed** | caught |
| 13 | myeloma not counted as haematological | **missed** | caught |
| 14 | deficit of E computed with Γ_all instead of Γ_nh | **missed** | caught |
| 15 | K4 failure ignored (the run goes on) | **missed** | caught |
| 16 | V read on the median instead of the 2.5th percentile | **missed** | caught |
| 17 | cap at ΔE = 1 dropped from the linear link | **missed** | caught |
| 18 | tail distance 1.96 instead of 2.338 | caught | caught |
| 19 | W CONFIRMED read on the lower end | caught | caught |
| 20 | one-run guard overwrites the log | caught | caught |
| 21 | E25 interval with se = abs(a)·√LR instead of abs(a)/√LR | **missed** | caught |
| 22 | HIV expected count observed × SIR | caught | caught |
| 23 | error path without "E38: UNINFORMATIVE" | — | caught |
| 24 | unknown options accepted | — (the registered script dropped them) | caught |

Before the audit, 11 of 22 mutants were caught, 4 of them only by chance. After the audit, 24 of 24
were caught.

Self-test after the audit: **SELFTEST PASS (64 of 64 checks)**, about 8.4 minutes on one core on a loaded machine (the registered self-test, 46 checks, took 3.5 minutes on a quieter machine). Output: `selftest.txt`; the registered one is kept as `selftest_before_audit.txt`. `--check-table` on the real transcription after the
audit: K0–K3 PASS, unchanged.
