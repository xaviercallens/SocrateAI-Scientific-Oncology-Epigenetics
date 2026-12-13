#!/usr/bin/env python3
"""OrgaCell x CellGemma loop 8: the specialised bridges on fresh sections of other donors (registered).

Written 2026-12-08 by a language model (Claude). Not human-checked. Research only.
Rules: protocol/ORGACELL-BRIDGES-PREREG.md. Engine: sim/orgacell_tissue_match.py through
sim/orgacell_bridges.py, with the setting frozen after autoresearch round 1 (the starting setting).

Bridges tested, each on a tissue never read:
  tcell  Jurkat signatures on healthy thymus, GEO GSE207205, 8 sections;
  liver  HepG2 signatures on liver cancer of other patients, GEO GSE238264, the sections that pass the quality rule.
The blood bridge is not tested: no fresh marrow or blood section of sufficient quality was found.

For each bridge the three measured signature sets and CellGemma's predicted K562 set are read against 199
gene-relabelled copies, on a ring of section pairs (each section fitted once and scored once).

Part B of the liver bridge (described in the pre-registration, added to this file after the run of part A,
before the predicted HepG2 signatures existed): CellGemma's predicted HepG2 set on the same liver cancer
sections and the same pairs, beside the measured sets cut to the same knockdowns. Reported, not a gate.

    python3 -I -B sim/orgacell_bridges_run.py --selftest
    python3 -I -B sim/orgacell_bridges_run.py --run OUT_DIR [workers, default 6]
    python3 -I -B sim/orgacell_bridges_run.py --run-b OUT_DIR hepg2_cellgemma_signatures.npz [workers]
    python3 -I -B sim/orgacell_bridges_run.py --run-tcell-pred OUT_DIR jurkat_cellgemma_signatures.npz [workers]

Predicted T-cell line (protocol/JURKAT-T4-CELLGEMMA-SIGNATURES.md, section "What the signatures are for", fixed
before any Jurkat output): CellGemma's predicted Jurkat set on the same 8 thymus sections, same ring of pairs,
same frozen setting, same 199 relabelled copies as loop 8, beside the measured sets cut to the same knockdowns.
Run only if at least 100 knockdowns are complete. One line, one run, threshold 0.025 on the predicted set's p:
"the predicted T-cell line carries signal in thymus" if p <= 0.025, otherwise "no signal shown". Reported with it:
the share of the measured Jurkat lead. Not a gate for anything else.
"""
from __future__ import annotations

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gene_modules as gm  # noqa: E402
import orgacell_autoresearch as ar  # noqa: E402
import orgacell_bridges as br  # noqa: E402
import orgacell_tissue_match as tm  # noqa: E402
import orgacell_tissue_match_run as tr  # noqa: E402

_D = "/mnt/disks/disk-socrateai-local-1/"
TESTS = {
    "tcell": {"dir": _D + "spatial_thymus_gse207205", "what": "healthy thymus, GEO GSE207205",
              "sections": ["GSM6281320_S1_A1", "GSM6281321_S1_B1", "GSM6281322_S1_C1", "GSM6281323_S1_D1",
                           "GSM6281324_S2_A1", "GSM6281325_S2_B1", "GSM6281326_S2_C1", "GSM6281327_S2_D1"]},
    "liver": {"dir": _D + "spatial_hcc_gse238264", "what": "liver cancer, seven patients, GEO GSE238264",
              "sections": ["GSM7661255_HCC1R", "GSM7661256_HCC2R", "GSM7661257_HCC3R", "GSM7661258_HCC4R",
                           "GSM7661259_HCC5NR", "GSM7661260_HCC6NR", "GSM7661261_HCC7NR"]},
}
MIN_GENES = 500          # a section is used if the median number of genes per usable spot is at least this
ALPHA = 0.05 / 2         # two bridges tested
N_COPIES = 199
EXTRA = ("k562_cellgemma",)
MEASURED = tuple(f"{l}_obs" for l in br.LINES)


