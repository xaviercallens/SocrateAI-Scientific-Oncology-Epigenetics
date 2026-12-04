# Proposed gates for a second CellGemma pass — for owner decision, not adopted

Written 2026-12-04 by a language model (Claude); not human-checked. **These are proposals.** Nothing
here is in force. Step S2 is an owner decision: the values below take effect only when the owner
commits them, alone, and the previous outputs
(`results/t4_cellgemma_controls_20261204.json`) become **void, not re-scored**, at that commit.

Hypothesis generation only. No clinical statement, no dose, no advice.

## 0. Why v1 has to be replaced rather than tuned

The v1 gates stopped the run at its first row, correctly. But the run also showed that **two of the
v1 gates could not have worked whatever the model did**, and that is a design fault, not a result:

| v1 gate | What the run showed | Why it cannot be repaired by moving a number |
|---|---|---|
| Rival: "at least one named gene with `\|z\| >= 2.0` and `\|residual\| >= 0.15`" | fired on a nonsense perturbation: 4,044 genes named, `MAD = 0.1026`, so the `0.15` floor sits at ~1.5 MAD | with thousands of named genes, *some* gene clears any fixed floor. The fault is the **aggregation rule** (any-one-gene), not the threshold |
| `KA-T4-01`: MYC knockdown must give `residual_delta_prolif < -0.15` | the **negative control** already gives `-0.2517` | the model's prior *is* "proliferation down". A known answer pointing the same way as the prior cannot distinguish the model from its prior, at any threshold |

So the replacement has to change the *form* of the test in two ways: score a row **against a
measured null**, not an absolute number; and choose known answers whose expected direction is
**not** the prior's direction.

## 1. Measure the null before setting any threshold (new step, S3b)

No threshold below can be fixed until the null is measured. Proposed calibration run, which
produces **no graded output** and licenses nothing:

