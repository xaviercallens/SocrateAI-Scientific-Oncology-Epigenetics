#!/usr/bin/env python3
"""OrgaCell x CellGemma loop 7: HepG2 signatures on fresh healthy liver sections.

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only.
Engine: sim/orgacell_tissue_match.py; steps and checkpoints: sim/orgacell_modules_run.py.

Sections: healthy adult liver, GEO GSE240429, C73 A1, B1, C1 (never read; D1 stays in reserve).

Part A, measured signatures (the two questions of loop 5, on liver):
  1. do the measured sets beat their gene-relabelled copies (K562, HepG2, Jurkat; plain baseline)?
  2. for a source that passes only: still with the 50 Hallmark scores in the baseline?
Part B, when the HepG2 GPU run has ended: CellGemma's PREDICTED HepG2 signatures through the same
two questions, beside the measured HepG2 set cut to the same knockdowns.

    python3 -I -B sim/orgacell_liver_run.py --selftest
    python3 -I -B sim/orgacell_liver_run.py --run-a OUT_DIR [workers, default 6]
    python3 -I -B sim/orgacell_liver_run.py --run-b OUT_DIR hepg2_cellgemma_signatures.npz [workers]
"""
from __future__ import annotations

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import orgacell_tissue_match as tm  # noqa: E402
import orgacell_tissue_match_run as tr  # noqa: E402
import orgacell_modules_run as mr  # noqa: E402

TISSUE = "liver_healthy_fresh"
TISSUES = {TISSUE: {"dir": "/mnt/disks/disk-socrateai-local-1/spatial_liver_gse240429",
                    "sections": ["GSM7697868_C73A1", "GSM7697869_C73B1", "GSM7697870_C73C1"]}}
MATCHED = "hepg2_obs"
PREDICTED = "hepg2_cellgemma"
PLAN_A = {TISSUE: ([(s, "plain") for s in mr.MEASURED] + [(s, "modules") for s in mr.MEASURED]
                   + [("hallmark", "plain"), ("k562_cellgemma", "plain")])}
PLAN_B = {TISSUE: [(PREDICTED, "plain"), (PREDICTED, "modules"), (MATCHED, "plain"), (MATCHED, "modules")]}
ALPHA_B = 0.05


def gains_of(res):
    with np.load(res["intermediate_npz"]) as z:
        return {k.split("|", 2)[2]: z[k].astype(float) for k in z.files}


def match_contrast(gains):
    """Per-cell gain of the matched measured line minus each other measured line, per baseline."""
    out = {}
    for b in ("plain", "modules"):
        a = gains[f"{MATCHED}|{b}"][:, 0]
        out[b] = {f"{MATCHED} minus {o}": tr.boot_ci(a - gains[f"{o}|{b}"][:, 0]) for o in mr.MEASURED if o != MATCHED}
    return out


def readings_b(row, gains):
    s1, s2 = row[f"{PREDICTED}|plain"]["summary"], row[f"{PREDICTED}|modules"]["summary"]
    first = bool(s1["p_perm"] <= ALPHA_B)
    second = bool(first and s2["p_perm"] <= ALPHA_B)
    out = {"alpha": ALPHA_B,
           "question_1": {"p_perm": s1["p_perm"], "z": s1["z"], "lead": mr.lead(s1), "pass": first},
           "question_2": {"p_perm": s2["p_perm"], "z": s2["z"], "lead": mr.lead(s2), "opened": first, "pass": second},
           "reading": ("CellGemma's predicted HepG2 signatures carry gene-specific information in healthy liver"
                       + (", beyond the Hallmark modules" if second else ", not shown beyond the Hallmark modules")
                       if first else "no evidence that CellGemma's predicted HepG2 signatures carry gene-specific "
                                     "information in healthy liver"),
           "measured_same_knockdowns": {b: {"p_perm": row[f"{MATCHED}|{b}"]["summary"]["p_perm"],
                                            "z": row[f"{MATCHED}|{b}"]["summary"]["z"],
                                            "lead": mr.lead(row[f"{MATCHED}|{b}"]["summary"])}
                                        for b in ("plain", "modules")},
           "predicted_minus_measured": {b: tr.boot_ci(gains[f"{PREDICTED}|{b}"][:, 0] - gains[f"{MATCHED}|{b}"][:, 0])
                                        for b in ("plain", "modules")}}
    return out


