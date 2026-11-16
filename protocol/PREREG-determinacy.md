# Pre-registration — determinacy of published trial-level surrogacy conclusions

**Status:** registered before the search was run. The commit that adds this
file contains no results, by construction. The results arrive in a later
commit, and the two timestamps are the evidence that the plan preceded the
data.

**Registered:** 2026-11-07
**Supersedes:** the convenience-sample pilot in `sim/rank_determinacy.py`,
which is not a census and whose 80 % figure is the quantity this study is
designed to confirm or refute.

---

## 1. Question

What proportion of published trial-level surrogacy conclusions in oncology
announce a strength category that their own published confidence interval does
not distinguish from the neighbouring category?

## 2. Why it is worth asking

The pilot found 12 of 15 evaluations (80 %) indeterminate, with 6 of 15
compatible with both weak and strong surrogacy. That corpus was assembled from
ad-hoc PubMed queries during a single working session. It may be biased by how
the papers were recruited. This study replaces that recruitment with a
documented, reproducible one.

## 3. Search strategy

**Database:** PubMed, via the PubMed MCP connector.

**Declared limitation, not a deviation:** Embase, Scopus and Web of Science
were not reachable from the working environment. This is therefore a
single-database study and cannot be presented as a systematic review. It is a
systematically-sampled study, which is a weaker but honest claim.

**Query** (to be run verbatim and recorded in the results):

```
("surrogate endpoint" OR "surrogate endpoints" OR "surrogate outcome" OR surrogacy)
AND ("trial-level" OR "trial level")
AND ("overall survival")
AND (meta-analysis[Publication Type] OR "systematic review"[Publication Type])
```

**Date range:** 2015-01-01 to 2026-11-07.
**Cap:** the first 120 records by relevance. If the query returns more, the cap
is recorded and the sample is a relevance-ranked subset, stated as such.

## 4. Eligibility

**Include** when all hold:

- **I1** Meta-analysis or pooled analysis of randomised trials in a malignant
  neoplasm.
- **I2** Evaluates a surrogate endpoint against a true endpoint **at the trial
  level** (association between treatment effects, not between raw outcomes).
- **I3** Reports at least one trial-level association as R² — or as a
  correlation coefficient from which R² follows — **with a 95 % confidence
  interval**.
- **I4** The paper assigns a verbal strength category to that association, or
  its stated conclusion turns on a numeric threshold.

**Exclude** when any hold:

- **E1** Non-oncology.
- **E2** Individual-level or arm-level association only; no trial-level estimate.
- **E3** No confidence interval on the trial-level association. *(These papers
  are counted and reported separately: they cannot be tested at all, which is
  itself a finding.)*
- **E4** Purely methodological; no applied estimate on real trials.
- **E5** Conference abstract, proceeding, editorial, comment, or no abstract.
- **E6** Not in English or French.

## 5. Extraction

Fields: study label, DOI, scope (disease / class / stratum), surrogate
endpoint, true endpoint, number of units (trials or comparisons), point
estimate, CI bounds, verbal label as printed by the authors, threshold the
authors state, whether the CI is on R² directly or derived by us.

**Any CI we transform ourselves** (for example squaring the bounds of a
correlation interval) is flagged in the data and reported separately, and the
primary analysis is repeated with those rows removed.

**Double extraction.** A second pass is performed by a fresh agent given the
abstracts and these rules, and not given our extraction or any conclusion.
This catches transcription error. It is **not** inter-rater reliability in the
proper sense — the second reader is not independent of the first in training
or disposition — and will not be described as such. Disagreements are listed,
not silently resolved.

## 6. Analysis

**Category bands** (modal convention, stated explicitly in several corpus
papers):

```
weak  : R² < 0.50
moderate : 0.50 ≤ R² < 0.70
strong   : R² ≥ 0.70
```

**Determinacy rule.** An evaluation is *determinate* if its published 95 % CI
lies entirely within one band; *indeterminate* otherwise; *indeterminate ×2* if
the CI is compatible with both weak and strong.

**Primary analysis.** One evaluation per paper — the paper's own primary or
headline trial-level result, chosen by the pre-specified order: (a) the result
the abstract's conclusion rests on; (b) failing that, the overall/unstratified
population; (c) failing that, the first reported. Chosen **before** the CI is
read. This removes the clustering that weakened the pilot.

**Secondary analysis.** All eligible evaluations, with paper-level grouping
reported alongside.

**Sensitivity.** Thresholds 0.50/0.65 (Wainberg 2023) and 0.50/0.80 (Chia
2026) in addition to the modal 0.50/0.70.

## 7. Pre-specified decision rule

Let *d* be the proportion **determinate** in the primary analysis. The pilot
gave *d* = 20 %.

| Outcome | Reading | What we publish |
|---|---|---|
| 5 % ≤ *d* ≤ 35 % | Pilot corroborated | The finding, with the single-database limit stated |
| *d* > 35 % | **Pilot overstated the problem** | That the convenience sample was biased, and by how much |
| *d* < 5 % | Pilot understated it | The finding, and that our recruitment was conservative |

We commit to reporting whichever of these occurs. The middle row is the one
that would retract the pilot, and it is the reason this table exists.

## 8. What this study cannot settle

- One database. A multi-database search could move the estimate in either
  direction.
- Relevance-ranked cap, not an exhaustive sweep.
- Double extraction that is not independent in the inter-rater sense.
- The determinacy rule depends on the category bands, which the field does not
  harmonise. The sensitivity analysis bounds this but does not remove it.
- Nothing here evaluates whether any surrogate endpoint is in fact valid. The
  object of study is the reporting of uncertainty, not the biology.

## 9. Scope

No clinical recommendation follows from this work. It concerns how surrogacy
evidence is reported, not which endpoints should be used in any trial.
