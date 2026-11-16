"""
d6_auc.py — G0' teste sans direction imposee.

d5 a echoue pour une raison instructive : le test a un echantillon compare les
donnees observees a une permutation qui detruit TOUTE structure. Or du bruit
isotrope est maximalement degenere (lambda2/lambda1 proche de 1), exactement
comme un cercle. Le comparateur spectral ne peut donc pas etre evalue contre ce
nul : sa direction de test n'est pas definie.

Le bon plan experimental pour la question de SPECIFICITE ne compare pas au
bruit mais aux DEUX FORMES DE STRUCTURE entre elles : une statistique separe-t-
elle les jeux « cycle » des jeux « gradient lineaire » ? On mesure donc l'aire
sous la courbe ROC (AUC) pour cette separation, qui ne depend d'aucune direction
choisie a l'avance : 0,5 = aucun pouvoir discriminant, 1,0 = separation
parfaite, 0,0 = separation parfaite en sens inverse (tout aussi utile).

C'est le test que le verrou G0' aurait du specifier.
"""
import json
import numpy as np
from sklearn.metrics import roc_auc_score
exec(open('d5_spectral_template.py').read().split('N_CELLS, N_GENES, N_CYC')[0])

N_CELLS, N_GENES, N_CYC, N_SIM = 400, 1500, 120, 40

def stats_for(struct, amp, rng):
    C = simulate_sc(N_CELLS, N_GENES, N_CYC, amp, rng, structure=struct)
    depth = np.log(np.maximum(C.sum(axis=0), 1.0))
    P = sc_normalize(C, depth=depth)
    return {**topo_stats(P, rng), **baseline_stats(P)}

print("=" * 92)
print("D6 — SEPARATION CYCLE vs GRADIENT LINEAIRE (AUC, sans direction imposee)")
print(f"  {N_SIM} jeux par condition. AUC 0,5 = aucun pouvoir discriminant ;")
print("  |AUC - 0,5| grand = la statistique distingue les deux FORMES de structure.")
print("=" * 92)

rng = np.random.default_rng(606060)
cyc, lin = [], []
for _ in range(N_SIM):
    cyc.append(stats_for("cycle", 1.2, rng))
    lin.append(stats_for("linear", 1.2, rng))

y = np.array([1] * N_SIM + [0] * N_SIM)
rows = []
print(f"  {'statistique':>22} {'type':>6} {'AUC':>8} {'|AUC-0,5|':>11}")
print("  " + "-" * 52)
for k in ALL:
    v = np.array([d[k] for d in cyc] + [d[k] for d in lin])
    if np.allclose(v, v[0]):
        auc = 0.5
    else:
        auc = float(roc_auc_score(y, v))
    kind = "ATD" if k in TOPO else "ref"
    rows.append({"stat": k, "topo": k in TOPO, "auc": auc,
                 "discrimination": abs(auc - 0.5)})
    print(f"  {k:>22} {kind:>6} {auc:>8.3f} {abs(auc-0.5):>11.3f}")

json.dump(rows, open("d6_auc.json", "w"), indent=1)
best_t = max(r["discrimination"] for r in rows if r["topo"])
best_b = max(r["discrimination"] for r in rows if not r["topo"])
se = np.sqrt(1/(12*N_SIM))
print("=" * 92)
print(f"  meilleure ATD        : {best_t:.3f}")
print(f"  meilleure reference  : {best_b:.3f}")
print(f"  ecart {best_t-best_b:+.3f}  (erreur-type approx. {se:.3f})")
if best_t - best_b > 2*se:
    print("  -> G0' FRANCHI : un descripteur topologique distingue les deux formes")
    print("     mieux que toute reference sans topologie.")
elif best_b - best_t > 2*se:
    print("  -> G0' ECHOUE : une reference sans topologie fait mieux.")
else:
    print("  -> AUCUN AVANTAGE DEMONTRABLE (non-superiorite).")
print("=" * 92)
