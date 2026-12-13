#!/usr/bin/env python3
"""Tissue-matched signature test, the run over real sections (OrgaCell x CellGemma loop 3).

Written 2026-12-07 by a language model (Claude). Not human-checked. Research only.
Engine: sim/orgacell_tissue_match.py. Signatures: sim/perturb_signatures.py (one formula, 3 lines).

For every tissue and every signature source: does the real signature set help predict the spatial
pattern of the source section's 10 top-variance genes in another section MORE than 199 copies of
the same set with relabelled genes? One exact permutation p per (source, tissue).

    python3 -I -B sim/orgacell_tissue_match_run.py --selftest
    python3 -I -B sim/orgacell_tissue_match_run.py --sizes                 # sizes only, no fit
    python3 -I -B sim/orgacell_tissue_match_run.py --run OUT_DIR [extra_signatures.npz]
"""
from __future__ import annotations

import hashlib
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import orgacell_tissue_match as tm  # noqa: E402

_D = "/mnt/disks/disk-socrateai-local-1/"
SIGS = _D + "perturb_signatures/signatures_3lines_v1.npz"
SIGS_SHA = "7fffcb3c160a8b03d6ad26579536951bf70c02fadc2a75196651e58f26bbab18"
TISSUES = {
    "marrow_healthy": {"dir": _D + "spatial_marrow_gse269875", "matched": "k562",
                       "sections": ["GSM8329290_hHBM1", "GSM8329291_hHBM2", "GSM8329292_hHBM3"]},
    "spleen_mpn": {"dir": _D + "spatial_spleen_gse332563", "matched": "k562",
                   "sections": ["GSM9750811_MPN1", "GSM9750812_MPN2"]},
    "spleen_control": {"dir": _D + "spatial_spleen_gse332563", "matched": "jurkat",
                       "sections": ["GSM9750808_CTRL1", "GSM9750809_CTRL2"]},
    "liver_metastasis": {"dir": _D + "orgacell_bclm_zenodo18306028", "matched": "hepg2",
                         "sections": ["A_0069226", "B_0069229"]},
}
PRIMARY = (("k562_obs", "marrow_healthy"), ("k562_obs", "spleen_mpn"), ("hepg2_obs", "liver_metastasis"))
ALPHA_PRIMARY = 0.05 / len(PRIMARY)
N_RANDOM = 199
K_TARGETS = 10
SEED = tm.SEED_BASE
FILES = ("barcodes.tsv", "features.tsv", "matrix.mtx", "tissue_positions.csv")
BOOT_DRAWS, BOOT_SEED = 10000, 0


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for blk in iter(lambda: fh.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def section_files(d, prefix):
    out = {}
    for f in FILES:
        p = os.path.join(d, f"{prefix}_{f}")
        p = p + ".gz" if os.path.exists(p + ".gz") else p
        out[os.path.basename(p)] = sha256(p)
    return out


def load_sources(path, extra=None):
    """{name: (W, genes)} from the 3-line file, plus the sources of an optional extra file whose
    knockdowns are a subset: every source is then cut to those knockdowns, so sets stay comparable."""
    with np.load(path, allow_pickle=False) as z:
        genes = [str(g) for g in z["genes"]]
        symbols = [str(s) for s in z["symbols"]]
        src = {k[2:]: z[k].astype(np.float64) for k in z.files if k.startswith("W_")}
    if extra:
        with np.load(extra, allow_pickle=False) as z:
            if [str(g) for g in z["genes"]] != genes:
                raise SystemExit("extra signatures are not on the shared genes")
            sub = [str(s) for s in z["symbols"]]
            if not set(sub) <= set(symbols):
                raise SystemExit("extra signatures have knockdowns outside the shared list")
            rows = [symbols.index(s) for s in sub]
            src = {k: W[rows] for k, W in src.items()}
            for k in z.files:
                if k.startswith("W_"):
                    src[k[2:]] = z[k].astype(np.float64)
            symbols = sub
    return {k: (W, genes) for k, W in src.items()}, symbols


def ordered_pairs(n):
    return [(i, j) for i in range(n) for j in range(n) if i != j]


def boot_ci(d):
    d = np.asarray(d, float)
    rng = np.random.default_rng(BOOT_SEED)
    m = d[rng.integers(0, d.size, (BOOT_DRAWS, d.size))].mean(1)
    return {"n": int(d.size), "mean": float(d.mean()), "ci95": [float(np.quantile(m, 0.025)),
            float(np.quantile(m, 0.975))], "wins": int((d > 0).sum())}


def readings(table, tissues):
    """table[tissue][source] = summary with 'p_perm', 'mean_gain_real' and 'cell_gain_real'."""
    out = {"primary": {}, "alpha_primary": ALPHA_PRIMARY, "match_contrast": {}}
    for s, t in PRIMARY:
        if t in table and s in table[t]:
            p = table[t][s]["p_perm"]
            out["primary"][f"{s} in {t}"] = {"p_perm": p, "pass": bool(p <= ALPHA_PRIMARY)}
    for t, row in table.items():
        m = tissues[t]["matched"] + "_obs"
        if m not in row:
            continue
        a = np.array(row[m]["cell_gain_real"])
        out["match_contrast"][t] = {
            f"{m} minus {o}": boot_ci(a - np.array(row[o]["cell_gain_real"]))
            for o in row if o.endswith("_obs") and o != m}
    npass = sum(v["pass"] for v in out["primary"].values())
    out["headline"] = (f"{npass} of {len(out['primary'])} primary matched pairs pass at p <= {ALPHA_PRIMARY:.4f} "
                       "(real signatures against gene-relabelled copies)")
    return out


def run(out_dir, extra=None, tissues=None, sigs=SIGS, sigs_sha=SIGS_SHA, n_random=N_RANDOM, workers=7):
    tissues = tissues or TISSUES
    if sigs_sha and sha256(sigs) != sigs_sha:
        raise SystemExit("signature file differs from the pinned one")
    sources, symbols = load_sources(sigs, extra)
    os.makedirs(out_dir, exist_ok=True)
    table, store, inputs = {}, {}, {"signatures": sha256(sigs), "extra": sha256(extra) if extra else None}
    for t, spec in tissues.items():
        secs, info = [], {}
        for pre in spec["sections"]:
            X, genes, coords, meta = tm.read_visium(spec["dir"], pre)
            secs.append(tm.prep_section(pre, X, genes, coords))
            info[pre] = {**meta, "files": section_files(spec["dir"], pre)}
            del X
        pairs = ordered_pairs(len(secs))
        table[t] = {}
        for name, (W, sg) in sources.items():                # one source at a time: bounded memory
            res = tm.run_tissue(secs, {name: (W, sg)}, k=K_TARGETS, n_random=n_random, seed=SEED,
                                workers=workers, pairs=pairs)
            s = res["summary"][name]
            G = np.array([c["gain"][name] for c in res["cells"]])              # cells x (1 + n_random)
            s["cell_gain_real"] = [float(x) for x in G[:, 0]]
            s["cell_base_r2z"] = [float(c["base_r2z"]) for c in res["cells"]]
            s["cells"] = [c["cell"] for c in res["cells"]]
            table[t][name] = s
            store[f"gain|{t}|{name}"] = G.astype(np.float32)
            print(t, name, "p_perm", s["p_perm"], "z", round(s["z"], 2), flush=True)
        inputs[t] = {"sections": info, "targets": res["targets"], "pairs": len(pairs)}
        del secs
    npz = os.path.join(out_dir, "tissue_match_intermediate.npz")
    np.savez_compressed(npz, **store)
    result = {"label": "real public Visium sections; signatures: measured knockdown effects (K562 Replogle 2022, "
                       "HepG2 and Jurkat Nadig 2025) and CellGemma MODEL PREDICTIONS (probably in training)",
              "knockdowns": len(symbols), "n_random": n_random, "k_targets": K_TARGETS, "seed": SEED,
              "inputs": inputs, "table": table, "readings": readings(table, tissues),
              "intermediate_npz": npz, "intermediate_sha256": sha256(npz)}
    with open(os.path.join(out_dir, "tissue_match_result.json"), "w") as fh:
        json.dump(result, fh, indent=1)
    return result


def sizes():
    for t, spec in TISSUES.items():
        for pre in spec["sections"]:
            _, genes, _, meta = tm.read_visium(spec["dir"], pre)
            print(t, pre, meta, flush=True)


def selftest() -> int:
    import gzip
    import tempfile
    ok = []

    def ck(name, cond, info=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name}  {'' if cond else info}")

    ck("ordered pairs: every direction once", ordered_pairs(3) == [(0, 1), (0, 2), (1, 0), (1, 2), (2, 0), (2, 1)])
    r = np.random.default_rng(0)
    ng, nk = 120, 6
    genes = [f"G{i}" for i in range(ng)]
    Wt = r.normal(size=(nk, ng))
    with tempfile.TemporaryDirectory() as td:
        def write(prefix, seed, signal):
            q = np.random.default_rng(seed)
            n = 150
            lam = np.abs(q.normal(3.0, 1.0, size=(n, ng)))
            if signal:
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
            write(pre, 10 + i, True)
        sig = os.path.join(td, "sigs.npz")
        syms = [f"KD{i}" for i in range(nk)]
        np.savez(sig, genes=np.array(genes), symbols=np.array(syms), W_k562_obs=Wt,
                 W_hepg2_obs=r.normal(size=(nk, ng)))
        extra = os.path.join(td, "extra.npz")
        np.savez(extra, genes=np.array(genes), symbols=np.array(syms[:4]), W_hepg2_cellgemma=r.normal(size=(4, ng)))
        src, sy = load_sources(sig, extra)
        ck("extra source: every source is cut to its knockdowns, in its order",
           sy == syms[:4] and {k: v[0].shape for k, v in src.items()}
           == {"k562_obs": (4, ng), "hepg2_obs": (4, ng), "hepg2_cellgemma": (4, ng)}
           and np.allclose(src["k562_obs"][0], Wt[:4]))
        tissues = {"marrow_healthy": {"dir": td, "matched": "k562", "sections": ["S0", "S1", "S2"]}}
        g = globals()
        k_saved = g["K_TARGETS"]
        g["K_TARGETS"] = 3
        try:
            res = run(os.path.join(td, "out"), tissues=tissues, sigs=sig, sigs_sha=None, n_random=19, workers=1)
        finally:
            g["K_TARGETS"] = k_saved
        row = res["table"]["marrow_healthy"]
        ck("three sections give 6 ordered pairs and 18 cells; the planted set tops its 19 relabelled copies",
           res["inputs"]["marrow_healthy"]["pairs"] == 6 and row["k562_obs"]["n_cells"] == 18
           and row["k562_obs"]["p_perm"] == 0.05, row["k562_obs"]["p_perm"])
        rd = res["readings"]
        ck("readings: the primary pair is read at its own threshold; the match contrast favours the planted set",
           list(rd["primary"]) == ["k562_obs in marrow_healthy"] and rd["primary"]["k562_obs in marrow_healthy"]["pass"] is False
           and rd["match_contrast"]["marrow_healthy"]["k562_obs minus hepg2_obs"]["mean"] > 0, rd)
        with np.load(res["intermediate_npz"]) as z:
            ck("intermediates: gains of every cell for the real set and each relabelled set",
               z["gain|marrow_healthy|k562_obs"].shape == (18, 20))
        try:
            run(os.path.join(td, "out2"), tissues=tissues, sigs=sig, sigs_sha="0" * 64, n_random=3, workers=1)
            ck("a changed signature file is refused", False)
        except SystemExit:
            ck("a changed signature file is refused", True)
    fake = {"t": {"k562_obs": {"p_perm": 0.005, "cell_gain_real": [0.2, 0.1]},
                  "hepg2_obs": {"p_perm": 0.5, "cell_gain_real": [0.0, 0.3]}}}
    g = globals()
    saved = g["PRIMARY"]
    g["PRIMARY"] = (("k562_obs", "t"),)
    try:
        rd = readings(fake, {"t": {"matched": "k562"}})
    finally:
        g["PRIMARY"] = saved
    ck("readings: p = 0.005 passes the corrected threshold; contrast is matched minus mismatched",
       rd["primary"]["k562_obs in t"]["pass"] is True
       and abs(rd["match_contrast"]["t"]["k562_obs minus hepg2_obs"]["mean"] - 0.0) < 1e-12)
    print(f"\nTISSUE MATCH RUN SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--selftest"]:
        sys.exit(selftest())
    if a[:1] == ["--sizes"]:
        sizes()
        sys.exit(0)
    if a[:1] == ["--run"]:
        r = run(a[1], a[2] if len(a) > 2 else None)
        print(json.dumps(r["readings"], indent=1))
        sys.exit(0)
    print(__doc__)
