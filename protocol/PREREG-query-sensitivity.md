# Pre-registration — is the finding an artefact of one query formulation?

**Registered before the alternative query was run.** This commit contains no
results, by construction; the ordering is checkable in the history.

**Registered:** 2026-11-07

---

## 1. The threat

The determinacy study rests on a single query. Its most restrictive element is
the literal phrase `"trial-level" OR "trial level"`. Papers that use that
phrase are plausibly the more methodologically self-aware ones, and may
systematically differ from the wider surrogacy literature in how they report
uncertainty. If so, the 29 % determinate figure describes a selected
sub-literature rather than the field.

This is distinct from the single-database limit, and unlike that one it can be
tested from here.

## 2. Alternative query

Deliberately routed differently: the `trial-level` phrase is **dropped** and
replaced by the statistics such analyses report.

```
("surrogate endpoint" OR "surrogate endpoints" OR surrogacy)
AND ("coefficient of determination" OR "R2" OR "weighted linear regression"
     OR "surrogate threshold effect")
AND (neoplasms[MeSH] OR cancer OR carcinoma)
AND (meta-analysis[Publication Type] OR "systematic review"[Publication Type])
```

Date range and cap as before: 2015-01-01 to 2026-11-07, first 120 by relevance.

## 3. Design

1. Run the alternative query.
2. **Remove every PMID already in the original 65.** The test is run on the
   *disjoint* set only — articles the first query missed. Re-screening the
   overlap would just reproduce the first result.
3. Screen and extract the disjoint set with the **same** I1–I4 / E1–E7 criteria
   and the same double-pass procedure.
4. Compute determinacy on the disjoint set, primary analysis, modal thresholds.

## 4. Pre-specified decision rule

Let *d*₂ be the proportion determinate on the disjoint set. The original gave
*d* = 29 %.

| Outcome | Reading | What we publish |
|---|---|---|
| 9 % ≤ *d*₂ ≤ 49 % | Not query-dependent | The finding stands; report both |
| *d*₂ > 49 % | **Query-dependent** | That our query selected a sub-literature, and the corrected figure |
| *d*₂ < 9 % | Query-dependent the other way | That our query was conservative |

The band is ±20 points, wider than the ±15 used for the pilot comparison,
because the disjoint set will be small and the estimate correspondingly noisy.

We commit to reporting whichever occurs. The middle row would force a
substantial rewrite of the note's central claim, and that is why it is here.

## 5. What this does not fix

Still one database. A query-formulation check bounds one threat; it says
nothing about what Embase or Scopus index and PubMed does not.

If the disjoint set turns out to be very small (fewer than 8 eligible
articles), the comparison is underpowered and will be reported as
*inconclusive* rather than as corroboration. We will not read a null from a
sample too small to show a difference.
