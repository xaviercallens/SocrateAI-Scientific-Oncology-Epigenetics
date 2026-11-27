#!/usr/bin/env python3
"""S3 round 2: two placebo-controlled aspirin trials as held-out sources (ASCEND, WHS), and ONE detection form (D) calibrated on JPPP.

    python3 -P sim/s3_round2.py --selftest
    python3 -P sim/s3_round2.py --predict > results/s3_round2_predictions_log.txt     # before any extraction
    python3 -P sim/s3_round2.py --read results/s3_round2_extracted.json > results/s3_round2_read_log.txt   # once

Plan and rule: results/s3_round2_plan.md. Deterministic; reads only results/s3_seer_survival.json (seen input) and, with --read, the extraction file.
Forms:
  F1  C2, aspirin = one multiplier on g (x0.418, frozen), time to death from SEER (empirical, frozen). Same as the JPPP test (C-080).
  D   F1 plus earlier diagnosis in the aspirin arm: a fraction delta of cancers whose diagnosis would fall at time u >= 0 is diagnosed at max(u - L, 0)
      (lead time L, declared 2 years; 1 and 3 as sensitivity). Death times are unchanged (only the label moves). delta is calibrated on the JPPP
      new-cancer HR 1.24 (seen, C-080) at L, and frozen. A delta above 1 means D cannot reach JPPP at that L.
All numbers fitted or calibrated here are seen; the held-out targets are ASCEND and WHS only. Not a statement about any person; no dose, no use.
"""
import sys
import json
from pathlib import Path
import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gt3_aspirin_prediction as G     # noqa: E402
import s3_survival_aspirin as S        # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
C8 = G.calibrate(0.76, 5.0, 8)
SEER = json.loads((ROOT / "results/s3_seer_survival.json").read_text())
_, _, FSEER = S.seer_m(SEER["periods"]["1990-1994"])
CDF = S.cdf_emp(FSEER)

# Trial designs (declared from the blind selection report; ages are a uniform grid matching the reported mean)
DESIGNS = {
    "JPPP":   {"ages": np.arange(60.0, 81.5, 1.0), "male": 0.42, "W": 5.0, "Ws": (4.0, 6.5), "dose": 1.0},
    "ASCEND": {"ages": np.arange(46.0, 80.5, 1.0), "male": 0.626, "W": 7.4, "Ws": (6.0, 8.5), "dose": 1.0},
    "WHS":    {"ages": np.arange(45.0, 65.5, 1.0), "male": 0.0, "W": 10.3, "Ws": (9.0, 11.5), "dose": 1.0},
}
JPPP_T1 = 1.24
LS = (2.0, 1.0, 3.0)


def counts(c, ages, wmale, W, dt=S.DT):
    """Per-bin diagnoses after randomisation over [0, W], both arms."""
    edges = np.arange(0.0, W + 1e-9, dt)
    out = {}
    for tr in (True, False):
        cumv = np.zeros(len(edges))
        for male, wt in ((1.0, wmale), (0.0, 1 - wmale)):
            if wt == 0:
                continue
            for i, t in enumerate(edges):
                cumv[i] += wt * G.cum(c, male, ages, t, 0.0, tr).sum()
        out[tr] = np.diff(cumv)
    return 0.5 * (edges[1:] + edges[:-1]), out[True], out[False]


def predict(name, delta=0.0, L=2.0, W=None, c=C8):
    """(incidence ratio, cancer-death ratio among cancers diagnosed after randomisation) for trial `name` under D(delta, L); delta 0 = F1."""
    d = DESIGNS[name]
    W = d["W"] if W is None else W
    mid, iT, iC = counts(c, d["ages"], d["male"], W + L)
    inW = mid < W
    # D: a fraction delta of aspirin-arm diagnoses at u in [0, W + L) moves to max(u - L, 0); counted if the new time is < W
    nT = (1 - delta) * iT[inW].sum() + delta * iT[np.maximum(mid - L, 0) < W].sum()
    ir = nT / iC[inW].sum()
    p = CDF(W - mid[inW])          # death times unchanged by D
    dr = (iT[inW] * p).sum() / (iC[inW] * p).sum()
    return ir, dr


def calibrate_delta(L):
    f = lambda dl: predict("JPPP", dl, L)[0] - JPPP_T1
    return brentq(f, 0.0, 1.0) if f(1.0) > 0 else float("nan")


def selftest():
    ok = []
    a = predict("JPPP", 0.0)
    b = S.jppp_predict(C8, CDF, 5.0)
    ok.append(abs(a[0] - b[0]) < 1e-9 and abs(a[1] - b[1]) < 1e-9)
    print(f"selftest (a) F1 here = the frozen JPPP prediction of C-080 ({a[0]:.3f}/{a[1]:.3f} vs {b[0]:.3f}/{b[1]:.3f}): {ok[-1]}")
    ok.append(abs(predict("ASCEND", 0.0, c=1e-9)[0] - 1) < 1e-9 and abs(predict("ASCEND", 0.5, L=0.0, c=1e-9)[0] - 1) < 1e-9)
    ok.append(predict("WHS", 0.3, c=1e-9)[0] > 1 and abs(predict("WHS", 0.3, c=1e-9)[1] - 1) < 1e-9)
    print(f"selftest (b) no effect -> 1; lead time 0 -> no change; D raises incidence only, not deaths: {all(ok[-2:])}")
    dl = calibrate_delta(2.0)
    ok.append(np.isnan(dl) or abs(predict("JPPP", dl, 2.0)[0] - JPPP_T1) < 1e-6)
    ok.append(predict("JPPP", 0.2, 3.0)[0] > predict("JPPP", 0.2, 1.0)[0])
    print(f"selftest (c) delta calibration reproduces 1.24 on JPPP; a longer lead time gives a larger excess: {all(ok[-2:])}")
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