def ring(n):
    """Each section is fitted once and scored once: section i is fitted, section i + 1 is scored."""
    return [(i, (i + 1) % n) for i in range(n)]


def usable(infos):
    return [i for i, info in enumerate(infos) if info["median_genes_kept"] >= MIN_GENES]


def reading(res, alpha=ALPHA):
    """Exactly one of three readings per bridge, fixed before the run."""
    m = f"{res['line']}_obs"
    src = res["sources"]
    con = {o: tr.boot_ci(np.asarray(src[m]["cell_gains"])[:, 0] - np.asarray(src[o]["cell_gains"])[:, 0])
           for o in MEASURED if o != m}
    passed = bool(src[m]["p"] <= alpha)
    if not passed:
        label = "no bridge on this tissue"
    elif all(c["ci95"][0] > 0 for c in con.values()):
        label = "tissue-matched"
    else:
        label = "generic"
    return {"matched": m, "p": src[m]["p"], "z": src[m]["z"], "passed": passed, "matched_minus_other": con, "reading": label}


def run_bridge(bridge, sources, markers, out_dir, workers):
    spec = TESTS[bridge]
    raw, infos = [], []
    for pre in spec["sections"]:
        X, genes, coords, info = tm.read_visium(spec["dir"], pre)
        raw.append((pre, X, genes, coords))
        infos.append(info)
    keep = usable(infos)
    raw = [raw[i] for i in keep]
    res = br.read_bridge(bridge, raw, sources, markers, n_random=N_COPIES, workers=workers, pairs=ring(len(raw)), extra=EXTRA)
    rd = reading(res)
    np.savez_compressed(os.path.join(out_dir, f"bridge_{bridge}_cell_gains.npz"),
                        **{k: np.asarray(v["cell_gains"], np.float32) for k, v in res["sources"].items()})
    for v in res["sources"].values():
        v.pop("cell_gains")
        v["copies_at_or_above_real"] = int((np.asarray(v["set_means"][1:]) >= v["set_means"][0]).sum())
        v.pop("set_means")
    out = {"bridge": bridge, "tissue": spec["what"],
           "sections": {pre: {**infos[i], "used": i in keep} for i, pre in enumerate(spec["sections"])},
           "sections_used": [spec["sections"][i] for i in keep], **res, "verdict": rd}
    with open(os.path.join(out_dir, f"bridge_{bridge}.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    s = res["sources"]
    print(bridge, "|", " ".join("%s z %+.2f p %.3f" % (n, s[n]["z"], s[n]["p"]) for n in s), "|", rd["reading"], flush=True)
    return out


def part_b(res):
    """The reported reading of part B from a bridge result that holds the predicted set of the bridge's line."""
    m, pr = f"{res['line']}_obs", f"{res['line']}_cellgemma"
    src = res["sources"]
    top = src[m]["lead"]
    return {"measured_same_knockdowns": {k: src[m][k] for k in ("z", "p", "gain", "lead")},
            "predicted": {k: src[pr][k] for k in ("z", "p", "gain", "lead")},
            "share_of_ceiling": float(src[pr]["lead"] / top) if top > 0 else None,
            "predicted_minus_measured_per_cell": tr.boot_ci(np.asarray(src[pr]["cell_gains"])[:, 0]
                                                            - np.asarray(src[m]["cell_gains"])[:, 0])}


def run_b(out_dir, extra_npz, workers=6):
    os.makedirs(out_dir, exist_ok=True)
    if tr.sha256(tr.SIGS) != tr.SIGS_SHA:
        raise SystemExit("signature file differs from the pinned one")
    sets = gm.read_gmt(ar.C8)
    markers = {spec["markers"]: sets[spec["markers"]] for spec in br.BRIDGES.values()}
    sources, _ = tr.load_sources(tr.SIGS, extra=extra_npz)
    if "hepg2_cellgemma" not in sources:
        raise SystemExit("the extra file holds no hepg2_cellgemma source")
    spec = TESTS["liver"]
    raw, infos = [], []
    for pre in spec["sections"]:
        X, genes, coords, info = tm.read_visium(spec["dir"], pre)
        raw.append((pre, X, genes, coords))
        infos.append(info)
    keep = usable(infos)
    raw = [raw[i] for i in keep]
    res = br.read_bridge("liver", raw, sources, markers, n_random=N_COPIES, workers=workers, pairs=ring(len(raw)))
    rep = part_b(res)
    np.savez_compressed(os.path.join(out_dir, "bridge_liver_b_cell_gains.npz"),
                        **{k: np.asarray(v["cell_gains"], np.float32) for k, v in res["sources"].items()})
    for v in res["sources"].values():
        v.pop("cell_gains")
        v["copies_at_or_above_real"] = int((np.asarray(v["set_means"][1:]) >= v["set_means"][0]).sum())
        v.pop("set_means")
    out = {"label": "Loop 8 part B, liver bridge: CellGemma's predicted HepG2 signatures on the liver cancer sections; "
                    "described in the pre-registration; reported, not a gate; written by a language model, not human-checked",
           "gate_file": "protocol/ORGACELL-BRIDGES-PREREG.md", "extra_sha256": tr.sha256(extra_npz),
           "knockdowns": int(sources["hepg2_cellgemma"][0].shape[0]), "sections_used": [spec["sections"][i] for i in keep],
           **res, "part_b": rep}
    with open(os.path.join(out_dir, "bridge_liver_b.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    s = res["sources"]
    print("liver part B |", " ".join("%s z %+.2f p %.3f" % (n, s[n]["z"], s[n]["p"]) for n in s),
          "| share of the ceiling", rep["share_of_ceiling"], flush=True)
    return 0


TCELL_MIN_KNOCKDOWNS = 100
TCELL_ALPHA = 0.025


def tcell_reading(p):
    """The single reading of the predicted T-cell line, fixed before the run."""
    return "the predicted T-cell line carries signal in thymus" if p <= TCELL_ALPHA else "no signal shown"


def run_tcell_pred(out_dir, extra_npz, workers=6):
    os.makedirs(out_dir, exist_ok=True)
    if tr.sha256(tr.SIGS) != tr.SIGS_SHA:
        raise SystemExit("signature file differs from the pinned one")
    if tr.sha256(ar.C8) != ar.C8_SHA:
        raise SystemExit("cell-type gene set file differs from the pinned one")
    sets = gm.read_gmt(ar.C8)
    markers = {spec["markers"]: sets[spec["markers"]] for spec in br.BRIDGES.values()}
    sources, symbols = tr.load_sources(tr.SIGS, extra=extra_npz)
    if "jurkat_cellgemma" not in sources:
        raise SystemExit("the extra file holds no jurkat_cellgemma source")
    nk = int(sources["jurkat_cellgemma"][0].shape[0])
    if nk < TCELL_MIN_KNOCKDOWNS:
        raise SystemExit(f"only {nk} complete knockdowns: the line runs only with at least {TCELL_MIN_KNOCKDOWNS}")
    spec = TESTS["tcell"]
    raw, infos = [], []
    for pre in spec["sections"]:
        X, genes, coords, info = tm.read_visium(spec["dir"], pre)
        raw.append((pre, X, genes, coords))
        infos.append(info)
    keep = usable(infos)
    raw = [raw[i] for i in keep]
    res = br.read_bridge("tcell", raw, sources, markers, n_random=N_COPIES, workers=workers, pairs=ring(len(raw)))
    rep = part_b(res)
    p = float(res["sources"]["jurkat_cellgemma"]["p"])
    np.savez_compressed(os.path.join(out_dir, "bridge_tcell_pred_cell_gains.npz"),
                        **{k: np.asarray(v["cell_gains"], np.float32) for k, v in res["sources"].items()})
    for v in res["sources"].values():
        v.pop("cell_gains")
        v["copies_at_or_above_real"] = int((np.asarray(v["set_means"][1:]) >= v["set_means"][0]).sum())
        v.pop("set_means")
    out = {"label": "Predicted T-cell line of the thymus bridge: CellGemma's predicted Jurkat signatures on the loop 8 "
                    "thymus sections; registered in protocol/JURKAT-T4-CELLGEMMA-SIGNATURES.md; one line, one run, "
                    "threshold 0.025; written by a language model, not human-checked",
           "gate_file": "protocol/JURKAT-T4-CELLGEMMA-SIGNATURES.md", "alpha": TCELL_ALPHA, "copies": N_COPIES,
           "setting": br.SETTING, "signatures_sha256": tr.SIGS_SHA, "extra_sha256": tr.sha256(extra_npz),
           "knockdowns": nk, "sections_used": [spec["sections"][i] for i in keep], **res, "part_b": rep,
           "verdict": {"p": p, "reading": tcell_reading(p), "share_of_measured_jurkat_lead": rep["share_of_ceiling"]}}
    with open(os.path.join(out_dir, "bridge_tcell_pred.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    s = res["sources"]
    print("tcell predicted |", " ".join("%s z %+.2f p %.3f" % (n, s[n]["z"], s[n]["p"]) for n in s),
          "| share of the measured Jurkat lead", rep["share_of_ceiling"], "|", tcell_reading(p), flush=True)
    return 0


def run(out_dir, workers=6):
    os.makedirs(out_dir, exist_ok=True)
    if tr.sha256(tr.SIGS) != tr.SIGS_SHA:
        raise SystemExit("signature file differs from the pinned one")
    if tr.sha256(ar.C8) != ar.C8_SHA:
        raise SystemExit("cell-type gene set file differs from the pinned one")
    sets = gm.read_gmt(ar.C8)
    markers = {spec["markers"]: sets[spec["markers"]] for spec in br.BRIDGES.values()}
    sources, _ = tr.load_sources(tr.SIGS)
    out = {"label": "OrgaCell x CellGemma loop 8, specialised bridges on fresh sections; pre-registered; written by a "
                    "language model, not human-checked",
           "gate_file": "protocol/ORGACELL-BRIDGES-PREREG.md", "alpha": ALPHA, "copies": N_COPIES, "min_genes": MIN_GENES,
           "setting": br.SETTING, "signatures_sha256": tr.SIGS_SHA, "bridges": {}}
    for bridge in TESTS:
        path = os.path.join(out_dir, f"bridge_{bridge}.json")
        out["bridges"][bridge] = json.load(open(path)) if os.path.exists(path) else run_bridge(bridge, sources, markers, out_dir, workers)
    out["blood"] = "not tested: no fresh marrow or blood section of sufficient quality"
    with open(os.path.join(out_dir, "bridges_result.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print("done:", {b: v["verdict"]["reading"] for b, v in out["bridges"].items()})
    return 0


def selftest() -> int:
    ok = []

    def ck(name, cond, info=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}  {'' if cond else info}")

    ck("ring: every section is fitted once and scored once, never against itself",
       ring(4) == [(0, 1), (1, 2), (2, 3), (3, 0)] and all(i != j for i, j in ring(7))
       and sorted(i for i, _ in ring(7)) == sorted(j for _, j in ring(7)) == list(range(7)))
    ck("quality rule: a section with a median under 500 genes per spot is left out",
       usable([{"median_genes_kept": 1450.0}, {"median_genes_kept": 318.0}, {"median_genes_kept": 500.0}]) == [0, 2])
    rng = np.random.default_rng(0)

    def fake(pm, shift_k, shift_j):
        g = {n: np.column_stack([rng.normal(0, 0.01, 60)] * 2) for n in MEASURED}
        g["hepg2_obs"][:, 0] += 0.05
        g["k562_obs"][:, 0] += 0.05 - shift_k
        g["jurkat_obs"][:, 0] += 0.05 - shift_j
        return {"line": "hepg2", "sources": {n: {"p": (pm if n == "hepg2_obs" else 0.5), "z": 3.0, "cell_gains": g[n]} for n in MEASURED}}

    r1, r2, r3 = reading(fake(0.005, 0.03, 0.03)), reading(fake(0.005, 0.03, 0.0)), reading(fake(0.2, 0.03, 0.03))
    ck("three readings, exactly one each: matched above both others; matched passes but not above both; matched fails",
       (r1["reading"], r2["reading"], r3["reading"]) == ("tissue-matched", "generic", "no bridge on this tissue"),
       (r1["reading"], r2["reading"], r3["reading"]))
    ck("the threshold is 0.025 for each of the two bridges, at the edge included",
       reading(fake(0.025, 0.03, 0.03))["passed"] and not reading(fake(0.03, 0.03, 0.03))["passed"] and abs(ALPHA - 0.025) < 1e-12)
    ck("the setting is the frozen starting one; the blood bridge is not among the tests",
       br.SETTING == ar.BASE and set(TESTS) == {"tcell", "liver"} and all(b in br.BRIDGES for b in TESTS))
    g = {n: np.column_stack([rng.normal(0, 0.01, 60)] * 2) for n in ("hepg2_obs", "hepg2_cellgemma")}
    g["hepg2_obs"][:, 0] += 0.05
    g["hepg2_cellgemma"][:, 0] += 0.02
    pb = part_b({"line": "hepg2", "sources": {"hepg2_obs": {"z": 5.0, "p": 0.005, "gain": 0.012, "lead": 0.010, "cell_gains": g["hepg2_obs"]},
                                              "hepg2_cellgemma": {"z": 2.0, "p": 0.03, "gain": 0.006, "lead": 0.004,
                                                                  "cell_gains": g["hepg2_cellgemma"]}}})
    ck("part B: share of the ceiling is the predicted lead over the measured lead; the per-cell difference is negative here",
       abs(pb["share_of_ceiling"] - 0.4) < 1e-12 and pb["predicted_minus_measured_per_cell"]["ci95"][1] < 0, pb)
    ck("predicted T-cell line: threshold 0.025 at the edge included, one reading each side, needs 100 knockdowns",
       tcell_reading(0.025) == "the predicted T-cell line carries signal in thymus" and tcell_reading(0.03) == "no signal shown"
       and TCELL_ALPHA == 0.025 and TCELL_MIN_KNOCKDOWNS == 100)
    for b, spec in TESTS.items():
        if os.path.isdir(spec["dir"]):
            miss = [p for p in spec["sections"] if not os.path.exists(os.path.join(spec["dir"], p + "_matrix.mtx.gz"))]
            ck(f"{b}: every listed section has its matrix file on disk", not miss, miss)
    print(f"\nBRIDGES RUN SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    if "--run" in sys.argv:
        i = sys.argv.index("--run")
        sys.exit(run(sys.argv[i + 1], int(sys.argv[i + 2]) if len(sys.argv) > i + 2 else 6))
    if "--run-tcell-pred" in sys.argv:
        i = sys.argv.index("--run-tcell-pred")
        sys.exit(run_tcell_pred(sys.argv[i + 1], sys.argv[i + 2], int(sys.argv[i + 3]) if len(sys.argv) > i + 3 else 6))
    if "--run-b" in sys.argv:
        i = sys.argv.index("--run-b")
        sys.exit(run_b(sys.argv[i + 1], sys.argv[i + 2], int(sys.argv[i + 3]) if len(sys.argv) > i + 3 else 6))
    print(__doc__)
