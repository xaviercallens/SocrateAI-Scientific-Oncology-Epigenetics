"""
check_statements_v2.py — test de falsification des enonces AJOUTES en v2
(§5bis du fichier Lean). Complete check_statements.py, qui couvre la v1.

Ne remplace pas la verification par le noyau Lean.
"""
import math
import random

random.seed(20261026)
res = {}

# --- sqrt_not_lipschitz : pour tout K>0, x=1/(4K^2), y=0 viole la borne -------
fails = 0
margins = []
for _ in range(50000):
    K = math.exp(random.uniform(-8, 8))          # K sur 7 ordres de grandeur
    x = 1.0 / (4 * K * K)
    y = 0.0
    lhs = K * abs(x - y)                          # = 1/(4K)
    rhs = abs(math.sqrt(x) - math.sqrt(y))        # = 1/(2K)
    if not (lhs < rhs):
        fails += 1
    margins.append(rhs / lhs if lhs > 0 else float("inf"))
res["sqrt_not_lipschitz (temoin explicite)"] = fails
res["  ratio rhs/lhs attendu = 2.0, observe"] = round(sum(margins) / len(margins), 9)

# --- sqrt_holder_half : |sqrt x - sqrt y| <= sqrt|x-y| -------------------------
fails = 0
tight = 0
for _ in range(200000):
    scale = math.exp(random.uniform(-10, 10))
    x = abs(random.gauss(0, 1)) * scale
    y = abs(random.gauss(0, 1)) * scale
    lhs = abs(math.sqrt(x) - math.sqrt(y))
    rhs = math.sqrt(abs(x - y))
    if lhs > rhs * (1 + 1e-12) + 1e-15:
        fails += 1
    if abs(lhs - rhs) < 1e-9 * max(rhs, 1e-12):
        tight += 1
res["sqrt_holder_half"] = fails
# cas d'egalite : y = 0 (ou x = 0) => |sqrt x| = sqrt|x|. La borne est atteinte.
eq_check = abs(abs(math.sqrt(7.0) - 0.0) - math.sqrt(abs(7.0 - 0.0))) < 1e-12
res["  borne atteinte en y=0 (donc optimale)"] = eq_check

# --- corrToDistAbs_lipschitz : |(1-|r|)-(1-|s|)| <= |r-s| ----------------------
fails = 0
for _ in range(200000):
    r = random.uniform(-1, 1)
    s = random.uniform(-1, 1)
    if abs((1 - abs(r)) - (1 - abs(s))) > abs(r - s) + 1e-12:
        fails += 1
res["corrToDistAbs_lipschitz"] = fails

# --- consequence pratique : amplification sur la plage transcriptomique --------
# Pour rho proche de 1, quelle perturbation la racine produit-elle ?
print("=" * 74)
print("TEST DE FALSIFICATION — enonces ajoutes en v2 (§5bis)")
print("=" * 74)
for k, v in res.items():
    print(f"  {k:48s} : {v}")
print("-" * 74)
print("  Consequence pratique — perturbation eps = 0,001 vers le BAS depuis rho")
print("  (vers le bas : jamais tronquee a 1, donc comparaison honnete)")
print(f"  {'rho':>8} {'1-rho':>12} {'sqrt(2(1-rho))':>16} {'amplification':>15}")
eps = 0.001
for rho in [0.90, 0.99, 0.999, 0.99999, 0.9999999]:
    lin = eps
    a = math.sqrt(2 * (1 - rho))
    b = math.sqrt(2 * (1 - (rho - eps)))
    print(f"  {rho:>8.7f} {lin:>12.6f} {abs(a-b):>16.6f} {abs(a-b)/lin:>14.1f}x")
print("-" * 74)
ok = all(res[k] == 0 for k in
         ["sqrt_not_lipschitz (temoin explicite)", "sqrt_holder_half",
          "corrToDistAbs_lipschitz"])
print("  ENONCES v2 :", "AUCUN CONTRE-EXEMPLE" if ok else "*** FALSIFIE ***")
print("=" * 74)
