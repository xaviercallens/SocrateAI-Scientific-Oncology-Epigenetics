"""KG-neighbour lookup baseline on MEASURED K562 CRISPRi pseudobulk (Replogle 2022, essential screen).
No model is loaded.  Usage: python -I -B kg_lookup_baseline.py --selftest | --run OUT.json
Protocol, written before the first real run:
  delta_p = log1p(1e4 * x_p / sum x_p) - mean of the same over non-targeting rows; rows of one gene averaged.
  Eligible p: has >= 1 focal-sentence neighbour (other than itself) that was also perturbed.
  Predictors (p never used): no_change (zeros); mean_shift (mean delta of all other targets);
  kg_lookup (mean delta of p's focal-sentence neighbours); random_k (same number of random targets,
  20 draws, metric averaged); scrambled_sentence (neighbour set of another eligible gene, 20 draws).
  The target gene's own readout is removed before scoring.
  Metrics: r = Pearson(pred, obs); r_resid = Pearson(pred - mean_shift, obs - mean_shift); MSE.
  PRIMARY: mean over p of r_resid(kg_lookup) - r_resid(scrambled_sentence), bootstrap 95% interval
  over p (optimistic: targets in one complex are not independent).
  Only aggregates are written; no per-gene result is printed."""
import sys, json, hashlib
import numpy as np
KG = "/mnt/disks/disk-socrateai-local-1/cellgemma_hf/cellgemma-e4b-6212145e/kg_sentences.json"
D = "/mnt/disks/disk-socrateai-local-1/cellgemma_groundtruth/replogle2022_fs20029387/"
SEED, DRAWS, BOOT = 20261204, 20, 2000


def focal_neighbours(kg, gene):
    out = []
    for line in kg.get(gene, "").strip().split("\n")[1:]:
        p = line.split()
        if len(p) == 3 and p[0] == gene and p[2] != gene:
            out.append(p[2])
    return out


def pearson(a, b):
    a = a - a.mean()
    b = b - b.mean()
    d = np.sqrt((a * a).sum() * (b * b).sum())
    return float((a * b).sum() / d) if d > 0 else 0.0


def evaluate(delta, targets, readouts, nbrs, subset=None):
    rng = np.random.default_rng(SEED)
    n = len(targets)
    idx = {t: i for i, t in enumerate(targets)}
    N = {t: sorted({idx[g] for g in nbrs.get(t, []) if g in idx and g != t}) for t in targets}
    elig = [t for t in targets if N[t]]
    total = delta.sum(0)
    ro = {}  # a symbol can label several readout columns; drop all of them for the target
    for i, g in enumerate(readouts):
        ro.setdefault(g, []).append(i)
    names = ("mean_shift", "kg_lookup", "random_k", "scrambled_sentence")
    acc = {m: {k: [] for k in ("r", "r_resid", "mse")} for m in names + ("no_change",)}
    for t in elig:
        i = idx[t]
        keep = np.ones(len(readouts), bool) if subset is None else subset.copy()
        if t in ro:
            keep[ro[t]] = False
        y = delta[i][keep]
        ms = ((total - delta[i]) / (n - 1))[keep]

        def score(pred):
            return pearson(pred, y), pearson(pred - ms, y - ms), float(((pred - y) ** 2).mean())

        def put(m, s):
            for k, v in zip(("r", "r_resid", "mse"), s):
                acc[m][k].append(v)

        acc["no_change"]["mse"].append(float((y ** 2).mean()))
        put("mean_shift", (pearson(ms, y), 0.0, float(((ms - y) ** 2).mean())))
        put("kg_lookup", score(delta[N[t]].mean(0)[keep]))
        k = len(N[t])
        others = np.delete(np.arange(n), i)
        put("random_k", np.mean([score(delta[rng.choice(others, k, replace=False)].mean(0)[keep])
                                 for _ in range(DRAWS)], axis=0))
        sc = []
        while len(sc) < DRAWS:
            u = elig[rng.integers(len(elig))]
            s = [j for j in N[u] if j != i]
            if u != t and s:
                sc.append(score(delta[s].mean(0)[keep]))
        put("scrambled_sentence", np.mean(sc, axis=0))
    res = {"n_targets": n, "n_eligible": len(elig),
           "median_neighbours_measured": float(np.median([len(N[t]) for t in elig]))}
    for m, d in acc.items():
        res[m] = {k: {"mean": float(np.mean(v)), "median": float(np.median(v))} for k, v in d.items() if v}
    for ctrl in ("scrambled_sentence", "random_k", "mean_shift"):
        d = np.array(acc["kg_lookup"]["r_resid"]) - np.array(acc[ctrl]["r_resid"])
        b = [d[rng.integers(len(d), size=len(d))].mean() for _ in range(BOOT)]
        res["diff_r_resid_kg_minus_" + ctrl] = {
            "mean": float(d.mean()), "ci95": [float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))],
            "frac_targets_positive": float((d > 0).mean())}
    res["frac_targets_kg_mse_below_mean_shift"] = float(np.mean(
        np.array(acc["kg_lookup"]["mse"]) < np.array(acc["mean_shift"]["mse"])))
    return res


