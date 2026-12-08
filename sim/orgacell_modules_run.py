#!/usr/bin/env python3
"""OrgaCell x CellGemma loop 5: fresh spleen sections, then knockdown signatures against known modules.

Written 2026-12-07 by a language model (Claude). Not human-checked. Research only.
Engine: sim/orgacell_tissue_match.py. Modules: sim/gene_modules.py (MSigDB Hallmark, 50 sets).

Two questions, in this order, on three myelofibrosis spleen sections never read before:
  1. Replication. Does a measured knockdown signature set still beat its 199 gene-relabelled copies
     (the loop 3 test, unchanged)?
  2. Beyond known modules. For a source that passes question 1 only: does it still beat its copies
     when the scores of the 50 Hallmark gene sets are already in the baseline of every fit?
Secondary: the Hallmark sets as a source (a yardstick), CellGemma's K562 predictions, and the module
question on the two liver sections already used in loops 1 to 3.

Every step (tissue, source, baseline) is checkpointed; a rerun after a crash skips finished steps.

    python3 -I -B sim/orgacell_modules_run.py --selftest
    python3 -I -B sim/orgacell_modules_run.py --run OUT_DIR [workers, default 6]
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
import gene_modules as gm  # noqa: E402
from checkpoint import Checkpoint  # noqa: E402

_D = "/mnt/disks/disk-socrateai-local-1/"
TISSUES = {
    "spleen_mpn_fresh": {"dir": _D + "spatial_spleen_gse332563_fresh",
                         "sections": ["GSM9750813_MPN3", "GSM9750815_MPN5", "GSM9750816_MPN6"]},
    "liver_metastasis": {"dir": _D + "orgacell_bclm_zenodo18306028", "sections": ["A_0069226", "B_0069229"]},
}
MEASURED = ("k562_obs", "hepg2_obs", "jurkat_obs")
PRIMARY_TISSUE = "spleen_mpn_fresh"
PLAN = {      # (source, baseline) per tissue, in the order of the run; the primary steps come first
    "spleen_mpn_fresh": ([(s, "plain") for s in MEASURED] + [(s, "modules") for s in MEASURED]
                         + [("hallmark", "plain"), ("k562_cellgemma", "plain")]),
    "liver_metastasis": [(s, "modules") for s in MEASURED] + [("hallmark", "plain")],
}
ALPHA_PRIMARY = 0.05 / len(MEASURED)
N_RANDOM = 199
K_TARGETS = 10
SEED = tm.SEED_BASE


def all_sources(sigs, gmt, extra=None):
    """The four signature sources of the 3-line file, plus the Hallmark sets as a source; and the
    module block (M, genes) that joins the baseline in 'modules' steps. With an extra signature
    file, every signature source is cut to its knockdowns and its sources are added (loop 7)."""
    src, symbols = tr.load_sources(sigs, extra)
    M, mgenes, names = gm.module_matrix(gm.read_gmt(gmt))
    src["hallmark"] = (M.astype(np.float64), mgenes)
    return src, symbols, (M, mgenes), names


def lead(s):
    return s["mean_gain_real"] - s["mean_gain_null_mean"]


def cell_lead(rec):
    G = np.asarray(rec["gains"], float)
    return G[:, 0] - np.median(G[:, 1:], axis=1)


def readings(table, primary=PRIMARY_TISSUE):
    """table[tissue]["source|baseline"] = step record with 'summary' and 'gains' (cells x sets)."""
    row = table[primary]
    rep = {}
    for s in MEASURED:
        p = row[f"{s}|plain"]["summary"]["p_perm"]
        rep[s] = {"p_perm": p, "pass": bool(p <= ALPHA_PRIMARY)}
    n_rep = sum(v["pass"] for v in rep.values())
    beyond = {}
    for s in MEASURED:
        a, b = row[f"{s}|plain"], row[f"{s}|modules"]
        pm = b["summary"]["p_perm"]
        la, lb = lead(a["summary"]), lead(b["summary"])
        beyond[s] = {"p_perm": pm, "opened": rep[s]["pass"], "pass": bool(rep[s]["pass"] and pm <= ALPHA_PRIMARY),
                     "lead_plain": la, "lead_with_modules": lb,
                     "lead_kept": (lb / la) if la > 0 else None,
                     "cell_lead_change": tr.boot_ci(cell_lead(b) - cell_lead(a))}
    n_bey = sum(v["pass"] for v in beyond.values())
    if n_rep == 0:
        second = "not opened: no measured source replicated"
    elif n_bey == n_rep:
        second = "information beyond the Hallmark modules"
    elif n_bey == 0:
        second = "no evidence beyond the Hallmark modules"
    else:
        second = "mixed: beyond the Hallmark modules for some sources only"
    out = {"alpha_primary": ALPHA_PRIMARY, "replication": rep, "beyond_modules": beyond,
           "replication_reading": ("replicated on fresh sections" if n_rep else "not replicated on fresh sections"),
           "modules_reading": second,
           "headline": f"{n_rep} of {len(MEASURED)} measured sources replicate at p <= {ALPHA_PRIMARY:.4f}; "
                       f"{n_bey} of {n_rep} still pass with the Hallmark modules in the baseline",
           "secondary": {}}
    for t, r in table.items():
        out["secondary"][t] = {k: {"p_perm": v["summary"]["p_perm"], "z": v["summary"]["z"], "lead": lead(v["summary"])}
                               for k, v in r.items()}
    return out


def run(out_dir, workers=6, tissues=None, plan=None, sigs=tr.SIGS, sigs_sha=tr.SIGS_SHA, gmt=gm.HALLMARK,
        gmt_sha=gm.HALLMARK_SHA, n_random=N_RANDOM, k_targets=K_TARGETS, extra=None, primary=PRIMARY_TISSUE):
    tissues, plan = tissues or TISSUES, plan or PLAN
    if sigs_sha and tr.sha256(sigs) != sigs_sha:
        raise SystemExit("signature file differs from the pinned one")
    if gmt_sha and tr.sha256(gmt) != gmt_sha:
        raise SystemExit("module file differs from the pinned one")
    sources, symbols, modules, names = all_sources(sigs, gmt, extra)
    os.makedirs(out_dir, exist_ok=True)
    meta = {"script": "sim/orgacell_modules_run.py", "engine": tr.sha256(os.path.join(HERE, "orgacell_tissue_match.py")),
            "signatures": tr.sha256(sigs), "modules": tr.sha256(gmt), "n_random": n_random, "k_targets": k_targets,
            "seed": SEED, "plan": {t: [list(x) for x in plan[t]] for t in tissues}}
    if extra:
        meta["extra"] = tr.sha256(extra)
    if any(spec.get("pairs") for spec in tissues.values()):
        meta["pairs"] = {t: [list(x) for x in spec["pairs"]] for t, spec in tissues.items() if spec.get("pairs")}
    ck = Checkpoint(os.path.join(out_dir, "steps.jsonl"), meta=meta)
    table, inputs = {}, {}
    for t, spec in tissues.items():
        todo = [x for x in plan[t] if f"{t}|{x[0]}|{x[1]}" not in ck]
        secs, info = [], {}
        if todo:                                               # sections are read only when a step needs them
            for pre in spec["sections"]:
                X, genes, coords, m = tm.read_visium(spec["dir"], pre)
                secs.append(tm.prep_section(pre, X, genes, coords))
                info[pre] = {**m, "files": tr.section_files(spec["dir"], pre)}
                del X
            ck.add(f"{t}|sections", info)
        pairs = ([tuple(x) for x in spec["pairs"]] if spec.get("pairs")      # loop 6: chosen pairs only
                 else tr.ordered_pairs(len(spec["sections"])))
        for name, baseline in todo:
            W, sg = sources[name]
            res = tm.run_tissue(secs, {name: (W, sg)}, k=k_targets, n_random=n_random, seed=SEED, workers=workers,
                                pairs=pairs, extra_baseline=modules if baseline == "modules" else None)
            G = np.array([c["gain"][name] for c in res["cells"]])
            ck.add(f"{t}|{name}|{baseline}",
                   {"summary": res["summary"][name], "gains": [[round(float(x), 7) for x in g] for g in G],
                    "base_r2z": [float(c["base_r2z"]) for c in res["cells"]],
                    "cells": [c["cell"] for c in res["cells"]], "targets": res["targets"]})
            s = res["summary"][name]
            print(t, name, baseline, "p_perm", s["p_perm"], "z", round(s["z"], 2), flush=True)
        del secs
        table[t] = {f"{n}|{b}": ck[f"{t}|{n}|{b}"] for n, b in plan[t]}
        inputs[t] = {"sections": ck[f"{t}|sections"], "pairs": len(pairs)}
    npz = os.path.join(out_dir, "modules_intermediate.npz")
    np.savez_compressed(npz, **{f"gain|{t}|{k}": np.asarray(v["gains"], np.float32)
                                for t, r in table.items() for k, v in r.items()})
    result = {"label": "real public Visium sections; signatures: measured knockdown effects (K562 Replogle 2022, "
                       "HepG2 and Jurkat Nadig 2025), CellGemma MODEL PREDICTIONS (probably in training) and "
                       "MSigDB Hallmark gene sets",
              "knockdowns": len(symbols), "modules": len(names), "module_genes": len(modules[1]),
              "n_random": n_random, "k_targets": k_targets, "seed": SEED, "meta": meta, "inputs": inputs,
              "table": {t: {k: {kk: vv for kk, vv in v.items() if kk != "gains"} for k, v in r.items()}
                        for t, r in table.items()},
              "readings": (readings(table, primary) if primary in table and all(
                  f"{s}|{b}" in table[primary] for s in MEASURED for b in ("plain", "modules")) else None),
              "intermediate_npz": npz, "intermediate_sha256": tr.sha256(npz)}
    with open(os.path.join(out_dir, "modules_result.json"), "w") as fh:
        json.dump(result, fh, indent=1)
    return result


def selftest() -> int:
    import gzip
    import tempfile
    ok = []

    def ck(name, cond, info=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}  {'' if cond else info}")

    ck("plan: the six primary steps come first; liver gets the module question and the yardstick only",
       PLAN["spleen_mpn_fresh"][:6] == [(s, b) for b in ("plain", "modules") for s in MEASURED]
       and PLAN["liver_metastasis"] == [("k562_obs", "modules"), ("hepg2_obs", "modules"), ("jurkat_obs", "modules"),
                                        ("hallmark", "plain")])

    def rec(p, real=0.02, null=0.01, n=4):
        g = [[real] + [null] * 9 for _ in range(n)]
        return {"summary": {"p_perm": p, "z": 1.0, "mean_gain_real": real, "mean_gain_null_mean": null}, "gains": g}

    def fake(plain, mods, lead_mod=0.015):
        row = {}
        for s, p, q in zip(MEASURED, plain, mods):
            row[f"{s}|plain"], row[f"{s}|modules"] = rec(p), rec(q, real=lead_mod)
        return {PRIMARY_TISSUE: row}

    r0 = readings(fake((0.5, 0.2, 0.03), (0.005, 0.005, 0.005)))
    ck("no source replicates: the module question is not opened, whatever the module p-values",
       r0["replication_reading"] == "not replicated on fresh sections" and r0["modules_reading"].startswith("not opened")
       and not any(v["pass"] for v in r0["beyond_modules"].values()), r0)
    r1 = readings(fake((0.005, 0.5, 0.015), (0.01, 0.005, 0.2)))
    ck("gate: only a replicated source can pass the module question; one of two gives 'mixed'",
       r1["replication_reading"] == "replicated on fresh sections" and r1["modules_reading"].startswith("mixed")
       and [r1["beyond_modules"][s]["pass"] for s in MEASURED] == [True, False, False]
       and [r1["beyond_modules"][s]["opened"] for s in MEASURED] == [True, False, True], r1)
    r2 = readings(fake((0.005, 0.5, 0.5), (0.3, 0.005, 0.005)))
    r3 = readings(fake((0.005, 0.005, 0.5), (0.01, 0.015, 0.5)))
    ck("readings: 'no evidence beyond' when no replicated source passes, 'beyond' when all of them do",
       r2["modules_reading"] == "no evidence beyond the Hallmark modules"
       and r3["modules_reading"] == "information beyond the Hallmark modules")
    b = r1["beyond_modules"]["k562_obs"]
    ck("lead: real minus mean copy; share kept with modules; paired change over cells",
       abs(b["lead_plain"] - 0.01) < 1e-12 and abs(b["lead_with_modules"] - 0.005) < 1e-12
       and abs(b["lead_kept"] - 0.5) < 1e-9 and abs(b["cell_lead_change"]["mean"] + 0.005) < 1e-9, b)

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
        sig = os.path.join(td, "sigs.npz")
        np.savez(sig, genes=np.array(genes), symbols=np.array([f"KD{i}" for i in range(nk)]), W_k562_obs=Wt,
                 W_hepg2_obs=r.normal(size=(nk, ng)), W_jurkat_obs=r.normal(size=(nk, ng)),
                 W_k562_cellgemma=r.normal(size=(nk, ng)))
        gmt = os.path.join(td, "m.gmt")
        with open(gmt, "w") as fh:
            for i in range(3):
                fh.write(f"MOD{i}\turl\t" + "\t".join(f"G{j}" for j in range(30 + 25 * i, 60 + 25 * i)) + "\tZZ9\n")
        tissues = {"spleen_mpn_fresh": {"dir": td, "sections": ["S0", "S1", "S2"]},
                   "liver_metastasis": {"dir": td, "sections": ["S0", "S1"]}}
        seen, orig = [], tm.run_tissue

        def spy(*a, **k):
            seen.append((list(a[1])[0], k.get("extra_baseline") is not None))
            return orig(*a, **k)

        tm.run_tissue = spy
        try:
            kw = dict(workers=1, tissues=tissues, sigs=sig, sigs_sha=None, gmt=gmt, gmt_sha=None, n_random=19, k_targets=3)
            out = os.path.join(td, "out")
            res = run(out, **kw)
            n_first = len(seen)
            again = run(out, **kw)
            ck("every planned step runs once; module scores join the baseline in 'modules' steps only",
               n_first == 12 and seen[:12] == [(s, b == "modules") for t in tissues for s, b in PLAN[t]], seen)
            ck("a second call on the same folder fits nothing and gives the same result",
               len(seen) == n_first and again["table"] == res["table"] and again["readings"] == res["readings"])
            try:
                run(out, **{**kw, "n_random": 9})
                ck("a changed design refuses to resume from the old checkpoints", False)
            except SystemExit:
                ck("a changed design refuses to resume from the old checkpoints", True)
        finally:
            tm.run_tissue = orig
        row = res["table"]["spleen_mpn_fresh"]
        ck("three sections give 6 ordered pairs and 18 cells; the planted set tops its 19 copies, plain baseline",
           res["inputs"]["spleen_mpn_fresh"]["pairs"] == 6 and row["k562_obs|plain"]["summary"]["n_cells"] == 18
           and row["k562_obs|plain"]["summary"]["p_perm"] == 0.05, row["k562_obs|plain"]["summary"])
        with np.load(res["intermediate_npz"]) as z:
            ck("intermediates: gains of every cell for the real set and each copy, for all 12 steps",
               len(z.files) == 12 and z["gain|spleen_mpn_fresh|k562_obs|modules"].shape == (18, 20)
               and z["gain|liver_metastasis|hallmark|plain"].shape == (6, 20), z.files)
        ck("modules: three sets on the genes present; the unknown gene is kept in the matrix and ignored by sections",
           res["modules"] == 3 and res["module_genes"] == 81 and res["readings"]["alpha_primary"] == 0.05 / 3)
        for path, key in ((sig, "sigs_sha"), (gmt, "gmt_sha")):
            try:
                run(os.path.join(td, "out2"), **{**kw, key: "0" * 64})
                ck(f"a changed input file is refused ({key})", False)
            except SystemExit:
                ck(f"a changed input file is refused ({key})", True)
    print(f"\nMODULES RUN SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--selftest"]:
        sys.exit(selftest())
    if a[:1] == ["--run"]:
        r = run(a[1], workers=int(a[2]) if len(a) > 2 else 6)
        print(json.dumps(r["readings"], indent=1))
        sys.exit(0)
    print(__doc__)
