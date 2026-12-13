#!/usr/bin/env python3
"""Post hoc look after the registered verdicts of the Dama 2025 replay (not registered; changes no verdict).
Written 2026-12-13 by a language model (Claude). Not human-checked.
    python3 -I -B sim/liquid_biopsy_mirna_lung_posthoc.py DATA_DIR OUT.json
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import liquid_biopsy_mirna_lung_replay as L

D = L.load(sys.argv[1])
pos = {m: i for i, m in enumerate(D["mirs"])}
sig = [pos[m] for m in L.SIG]
Xm, ym, _ = L.subset(D, "MUG", ["TUMOR", "CONTROL"])
Xh, yh, _ = L.subset(D, "HUM", ["TUMOR", "CONTROL"])
fm, fh = L.logit_fit(Xm[:, sig], ym), L.logit_fit(Xh[:, sig], yh)
out = {"coef_refit_mug_vs_table_S12_max_abs_diff": float(np.abs(fm[1] - np.array(L.SIG_COEF_MUG)).max()),
       "auc_mug_from_hum_model": L.auc(L.lin(Xm[:, sig], fh), ym),
       "auc_hum_from_mug_model": L.auc(L.lin(Xh[:, sig], fm), yh)}
# is the centre itself readable from the nine miRNAs among controls (batch / population shift)?
Xc = np.vstack([Xm[ym == 0][:, sig], Xh[yh == 0][:, sig]])
yc = np.r_[np.zeros((ym == 0).sum()), np.ones((yh == 0).sum())].astype(int)
out["auc_centre_from_nine_mirnas_controls_only_apparent"] = L.auc(L.lin(Xc, L.logit_fit(Xc, yc)), yc)
# per-miRNA direction of the case-control shift in each centre (signs), signature miRNAs
d = {}
for name, (X, y) in {"MUG": (Xm, ym), "HUM": (Xh, yh)}.items():
    d[name] = [float(np.sign(X[y == 1, j].mean() - X[y == 0, j].mean())) for j in sig]
out["signature_mirna_case_minus_control_sign"] = {"mirnas": L.SIG, **d}
out["signs_same_in_both_centres"] = int(sum(a == b for a, b in zip(d["MUG"], d["HUM"])))
json.dump(out, open(sys.argv[2], "w"), indent=1)
print(json.dumps(out, indent=1))
