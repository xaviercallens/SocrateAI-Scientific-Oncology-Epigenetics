"""
label_concordance.py — l'etiquette verbale suit-elle une echelle commune ?

Le pilote avait releve, sur 15 lignes, que l'adjectif annonce ne correspond pas
toujours a la bande modale de l'estimation ponctuelle. Ce script refait le
compte sur le corpus poole (40 articles), avec une table de correspondance
FIXEE ICI, avant calcul.

Correspondance adjectif -> bande (seuils modaux 0,50 / 0,70) :
  forte   : strong, strongly, strongest, good, very good, high, highly,
            well correlated
  moderee : moderate, moderately, modest, medium
  faible  : weak, weakly, low, low-strength, poor, poorly, no strong evidence
  hors analyse : NR, uncertain, stronger, moderate to strong (ni l'un ni l'autre)
"""
import os
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data",
                    "determinacy_rows_pooled.psv")
MAP = {}
for w in ("strong", "strongly", "strongest", "good", "very good", "high",
          "highly", "well correlated"):
    MAP[w] = "forte"
for w in ("moderate", "moderately", "modest", "medium"):
    MAP[w] = "moderee"
for w in ("weak", "weakly", "low", "low-strength", "poor", "poorly",
          "no strong evidence"):
    MAP[w] = "faible"


def band(x):
    return "faible" if x < 0.50 else ("moderee" if x < 0.70 else "forte")


rows = []
with open(DATA, encoding="utf-8") as f:
    hdr = f.readline().rstrip("\n").split("|")
    for ln in f:
        if ln.strip():
            rows.append(dict(zip(hdr, ln.rstrip("\n").split("|"))))

used, skipped, mism = 0, [], []
grid = {}
for r in rows:
    lab = r["verbal_label"].strip().lower()
    if lab not in MAP:
        skipped.append((r["label"], r["verbal_label"]))
        continue
    est = float(r["estimate"])
    r2 = est ** 2 if r["statistic_type"].strip() == "r" else est
    used += 1
    key = (MAP[lab], band(r2))
    grid[key] = grid.get(key, 0) + 1
    if MAP[lab] != band(r2):
        mism.append((r["label"], r["verbal_label"], r["statistic_type"], est, r2))

print(f"articles du corpus poole            : {len(rows)}")
print(f"avec adjectif classable             : {used}")
print(f"hors analyse (pas d'adjectif classable) : {len(skipped)}")
for s in skipped:
    print(f"    {s[0]:20s} '{s[1]}'")
print()
print("adjectif annonce (lignes) x bande modale du R2 ponctuel (colonnes)")
print(f"{'':10s}{'faible':>8s}{'moderee':>9s}{'forte':>7s}")
for a in ("faible", "moderee", "forte"):
    print(f"{a:10s}" + "".join(f"{grid.get((a, b), 0):>8d}" for b in
                               ("faible", "moderee", "forte")))
print()
print(f"discordances : {len(mism)}/{used} ({100*len(mism)/used:.0f} %)")
for m in mism:
    print(f"    {m[0]:20s} annonce '{m[1]}'  {m[2]}={m[3]}  R2={m[4]:.2f} -> {band(m[4])}")
n_r = sum(1 for m in mism if m[2] == "r")
print(f"\n  dont estimation rapportee comme correlation r : {n_r}/{len(mism)}")
print("  (un adjectif pose sur r n'est pas un adjectif pose sur R2 : r = 0,80")
print("   se lit 'forte' comme correlation et 'moderee' comme variance expliquee)")
