# G1d — screening of narrower candidates, result

**Run 2026-11-17**, after `protocol/PREREG-G1d-narrow-candidates.md` (commit
`58eefc4`). Agent reading; not reviewed by a human. Script log for the
prior-art part: `results/lit_screen_g1d_log.txt`. Bibliographic data from
PubMed and PubMed Central.

## Candidate 1 — TET against DNMT3, CpG-density threshold

Bonsu, Laszik, Trinh, Downing, Read et al. 2026, *Biophys J*,
[10.1016/j.bpj.2026.03.013](https://doi.org/10.1016/j.bpj.2026.03.013),
PMID 41814656, open text PMC13351868 (read through keyword extraction of the
Methods and Discussion, not cover to cover).

| Requirement | Finding | Holds |
|---|---|---|
| R1 open text | PubMed Central full text | yes |
| R2 deterministic polynomial form | The paper gives reactions `u ⇌ h ⇌ m` (eq. 5) with site rates `k_u+`, `k_h+`, `k̃_h−`, `k̃_m−`, plus four collaborative reactions `{u+m, h+m, h−u, m−u}` whose rates add a sum over neighbouring sites in state m or u weighted by a distance function (eqs 8–9). The paper itself works with a chemical master equation and a coarse-grained approximation, not with an ODE. The well-mixed mean field of these reactions is a quadratic polynomial system: **our reduction, not the paper's** | yes, with that caveat |
| R3 at most six variables | two independent fractions (u, m; h = 1 − u − m) | yes |
| R4 bistability or switch claimed | bimodal methylation, "ultrasensitive switch"; model "adapted from Haerter et al." where collaboration gives bistability | yes |
| R5 cancer-relevant enzymes | DNMT1, DNMT3A/B, TET1–3 named by the authors | yes |
| R6 no rigorous treatment of that model | The paper computes steady-state distributions numerically (eigenvalue solver). Semantic screen with a probe naming the three-state collaborative mean field: controls pass (Haerter rank 1, candidate paper rank 7, decoys below rank 640); none of the top 30 abstracts states a proof or closed-form bistability region for this model. Neighbouring models not read in full: Sontag, Lorincz, Luebeck 2006 (rank 5), Utsey and Keener 2020 (rank 4) | yes, "not found" |

**Verdict: RETAINED (provisional) as the G2 model.** Human confirmation owed
on two points: the transcription in `program/MODEL.md`, and whether Sontag
et al. 2006 or Utsey and Keener 2020 already cover this mean field.

## Candidate 2 — methylation coupled to nucleosome occupancy

Dodd and Sneppen 2016 (*Phys Rev E*; read as bioRxiv 10.1101/047332v1, pages
1–7). The model is a spatial stochastic simulation: nucleosomes random-walk
on DNA with hard-core exclusion, CpG sites change state when covered. No
low-dimensional deterministic form follows directly. **NOT SUITABLE (R2).**
Opened in the same call as candidate 1, before the outcome of candidate 1
was known; this departs from "one at a time" and changes no verdict.

## Candidate 3 — PRC2 ladder with transcription antagonism

Not opened: candidate 1 is retained.

## Limits

The retained object is a mean-field reduction that the source paper does not
write down. A result about it is a result about that reduction. The distance
dependence, which the paper's fit to data relies on, is dropped. "Not found"
rests on 686 PubMed abstracts and one embedding model.
