# L1 hybrid mechanistic and machine-learning scaffold

Drafted 2026-11-28 by a language model, not reviewed by a human. Method design only; no result. Slot: `l1_ml_hybrid_scaffold`, DESIGNED.

## Sources and tiers

| Source | Tier | Reading |
|---|---|---|
| Cranmer, Brehmer and Louppe 2020, PNAS, PMID:32471948, DOI:10.1073/pnas.1912789117 | L | abstract only; reviews simulation-based inference; keywords include approximate Bayesian computation, likelihood-free inference, neural density estimation |
| Meza et al 2008, PMID:18936480 | L | abstract only; the multistage model on registry data |
| Universal differential equations (Rackauckas and co-authors, 2020) and neural ODEs (Chen and co-authors, 2018) | X | recalled, unretrieved; PubMed does not index them and no preprint tool was queried in this run |

## The rule

The mechanistic core `cellmodel/clonal_expansion.py` stays the backbone. ML parts sit around it and never replace it silently.

## Four embeddings

| Pattern | What is learnt | What stays mechanistic | Failure mode declared |
|---|---|---|---|
| A. Calibration around the core | prior and posterior of r, g, rho per population | the hazard | priors drive the answer when data are thin |
| B. Simulation-based inference (SBI) | posterior of parameters from simulated data, by rejection ABC, regression-adjusted ABC, or a neural density estimator | the simulator | summaries lose information; misspecification gives confident wrong answers |
| C. Residual network on a site | a bounded function f(age, covariates) multiplying r, g or rho, inside a Period | the two-stage structure | f absorbs what the mechanism should explain |
| D. Universal differential equation for an unknown term | a small network for one missing term in a state equation (for example drift of e(t)) | the remaining equations | the learnt term is not identifiable from age-incidence data alone |

## Constraints that keep the limits intact

1. **Bounded outputs.** Networks emit log-multipliers inside a stated range (for example plus or minus 1), so signs and orders of magnitude stay mechanistic.
2. **Monotone or shape constraints** where biology gives them (a clone cannot have negative size).
3. **Baseline first.** Every hybrid is compared with `l1_clonal_core` on the same held-out data; no gain means the hybrid is dropped.
4. **Held-out rule frozen before reading** (policy rule 3, VALIDATED_INTERNAL).
5. **Population level only.** Outputs are age curves for groups. No individual risk is produced here (policy rule 4 is for layers 5 and 6).
6. **Uncertainty stays.** Posterior intervals, not point values; a posterior-predictive check against the observed curve is part of acceptance.

## Identifiability traps

| Trap | What happens | Guard |
|---|---|---|
| r and g form a narrow ridge | with rho fixed, the sketch shows corr(g, log r) near minus 0.99 across the posterior (synthetic data, 60,000 cases) and a g interval about 0.0035 wide: a narrow ridge, not an unidentified g. With rho free the correlation falls to about minus 0.09 and the interval stays narrow on this synthetic size; with a cohort 100 times smaller the interval is about 9 times wider. Identifiability on real data (about 1,000 cancer deaths in the E47 sample) is not shown by this sketch | report the joint posterior; use external information on r or g (clone growth measured directly, as in E22) |
| Only three combinations are learnable | division, death and mutation rates are not separable from age at onset (cellmodel README) | never report a rate the data cannot fix |
| Clearance versus growth | immune loss and slower division both lower g | label as net reading (slot l1_immune_layer) |
| Exposure site | a Period on g or on r can fit equally well | compare sites by held-out data; a better fit is not a mechanism |
| Network on top of g | a flexible f(age) reproduces any smooth curve, so g loses meaning | keep f small, bounded, and tested against f = 0 |
| Cohort effects and period effects | birth-cohort drift mimics an age effect | model cohort or restrict to one cohort |
| Competing risks and detection | screening or death by other causes changes observed incidence | state the observation model in the simulator |
| Misspecified simulator | SBI is exact for the simulator, not for biology | posterior predictive and coverage checks on simulated misfit |
| Summary statistic loss | poor summaries widen or bias the posterior | compare two summary sets; check coverage on simulated truth |
| Multiplicity | many hybrids on one dataset inflate apparent gains | one pre-stated comparison per held-out set |

## Calibration and coverage protocol (design)

1. Simulate N datasets with parameters drawn from the prior; run the inference on each; record the rank of the true value in the posterior. Ranks should be uniform (simulation-based calibration).
2. Repeat with deliberate misfit (an unmodelled site) and record how often the intervals miss.
3. Only then apply to a real age-incidence table, with the frozen held-out rule.

## The sketch

`sim/layers_l1_hybrid_sketch.py` (tier X, synthetic data, a sketch). It draws Poisson case counts per 5-year band from the closed-form core with r = 0.17, g = 0.087 per year, rho = 4.4e-6, and recovers g by regression-adjusted rejection ABC with r unknown. The self-test checks the closed-form core against an independent Runge-Kutta solution of the stated Riccati equation (and against numerical integration of the closed-form hazard), three seeds of recovery, that a small cohort widens the interval, a free-rho run, a misspecified world (hidden detection factor), a null world (age-flat counts), and simulation-based calibration over 200 datasets.