def do_predict():
    print("S3 ROUND 2 PREDICTIONS (before any extraction of ASCEND or WHS). Ratios aspirin / placebo over the trial follow-up W.")
    print(f"  F1: g x{np.exp(-C8):.3f}, SEER empirical time to death. D: + earlier diagnosis, delta calibrated on JPPP new-cancer HR {JPPP_T1} (seen)")
    for L in LS:
        dl = calibrate_delta(L)
        print(f"\n  lead time L {L:.0f} y: delta = " + (f"{dl:.3f}" if dl == dl else "NOT REACHABLE (above 1)"))
    for name in ("ASCEND", "WHS"):
        d = DESIGNS[name]
        print(f"\n{name}: ages {d['ages'][0]:.0f}-{d['ages'][-1]:.0f} (mean {d['ages'].mean():.1f}), men {d['male']:.3f}, follow-up {d['W']} y (sensitivity {d['Ws']})")
        for W in (d["W"],) + d["Ws"]:
            f1 = predict(name, 0.0, W=W)
            parts = [f"F1 inc {f1[0]:.3f} death {f1[1]:.3f}"]
            for L in LS:
                dl = calibrate_delta(L)
                if dl == dl:
                    v = predict(name, dl, L, W=W)
                    parts.append(f"D(L {L:.0f}) inc {v[0]:.3f} death {v[1]:.3f}")
            print(f"  W {W:4.1f} : " + " ; ".join(parts))
    return 0


def do_read(path):
    js = json.loads(Path(path).read_text())
    print("S3 ROUND 2 HELD-OUT READ (once; predictions and rule frozen before extraction)")
    res = {}
    for name in ("ASCEND", "WHS"):
        e = js[name]
        T = {k: (None if e[k] is None or e[k].get("value") is None else (e[k]["value"], e[k]["lo"], e[k]["hi"])) for k in ("new_cancer", "cancer_death")}
        print(f"\n{name}: new cancers {T['new_cancer']} ; cancer death {T['cancer_death']}")
        d = DESIGNS[name]
        for form in ["F1"] + [f"D(L {L:.0f})" for L in LS]:
            cnt = []
            for W in (d["W"],) + d["Ws"]:
                if form == "F1":
                    v = predict(name, 0.0, W=W)
                else:
                    L = float(form.split()[1].rstrip(")"))
                    dl = calibrate_delta(L)
                    if dl != dl:
                        cnt = None
                        break
                    v = predict(name, dl, L, W=W)
                k = [T[t][1] <= x <= T[t][2] for t, x in zip(("new_cancer", "cancer_death"), v) if T[t] is not None]
                cnt.append((sum(k), len(k)))
            if cnt is None:
                print(f"  {form}: not reachable on JPPP, not judged")
                continue
            res[(name, form)] = cnt
            print(f"  {form}: inside at central W {cnt[0][0]} of {cnt[0][1]} ; at sensitivity W {[x[0] for x in cnt[1:]]}" + (" FRAGILE" if len({x[0] for x in cnt}) > 1 else ""))
        nul = [T[t][1] <= 1.0 <= T[t][2] for t in T if T[t] is not None]
        print(f"  null ratio 1.0 inside all reported intervals: {all(nul)}" + (" -> NOT SEPARATED FROM NO EFFECT for any form inside" if all(nul) else ""))
    print("\nVERDICT (rule of results/s3_round2_plan.md)")
    for form in ["F1"] + [f"D(L {L:.0f})" for L in LS]:
        if ("ASCEND", form) not in res:
            continue
        passes = [res[(n, form)][0][0] == res[(n, form)][0][1] for n in ("ASCEND", "WHS")]
        print(f"  {form}: passes ASCEND {passes[0]}, WHS {passes[1]} -> " + ("SURVIVES (two held-out sources)" if all(passes) else "does not survive"))
    f1 = [res[(n, "F1")][0][0] for n in ("ASCEND", "WHS")]
    d2 = [res[(n, "D(L 2)")][0][0] for n in ("ASCEND", "WHS")] if ("ASCEND", "D(L 2)") in res else None
    if d2:
        better = any(a > b for a, b in zip(d2, f1)) and all(a >= b for a, b in zip(d2, f1))
        print(f"  D (L 2) preferred over F1: {better} (rule: inside where F1 is outside on one source, and not worse on the other)")
    print("No clinical claim.")
    return 0


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    if "--predict" in sys.argv:
        sys.exit(do_predict())
    if "--read" in sys.argv:
        sys.exit(do_read(sys.argv[sys.argv.index("--read") + 1]))
    print(__doc__)
