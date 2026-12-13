#!/usr/bin/env python3
"""First score of CellGemma predictions against OBSERVED data:
protocol/OBS-T4-CELLGEMMA-K562-ESSENTIAL.md.

Written 2026-12-05 by a language model (Claude). Not human-checked.

A fixed, hash-ordered list of K562 essential-screen knockdowns is sent to
CellGemma (one draw each). Each answer is scored with Pearson delta against the
Replogle 2022 bulk deltas and compared, on the same control cell, with four
rivals: the mean shift, the same model answers assigned to the wrong knockdown,
an answer that just copies the knowledge-graph sentence of the prompt, and the
leave-one-out mean of the observed deltas. Every comparison is REPORTED, NOT A
GATE. Overlap of these knockdowns with CellGemma's training is unknown.

The GPU loop, lease, VRAM guard and checkpoints are those of
t4_cellgemma_v3.py, driven with this file's plan.

    python3 -I -B t4_cellgemma_obs.py --selftest
    python3 -I -B t4_cellgemma_obs.py --plan            # print the list (CPU)
    python3 -I -B t4_cellgemma_obs.py --run --out-dir D --stop-new-rows-at T
    python3 -I -B t4_cellgemma_obs.py --analyse --out-dir D
"""
from __future__ import annotations

import argparse
import contextlib
import datetime as dt
import io
import json
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
import t4_cellgemma_v3 as v  # noqa: E402
import score_pearson_delta as sp  # noqa: E402

import numpy as np  # noqa: E402

n, runner = v.n, v.runner
RULES = os.path.join(HERE, "..", "protocol", "OBS-T4-CELLGEMMA-K562-ESSENTIAL.md")
H5AD = ("/mnt/disks/disk-socrateai-local-1/cellgemma_groundtruth/"
        "replogle2022_fs20029387/K562_essential_bulk_01.npz")   # replogle_bulk_npz.py
TAG = "obs-k562-essential-v1"
N_ROWS = 150
SEED_BASE = 20261206
KEEP = 250                      # primary: first 250 distinct genes
EXCLUDED = ("KLF1", "TAL1", "GATA1", "OR1A1")   # observed values already seen
BOOT_DRAWS, BOOT_SEED = 10_000, 0


# ---------------------------------------------------------------------- plan

def load_bulk(path: str) -> dict:
    """The npz written by replogle_bulk_npz.py (what sp.load_bulk returns)."""
    with np.load(path, allow_pickle=False) as z:
        b = {k: z[k] for k in ("X", "target", "nt", "n_cells", "ad")}
        b["genes"] = [str(g) for g in z["genes"]]
        b["h5ad_sha256"] = str(z["h5ad_sha256"])
    return b


def screen_targets(h5ad: str) -> list[str]:
    b = load_bulk(h5ad)
    return sorted({str(t) for t in b["target"][~b["nt"]]})


def population(kg: dict, h5ad: str) -> list[str]:
    pool = [g for g in screen_targets(h5ad) if g in kg and g not in EXCLUDED]
    return n.hash_order(pool, TAG)[:N_ROWS]


def build_plan(kg: dict, symbols) -> list[dict]:
    rows = []
    for i, g in enumerate(symbols):
        rid = f"OBS_{i:03d}_{g}"
        rows.append({"row_id": rid, "repeat": 0, "kind": "observed",
                     "decoder": n.K562, "symbol": g,
                     "perturbation_text": f"Gene knockdown: {runner.kg_sentence(kg, g)}",
                     "seed": runner.row_seed(rid, 0, base=SEED_BASE)})
    return rows


