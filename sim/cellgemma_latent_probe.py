#!/usr/bin/env python3
"""Latent-space probe: do CellGemma's internal representations of a gene's knowledge-graph sentence carry knowledge of
which genes have similar knockdown effects?  (Test 1 of docs/MODELES-T4-ETAT-2026-12-12.md, section 4.)

Written 2026-12-12 by a language model (Claude). Not human-checked. Rule: protocol/CELLGEMMA-LATENT-PROBE-PREREG.md
(draft until the owner merges it) and its AMENDMENTS entry. No generation: one forward pass per gene.

  embed:   one forward pass per eligible gene (sentence only), mean over tokens of two layers (middle and last), saved to npz
  analyse: Spearman rho between the pairwise cosine of the embeddings and the pairwise similarity of the OBSERVED knockdown
           signatures (generic mean effect removed), against a label-permutation null; text and random baselines. CPU.

  python3 -I -B sim/cellgemma_latent_probe.py --selftest
  CELLGEMMA_DIR=... IPSC_BULK=... IPSC_CONTROLS=... python3 -I -B sim/cellgemma_latent_probe.py --embed --out-dir D --expect-bulk-sha S --expect-controls-sha S
  CELLGEMMA_DIR=... IPSC_BULK=... IPSC_CONTROLS=... python3 -I -B sim/cellgemma_latent_probe.py --analyse --out-dir D --expect-bulk-sha S --expect-controls-sha S
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402

B_PERM = 1000
B_BOOT = 200
SEED = 20261213
ALPHA = 0.025            # two layers, Bonferroni
MIN_GENES = 100
LAYERS = ("middle", "last")


def zrank(x: np.ndarray) -> np.ndarray:
    """Rank (average ties not needed for continuous data) then standardise."""
    r = np.empty(len(x), dtype=np.float64)
    r[np.argsort(x, kind="stable")] = np.arange(len(x))
    r -= r.mean()
    return r / (np.linalg.norm(r) + 1e-30)


def cos_matrix(E: np.ndarray) -> np.ndarray:
    E = E - E.mean(axis=0, keepdims=True)          # centre across genes: the shared offset of a language model is not knowledge
    E = E / (np.linalg.norm(E, axis=1, keepdims=True) + 1e-30)
    return E @ E.T


def sig_similarity(D: np.ndarray) -> np.ndarray:
    """Pearson between knockdown signatures after removing the mean signature over all targets (the generic effect)."""
    X = D - D.mean(axis=0, keepdims=True)
    X = X - X.mean(axis=1, keepdims=True)
    X = X / (np.linalg.norm(X, axis=1, keepdims=True) + 1e-30)
    return X @ X.T


def rho(Ce: np.ndarray, Cs: np.ndarray, idx: np.ndarray | None = None) -> float:
    n = Ce.shape[0]
    iu = np.triu_indices(n, 1)
    a, b = Ce[iu], Cs[iu]
    return float(zrank(a) @ zrank(b))


def perm_null(Ce: np.ndarray, Cs: np.ndarray, b: int, seed: int) -> np.ndarray:
    n = Ce.shape[0]
    iu = np.triu_indices(n, 1)
    zs = zrank(Cs[iu])
    rng = np.random.default_rng(seed)
    out = np.empty(b)
    for k in range(b):
        p = rng.permutation(n)
        out[k] = zrank(Ce[np.ix_(p, p)][iu]) @ zs
    return out


def boot_ci(Ce: np.ndarray, Cs: np.ndarray, b: int, seed: int) -> list[float]:
    """Bootstrap over genes; pairs of the same resampled gene are dropped."""
    n = Ce.shape[0]
    rng = np.random.default_rng(seed)
    vals = []
    for _ in range(b):
        idx = np.unique(rng.integers(0, n, n))          # unique genes of a resample (about 63 %)
        sub = np.ix_(idx, idx)
        vals.append(rho(Ce[sub], Cs[sub]))
    return [float(np.percentile(vals, 2.5)), float(np.percentile(vals, 97.5))]


def text_embedding(sentences: list[str], dim: int = 512) -> np.ndarray:
    """Baseline with NO model: hashed character 3-gram counts of the same sentence (tf-idf weighted)."""
    X = np.zeros((len(sentences), dim))
    for i, s in enumerate(sentences):
        s = s.lower()
        for j in range(len(s) - 2):
            X[i, int(hashlib.md5(s[j:j + 3].encode()).hexdigest(), 16) % dim] += 1.0
    df = (X > 0).sum(axis=0)
    X = np.log1p(X) * np.log((1 + len(sentences)) / (1 + df))
    return X


def verdict(rho_obs: float, p: float, ci: list[float], n: int) -> str:
    if n < MIN_GENES:
        return "NOT_EVALUABLE"
    return "PASS" if (p <= ALPHA and ci[0] > 0 and rho_obs > 0) else "FAIL"


def analyse_arrays(emb: dict, sentences: list[str], D: np.ndarray, b_perm: int = B_PERM, b_boot: int = B_BOOT) -> dict:
    Cs = sig_similarity(D)
    n = D.shape[0]
    rng = np.random.default_rng(SEED)
    base = {"text_hashed_3gram": cos_matrix(text_embedding(sentences)),
            "random_vectors": cos_matrix(rng.normal(size=(n, 64)))}
    out = {"n_genes": n, "alpha_per_layer": ALPHA, "layers": {}, "baselines": {}}
    for name, C in base.items():
        out["baselines"][name] = {"rho": rho(C, Cs)}
    for layer in LAYERS:
        C = cos_matrix(emb[layer])
        r = rho(C, Cs)
        null = perm_null(C, Cs, b_perm, SEED + 1)
        p = float((1 + (null >= r).sum()) / (len(null) + 1))
        ci = boot_ci(C, Cs, b_boot, SEED + 2)
        diff = {nm: r - rho(base[nm], Cs) for nm in base}
        out["layers"][layer] = {"rho": r, "perm_p_one_sided": p, "perm_null_mean": float(null.mean()),
                                "perm_null_sd": float(null.std(ddof=1)), "boot_ci95_over_genes": ci,
                                "verdict": verdict(r, p, ci, n), "rho_minus_baseline": {k: float(v) for k, v in diff.items()}}
    out["verdict"] = "PASS" if any(v["verdict"] == "PASS" for v in out["layers"].values()) else (
        "NOT_EVALUABLE" if n < MIN_GENES else "FAIL")
    return out


def selftest() -> int:
    ok = []

    def ck(name, cond, detail=""):
        ok.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name:78s} {detail}")

    rng = np.random.default_rng(0)
    n, m = 150, 40
    latent = rng.normal(size=(n, 6))
    D = latent @ rng.normal(size=(6, m)) + 0.5 * rng.normal(size=(n, m))
    sents = [f"gene {i} is a regulator of process {int(latent[i, 0] > 0)}" for i in range(n)]
    good = latent @ rng.normal(size=(6, 32)) + 0.5 * rng.normal(size=(n, 32))
    emb_good = {"middle": good, "last": rng.normal(size=(n, 32))}
    r = analyse_arrays(emb_good, sents, D, b_perm=200, b_boot=40)
    ck("planted knowledge: the informative layer passes", r["layers"]["middle"]["verdict"] == "PASS", f"rho {r['layers']['middle']['rho']:.3f}")
    ck("random layer in the same run does not pass", r["layers"]["last"]["verdict"] == "FAIL", f"p {r['layers']['last']['perm_p_one_sided']:.3f}")
    ck("overall verdict is PASS when one layer passes", r["verdict"] == "PASS")
    r2 = analyse_arrays({"middle": rng.normal(size=(n, 32)), "last": rng.normal(size=(n, 32))}, sents, D, b_perm=200, b_boot=40)
    ck("pure noise: both layers fail, overall FAIL", r2["verdict"] == "FAIL")
    r3 = analyse_arrays({k: v[:50] for k, v in emb_good.items()}, sents[:50], D[:50], b_perm=20, b_boot=5)
    ck("under 100 genes is NOT_EVALUABLE", r3["verdict"] == "NOT_EVALUABLE")
    ck("the generic mean effect is removed: adding a constant to all signatures changes nothing",
       np.allclose(sig_similarity(D), sig_similarity(D + 5.0)))
    ck("the shared embedding offset is removed: adding a constant vector changes nothing",
       np.allclose(cos_matrix(good), cos_matrix(good + 3.0)))
    ck("deterministic", analyse_arrays(emb_good, sents, D, 50, 10)["layers"]["middle"]["rho"] == analyse_arrays(emb_good, sents, D, 50, 10)["layers"]["middle"]["rho"])
    print(f"\nLATENT PROBE SELF-TEST: {sum(ok)}/{len(ok)} pass\nsha256: {hashlib.sha256(open(os.path.abspath(__file__), 'rb').read()).hexdigest()}")
    return 0 if all(ok) else 1


def _inputs(args):
    import t4_cellgemma_ipsc as ip
    n, runner, sp, jc = ip.n, ip.runner, ip.sp, ip.jc
    model_dir = os.environ.get("CELLGEMMA_DIR", "")
    if not os.path.isdir(model_dir):
        raise SystemExit("set CELLGEMMA_DIR")
    ip.EXPECT["bulk"], ip.EXPECT["controls"] = args.expect_bulk_sha, args.expect_controls_sha
    ip.check_pins()
    _, kg = n.load_inputs(model_dir)
    bulk, controls = ip.load_bulk(ip.paths()[0]), ip.load_controls()
    ev, bank, _ = ip.split(kg, bulk)
    pool = [g for g in ip.eligible(bulk) if g in kg]
    return ip, n, runner, sp, jc, model_dir, kg, bulk, controls, sorted(pool)


def embed(args) -> int:
    ip, n, runner, sp, jc, model_dir, kg, bulk, controls, genes = _inputs(args)
    import t4_cellgemma_v3 as v
    import torch
    runner.MODEL_DIR = model_dir
    os.makedirs(args.out_dir, exist_ok=True)
    sents = [runner.kg_sentence(kg, g) for g in genes]
    mid, last = [], []
    with v.shared_lease(3600):
        v.clear_gpu()
        free = runner.gpu_free_mib()
        if free - v.CAP_MIB - v.CONTEXT_MIB < v.FLOOR_MIB:
            raise n.Refusal(f"only {free} MiB free: cap {v.CAP_MIB} + context {v.CONTEXT_MIB} would breach {v.FLOOR_MIB}")
        wd = runner.VramWatchdog()
        with wd:
            tok, model, info = runner.load_model(wd, **v.LOAD)
            for i, s in enumerate(sents):
                wd.check()
                inp = tok("<bos>" + s, return_tensors="pt", add_special_tokens=False).to(model.device)
                with torch.no_grad():
                    out = model(**inp, output_hidden_states=True, logits_to_keep=1)
                hs = out.hidden_states
                mid.append(hs[len(hs) // 2][0].float().mean(dim=0).cpu().numpy())
                last.append(hs[-1][0].float().mean(dim=0).cpu().numpy())
                if (i + 1) % 50 == 0:
                    print(f"[embed] {i + 1}/{len(sents)}", flush=True)
    path = os.path.join(args.out_dir, "latent_embeddings.npz")
    np.savez_compressed(path, genes=np.array(genes), sentences=np.array(sents), middle=np.stack(mid), last=np.stack(last),
                        n_hidden_states=len(hs), load=json.dumps(info, default=str))
    print("saved", path, "sha256", n.sha_file(path))
    return 0


def analyse(args) -> int:
    ip, n, runner, sp, jc, model_dir, kg, bulk, controls, genes = _inputs(args)
    z = np.load(os.path.join(args.out_dir, "latent_embeddings.npz"), allow_pickle=False)
    if [str(g) for g in z["genes"]] != genes:
        raise n.Refusal("embedded genes differ from the eligible pool")
    x = jc.cell_ctx(model_dir, controls, 0)
    cells = np.array([c["expression"] for c in controls[ip.DEC]["cells"]], dtype=np.float64)
    o = sp.observed_deltas(bulk, x["genes"], cells, "anchored")
    deltas = o["deltas"]
    sel = [i for i, g in enumerate(genes) if g in deltas]
    D = np.stack([deltas[genes[i]] for i in sel])
    emb = {k: z[k][sel] for k in LAYERS}
    res = analyse_arrays(emb, [str(z["sentences"][i]) for i in sel], D)
    res["header"] = {"label": "LATENT PROBE: CellGemma representations of the knowledge-graph sentence vs observed iPSC knockdown signature similarity",
                     "gate_file": "protocol/CELLGEMMA-LATENT-PROBE-PREREG.md", "embeddings_sha256": n.sha_file(os.path.join(args.out_dir, "latent_embeddings.npz")),
                     "script_sha256": n.sha_file(os.path.abspath(__file__)), "bulk_sha256": n.sha_file(ip.paths()[0]),
                     "n_hidden_states": int(z["n_hidden_states"])}
    n.atomic_write(os.path.join(args.out_dir, "latent_probe_result.json"), res)
    for k, v_ in res["layers"].items():
        print(f"{k}: rho {v_['rho']:+.4f} perm p {v_['perm_p_one_sided']:.4f} CI {v_['boot_ci95_over_genes']} {v_['verdict']}")
    print("baselines:", {k: round(v_["rho"], 4) for k, v_ in res["baselines"].items()}, "verdict:", res["verdict"])
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for m in ("selftest", "embed", "analyse"):
        ap.add_argument(f"--{m}", action="store_true")
    ap.add_argument("--out-dir")
    ap.add_argument("--expect-bulk-sha")
    ap.add_argument("--expect-controls-sha")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if not a.out_dir:
        ap.error("--out-dir is required")
    try:
        return embed(a) if a.embed else analyse(a)
    except Exception as ex:  # noqa: BLE001
        if ex.__class__.__name__ == "Refusal":
            print(f"REFUSED: {ex}", file=sys.stderr)
            return 2
        raise


if __name__ == "__main__":
    sys.exit(main())
