# Pre-registration — G4d, bimodality of CpG methylation in a public dataset

**Registered 2026-11-17, before any beta value was read.** Loop iteration
10. Written by a language model; not reviewed by a human. Only the dataset's
README and file listing were opened before this registration.

## 1. Why

Family 2 models exist to explain one observation: a CpG site, in a given
tissue, tends to be either mostly methylated or mostly unmethylated, with
few sites in between. Before any model is built, this premise is checked on
real data. It is a **known** fact of the field; this is a positive control
of our data pipeline and a first clinical-data anchor (GOAL G4), not a
discovery. It also gives the course a practical on real data.

## 2. Data (fixed now)

Hugging Face dataset `openaging/human_methylation_bench_ver1_train`,
revision `86aeb0f5cf9a89931e5332e667bc0f2a43aebc55`, CC-BY-4.0, file
`human_methylation_bench_ver1_main_train.csv`: beta values, human samples
from 65 public studies (mostly blood), 13,655 CpG sites common to the 27K
and 450K arrays. Downloaded anonymously, kept outside the repository.
Source: Kriukov et al. 2024 (bioRxiv 10.1101/2024.06.06.597715), as cited
by the dataset card; that paper was not opened.

## 3. Metrics (fixed now), script `sim/methylation_bimodality.py`

Per sample, over its non-missing sites:
- **extreme fraction** E = share of sites with beta < 0.2 or beta > 0.8;
- **valley** V = true if the density of beta in [0.4, 0.6] is lower than in
  both [0.0, 0.2] and [0.8, 1.0];
- **bimodality coefficient** BC (Sarle, with the small-sample correction);
  BC > 5/9 indicates departure from unimodality.

A sample is called *bimodal* if V is true and BC > 5/9. Across sites, the
same three quantities on the vector of per-site means. Samples with fewer
than 1,000 non-missing sites are excluded and counted. Seed 2026.

## 4. Controls (run first, on synthetic data of the same size)

- Positive: mixture 0.5·Beta(0.5, 8) + 0.5·Beta(8, 0.5) must be called
  bimodal in at least 95 of 100 draws.
- Negative 1: Uniform(0, 1) must be called bimodal in at most 5 of 100.
- Negative 2: Beta(5, 5) must be called bimodal in at most 5 of 100.
- Negative 3 (one-sided): Beta(0.5, 8) alone, all sites unmethylated: at
  most 5 of 100. A pile at one end is not two states.
If any fails, the verdict is UNINFORMATIVE.

## 5. Verdict table (fixed now)

| Outcome | Verdict |
|---|---|
| A control fails | UNINFORMATIVE |
| At least 90 % of samples bimodal, and the per-site means bimodal | **SUPPORTED** on this dataset |
| Between 50 % and 90 % of samples bimodal | PARTIAL; reported with the breakdown by array platform |
| Fewer than 50 % | **NOT SUPPORTED** on this dataset; the premise is questioned for array data and the reason is investigated as exploratory |

## 6. What a SUPPORTED verdict would not mean

Bimodality across sites at one time is compatible with bistable dynamics
at each site; it does not demonstrate them, since fixed sequence
features could produce the same picture. The 13,655 probes are a selected
set (the 27K array targets promoters and CpG islands), not the genome.
Mostly blood, mostly not cancer. Cell mixtures blur values toward the
middle. Tier C for the arithmetic on a public file, nothing more.