- **20 null rows**: 12 olfactory receptors drawn **by rule, not by name** — zero expression in the
  bundled `k562` control *and* a knowledge-graph sentence present. Measured 2026-12-04: the
  eligible pool is **310 symbols** of 321 OR-like symbols in the decoder's gene list, so the rule
  is not scraping the barrel. Then 4 scrambled knowledge-graph sentences (a real gene's sentence
  attached to a different gene's symbol), `DMSO_VEHICLE_NULL`, and 3 repeats of a single null at
  `temperature = 0.7` to separate **sampling** variance from **input** variance.

  Naming candidates by hand is how this goes wrong: a first draft of this file named `OR1A1`,
  `OR2B6` and `OR5V1`. Checked, `OR2B6` has expression `0.2457` in that control, not zero, and
  `OR5V1` is **not in the `k562` gene list at all**. Only `OR1A1` was admissible. The rule replaces
  the names.
- Each null gives a residual vector `r_j` over the decoder's genes.

Three numbers come out of this, and they decide whether a second pass is worth running at all:

1. `rho_null`, the median pairwise correlation between *different* nulls' residual vectors.
2. `rho_repeat`, the median correlation between *repeats of the same* null.
3. `p`, the mean null residual vector — the **prior direction**.

**Proposed abandonment criterion, fixed before the numbers exist.** If
`rho_null >= 0.9 * rho_repeat`, then changing the input changes the output no more than re-sampling
the same input does: the model is not reading the perturbation at this quantisation, and **no gate
can rescue the pass**. Stop, and spend the effort on section 5 instead. The S4 row already in hand
makes this a live possibility, not a formality.

## 2. Rival gate v2: the perturbation-specific component

Score the part of a response that is **not** the prior.

For a row `i`, with `p` from section 1:

```
r_i_perp = r_i - (<r_i, p> / <p, p>) * p          # project out the prior direction
T_i      = || r_i_perp ||_2                        # the statistic
```

The null ensemble gives `T_j` for every null `j` (leave-one-out, so `p` excludes `j`).

**A row clears the rival gate only if `T_i > Q(0.95)` of the null `T_j` distribution**, with
`n = 20` nulls, and only if the row also names fewer genes than the cap in section 3. One-sided,
`alpha = 0.05`, chosen before the nulls are run.

Why this fixes the v1 fault: it has no absolute floor to be swamped by gene count, and a row that
merely re-emits the prior has `r_i_perp` near zero however large `r_i` is. A nonsense row is now
expected to fail by construction, which is what a control is for.

Honest limitation: with 20 nulls, `Q(0.95)` is estimated from the 19th order statistic and is
noisy. 20 is chosen as what fits the measured cost (~25 min per row, so ~8 h). The quantile's
uncertainty must be reported with every verdict, not hidden.

## 3. Gene-count cap: a row that names everything says nothing

The S4 row named **4,044 of 18,238 genes (22%)**. A ranked differential-expression list that long
is not a prediction with a direction; it is a dump of the model's prior.

**Proposed cap: a row naming more than 10% of the decoder's genes is `UNINFORMATIVE_DUMP`**, is not
scored against any gate, and is reported as such. 10% is a judgement, not a measurement; it is
stated here so it can be disputed before any output exists. The null calibration of section 1 will
report the null gene-count distribution, and if nulls routinely exceed 10% that is itself the
finding.

## 4. Known answers v2: they must oppose the prior

The prior measured in S4 is **erythroid differentiation up, proliferation down**. A diagnostic known
answer must therefore predict something that prior does *not*.

| id | perturbation | decoder | required direction | why it is diagnostic |
|---|---|---|---|---|
| KA2-01 | `GATA1` knockdown | k562 | `HBG1`, `HBG2`, `GYPB`, `HEMGN` **down** | GATA1 is the master erythroid regulator; losing it must *reduce* the very genes the prior raises. **Opposes the prior** |
| KA2-02 | `OR1A1` minus `GATA1` paired contrast | k562 | erythroid genes higher in `OR1A1` than in `GATA1` | a paired difference cancels the shared prior exactly, so it tests the perturbation and nothing else |
| KA2-03 | `Panobinostat` 0.5 uM | tahoe | `CDKN1A` **up** and `T_i` over the null quantile | HDAC inhibition induces p21; the model card's own worked example |
| KA2-04 | `IFNG` | parse | interferon-response genes **up**, with a native `parse` baseline supplied | interferon is orthogonal to the erythroid/proliferation prior |

**Two measured caveats on KA2-01, both of which the owner should weigh before approving it.**

1. `GATA1` is **not in `results/ext_d16_depmap_essentiality_panel.psv` at all** (checked
   2026-12-04: the table holds 29 genes, the four flagged ones being `DNMT1`, `UHRF1`, `MYC`,
   `GAPDH`). So its essentiality was never assessed, which is **not** the same as being clean.
   GATA1 is a well-known dependency of erythroid leukaemia lines, so the honest expectation is
   that it *is* a strong K562 dependency. The essentiality guard must be extended to `GATA1`
   before KA2-01 is used, and if it comes back pan-essential, KA2-01 must be replaced — a gene
   whose knockdown kills the cell confounds a differentiation read-out.
2. `ALAS2` was in a first draft of this list and is **dropped**: its expression in the bundled
   control is exactly `0.0`. The decoder's reconstruction keeps predicted expression
   non-negative, so "ALAS2 goes down" is not a satisfiable requirement. A "down" direction is
   only testable on a gene with a non-zero baseline. The four kept genes have baselines
   `HBG2 = 3.123`, `HBG1 = 1.882`, `GYPB = 0.982`, `HEMGN = 0.246`.

By the same check, `KA2-03`'s `CDKN1A` has baseline `0.0`, which is fine: an **up** direction from
zero is detectable, where a down direction would not be.

**Proposed pass number: 3 of 4, and KA2-01 or KA2-02 must be among them.** A pass made up only of
prior-aligned rows does not count. `MYC` knockdown is **dropped** as a known answer: section 0 shows
why it cannot discriminate.

`KA2-04` requires a native `parse` pseudobulk baseline, which the repository does not have. If it is
not supplied, the pass number becomes 2 of 3 on the same condition.

## 5. The quantisation gate may be closable on this host after all — to be measured

v1 recorded the fidelity gate as unrunnable because 16-bit weights are 14.40 GiB against a T4's
~15 GiB. That is true **of the GPU** and it is not the only option.

Measured on the GPU host: **29 GiB of RAM, about 23 GiB available**. The 16-bit weights are
15.46 GB. A CPU-only 16-bit reference therefore **appears to fit in RAM**, and an all-CPU 4-bit run
was already observed to work there (12.2 GB resident). It would be slow — the earlier all-CPU
attempt managed no measurable token rate in 4 minutes — so the proposal is deliberately small:

- **Ten reference prompts, 16-bit, CPU, `do_sample=False`** (greedy, so the comparison is not
  confounded by sampling), against the same ten prompts in NF4 on the GPU, also greedy.
- Gate as in v1: `r >= 0.95` on the residual vectors.

This is stated as **feasible-looking and unmeasured**. The first thing to measure is one prompt's
wall-clock on CPU; if ten prompts cannot finish in a night, the gate stays open and every output
stays `UNVERIFIED`. What this would buy is the one thing the S4 result currently cannot say:
whether the prior-dominated response is **CellGemma's** or **NF4's**.

## 6. Reproducibility fixes, no judgement needed

1. **Stable sort.** `np.argsort(..., kind="stable")` everywhere a rank is reported. 23 genes share
   `HBG1`'s exact expression, so the unstable default put it anywhere in ranks 275–297 — the gate
   file said 281, the run header said 286, for the same cell.
2. **Record the seed.** The S4 row was sampled at `temperature = 0.7` with no seed set, so it is
   not reproducible even on the same hardware. Set and record `torch.manual_seed`, and report the
   seed in every output header.
3. **Record the decode length.** The S4 row's token count is not in the output; only the gene
   count is. Report prompt tokens, generated tokens and whether generation hit `max_new_tokens`.

Items 1–3 are mechanical and do not need an owner decision; they are listed here so the next gate
commit covers them in one place.

## 7. What the owner is being asked to decide

| | Decision |
|---|---|
| a | Run the section 1 null calibration (~8 h GPU, no graded output), or stop the CellGemma line here |
| b | The section 2 statistic and `alpha = 0.05` at `n = 20` |
| c | The section 3 cap of 10% of the decoder's genes |
| d | The section 4 known answers and the "3 of 4, one must oppose the prior" rule |
| e | Whether to spend a night on the section 5 CPU 16-bit reference |
| f | Whether to extend the essentiality guard to `GATA1` (needed before KA2-01 can be used) |

The abandonment criterion in section 1 is the one worth reading twice: it is written so that the
measurement can end this line of work, rather than being adjusted until it does not.
