# Pre-registration — is "no benefit in biomarker-negative patients" determined by the authors' own intervals?

**Registered before the query below was run.** This commit contains no
results from that query, by construction; the ordering is checkable in the
history.

**Registered:** 2026-11-16

---

## 1. The claim under test

Research note IV observed, on two publications (Armstrong 2025, Parker 2026),
that an AI-derived predictive biomarker was reported with a significant
treatment × biomarker interaction while the confidence interval of the
treatment effect *in the biomarker-negative subgroup* remained compatible with
a clinically relevant benefit. The note called this "the same confusion" as
the one documented in study II. Two cases are an anecdote. This study asks
whether the pattern holds on a sample drawn by a fixed query.

## 2. What was already seen (declared contamination)

Four publications were read before registration and motivated the hypothesis:
Spratt 2023, Armstrong 2025, Feng 2025, Parker 2026. **They are excluded from
the primary count** if the query returns them, and reported in a separate
line. Counting them would test the hypothesis on the data that generated it.

## 3. Query (PubMed, fixed)

```
("artificial intelligence"[tiab] OR "machine learning"[tiab] OR "deep learning"[tiab])
AND ("predictive biomarker"[tiab] OR "biomarker-treatment interaction"[tiab]
     OR "treatment interaction"[tiab] OR "predict benefit"[tiab]
     OR "predictive of benefit"[tiab] OR "treatment benefit"[tiab])
AND (randomized[tiab] OR randomised[tiab] OR "phase III"[tiab] OR "phase 3"[tiab])
AND (cancer[tiab] OR carcinoma[tiab] OR oncology[tiab])
```

Publication dates 2020/01/01 to 2026/11/16. All records are screened if the
query returns 120 or fewer; otherwise the first 120 sorted by publication
date, most recent first. The query is run once and not reworded.

## 4. Eligibility

- **I1** Original analysis of data from at least one randomised trial in
  oncology (not a review, protocol, editorial or commentary).
- **I2** A biomarker, score or classifier built with machine learning or
  artificial intelligence, used to split patients into at least two groups.
- **I3** The abstract reports the effect of the randomised treatment *within
  the group presented as benefiting less or not at all* ("negative", "low",
  "standard-risk"…) as a ratio (hazard, odds or risk ratio) with a 95 %
  confidence interval.

Exclusion codes: E1 not original trial data; E2 no ML-derived classifier;
E3 no within-subgroup ratio with interval in the abstract; E4 not oncology;
E5 prognostic only (no randomised comparison within subgroups); E6 seen
before registration (section 2).

If an abstract reports several endpoints, the **primary endpoint of the
analysis as named by the authors** is used; failing that, the first one
reported. If several negative subgroups exist, the one with the largest
sample.

## 5. Decision rule for each publication

Ratios are oriented so that values below 1 favour the treatment. With the
published interval (L, U) in the negative subgroup and a margin M:

| Condition | Class |
|---|---|
| L ≥ M | **non-benefit determined** (a reduction of 1 − M or more is excluded) |
| U < 1 | **benefit present** (the "negative" group benefits) |
| otherwise | **indeterminate** |

Primary margin **M = 0.80**. Sensitivity margins 0.70 and 0.90, reported
whatever they show. M = 0.80 is deliberately lenient towards the authors
relative to the 0.85–0.90 margins common in non-inferiority designs: the
conservative reading here is the one that makes "determined" easier to reach.

Secondary, descriptive: whether the abstract asserts absence of benefit in
words ("no benefit", "did not benefit", "can be spared", "does not derive
benefit" or equivalent), and whether an interaction p-value is reported.

## 6. Prediction and verdict table

Prediction, stated before the data: **most eligible publications are
indeterminate at M = 0.80.**

| Eligible n | Indeterminate share | Verdict |
|---|---|---|
| < 8 | any | **insufficient** — no general claim either way; note IV's wording is reduced to "in the two cases examined" |
| ≥ 8 | ≥ 60 % | pattern corroborated on this query |
| ≥ 8 | 40–60 % | ambiguous; reported as such |
| ≥ 8 | < 40 % | **prediction refuted**; note IV's generalisation is withdrawn |

## 7. Known limits, accepted in advance

Abstracts only: a subgroup interval printed only in the full text is invisible
here, which biases towards E3 and shrinks n. Single database. **Single
extraction by one language model**, not the double blinded extraction of
study II; every extracted value is listed for human checking. Subgroup
intervals are wide by construction (section 5 of note IV), so a high
indeterminate share is partly arithmetic — the informative quantity is the
co-occurrence of an indeterminate interval with a verbal claim of no benefit.
