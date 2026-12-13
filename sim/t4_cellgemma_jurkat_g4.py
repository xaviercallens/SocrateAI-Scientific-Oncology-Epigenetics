#!/usr/bin/env python3
"""G4: five decodes instead of three on the first 60 Jurkat knockdowns (protocol/CELLGEMMA-G4-FIVE-DECODES-PREREG.md).

Written 2026-12-13 by a language model (Claude). Not human-checked. MODEL PREDICTION.

Decodes 0-2 come from the registered Jurkat run and are read with that run's own fingerprints. The model, prompt,
decoder, control cell and scoring are those of the frozen Jurkat code, imported from its frozen copy (env
JURKAT_FROZEN_SIM). Only decodes 3 and 4 are new, under a new identity (repeats 3, 4; this file's and the G4
rules' sha256), so they never mix with the Jurkat run's rows.

    python3 -I -B sim/t4_cellgemma_jurkat_g4.py --selftest
    python3 -I -B sim/t4_cellgemma_jurkat_g4.py --plan
    python3 -I -B sim/t4_cellgemma_jurkat_g4.py --run --out-dir D --stop-new-rows-at T
    python3 -I -B sim/t4_cellgemma_jurkat_g4.py --analyse --out-dir D
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import site
import sys

# As in the frozen Jurkat code (t4_cellgemma_null.py): -I hides the user's site-packages, where torch and its
# numpy live on this host. Put that one directory back before numpy is imported, or accelerate later sees two
# numpy versions (fixed 2026-12-13 after the first launch stopped at model load, before any decode).
if sys.flags.isolated and site.getusersitepackages() not in sys.path:
    sys.path.insert(next((i for i, d in enumerate(sys.path) if d.endswith("-packages")), len(sys.path)),
                    site.getusersitepackages())

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
FROZEN = os.environ.get("JURKAT_FROZEN_SIM",
                        "/mnt/disks/disk-socrateai-local-1/cellgemma_runs/jurkat_1c60281/frozen/sim")
JURKAT_OUT = os.environ.get("JURKAT_OUT", "/mnt/disks/disk-socrateai-local-1/cellgemma_runs/jurkat_1c60281/out")
JURKAT_CODE_SHA = "86087cc1ecb5c38c6adee4b1c9045bafb954f6de54f9d75789701af11dded31f"
RULES = os.path.join(HERE, "..", "protocol", "CELLGEMMA-G4-FIVE-DECODES-PREREG.md")
N_KD = 60
OLD = (0, 1, 2)
NEW = (3, 4)
MIN_COMPLETE = 40
LEASE_HOLDER = "cellgemma-jurkat-g4"


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for blk in iter(lambda: fh.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def frozen_jurkat():
    """The Jurkat run's own code, from its frozen copy, checked against its pin."""
    path = os.path.join(FROZEN, "t4_cellgemma_jurkat.py")
    if sha(path) != JURKAT_CODE_SHA:
        raise SystemExit("the frozen Jurkat code differs from the pinned one")
    if FROZEN not in sys.path:
        sys.path.insert(0, FROZEN)
    import t4_cellgemma_jurkat as jk
    return jk


def first_symbols(rows0, n=N_KD):
    out = []
    for r in rows0:
        if r["symbol"] not in out:
            out.append(r["symbol"])
    return out[:n]


def new_rows(rows0, symbols, seed_fn):
    """Decodes 3 and 4 of each chosen knockdown: the repeat-0 row with its repeat and seed changed."""
    base = {r["symbol"]: r for r in rows0 if r["repeat"] == 0}
    out = []
    for s in symbols:
        for k in NEW:
            r = dict(base[s])
            r["repeat"] = k
            r["seed"] = seed_fn(r["row_id"], k)
            out.append(r)
    return out


def new_identity(identity0):
    return {**identity0, "repeats": list(NEW), "g4_sha256": sha(os.path.abspath(__file__)),
            "g4_rules_sha256": sha(RULES), "g4_n_knockdowns": N_KD}


def plan(model_dir):
    jk = frozen_jurkat()
    jk.runner.MODEL_DIR = model_dir
    rows0, ctx, id0 = jk.load_all(model_dir)
    syms = first_symbols(rows0)
    old = [r for r in rows0 if r["symbol"] in syms and r["repeat"] in OLD]
    new = new_rows(rows0, syms, lambda rid, k: jk.runner.row_seed(rid, k, base=jk.SEED_BASE))
    return jk, syms, old, new, ctx, id0, new_identity(id0)