def prepare(model_dir: str, controls: dict, rows) -> dict:
    with open(os.path.join(model_dir, "decoders", n.K562, "mean_delta_global.json")) as fh:
        md = json.load(fh)
    genes, ctrl, base = runner.load_control_cell(controls, n.K562, n.CELL_IDX, md)
    d = os.path.join(model_dir, "decoders", n.K562)
    ctx = {n.K562: {"genes": genes, "ctrl": ctrl, "baseline": base,
                    "files": {x: n.sha_file(os.path.join(d, x)) for x in
                              ("config.json", "model.safetensors", "mean_delta_global.json")}}}
    for r in rows:
        r["prompt"] = runner.build_prompt(r["perturbation_text"], genes, ctrl, base)
        r["prompt_sha256"] = n.sha_bytes(r["prompt"].encode())
    return ctx


def load_all(model_dir: str, h5ad: str = H5AD):
    controls, kg = n.load_inputs(model_dir)
    rows = build_plan(kg, population(kg, h5ad))
    ctx = prepare(model_dir, controls, rows)
    identity = {
        "obs_sha256": n.sha_file(os.path.abspath(__file__)),
        "rules_sha256": n.sha_file(RULES),
        "v3_sha256": n.sha_file(v.__file__),
        "scorer_sha256": n.sha_file(sp.__file__),
        "runner_sha256": runner.runner_sha256(),
        "model_commit": runner.PINNED_COMMIT,
        "quantisation": runner.quantisation_label("bf16"),
        "temperature": runner.TEMPERATURE, "max_new_tokens": v.MAX_NEW,
        "seed_base": SEED_BASE, "tag": TAG, "cell_idx": n.CELL_IDX,
        "h5ad_sha256": n.sha_file(h5ad),
        "controls_sha256": n.sha_file(os.path.join(model_dir, "controls_sample.json")),
        "kg_sha256": n.sha_file(os.path.join(model_dir, "kg_sentences.json")),
    }
    return rows, ctx, identity


# ------------------------------------------------------------------- scoring

def echo_text(sentence: str, own: str, vocab, keep: int = KEEP) -> str:
    """The rival that copies its prompt: every gene of the knowledge-graph
    sentence, in order of first mention, called DOWN."""
    seen: list = []
    for line in sentence.strip().split("\n"):
        t = line.split()
        if len(t) < 3:
            continue
        for g in (t[0].upper(), t[-1].upper()):
            if g != own and g in vocab and g not in seen:
                seen.append(g)
    return " ".join("-" + g for g in seen[:keep])


def boot_ci(d: np.ndarray) -> dict:
    d = np.asarray(d, dtype=np.float64)
    rng = np.random.default_rng(BOOT_SEED)
    m = d[rng.integers(0, d.size, (BOOT_DRAWS, d.size))].mean(axis=1)
    return {"n": int(d.size), "mean": float(d.mean()),
            "ci95": [float(np.quantile(m, 0.025)), float(np.quantile(m, 0.975))],
            "share_positive": float((d > 0).mean())}


def compare(truth: np.ndarray, arms: dict) -> dict:
    """Pure. truth (P, G) observed deltas; arms name -> (P, G) predicted deltas,
    row i for perturbation i. 'model' is required. Adds the wrong-assignment
    rival: model row j scored against truth row i, averaged over j != i."""
    P = truth.shape[0]
    r = {k: np.array([sp.pearson(a[i], truth[i]) for i in range(P)])
         for k, a in arms.items()}
    mt = arms["model"]
    if P > 1:
        cross = np.array([[sp.pearson(mt[j], truth[i]) for j in range(P)] for i in range(P)])
        np.fill_diagonal(cross, np.nan)
        r["model_wrong_knockdown"] = np.nanmean(cross, axis=1)
    out = {"mean_r": {k: float(np.nanmean(x)) for k, x in r.items()},
           "model_minus": {k: boot_ci(r["model"] - x) for k, x in r.items() if k != "model"}}
    out["per_perturbation_r"] = {k: [float(y) for y in x] for k, x in r.items()}
    return out


