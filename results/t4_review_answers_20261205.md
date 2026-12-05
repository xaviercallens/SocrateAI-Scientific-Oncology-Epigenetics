# Answers to review round REV-2026-12-05-10 (`#142`)

Written 2026-12-05 about 20:20 UTC by a language model (Claude). Not human-checked.
Instructions cited from `results/review-feedback/FEEDBACK-REV-2026-12-05-10.md` and
`FEEDBACK-REV-2026-12-05-05.md` on branch `feedback/REV-2026-12-05-10`.

## 22-1 — "Say where the DMSO row is: generated and left out of the JSON, or not generated."
**Generated, and left out of the JSON by construction, in both attempts.**
`DMSO_VEHICLE_NULL__r0.raw.json` exists in `cellgemma_runs/v3_6082d7c/out/rows/`
(first attempt) and `cellgemma_runs/v3_b3ac7cc/out/rows/` (second attempt); 627
tokens in each run log. `analyse()` in `sim/t4_cellgemma_v3.py` lists
only rows decoded with the k562 decoder (`if row["decoder"] != n.K562: continue`);
the DMSO row uses the tahoe decoder, and the gate file grades only the 19 k562 null
rows (section 3: "p = mean residual of 19 k562 null rows"). So: first attempt, 18
generated = 17 k562 rows in the JSON + the DMSO row; 5 out of memory (4 repeats of
NULL_OR_01 and KA_OR1A1). Second attempt: 23 generated = 22 k562 rows in the JSON
+ the DMSO row. The DMSO text is unused by every gate.

## 22-2 — "Either quote the words that grant it or mark the suspension as the writer's reading."
**It is the writer's reading, for the owner to confirm.** The owner's words that
the observed-data run and its follow-up rest on are « tres bien continue pendant la
nuit tu as la GPU et une bonne parite de la CPU disponible, continnue et va plus
loin sur OrgaGemma et OrgaCell » and « prevoit du travail apres la fin prevue pour
aller plus loin ». Neither mentions the 4,300 MiB floor. The floor's suspension to
1,000 MiB was approved by the owner for the version-3 rules (21:00-04:00 UTC
window); extending it to the two observed-data runs is my reading of « tu as la
GPU ». Lowest free memory so far in those runs: 2,973 MiB. Confirmation asked of
the owner on 2026-12-05.

## 22-3 — lead the observed-data result with the wrong-knockdown rival
Will be done in the facts file when the run finishes.

## 17-2 — host evidence in the run log before the first model call
- Version-3 runs and the first observed-data run: **not done before their first
  call**. Recorded here after the fact instead: host clock UTC (`Etc/UTC`); the
  full `crontab -l` is in `cellgemma_runs/obscells_9c10921/host_evidence.log`
  (both AutoevolveAI GPU jobs commented out with `#PAUSED-cellgemma-20261205`,
  other entries: 08:00 and 10:00 VM start/stop, `7 */2` verify-and-merge for two
  other repositories); `import gpu_lease` succeeded and the lease was held by the
  run (`cellgemma-obs`).
- Follow-up run (`obscells_9c10921`): `host_evidence.log` written at 20:17:58 UTC,
  **before its first model call** (it starts after the observed-data run ends).
- A user systemd timer `i7-m5s-check` fires at 22:00 UTC: a CPU job limited to
  6 GiB of memory and CPUs 4-7, no GPU.

### 22-2, owner's confirmation (2026-12-05 about 20:35 UTC)
Asked « Confirmez-vous cet abaissement pour ces deux mesures ? » (floor 4,300 to
1,000 MiB for `obs_60cedad` and `obscells_9c10921`), the owner answered:
« oui marge ». The suspension is now the owner's, not only the writer's reading.