def verdict(ci, n_complete):
    if n_complete < MIN_COMPLETE or ci is None:
        return "NOT_EVALUABLE"
    return "PASS" if ci[0] > 0 else "FAIL"


def fit_ab(gains_by_k):
    ks = np.array(sorted(gains_by_k), float)
    X = np.c_[np.ones(len(ks)), -1.0 / ks]
    (a, b), *_ = np.linalg.lstsq(X, np.array([gains_by_k[int(k)] for k in ks], float), rcond=None)
    return float(a), float(b)


def spread(single_preds, truth_row, pearson):
    """single_preds (5, G): mean pairwise r between decodes, and SD of the single-decode r."""
    k = single_preds.shape[0]
    pair = [pearson(single_preds[i], single_preds[j]) for i in range(k) for j in range(i + 1, k)]
    rs = [pearson(single_preds[i], truth_row) for i in range(k)]
    return float(np.mean(pair)), float(np.std(rs, ddof=1))


def analyse(model_dir, out_dir):
    jk, syms, old, new, ctx, id0, id1 = plan(model_dir)
    n, runner, v, sp, obs = jk.n, jk.runner, jk.v, jk.sp, jk.obs
    texts = {}
    for rows, ident, d in ((old, id0, JURKAT_OUT), (new, id1, out_dir)):
        for r in rows:
            b = n.read_checkpoint(os.path.join(d, "rows", n.row_key(r) + ".raw.json"), n.fingerprint(ident, ctx, r))
            if b is not None:
                texts[(r["symbol"], r["repeat"])] = b["raw_text"]
    controls, _, _ = jk.inputs()
    x, cells, o = jk.observed(model_dir, controls)
    keep, deltas = o["keep"], o["deltas"]
    total = sum(deltas.values())
    dec, _ = runner.load_decoder(jk.DEC)
    vocab = set(x["genes"])

    def residual(text):
        short, _ = v.truncate(text, vocab)
        return runner.reconstruct(short, x["genes"], x["ctrl"], x["baseline"], dec)[1].astype(np.float64)

    reps = OLD + NEW
    done = [g for g in syms if all((g, k) in texts for k in reps) and g in deltas]
    res = {"header": {"label": "G4: MODEL PREDICTION, 5 vs 3 decodes, Jurkat; decodes 0-2 from the registered Jurkat "
                                "run (seen); written by a language model, not human-checked",
                      "gate_file": "protocol/CELLGEMMA-G4-FIVE-DECODES-PREREG.md", "identity_new": id1},
           "n_planned": len(syms), "n_complete": len(done), "new_rows_found": sum((g, k) in texts for g in syms for k in NEW),
           "sessions": n.read_json_files(out_dir, "session-"), "headroom_breach": n.read_json_files(out_dir, "BREACH")}
    if len(done) >= 3:
        md = x["md"]
        R = {g: np.stack([residual(texts[(g, k)]) for k in reps]) for g in done}
        truth = np.stack([deltas[g] for g in done])
        arm = lambda k: np.stack([sp.predicted_delta(cells[[0] * k], md, R[g][:k])[keep] for g in done])
        arms = {"model": arm(5), "model_3_decodes": arm(3), "model_1_decode": arm(1), "model_2_decodes": arm(2),
                "model_4_decodes": arm(4), "mean_shift": np.stack([sp.predicted_delta(cells[[0]], md)[keep] for _ in done]),
                "observed_mean_leave_one_out": np.stack([(total - deltas[g]) / (len(deltas) - 1) for g in done])}
        out = obs.compare(truth, arms)
        res.update(out)
        r = {k: np.array(vv) for k, vv in out["per_perturbation_r"].items()}
        res["primary_5_minus_3"] = obs.boot_ci(r["model"] - r["model_3_decodes"])
        res["three_minus_mean_shift"] = obs.boot_ci(r["model_3_decodes"] - r["mean_shift"])
        gains = {1: r["model_1_decode"], 2: r["model_2_decodes"], 3: r["model_3_decodes"], 4: r["model_4_decodes"],
                 5: r["model"]}
        gk = {k: float((g - r["mean_shift"]).mean()) for k, g in gains.items()}
        a, b = fit_ab(gk)
        res["gain_over_mean_shift_by_k"] = gk
        res["fit_a_minus_b_over_k"] = {"a": a, "b": b, "gain_at_infinity": a}
        sp_ = [spread(np.stack([sp.predicted_delta(cells[[0]], md, R[g][i:i + 1])[keep] for i in range(5)]),
                      deltas[g], sp.pearson) for g in done]
        res["between_decodes"] = {"mean_pairwise_r": float(np.mean([s[0] for s in sp_])),
                                  "mean_sd_single_decode_r": float(np.mean([s[1] for s in sp_]))}
        res["verdict"] = verdict(res["primary_5_minus_3"]["ci95"], len(done))
    else:
        res["verdict"] = "NOT_EVALUABLE"
    n.atomic_write(os.path.join(out_dir, "g4_result.json"), res)
    return res