def analyse(model_dir: str, out_dir: str, h5ad: str = H5AD) -> dict:
    runner.MODEL_DIR = model_dir
    rows, ctx, identity = load_all(model_dir, h5ad)
    _, kg = n.load_inputs(model_dir)
    c = ctx[n.K562]
    genes = list(c["genes"])
    vocab = set(genes)
    sp_genes, cells, md = sp.load_model_inputs(model_dir)
    if sp_genes != genes:
        raise n.Refusal("scorer and runner disagree on the gene order")
    bulk = load_bulk(h5ad)
    obs = sp.observed_deltas(bulk, genes, cells, "anchored")
    keep, deltas = obs["keep"], obs["deltas"]
    cell = cells[[n.CELL_IDX]]
    shift = sp.predicted_delta(cell, md)[keep]
    total = np.sum([d for d in deltas.values()], axis=0)
    dec, _ = runner.load_decoder(n.K562)

    def delta_of(text):
        _, res, _, _ = runner.reconstruct(text, genes, c["ctrl"], c["baseline"], dec)
        return sp.predicted_delta(cell, md, res[None].astype(np.float64))[keep]

    done, listing = [], []
    for row in rows:
        key = n.row_key(row)
        body = n.read_checkpoint(os.path.join(out_dir, "rows", key + ".raw.json"),
                                 n.fingerprint(identity, ctx, row))
        status = "missing" if body is None else "done"
        if body is None and os.path.exists(os.path.join(out_dir, "rows", key + ".oom.json")):
            status = "out_of_memory"
        g = row["symbol"]
        if body is not None and g not in deltas:
            status = "not_in_screen"
        listing.append({"key": key, "symbol": g, "status": status,
                        "decode": body and body["decode"]})
        if status == "done":
            done.append((g, body["raw_text"]))
    if not done:
        return {"n_scored": 0, "rows": listing}
    truth = np.stack([deltas[g] for g, _ in done])
    arms = {"model": [], "model_full_text": [], "mean_shift": [], "prompt_echo": [],
            "observed_mean_leave_one_out": []}
    kept = []
    for g, text in done:
        short, k = v.truncate(text, vocab)
        kept.append(k)
        arms["model"].append(delta_of(short))
        arms["model_full_text"].append(delta_of(text))
        arms["mean_shift"].append(shift)
        arms["prompt_echo"].append(delta_of(echo_text(runner.kg_sentence(kg, g), g, vocab)))
        arms["observed_mean_leave_one_out"].append((total - deltas[g]) / (len(deltas) - 1))
    res = compare(truth, {k: np.stack(x) for k, x in arms.items()})
    res["genes_kept"] = {"min": int(min(kept)), "median": float(np.median(kept)),
                         "under_240": int(sum(x < v.MIN_KEPT for x in kept))}
    res["symbols"] = [g for g, _ in done]
    head = {"label": "MODEL PREDICTION scored against Replogle 2022 K562 essential bulk; "
                     "overlap with CellGemma training UNKNOWN; comparisons reported, "
                     "not gates", "gate_file": "protocol/OBS-T4-CELLGEMMA-K562-ESSENTIAL.md",
            "identity": identity, "n_genes": int(keep.size),
            "source_h5ad_sha256": bulk["h5ad_sha256"],
            "target_sum_used": obs["target_sum"]}
    result = {"header": head, "n_planned": len(rows), "n_scored": len(done),
              "rows": listing, **res,
              "sessions": n.read_json_files(out_dir, "session-"),
              "headroom_breach": n.read_json_files(out_dir, "BREACH")}
    n.atomic_write(os.path.join(out_dir, "obs_result.json"), result)
    return result


# ----------------------------------------------------------------- self-test

def _mock_h5ad(path: str, genes, targets, rng) -> None:
    base = rng.random(len(genes)) * 5 + 0.5
    X = np.stack([base * np.exp(rng.normal(0, 0.3, len(genes))) for _ in targets]
                 + [base, base])
    tg = np.array(list(targets) + ["NON-TARGETING", "NON-TARGETING"])
    np.savez(path, X=X, genes=np.array(genes), target=tg, nt=tg == "NON-TARGETING",
             n_cells=np.full(len(tg), 50.0), ad=np.full(len(tg), 10),
             h5ad_sha256=np.array("mock"))


