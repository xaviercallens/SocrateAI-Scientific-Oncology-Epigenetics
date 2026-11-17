# The G2 model — transcription and reduction

**Written 2026-11-17** by a language model. **Not checked by a human; this
check is a gate** before any claim is made about the published model.
Status of the model choice: retained, provisional (`results/g1d_narrow_candidates.md`).

## Source

Bonsu, Laszik, Trinh, Downing, Read et al. 2026, *Biophysical Journal*,
doi 10.1016/j.bpj.2026.03.013, PubMed Central PMC13351868, section
"Mathematical model description and fitting to data". The model is stated
there as adapted from Haerter et al. 2014 (doi 10.1093/nar/gkt1235).

## What the source states

Each CpG site is unmethylated (u), hemimethylated (h) or methylated (m).

- Standard reactions (source eq. 5): `u ⇌ h ⇌ m`, with site rates
  `k_u+` (u → h), `k_h+` (h → m), `k̃_h−` (h → u), `k̃_m−` (m → h). The tilde
  rates include passive loss at replication (`k̃_m− = k_m− + 1/N_t`,
  `k̃_h− = k_h− + 1/(2 N_t)`).
- Collaborative reactions `{u+m, h+m, h−u, m−u}`: a methylating step is
  helped by nearby sites in state m, a demethylating step by nearby sites in
  state u. Source eq. 8: total rate of u → h at site i is
  `k_u+ + Σ_{j≠i} f_m(d_j) · k_u+m · δ_j^m`; eq. 9 likewise for h → u with
  `f_u` and `k_h−u`; "and so on" for the other two.
- Distance functions `f_m(d) = exp(−d/λ_m)`, `f_u(d) = exp(−d/λ_u)`.
- The source solves a chemical master equation numerically. It writes no ODE.

## Our reduction (not in the source)

Well-mixed mean field: every site feels the average state of the others, the
distance functions are absorbed into effective collaborative constants, and
fractions `u, h, m ≥ 0`, `u + h + m = 1` replace site counts. Writing

| Symbol here | Source | Reaction |
|---|---|---|
| k1 | `k_u+` | u → h, standard |
| a | `k_u+m` × mean of `f_m` × number of neighbours | u → h, helped by m |
| k2 | `k_h+` | h → m, standard |
| b | `k_h+m` × same factor | h → m, helped by m |
| k3 | `k̃_h−` | h → u, standard |
| c | `k_h−u` × mean of `f_u` × number of neighbours | h → u, helped by u |
| k4 | `k̃_m−` | m → h, standard |
| d | `k_m−u` × same factor | m → h, helped by u |

the equations are, with `h = 1 − u − m`:

    du/dt = (k3 + c·u)·h − (k1 + a·m)·u
    dm/dt = (k2 + b·m)·h − (k4 + d·u)·m

All eight constants are non-negative. The right-hand sides are polynomials
of degree two in (u, m) and **linear in the eight constants**, which is what
makes exact rational certificates cheap: fixing rational steady states gives
linear equations for the constants.

## What a reader should check

1. That the four standard and four collaborative reactions above are those
   of the source, with the right direction and the right helper state.
2. That nothing in the source makes the well-mixed limit meaningless for the
   question asked (the source's own conclusions depend on distance).
3. That no earlier paper analyses this same mean field exactly (candidates:
   Sontag, Lorincz, Luebeck 2006; Utsey and Keener 2020; supplements of
   Haerter et al. 2014 and Lövkvist et al. 2016).

## What this model is not

Not fitted to data here; parameter values used later are chosen for exact
arithmetic, not for biological realism. Not a model of a tumour.