def run_a(out_dir, workers=6, tissues=None, **kw):
    res = mr.run(out_dir, workers=workers, tissues=tissues or TISSUES, plan=PLAN_A, primary=TISSUE, **kw)
    res["readings"]["match_contrast"] = match_contrast(gains_of(res))
    res["label"] = "loop 7 part A, fresh healthy liver; " + res["label"]
    with open(os.path.join(out_dir, "liver_a_result.json"), "w") as fh:
        json.dump(res, fh, indent=1)
    return res


def run_b(out_dir, extra, workers=6, tissues=None, **kw):
    res = mr.run(out_dir, workers=workers, tissues=tissues or TISSUES, plan=PLAN_B, primary=TISSUE, extra=extra, **kw)
    res["readings"] = readings_b(res["table"][TISSUE], gains_of(res))
    res["label"] = "loop 7 part B, fresh healthy liver, sources cut to the knockdowns decoded for HepG2; " + res["label"]
    with open(os.path.join(out_dir, "liver_b_result.json"), "w") as fh:
        json.dump(res, fh, indent=1)
    return res


def selftest() -> int:
    import gzip
    import tempfile
    ok = []

    def ck(name, cond, info=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}  {'' if cond else info}")

    ck("plans: part A asks the two questions for the three measured lines; part B for the predicted HepG2 set, "
       "with the measured HepG2 set beside it",
       PLAN_A[TISSUE][:6] == [(s, b) for b in ("plain", "modules") for s in mr.MEASURED]
       and PLAN_B[TISSUE] == [("hepg2_cellgemma", "plain"), ("hepg2_cellgemma", "modules"), ("hepg2_obs", "plain"),
                              ("hepg2_obs", "modules")] and len(TISSUES[TISSUE]["sections"]) == 3)

    def rec(p, real=0.02, null=0.01):
        return {"summary": {"p_perm": p, "z": 1.0, "mean_gain_real": real, "mean_gain_null_mean": null}}

    g = {f"{s}|{b}": np.array([[0.03, 0.0], [0.01, 0.0]]) for s in (PREDICTED, MATCHED) for b in ("plain", "modules")}
    g[f"{MATCHED}|plain"] = np.array([[0.05, 0.0], [0.03, 0.0]])
    row = {f"{PREDICTED}|plain": rec(0.05), f"{PREDICTED}|modules": rec(0.2), f"{MATCHED}|plain": rec(0.005),
           f"{MATCHED}|modules": rec(0.01)}
    rb = readings_b(row, g)
    ck("part B: p = 0.05 passes question 1; question 2 is opened and fails at 0.2; predicted minus measured per cell",
       rb["question_1"]["pass"] and rb["question_2"]["opened"] and not rb["question_2"]["pass"]
       and rb["reading"].endswith("not shown beyond the Hallmark modules")
       and abs(rb["predicted_minus_measured"]["plain"]["mean"] + 0.02) < 1e-12
       and abs(rb["predicted_minus_measured"]["modules"]["mean"]) < 1e-12, rb)
    row[f"{PREDICTED}|plain"], row[f"{PREDICTED}|modules"] = rec(0.06), rec(0.005)
    rb = readings_b(row, g)
    ck("part B: a failed question 1 keeps question 2 closed, whatever its p",
       not rb["question_1"]["pass"] and not rb["question_2"]["opened"] and not rb["question_2"]["pass"]
       and rb["reading"].startswith("no evidence"))

    r = np.random.default_rng(0)
    ng, nk = 120, 6
    genes = [f"G{i}" for i in range(ng)]
    Wt = r.normal(size=(nk, ng))
    with tempfile.TemporaryDirectory() as td:
        def write(prefix, seed):
            q = np.random.default_rng(seed)
            n = 150
            lam = np.abs(q.normal(3.0, 1.0, size=(n, ng)))
            prog = tm.b1.zscore(np.log1p(lam))[:, 20:] @ Wt[0, 20:]
            lam[:, :3] = np.exp(1.5 + 0.9 * tm.b1.zscore(prog[:, None])) * [3.0, 4.0, 5.0]
            C = q.poisson(lam * 6)
            rows, cols = np.nonzero(C.T)
            with gzip.open(os.path.join(td, f"{prefix}_matrix.mtx.gz"), "wt") as fh:
                fh.write(f"%%MatrixMarket matrix coordinate integer general\n{ng} {n} {len(rows)}\n")
                fh.write("".join(f"{i + 1} {j + 1} {C[j, i]}\n" for i, j in zip(rows, cols)))
            with gzip.open(os.path.join(td, f"{prefix}_features.tsv.gz"), "wt") as fh:
                fh.write("".join(f"E{i}\t{g}\tGene Expression\n" for i, g in enumerate(genes)))
            with gzip.open(os.path.join(td, f"{prefix}_barcodes.tsv.gz"), "wt") as fh:
                fh.write("".join(f"b{j}\n" for j in range(n)))
            with gzip.open(os.path.join(td, f"{prefix}_tissue_positions.csv.gz"), "wt") as fh:
                fh.write("".join(f"b{j},1,{j // 15},{j % 15},0,0\n" for j in range(n)))
        for i, pre in enumerate(("S0", "S1", "S2")):
            write(pre, 10 + i)
        syms = [f"KD{i}" for i in range(nk)]
        sig = os.path.join(td, "sigs.npz")
        np.savez(sig, genes=np.array(genes), symbols=np.array(syms), W_k562_obs=r.normal(size=(nk, ng)),
                 W_hepg2_obs=Wt, W_jurkat_obs=r.normal(size=(nk, ng)), W_k562_cellgemma=r.normal(size=(nk, ng)))
        extra = os.path.join(td, "extra.npz")
        np.savez(extra, genes=np.array(genes), symbols=np.array(syms[:4]), W_hepg2_cellgemma=Wt[:4])
        gmt = os.path.join(td, "m.gmt")
        with open(gmt, "w") as fh:
            for i in range(3):
                fh.write(f"MOD{i}\turl\t" + "\t".join(f"G{j}" for j in range(30 + 25 * i, 60 + 25 * i)) + "\n")
        tissues = {TISSUE: {"dir": td, "sections": ["S0", "S1", "S2"]}}
        kw = dict(workers=1, tissues=tissues, sigs=sig, sigs_sha=None, gmt=gmt, gmt_sha=None, n_random=19, k_targets=3)
        a = run_a(os.path.join(td, "a"), **kw)
        ra = a["readings"]
        ck("part A: the planted (matched) set tops its 19 copies; readings of loop 5 apply to the liver tissue; "
           "the match contrast favours the matched line",
           a["table"][TISSUE]["hepg2_obs|plain"]["summary"]["p_perm"] == 0.05
           and set(ra["replication"]) == set(mr.MEASURED) and ra["replication"]["hepg2_obs"]["p_perm"] == 0.05
           and ra["match_contrast"]["plain"]["hepg2_obs minus k562_obs"]["mean"] > 0
           and ra["match_contrast"]["plain"]["hepg2_obs minus k562_obs"]["n"] == 18, ra["replication"])
        b = run_b(os.path.join(td, "b"), extra, **kw)
        rbb = b["readings"]
        ck("part B: every source is cut to the 4 decoded knockdowns; the planted predicted set passes question 1",
           b["knockdowns"] == 4 and rbb["question_1"]["p_perm"] == 0.05 and rbb["question_1"]["pass"]
           and b["meta"]["extra"] == tr.sha256(extra)
           and abs(rbb["predicted_minus_measured"]["plain"]["mean"]) < 1e-9, rbb["question_1"])
        try:
            run_b(os.path.join(td, "a"), extra, **kw)
            ck("part B refuses to reuse part A's checkpoints", False)
        except SystemExit:
            ck("part B refuses to reuse part A's checkpoints", True)
        ck("result files written",
           os.path.exists(os.path.join(td, "a", "liver_a_result.json"))
           and os.path.exists(os.path.join(td, "b", "liver_b_result.json")))
    print(f"\nLIVER RUN SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--selftest"]:
        sys.exit(selftest())
    if a[:1] == ["--run-a"]:
        out = run_a(a[1], workers=int(a[2]) if len(a) > 2 else 6)
        print(json.dumps(out["readings"], indent=1))
        sys.exit(0)
    if a[:1] == ["--run-b"]:
        out = run_b(a[1], a[2], workers=int(a[3]) if len(a) > 3 else 6)
        print(json.dumps(out["readings"], indent=1))
        sys.exit(0)
    print(__doc__)
