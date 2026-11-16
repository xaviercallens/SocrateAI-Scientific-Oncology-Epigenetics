#!/usr/bin/env python3
"""EXPLORATOIRE, non pre-enregistre. Ecrit APRES lecture des resultats de
sim/autoresearch_loop.py, pour une seule question : l'ecart entre metrique de
developpement et controle verrouille tient-il au decoupage tire ?
Modele de reference H0 seulement, 20 decoupages par jeu de donnees.
"""
import sys, functools
import numpy as np
sys.path.insert(0, "sim")
import autoresearch_loop as A
print = functools.partial(print, flush=True)

print("jeu        | metrique dev. (H0) : moyenne [min ; max] | -z controle : moyenne [min ; max]"
      " | correlation | controle <= -1,96")
for name in ("colon", "GBSG2", "prostate", "e1684", "veteran"):
    X, T, time, event = A.load(name)
    Xv = X.values
    dv, hv = [], []
    for k in range(20):
        rng = np.random.default_rng(900 + k)
        hold = np.zeros(len(T), bool)
        for a in (0, 1):
            for e in (0, 1):
                idx = np.where((T == a) & (event == e))[0]
                rng.shuffle(idx)
                hold[idx[: int(round(A.HOLDOUT * len(idx)))]] = True
        dev = ~hold
        dv.append(A.dev_metric(A.BASE, Xv[dev], T[dev], time[dev], event[dev]))
        hv.append(-A.holdout_eval(A.BASE, Xv, T, time, event, dev, hold)["z"])
    dv, hv = np.array(dv), np.array(hv)
    print(f"{name:10s} | {dv.mean():+.2f} [{dv.min():+.2f} ; {dv.max():+.2f}]"
          f"            | {hv.mean():+.2f} [{hv.min():+.2f} ; {hv.max():+.2f}]"
          f"      | {np.corrcoef(dv, hv)[0, 1]:+.2f}       | {int(np.sum(hv >= 1.96))}/20")
