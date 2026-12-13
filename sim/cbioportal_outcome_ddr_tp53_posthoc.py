#!/usr/bin/env python3
"""POST HOC (after the verdicts of the registered run; changes no verdict). Written 2026-12-13 by a language model (Claude). Not human-checked.
Among patients with a proxy-DDR mutation: TP53 mutated vs wild type, Cox adjusted for drug type, histology and TMB; and the same unadjusted.
    python -I -B sim/cbioportal_outcome_ddr_tp53_posthoc.py DATA_DIR
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cbioportal_outcome_ddr_tp53_replay as m

samp, pat, muts, common = m.load(sys.argv[1])
rows = m.select(samp, pat)
ms = [muts.get(r["sample"], set()) & common for r in rows]
t = np.array([r["time"] for r in rows]); e = np.array([r["event"] for r in rows]); tmb = np.array([r["tmb"] for r in rows])
tp53 = np.array(["TP53" in x for x in ms]); oth = np.array([any(g in x for g in m.DDR_PROXY) for x in ms])
k = oth
lv, Xd = m.design_drug(rows)
hist = np.column_stack([[float(r["hist"] == h) for r in rows] for h in ("LUSC", "OTHER")])
X = np.column_stack([tp53.astype(float), Xd, hist, tmb])[k]
print("n DDR+ =", int(k.sum()), " TP53+ =", int(tp53[k].sum()))
print("TP53 vs wt among DDR+, unadjusted HR (CI) p:", m.hr_ci(m.cox(t[k], e[k], tp53[k].astype(float))))
print("TP53 vs wt among DDR+, adjusted drug+histology+TMB HR (CI) p:", m.hr_ci(m.cox(t[k], e[k], X)))
print("TMB median, TP53+ vs TP53- among DDR+:", float(np.median(tmb[k & tp53])), float(np.median(tmb[k & ~tp53])))
print("TMB median by class: ref %.2f TP53only %.2f DDRonly %.2f both %.2f" % tuple(float(np.nanmedian(tmb[s])) for s in (~(tp53 | oth), tp53 & ~oth, ~tp53 & oth, tp53 & oth)))