def selftest() -> int:
    os.environ["CUDA_VISIBLE_DEVICES"] = ""
    results: list = []

    def ck(name, cond, detail=""):
        results.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name:66s} {detail}")

    sent = "A\nA functional B\nC functional A\nA functional D\nA functional B"
    ck("echo lists the sentence's genes once, in order, all down",
       echo_text(sent, "A", {"A", "B", "C", "D"}) == "-B -C -D")
    ck("echo drops genes outside the vocabulary", echo_text(sent, "A", {"B"}) == "-B")

    rng = np.random.default_rng(1)
    P, G = 40, 300
    truth = rng.normal(0, 1, (P, G))
    common = rng.normal(0, 1, G)
    exact = compare(truth, {"model": truth + rng.normal(0, .5, (P, G)),
                            "mean_shift": np.tile(common, (P, 1))})
    ck("a specific model beats the mean shift and the wrong assignment",
       exact["model_minus"]["mean_shift"]["ci95"][0] > 0
       and exact["model_minus"]["model_wrong_knockdown"]["ci95"][0] > 0)
    generic = compare(truth + common, {"model": np.tile(common, (P, 1)) + rng.normal(0, .1, (P, G)),
                                       "mean_shift": np.tile(common * 0.1, (P, 1))})
    ck("a generic signature is not credited as specific",
       generic["model_minus"]["model_wrong_knockdown"]["ci95"][0] <= 0
       <= generic["model_minus"]["model_wrong_knockdown"]["ci95"][1],
       f"{generic['model_minus']['model_wrong_knockdown']['mean']:+.3f}")
    ck("bootstrap is reproducible", boot_ci(np.arange(9.0)) == boot_ci(np.arange(9.0)))

    g = globals()
    saved = (v.clear_gpu, v.shared_lease, runner.load_model, runner.load_decoder,
             runner.gpu_free_mib, runner.MODEL_DIR, runner.MAX_NEW_TOKENS,
             os.environ.get("CELLGEMMA_DIR"), g["H5AD"])
    seen: dict = {}
    try:
        with tempfile.TemporaryDirectory() as tmp:
            md = os.path.join(tmp, "model")
            os.makedirs(md)
            controls = n._mock_model_dir(md)
            names = [x.upper() for x in controls["k562"]["genes"]]
            kg = json.load(open(os.path.join(md, "kg_sentences.json")))
            targets = [x for x in names if x.startswith("GENE")][:30] + ["KLF1", "NOKG"]
            h5 = os.path.join(tmp, "screen.npz")
            _mock_h5ad(h5, names, targets, rng)
            g["H5AD"] = h5
            pop = population(kg, h5)
            ck("population: screen targets with a sentence, none excluded",
               len(pop) == 30 and "KLF1" not in pop and "NOKG" not in pop)
            ck("population order is the hash order, fixed",
               pop == n.hash_order(pop, TAG) and pop == population(kg, h5))

            class Decoder:
                def __call__(self, feats, ctrl_vals):
                    return (feats[:, 0] * 2 - 1) / (1 + feats[:, 1] / 20.0)

            def fake_load(wd, **kw):
                seen.update(kw, max_new=runner.MAX_NEW_TOKENS)
                return n._StandInTok(names), n._StandInModel(len(names), 1.5, 0.3), {}

            @contextlib.contextmanager
            def lease(ttl):
                seen["lease"] = True
                yield

            v.clear_gpu, v.shared_lease = (lambda: []), lease
            runner.load_model, runner.load_decoder = fake_load, lambda name: (Decoder(), {})
            runner.gpu_free_mib = lambda: 14909
            os.environ["CELLGEMMA_DIR"] = md
            out = os.path.join(tmp, "out")
            later = (v.utc_now() + dt.timedelta(hours=1)).isoformat()
            with contextlib.redirect_stdout(io.StringIO()):
                rc = main(["--run", "--out-dir", out, "--stop-new-rows-at", later])
                rc2 = main(["--analyse", "--out-dir", out])
            res = json.load(open(os.path.join(out, "obs_result.json")))
            ck("main --run then --analyse score every planned row",
               rc == 0 and rc2 == 0 and res["n_scored"] == 30, f"rc={rc},{rc2}")
            ck("all five arms and the wrong-assignment rival are reported",
               set(res["mean_r"]) == {"model", "model_full_text", "mean_shift",
                                     "prompt_echo", "observed_mean_leave_one_out",
                                     "model_wrong_knockdown"})
            ck("the run used 700 new tokens, the 12,900 MiB cap and the lease",
               seen["max_new"] == v.MAX_NEW and seen["cap_mib"] == 12900 and seen["lease"])
            ck("the fingerprint names this file and its rules",
               res["header"]["identity"]["obs_sha256"] == n.sha_file(os.path.abspath(__file__)))
            os.remove(os.path.join(out, "rows", n.row_key(build_plan(kg, pop)[3]) + ".raw.json"))
            with contextlib.redirect_stdout(io.StringIO()):
                main(["--analyse", "--out-dir", out])
            res = json.load(open(os.path.join(out, "obs_result.json")))
            ck("a missing row is listed, not scored", res["n_scored"] == 29)
    finally:
        (v.clear_gpu, v.shared_lease, runner.load_model, runner.load_decoder,
         runner.gpu_free_mib, runner.MODEL_DIR, runner.MAX_NEW_TOKENS, env, g["H5AD"]) = saved
        if env is None:
            os.environ.pop("CELLGEMMA_DIR", None)
        else:
            os.environ["CELLGEMMA_DIR"] = env
    print(f"\nOBS SELF-TEST (stand-ins, no GPU, no weights): {sum(results)}/{len(results)} pass")
    print(f"sha256: {n.sha_file(os.path.abspath(__file__))}")
    return 0 if all(results) else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = ap.add_mutually_exclusive_group(required=True)
    for m in ("selftest", "plan", "run", "analyse"):
        mode.add_argument(f"--{m}", action="store_true")
    ap.add_argument("--out-dir")
    ap.add_argument("--stop-new-rows-at")
    args = ap.parse_args(argv)
    try:
        if args.selftest:
            return selftest()
        model_dir = os.environ.get("CELLGEMMA_DIR", "")
        if not os.path.isdir(model_dir):
            ap.error("set CELLGEMMA_DIR")
        runner.MODEL_DIR = model_dir
        if args.plan:
            _, kg = n.load_inputs(model_dir)
            for i, g in enumerate(population(kg, H5AD)):
                print(f"{i:03d} {g}")
            return 0
        if not args.out_dir:
            ap.error("--out-dir is required")
        if args.run:
            if not args.stop_new_rows_at:
                ap.error("--run needs --stop-new-rows-at")
            stop = dt.datetime.fromisoformat(args.stop_new_rows_at.replace("Z", "+00:00"))
            v.load_all = lambda md: load_all(md, H5AD)
            v.LEASE_HOLDER = "cellgemma-obs"
            return v.run(model_dir, args.out_dir, stop)
        res = analyse(model_dir, args.out_dir, H5AD)
        print("scored", res["n_scored"], "of", res.get("n_planned"))
        for k, x in res.get("model_minus", {}).items():
            print(f"model minus {k:30s} {x['mean']:+.4f}  CI95 "
                  f"[{x['ci95'][0]:+.4f}, {x['ci95'][1]:+.4f}]")
        return 0
    except n.Refusal as ex:
        print(f"REFUSED: {ex}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
