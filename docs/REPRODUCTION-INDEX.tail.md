## 6. Leads for future work and adaptation (none is a result)

1. **Pre-register a `logage`-type form** (round 3, C-072) with window and onset stated, on data not yet seen: see `docs/GT7-SYNTHESIS.md` section 5. (Also untried:
   **a model variant that removes only exposure-attributable clones** (G-T7 round 2 noted negative shares when removal acts on all clones): untried; targets and pass rule in `program/TREATMENT-GOAL.md` section 9 stay fixed, so a new mechanism is judged on the same held-out targets (and the
   hold-out is no longer virgin: say so). Add the half-life by age as a function of stop age and a deepening aspirin effect as explicit targets.
2. **Retrieve and read the full texts** behind the treatment track (abstract-level only so far): Thun 2013 (PMC3632080) for the lung share of cancer deaths in smokers (site-mix conversion), the later ATBC and CARET follow-ups (to unblock G-T4), prostate-specific death in PCPT, CTT statin rate ratios.
3. **Sites.** NHANES linked mortality has the leading cause only. Data with the site (SEER-linked cohorts, UK Biobank under its own governance) would let C2 be fitted organ by organ without the dilution declared in G-T2.
4. **Weight-loss line** (`results/weightloss_preflight_log.txt`): markers registrable at 0.10 SD (power 0.94), cancer death not (power 0.61 at HR 0.70); a pre-registration must say that the crude 0.07 SD difference was seen.
5. **E41 (I-SPY2)** is prepared and not run; the data are kept unread (rule P0).
6. **Adapting the pipeline.** `sim/cell_fast_fit.py` (profiled fit, 12x faster), `sim/checkpoint.py`, `sim/run_resilient.sh`, `sim/gt2_relax.py` (time-varying growth in closed form on yearly steps) and the preflight scripts (`sim/e47_preflight_v2.py`, `sim/gt2_power_preflight.py`) are the reusable parts. The lessons are in `LL.md` (LL-1 to LL-7);
   the three skills in `.claude/skills/` (`p0-preflight`, `registered-test`, `resume-lost-session`) encode the procedure.
7. **Independent reading.** The most useful next step is a person who reads the scripts and one pre-registration against its log; the ledger records `human: none` until then.

## 7. References and how to cite

- Zenodo record of this work: concept DOI [10.5281/zenodo.24307466](https://doi.org/10.5281/zenodo.24307466) (all versions); version 1 10.5281/zenodo.24307467, version 2 10.5281/zenodo.24478271, version 3 10.5281/zenodo.24491213; this release is the next version of the same record.
- Sources of the treatment track (abstract level, read through PubMed on 2026-11-26; details and what matched in `program/TREATMENT-G-T1.md`): Reitsma 2020, PMID 32603182 (doi 10.1513/AnnalsATS.201909-659OC); Fry 2013, PMID 23764305 (10.1016/j.yrtph.2013.06.001);
  Rothwell 2012, PMID 22440946 (10.1016/S0140-6736(11)61720-0) and 22440947 (10.1016/S0140-6736(12)60209-8); ASPREE, PMID 32778876 (10.1093/jnci/djaa114); ATBC, PMID 8127329 (10.1056/NEJM199404143301501); CARET, PMID 8901853 (10.1093/jnci/88.21.1550);
  SELECT, PMID 19066370 (10.1001/jama.2008.864); Thun 2013, PMID 23343064 (10.1056/NEJMsa1211127).
- Data: NHANES 1999-2014 with the public-use linked mortality files to 2019 (US CDC/NCHS); GWAS Catalog summary statistics (CC0) for E46; I-SPY2 (GEO GSE194040; Wolf et al. 2022, doi 10.1016/j.ccell.2022.05.005); the two public clone tables of E22 (see `protocol/PREREG-E22*.md`). Source addresses and fingerprints: `docs/DONNEES-CONSERVEES.md` and each pre-registration.
- Licence of the repository snapshot: as stated in `.zenodo.json` (CC BY 4.0). Review status: AI-prepared, authors' declarations only, no independent review.
