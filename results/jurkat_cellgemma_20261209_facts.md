# CellGemma on Jurkat: registered single analysis (2026-12-09)

*Written by a language model (Claude), not by a human. Research only; no clinical claim. The analysis was ordered by the owner on 2026-12-09 (« lance l'analyse Jurkat maintenant »); the entry is in the open pull request #333 (`protocol/AMENDMENTS.md`), not yet merged.*

**Verdict by the owner's threshold: PASS.** On 152 knockdowns (456 rows, 3 decodes each, all complete), the 3-decode CellGemma prediction beats the model's mean shift by `+0.0207` in Pearson r per knockdown (95 % paired bootstrap CI `[+0.0132, +0.0288]`, 10,000 draws, seed 0). It does **not** show a gain over the leave-one-out mean of the measured effects: `+0.0049` (CI `[-0.0064, +0.0172]`).

Rule: `protocol/JURKAT-T4-CELLGEMMA-SIGNATURES.md` (on the branch of `#254`, not on `main`). Command, from the frozen copy on the VM: `python3 -I -B sim/t4_cellgemma_jurkat.py --analyse --out-dir ../out`. The first call failed before reading any row (missing `CELLGEMMA_DIR`); the second ran once. Log: `jurkat_cellgemma_20261209_log.txt`.

## Numbers (from `jurkat_cellgemma_20261209_result.json`)
| Mean Pearson r per knockdown | value |
|---|---|
| CellGemma, 3 decodes | `0.2491` |
| model's mean shift | `0.2284` |
| leave-one-out measured mean | `0.2441` |
| 1 decode / 2 decodes | `0.2408` / `0.2466` |
| wrong-knockdown assignment | `0.2021` |

Reported in the registered order: model minus leave-one-out mean `+0.0049` `[-0.0064, +0.0172]`; model minus wrong knockdown `+0.0470` `[+0.0380, +0.0566]`; gain over the mean shift by number of decodes: 1 decode `+0.0125` `[+0.0054, +0.0201]`, 2 decodes `+0.0183` `[+0.0109, +0.0264]`, 3 decodes `+0.0207` `[+0.0132, +0.0288]` (positive in 56 %, 60 %, 62 % of knockdowns). No memory-headroom breach recorded.

## Reading
- It passes the registered threshold, as the protocol thought plausible. The gain is small (`+0.02` in r), shared by about 62 % of knockdowns, and rises with the number of decodes.
- It does not beat the average of the measured effects of the other knockdowns: the registered expectation ("not expected") held. The prediction carries about what the measured mean carries.
- The Jurkat screen of Nadig 2025 was very probably in the model's training data (protocol, "Labels and limits"): this is not independent evidence of generalisation.
- HepG2 failed the same rule; one pass in two lines is not a general statement.
- Signatures: `jurkat_cellgemma_signatures.npz` (152 knockdowns x 6,449 genes, sha256 `c2a2e6d28d9cc9386a19cc6f295068dbb235b787291a8a9c0dff43ac6d591c27`) kept on the workstation (`/mnt/data/xdev-cache/backups/jurkat_1c60281/analysis_20261209/`) and on the VM; they become the source `jurkat_cellgemma` and are not labelled "not validated" since the verdict is PASS.

## Not done
The T-cell bridge line that uses these signatures (thymus, threshold 0.025) and the other OrgaCell analyses; the blend test. They follow, by the owner's order of GPU use.
