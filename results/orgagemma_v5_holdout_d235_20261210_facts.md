# OrgaGemma v5 (instability features) on 4,675 held-out MSK-MET patients: PASS (+0.029 of within-primary AUROC, better Brier)

*Written 2026-12-10 by a language model (Claude). Not human-checked. Research only, no clinical use.*

- **Rules:** `protocol/ORGAGEMMA-V5-HOLDOUT-PREREG.md`, spec sha256 `9c0f3715…`, checked on disk by the script. Owner registration `#357`; reproduction rule `#360`; sha256 entry `#373`.
- **Code:** `sim/run_d235_holdout.py`, sha256 `99c14530…`, from `main` `b22b2df`. Run once, 2026-12-10 ~14:05 UTC, on CPU, by the main session.
- **Inline reproduction gate:** `PASS` on the 10,655 training patients (AUROC `0.576843`, Brier `0.175755`, `H00` `0.534846`).
- **Data:** MSK-MET `data_clinical_sample.txt` (sha256 `ff04df09…`). There are 4,675 held-out patients, selected by a hash of the patient identifier; no overlap with the `D220` identifiers.

## Verdict (pre-registered, joint criteria): PASS
Within-primary AUROC is the mean over 6 metastatic sites, so that "primary alone" scores 0.5. The bootstrap is paired over held-out patients, with 10,000 draws and seed `20261209`.

| | `H00` (v4 subtype baseline) | `Instability_Only_H20` | difference, 95 % CI |
|---|---|---|---|
| within-primary AUROC | 0.5418 | 0.5710 | **+0.0292 [+0.0199, +0.0386]** |
| mean Brier (6 sites) | 0.17642 | 0.17536 | **−0.00106 [−0.00146, −0.00067]** |
| reliability | 0.00052 | 0.00037 | guard passed |

The AUROC lower bound is above 0, the Brier upper bound is below 0, and the reliability guard passed: `joint_pass = True`.

- **Per site, AUROC of `H20`:** liver 0.612, brain 0.617, lung 0.579, bone 0.551, lymph node 0.547, peritoneum 0.521.
- **Secondary (descriptive):** the 65-gene `Curated_65_H20` model does no better than instability alone. AUROC `+0.0055 [−0.0039, +0.0150]`; Brier worse, `+0.00045 [+0.00002, +0.00088]`. The three instability measures (TMB, FGA, MSI) carry the gain; the curated genes add nothing measurable.

## Reading
- **This is the first held-out confirmation of this line.** The gain is smaller than the preflight expectation (`+0.0429`), as is usual when moving from training to held-out data. It remains well above the detectable effect at 80 % power (`+0.0145`).
- **The effect is modest in absolute terms.** An AUROC near 0.57 within a primary is far from a usable individual prediction.
- **Limits:** one centre (MSK), with a hash split inside it. This is an internal hold-out, not an external validation.
