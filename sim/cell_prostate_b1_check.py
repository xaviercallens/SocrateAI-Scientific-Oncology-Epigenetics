#!/usr/bin/env python3
"""E19, post-hoc check of line B1 (after the run; see protocol/AMENDMENTS.md).

In the registered script the expected number of men with a prostate cancer in 2007-2014 is computed at the age
of DIAGNOSIS for the men who have one, instead of the age at the examination: the expected count is too low,
and the table "examined at" sorts those men by age at diagnosis. This script rebuilds the same men, refits the
same three numbers on 1999-2006, and computes the expected count at the age at the examination for everyone.

    python3 -P sim/cell_prostate_b1_check.py POOL_DIR > results/cell_prostate_b1_check_log.txt
"""
import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cell_level_model as c17  # noqa: E402
from cell_weight_prostate import N_BOOT, SEED, Hcum, fit, rd, sub  # noqa: E402


def main() -> int:
    warnings.filterwarnings("ignore")
    from mechanistic_model_v2 import years_smoked
    from pooled_risk_factors import WAVES
    d = Path(sys.argv[1])
    rng = np.random.default_rng(SEED)
    parts = []
    for i, (label, suf, *_) in enumerate(WAVES):
        x = rd(d, f"DEMO{suf}", ["RIDAGEYR", "RIAGENDR"]).join(rd(d, f"MCQ{suf}", ["MCQ220", "MCQ230A", "MCQ230B", "MCQ230C", "MCQ230D", "MCQ240U"]))
        x = x.join(rd(d, f"SMQ{suf}", ["SMQ020", "SMQ040"]))
        x["wave"] = i
        parts.append(x)
    m = pd.concat(parts)
    m = m[~m.index.duplicated()]
    m["dur"] = years_smoked(d, WAVES).reindex(m.index)
    m["start"] = c17.age_started(d, WAVES).reindex(m.index)
    m = m[(m["RIAGENDR"] == 1) & (m["RIDAGEYR"] >= 20) & m["MCQ220"].isin([1, 2])].copy()
    age = m["RIDAGEYR"].to_numpy(float)
    pc = ((m[["MCQ230A", "MCQ230B", "MCQ230C", "MCQ230D"]] == 30).any(axis=1) & (m["MCQ220"] == 1)).to_numpy()
    adx = m["MCQ240U"].where((m["MCQ240U"] >= 20) & (m["MCQ240U"] <= 85)).to_numpy(float)
    smoker = (m["dur"] > 0).to_numpy()
    startv = m["start"].to_numpy(float)
    ok = ~(pc & (np.isnan(adx) | (adx > age))) & m["dur"].notna().to_numpy() & ~(smoker & np.isnan(startv))
    m, age, pc, adx = m[ok], age[ok], pc[ok], adx[ok]
    early = (m["wave"] <= 3).to_numpy()
    D = {"male": np.zeros(len(m)), "t1": np.where(pc, np.minimum(adx + 0.5, age + 0.5), age + 0.5), "e": pc.astype(float), "exam": age + 0.5}
    De, Dl = sub(D, early), sub(D, ~early)
    best = None
    for g0, lr0 in ((0.12, -0.9), (0.2, -4.0), (0.3, -8.0)):
        th, nl = fit(De, [], np.array([lr0, 0.0, np.log(g0), np.log(1e-6), 0.0, np.log(3.0)]), free=[0, 2, 3], like="birth")
        if best is None or nl < best[1]:
            best = (th, nl)
    th0, n0 = best
    print("POST-HOC CHECK OF E19 LINE B1: expected count computed at the age at the examination for every man")
    print(f"  men {len(m)}, prostate cancers {int(pc.sum())} ; fitting waves {int(early.sum())} men, {int(De['e'].sum())} ; later waves {int((~early).sum())} men, {int(Dl['e'].sum())}")
    print(f"  refit on 1999-2006: g = {np.exp(th0[2]):.3f} per year, log-likelihood {-n0:.2f} (registered log: 0.227, -1776.74)")
    for label, Dx in (("2007-2014 (read)", Dl), ("1999-2006 (fitted)", De)):
        P = 1 - np.exp(-Hcum(th0, Dx["exam"], Dx, []))
        bs = []
        for _ in range(N_BOOT):
            i = rng.integers(0, len(P), len(P))
            bs.append(Dx["e"][i].sum() / P[i].sum())
        lo, hi = np.percentile(bs, [2.5, 97.5])
        print(f"  {label}: {int(Dx['e'].sum())} observed, {P.sum():.1f} expected ; ratio {Dx['e'].sum() / P.sum():.3f} [{lo:.3f}, {hi:.3f}]")
        ag = Dx["exam"] - 0.5
        for lab, mk in (("under 60", ag < 60), ("60 to 69", (ag >= 60) & (ag < 70)), ("70 to 79", (ag >= 70) & (ag < 80)), ("80 or more", ag >= 80)):
            print(f"      examined at {lab.ljust(10)} {int(Dx['e'][mk].sum()):4d} observed ; {P[mk].sum():6.1f} expected")
    return 0


if __name__ == "__main__":
    sys.exit(main())