What the sketch shows (run output, synthetic data, tier X; none of it is a ledger row):
- With the simulator as truth, g is recovered (three seeds, 90 percent intervals contain 0.087). Truth inside the interval on three seeds passes by chance about 73 percent of the time for a calibrated method, so it is a weak test; simulation-based calibration over 200 datasets gives 90 percent coverage 0.92 and a flat rank histogram (chi-square 4.0, 4 degrees of freedom), which is the stronger statement and still an inverse crime (same simulator for data and inference).
- Coverage alone does not flag misfit. In a misspecified world (hidden detection factor rising to 1.8) the g interval covered the truth in 12 of 12 seeds against 10 of 12 for the well-specified runs, because the regression adjustment widens the interval. The median retained ABC distance rose by a factor of about 1.7 and is the read-out to use.
- In a null world (age-flat counts, mechanism off) the regression-adjusted g left the prior (median about 0.25 against a prior upper edge of 0.20, narrow interval) while the retained distance was about 9 times that of the well-specified runs. The adjusted posterior is then confident and wrong; the distance and the fraction of adjusted draws outside the prior are the flags, and they must be part of acceptance.
- Not shown: anything about real data, competing risks, screening or cohort effects. The planted values (r = 0.17, g = 0.087) sit near the real fit (0.0906) for convenience and must not be read as a result about real g. The E47 result (C-068) is why a real fit would meet misfit.

## Upgrade path

| Step | Replaces | Needs |
|---|---|---|
| Neural posterior or ratio estimation | rejection step | a framework with sbi methods (owner choice; not installed here) |
| Hierarchical partial pooling over tissues | independent fits | several tissue age-incidence tables (layer 2 cards) |
| Universal differential equation for e(t) | fixed drift rate | serial methylation cohort (slot l1_epigenetic_state data request) |
| Conformal wrappers | none at L1 | layer 5 predictions; belongs there |

## Acceptance for slot l1_ml_hybrid_scaffold

Recovery of planted parameters in synthetic tests, a null (mechanism off) test, a coverage check with a misfit case, and a declared failure mode per pattern. Status above DESIGNED needs a source set retrieved for the learned components (PRIOR) and then a ledger row from a registered test.

## Round 2 addition: identifiability for germline, survivor and ageing terms

Drafted 2026-11-28 by a language model, not reviewed by a human.

| Trap | Why it breaks inference | Guard |
|---|---|---|
| Germline multiplier on r versus initiated count n0 at birth | both raise early incidence; age-incidence alone may not separate them | fit carrier and non-carrier curves jointly with a shared structure; report the joint posterior, not one site |
| Polygenic score versus ancestry | a score trained in one ancestry shifts mean and spread in another; the score mean changes with small SNP-list changes (PMID:36649146, abstract only, L) | calibrate within ancestry group; never pool without a group term |
| Immune competence k(age) versus g | clearance and growth enter incidence only as a net rate | state the net reading; separate only with immune profiling before diagnosis |
| Second-primary excess versus surveillance | survivors are screened more, so detected incidence rises without a biological change | include detection covariates or restrict to symptomatic presentation |
| Survival-time bias in cachexia or recurrence data | only patients who live long enough enter later strata (immortal time) | landmark or multi-state modelling with the rule frozen first |
| Neural residual terms on a carrier subgroup | small n gives a flexible term enough room to absorb the germline effect | no learned term on subgroups under a stated sample size; compare against the mechanistic modifier |

Null tests extend to the new terms: set the germline multiplier to 1 on synthetic data and require no effect recovered.

## Repair round 2: size of the cohort and the free-rho contrast
- Real-size run (`python3 -P sim/layers_l1_hybrid_sketch.py --realsize`, synthetic, same simulator for data and inference, tier X). At about 1,000 cases in total (6,574 synthetic persons, the order of the real E47 cancer-death sample) the 90 percent interval of g has median width about 0.026 (against about 0.0035 at about 60,000 cases), and the planted g lay inside the interval in 0.90 of 20 seeds (a noisy estimate). The posterior median across seeds was 0.0865 for a planted 0.087. This is the realistic precision of the method on data of the real size in an inverse-crime world. It says nothing about real data, where the model is misspecified.
- The free-rho contrast is not explained. With rho free, corr(g, log r) falls to about minus 0.09 while the g interval widens only from about 0.0035 to about 0.0056 at 60,000 cases. The README states that only three combinations of the biology are identifiable; that reading predicts that g alone would be less well fixed when rho is free. Possible reasons, none tested here: the regression adjustment moves the ridge into the rho direction that the two-parameter correlation does not show; the rho prior; the summary statistic. Until it is resolved, do not quote the free-rho interval as a measure of how well g is identified, and do not use the contrast to argue for or against the README claim.