def selftest():
    ok = []

    def ck(name, c, info=""):
        ok.append(bool(c))
        print(f"{'PASS' if c else 'FAIL'}  {name}  {'' if c else info}")

    rows0 = [{"row_id": f"J_{i:03d}_{s}_c0", "symbol": s, "repeat": k, "seed": 100 * i + k, "prompt": f"p{s}",
              "prompt_sha256": f"h{s}", "decoder": "jurkat"}
             for i, s in enumerate(["A", "B", "C", "D"]) for k in OLD]
    syms = first_symbols(rows0, 3)
    ck("knockdowns chosen by file order only", syms == ["A", "B", "C"])
    nr = new_rows(rows0, syms, lambda rid, k: hash((rid, k)) % 10**9)
    ck("two new rows per knockdown, repeats 3 and 4, same prompt, new seeds",
       len(nr) == 6 and [r["repeat"] for r in nr[:2]] == [3, 4] and nr[0]["prompt"] == "pA"
       and nr[0]["seed"] not in {r["seed"] for r in rows0} and nr[0]["seed"] != nr[1]["seed"])
    ck("old rows are not modified", all(r["repeat"] in OLD for r in rows0))
    ck("verdict: interval above 0 passes, else fails, under 40 not evaluable",
       verdict([0.001, 0.01], 60) == "PASS" and verdict([-0.001, 0.01], 60) == "FAIL"
       and verdict([0.001, 0.01], 39) == "NOT_EVALUABLE")
    a, b = fit_ab({k: 0.02 - 0.012 / k for k in range(1, 6)})
    ck("fit a - b/k recovers a and b", abs(a - 0.02) < 1e-12 and abs(b - 0.012) < 1e-12)
    rng = np.random.default_rng(0)
    t = rng.normal(size=200)
    p = np.stack([t + rng.normal(size=200) for _ in range(5)])
    pr = lambda u, w: float(np.corrcoef(u, w)[0, 1])
    m, s = spread(p, t, pr)
    ck("spread: pairwise r near 0.5 for equal signal and noise, SD of single-decode r small",
       0.35 < m < 0.65 and 0 < s < 0.1, (m, s))
    if os.path.isfile(os.path.join(FROZEN, "t4_cellgemma_jurkat.py")):
        ck("the frozen Jurkat code on disk matches its pin", sha(os.path.join(FROZEN, "t4_cellgemma_jurkat.py")) == JURKAT_CODE_SHA)
    print(f"\nG4 SELF-TEST: {sum(ok)}/{len(ok)} pass")
    return 0 if all(ok) else 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    m = ap.add_mutually_exclusive_group(required=True)
    for k in ("selftest", "plan", "run", "analyse"):
        m.add_argument(f"--{k}", action="store_true")
    ap.add_argument("--out-dir")
    ap.add_argument("--stop-new-rows-at")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    md = os.environ.get("CELLGEMMA_DIR", "")
    if not os.path.isdir(md):
        ap.error("set CELLGEMMA_DIR")
    if a.plan:
        jk, syms, old, new, ctx, id0, id1 = plan(md)
        print(len(syms), "knockdowns:", syms[:3], "...", syms[-1], "| old rows", len(old), "| new rows", len(new),
              "| first new", jk.n.row_key(new[0]), new[0]["seed"])
        return 0
    if not a.out_dir:
        ap.error("--out-dir is required")
    if a.run:
        jk, syms, old, new, ctx, id0, id1 = plan(md)
        stop = dt.datetime.fromisoformat(a.stop_new_rows_at.replace("Z", "+00:00"))
        jk.v.load_all = lambda _md: (new, ctx, id1)
        jk.v.LEASE_HOLDER = LEASE_HOLDER
        return jk.v.run(md, a.out_dir, stop)
    r = analyse(md, a.out_dir)
    print("planned", r["n_planned"], "complete", r["n_complete"], "verdict", r["verdict"])
    if "primary_5_minus_3" in r:
        p = r["primary_5_minus_3"]
        print(f"5 minus 3 decodes {p['mean']:+.4f} CI95 [{p['ci95'][0]:+.4f}, {p['ci95'][1]:+.4f}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
