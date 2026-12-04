# Observed K562 data, and an OrgaGemma audit, 2026-12-04

Written by a language model (Claude) in an unattended overnight session; not human-checked. A second
model agent re-ran the scripts and tried to refute the claims. Research only. No gate changed.

## 1. Observed data now on the GPU host

Replogle et al. 2022, figshare+ DOI 10.25452/figshare.plus.20029387.v1, CC BY 4.0. Not committed.

| file | MD5 |
|---|---|
| `K562_essential_raw_bulk_01.h5ad` | `8321d5d3ffc99db2a5c71edca4189735` |
| `K562_gwps_raw_bulk_01.h5ad` | `4570b53c9d62ff6df281e622f0350060` |

This makes section 4b of the V2 proposal ("this host has no observed perturbation responses") out of
date. The proposal text is left as it is; an amendment is the owner's.

## 2. The shipped mean-shift baseline against observed data

`sim/score_pearson_delta.py` (14 synthetic tests; needs `h5py`). Pearson delta, mean over
perturbations, all shared genes:

| screen | perturbations | genes | mean shift |
|---|---|---|---|
| essential | 2,057 | 7,631 | 0.201 (sem 0.004) |
| genome-wide | 9,866 | 7,389 | 0.062 (sem 0.001) |

`KLF1` 0.198 (157 cells), `TAL1` 0.274 (408 cells), `GATA1` 0.380 (46 cells), genome-wide screen.

**Not a reproduction of the model card's numbers**: bulk rather than micro-pseudobulk averaging, a
different perturbation list and gene space, and unknown overlap with CellGemma's training data.
**No CellGemma prediction has been scored.**

## 3. Pinned knowledge-graph file

`kg_sentences.json` in the pinned model directory: 30,786,275 bytes, sha256
`789851c4a58e60f2affce93b10bcafddb6b30000aeba1f62714a02afd1e697d3`. One relation only
("functional", unsigned). Its source was not found in the model README.

## 4. OrgaGemma audit

Scripts `sim/orgagemma_*.py`, outputs `results/orgagemma_*_20261204.json`.

- **Knowledge-graph edges** are present far above degree-matched chance: D26 23/23 against a mean of
  0.22; D27 37/40 in either gene's own sentence against 0.45 (33/40 in both). Presence validates
  neither a ligand-receptor pair nor a sign.
- **Metastatic-site ranking**: Spearman over the sinks is the same when the organ score is replaced
  by 1. The agreement comes from the tropism weights, largely derived from MSK-MET, the data they
  are compared with.
- **Histology**: the oesophagus and liver comparators do not match the modelled histology. The
  "strict" peritoneum mapping was chosen after seeing data.
- **The lattice cannot be re-run**: its scripts were not found.
- **A simple rival, a knowledge-graph neighbour lookup** on 1,876 essential-screen knockdowns:
  residual correlation 0.305 above the scrambled-sentence control (95 % bootstrap 0.293 to 0.318);
  raw r 0.355 against 0.236 for mean shift. But its squared error beats mean shift on only 44 % of
  targets and its median error is worse. It needs measured neighbour knockdowns in the same line,
  the graph's provenance is unknown (possible circularity), and the bootstrap ignores dependence
  within protein complexes. With large gene families removed (chosen after seeing results): 0.246.
- **It is not usable as a graded rival for the v2 knockdowns** as they stand: in the essential
  screen `KLF1` has 4 measured neighbours, `TAL1` 1, `OR1A1` 0.

## 5. Blinding

This session has looked at observed values for the `KLF1` and `TAL1` marker genes. It should not be
the one to choose new known answers, and any gate change that uses those values must say so.
