# Pre-registration — G4g, confirmation on unseen data: do the same sites lag in other cell lines?

**Registered 2026-11-20, before the data file of GSE57342 was downloaded.**
Loop iteration 19. Written by a language model; not reviewed by a human.
Only the sample records of GSE57342 (cell line, treatment, day) were read.

## 1. What is being confirmed

G4f (exploratory, tier X) defined, in HCT116 cells followed for 68 days
after decitabine (GSE51810), two sets of array probes of Infinium design I:

- **STAY** (1,931 probes, `results/g4f_stay_sites_designI.txt`): flat after
  day 42 and at most half recovered at day 68;
- **BACK** (10,549 probes): at least nine tenths recovered at day 68.

Both sets are **frozen**: the script recomputes them from GSE51810 with the
registered definitions of G4f and stops if STAY differs from the saved list.

The lead to confirm: the lag is a property of the sites.

## 2. Unseen data

GEO GSE57342 (PubMed 24583822), another laboratory, another drug
(azacitidine), 450K arrays, 63 cancer cell lines. File
`GSE57342_processed_data.txt.gz`. Used here: the **colorectal** lines that
have a mock sample and treated samples at day 3 and day 21 — by the
records: COLO201, DLD1, HCT116, Lovo, RKO, SW480, CACO-2, SW620, SKCO1,
COLO205. The mock is the line's single mock sample (day 1 or day 3).
Columns are matched to samples by the names in the file header and the GEO
sample titles; if a sample cannot be matched without guessing, that line is
dropped and counted.

## 3. Definitions

Per line: eligible probes have β(mock) ≥ 0.8 and
β(treated, day 3) ≤ β(mock) − 0.2. Recovery
R21 = (β(day 21) − β(day 3)) / (β(mock) − β(day 3)).
Statistic: AUC = probability that an eligible BACK probe has a higher R21
than an eligible STAY probe. A line is **evaluable** if at least 2 % of its
probes high in the mock are eligible and at least 50 STAY and 50 BACK
probes are eligible. Probes with a missing value in the three samples are
dropped; if the file carries detection p-values, p ≤ 0.01 is required.

## 4. Predictions

- **C1, same line, other laboratory, other drug.** HCT116: AUC ≥ 0.65.
- **C2, other colorectal lines.** Among the evaluable lines other than
  HCT116 (at least 5 must be evaluable), the median AUC is ≥ 0.60 and at
  least two thirds of them have AUC ≥ 0.60.
- **C3, the sites or only their kind?** Restricted to probes located in CpG
  islands (manifest of G4f), HCT116 AUC ≥ 0.60 and the median over the
  other evaluable lines ≥ 0.55. If C2 holds and C3 fails, the lag follows
  the class "CpG island" and not the individual sites.

The agent's expectation: C1 likely, C2 uncertain, C3 uncertain. Day 21 is
early (in GSE51810 the median recovery at day 24 was 0.20), so a real
difference may be too small to see; that would be a failure of the test as
designed and is reported as REFUTED, with that remark.

## 5. Controls

- Frozen sets: STAY recomputed equals the saved list (else stop).
- Negative: in HCT116, with STAY and BACK labels shuffled 200 times among
  eligible probes, AUC ≥ 0.60 in fewer than 5 % of shuffles.
- Negative, direction: the same AUC computed on the **demethylation depth**
  (β(mock) − β(day 3)) instead of R21 is reported for each line. If STAY
  and BACK already differ strongly at day 3 (that AUC outside 0.35–0.65 in
  HCT116), R21 is confounded with depth and C1 is reported with that
  caveat, not as clean.
- Data quality: in each line's mock, at least 60 % of probes in the low
  (≤ 0.2) or high (≥ 0.8) zone; lines failing are not evaluable.

## 6. Verdict table

| Outcome | Verdict |
|---|---|
| Frozen-set or shuffle control fails; fewer than 5 other lines evaluable (for C2, C3) | UNINFORMATIVE (for the predictions concerned) |
| C1 and C2 refuted | the lead of G4f is **not confirmed** on unseen data |
| C1 confirmed, C2 refuted | the lag is reproducible in HCT116 across laboratories and drugs; not shown to be general |
| C1 and C2 confirmed | the lag is a property of the sites across colorectal lines, at 21 days; C3 says whether beyond CpG-island membership |

Descriptive, tier X: the same AUC at day 10 for the breast and ovarian
lines of the dataset.

## 7. What a pass would not mean

- Cultured cancer cell lines, 21 days. Not a stable state, not a tissue.
- Sites chosen in one line: a pass says these sites lag elsewhere, not that
  each line has no other lagging sites.
- Nothing on mechanism. Nothing on patients or on the use of these drugs.
