# data/

`determinacy_rows.psv` holds the extraction for the study registered in
`protocol/PREREG-determinacy.md`. It is pipe-delimited with a mandatory header:

```
pmid|doi|label|scope|surrogate|true_endpoint|n_units|statistic_type|estimate|ci_low|ci_high|verbal_label|author_threshold|is_headline|derived
```

- `statistic_type` — `R2` or `r`, as the paper prints it. Never converted at
  extraction time; the analysis script does the conversion and flags it.
- `derived` — `yes` when the interval on R² is our transformation of an
  interval on a correlation coefficient, `no` when the paper publishes an
  interval on R² directly.
- `is_headline` — `YES` for the one evaluation per paper that the primary
  analysis uses, chosen by the order given in the protocol, before the
  confidence interval was read.

The file is produced by double extraction: two independent passes over the same
abstracts, disagreements listed rather than silently resolved. The second pass
is a check on transcription error, not inter-rater reliability — see the
protocol, which says why the stronger word does not apply.