def selftest():
    rng = np.random.default_rng(1)
    targets = [f"g{i}" for i in range(60)]
    readouts = [f"r{i}" for i in range(300)]
    sig = rng.normal(size=(6, 300))
    shared = rng.normal(size=300)
    nbrs = {t: [f"g{j}" for j in range(60) if j % 6 == i % 6 and j != i][:5] for i, t in enumerate(targets)}
    planted = np.array([shared + sig[i % 6] + rng.normal(size=300) * .5 for i in range(60)])
    a = evaluate(planted, targets, readouts, nbrs)
    assert a["diff_r_resid_kg_minus_scrambled_sentence"]["ci95"][0] > 0.3, a
    null = np.array([shared + rng.normal(size=300) for _ in range(60)])
    b = evaluate(null, targets, readouts, nbrs)
    assert abs(b["diff_r_resid_kg_minus_scrambled_sentence"]["mean"]) < 0.05, b
    assert b["mean_shift"]["r"]["mean"] > 0.5
    kg = {"A": "A\nA functional B\nB functional C\nA functional A"}
    assert focal_neighbours(kg, "A") == ["B"] and focal_neighbours(kg, "Z") == []
    dup = planted.copy()
    dup[0, 0] = dup[0, 1] = 1e4
    names = ["g0", "g0"] + readouts[2:]
    assert evaluate(dup, targets, names, nbrs)["no_change"]["mse"]["mean"] < 10, "duplicate own readout kept"
    print("SELFTEST PASS (planted structure recovered; null gives no gain)")


def run(out):
    import h5py
    path = D + "K562_essential_raw_bulk_01.h5ad"
    with h5py.File(path, "r") as f:
        X = f["X"][:].astype(np.float64)
        obs = [s.decode() for s in f["obs"][f["obs"].attrs["_index"]][:]]
        cats = [s.decode() for s in f["var/__categories/gene_name"][:]]
        readouts = [cats[c] for c in f["var/gene_name"][:]]
    L = np.log1p(1e4 * X / X.sum(1, keepdims=True))
    ctl = np.array(["non-targeting" in o for o in obs])
    delta_all = L - L[ctl].mean(0)
    gene = [o.split("_")[1] for o in obs]
    targets = sorted({g for g, c in zip(gene, ctl) if not c})
    rows = {t: [] for t in targets}
    for i, (g, c) in enumerate(zip(gene, ctl)):
        if not c:
            rows[g].append(i)
    delta = np.array([delta_all[rows[t]].mean(0) for t in targets])
    kg = json.load(open(KG))
    nbrs = {t: focal_neighbours(kg, t) for t in targets}
    top = np.zeros(len(readouts), bool)
    top[np.argsort(-L[ctl].mean(0), kind="stable")[:2000]] = True
    res = {"data_kind": "MEASURED (Replogle 2022 K562 essential, raw pseudobulk); predictors are lookups, not a model",
           "sha256_h5ad": hashlib.sha256(open(path, "rb").read()).hexdigest(),
           "n_rows": len(obs), "n_control_rows": int(ctl.sum()), "n_readout_genes": len(readouts),
           "all_genes_PRIMARY": evaluate(delta, targets, readouts, nbrs),
           "top2000_control_expressed_secondary": evaluate(delta, targets, readouts, nbrs, top)}
    # coverage of OrgaGemma's curated edge genes (names only, no response values)
    root = __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "results", "")
    g = json.load(open(root + "ext_d27_orgagemma_multi_organ_atlas.json"))["cellgemma_kg_organ_grounding"]
    genes = sorted({r[k] for r in g["verified_edges"] for k in ("a", "b")})
    with h5py.File(D + "K562_gwps_raw_bulk_01.h5ad", "r") as f:
        gw = {s.decode().split("_")[1] for s in f["obs"][f["obs"].attrs["_index"]][:]}
    ctl_mean = X[ctl].mean(0)
    expr = {r: float(ctl_mean[i]) for i, r in enumerate(readouts)}
    res["orgagemma_edge_gene_coverage_in_K562"] = {
        "n_genes": len(genes),
        "perturbed_in_essential": sorted(set(genes) & set(targets)),
        "perturbed_in_genome_wide": sorted(set(genes) & gw),
        "present_as_readout": sorted(set(genes) & set(readouts)),
        "absent_as_readout": sorted(set(genes) - set(readouts)),
        "n_edges_source_perturbed_gwps_and_partner_readout": sum(
            any(a in gw and b in expr for a, b in ((r["a"], r["b"]), (r["b"], r["a"]))) for r in g["verified_edges"])}
    json.dump(res, open(out, "w"), indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    selftest()
    if sys.argv[1] == "--run":
        run(sys.argv[2])
