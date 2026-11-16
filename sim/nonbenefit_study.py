#!/usr/bin/env python3
"""Verdict pre-enregistre de l'etude 'non-benefice' (protocol/PREREG-nonbenefit.md).

Usage : python3 sim/nonbenefit_study.py [data/nonbenefit_rows.psv]
"""
import csv, sys

path = sys.argv[1] if len(sys.argv) > 1 else "data/nonbenefit_rows.psv"
rows = list(csv.DictReader(open(path, encoding="utf-8"), delimiter="|"))
scr = list(csv.DictReader(open("data/nonbenefit_screening.psv", encoding="utf-8"),
                          delimiter="|"))


def classify(lo, hi, m):
    if lo >= m:
        return "non-benefice determine"
    if hi < 1:
        return "benefice present"
    return "indetermine"


print("TRI")
codes = {}
for r in scr:
    key = r["code"] or "eligible"
    codes[key] = codes.get(key, 0) + 1
print(f"  {len(scr)} notices ; " + " ; ".join(f"{k} : {v}" for k, v in sorted(codes.items())))

for label in ("primary", "seen"):
    sub = [r for r in rows if r["set"] == label]
    name = "ENSEMBLE PRIMAIRE (non vu avant enregistrement)" if label == "primary" \
        else "DEJA VUS AVANT ENREGISTREMENT (hors decompte)"
    print()
    print(name)
    for r in sub:
        lo, hi = float(r["ci_low"]), float(r["ci_high"])
        cls = " | ".join(f"M={m:.2f}: {classify(lo, hi, m)}" for m in (0.70, 0.80, 0.90))
        print(f"  {r['first_author']} {r['year']} ({r['trial']}, n={r['n_subgroup']}) "
              f"{r['ratio']} ({r['ci_low']}-{r['ci_high']}) ; texte : {r['verbal']}")
        print(f"      {cls}")
    for m in (0.70, 0.80, 0.90):
        k = sum(classify(float(r["ci_low"]), float(r["ci_high"]), m) == "indetermine"
                for r in sub)
        print(f"  marge {m:.2f} : {k}/{len(sub)} indetermines")

prim = [r for r in rows if r["set"] == "primary"]
n = len(prim)
k = sum(classify(float(r["ci_low"]), float(r["ci_high"]), 0.80) == "indetermine" for r in prim)
print()
print("VERDICT PRE-ENREGISTRE (marge principale 0,80)")
if n < 8:
    print(f"  n eligible = {n} < 8  ->  INSUFFISANT.")
    print("  Aucune affirmation generale, ni dans un sens ni dans l'autre.")
    print("  Consequence fixee d'avance : la formulation de la note IV est ramenee")
    print("  aux seuls cas examines.")
else:
    share = k / n
    v = "corrobore" if share >= 0.60 else ("ambigu" if share >= 0.40 else "prediction refutee")
    print(f"  n = {n}, indetermines = {k} ({100*share:.0f} %)  ->  {v}")
