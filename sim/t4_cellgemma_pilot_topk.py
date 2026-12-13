"""Pilot, on the 19 DRAFT rows: score only the first K distinct genes of each
answer. CPU only; real decoder; tokenizer only, no model weights.

"First K distinct genes": in the order the model wrote them, in-vocabulary
+GENE/-GENE tokens, a repeated gene counted once (its first mention). The kept
text is re-decoded, so rank and list-length features see the truncated list.
usage: python3 -I -B pilot_topk.py FROZEN_SIM MODEL_DIR ROWS_DIR OUT.json
"""
import itertools
import json
import os
import sys

os.environ["CUDA_VISIBLE_DEVICES"] = ""
sys.dont_write_bytecode = True
sim, md, rows_dir, out = sys.argv[1:5]
sys.path.insert(0, sim)
import t4_cellgemma_null as n  # noqa: E402

n.import_sim(sim)
import numpy as np  # noqa: E402
from transformers import AutoTokenizer  # noqa: E402

n.runner.MODEL_DIR = md
controls, kg = n.load_inputs(md)
rows, _ = n.build_plan(controls, kg)
ctx = n.prepare(md, controls, rows)
c = ctx[n.K562]
vocab = set(c["genes"])
dec, _ = n.runner.load_decoder(n.K562)
tok = AutoTokenizer.from_pretrained(md)


def truncate(text, k):
    """(kept text, distinct genes kept, character end of the K-th gene or None)."""
    seen, kept, pos, end = set(), [], 0, None
    for t in text.split():
        pos = text.index(t, pos) + len(t)
        g = t[1:].upper()
        if t[:1] in "+-" and g in vocab and g not in seen:
            seen.add(g)
            kept.append(t)
            if len(seen) == k:
                end = pos
                break
    return " ".join(kept), len(seen), end


data = []
for r in rows:
    path = os.path.join(rows_dir, n.row_key(r) + ".row.json")
    if r["decoder"] == n.K562 and os.path.exists(path):
        with open(path) as fh:
            data.append((r, json.load(fh)["body"]))
assert len(data) == 19, len(data)

result = {"data_kind": "MODEL PREDICTION", "status": "PILOT on draft rows; no gate",
          "n_rows": len(data), "K": {}}
tokens = {}
for k in (None, 500, 250):
    vec, count, short = [], [], 0
    for r, b in data:
        if k is None:
            text, nd = b["raw_text"], b["n_unique_nonzero"]
        else:
            text, nd, end = truncate(b["raw_text"], k)
            if end is None:
                short += 1
            else:
                tokens.setdefault(k, []).append(
                    len(tok(b["raw_text"][:end], add_special_tokens=False)["input_ids"]))
        _, resid, _, _ = n.runner.reconstruct(text, c["genes"], c["ctrl"], c["baseline"], dec)
        v = resid.astype(np.float64)
        vec.append(v)
        count.append(int(np.count_nonzero(v)))
    distinct = [v for v, (r, _) in zip(vec, data) if r["repeat"] == 0]
    repeats = [v for v, (r, _) in zip(vec, data) if r["row_id"] == "NULL_OR_01"]
    rn = n.median_rho(list(itertools.combinations(distinct, 2)))
    rr = n.median_rho(list(itertools.combinations(repeats, 2)))
    t = n.loo_T(vec)
    x = np.array(count, float)
    rank = lambda a: np.argsort(np.argsort(a))
    entry = {
        "rows_shorter_than_K": short,
        "genes_scored_min_max": [int(x.min()), int(x.max())],
        "pearson_T_vs_genes": float(np.corrcoef(x, t)[0, 1]) if np.ptp(x) else None,
        "spearman_T_vs_genes": float(np.corrcoef(rank(x), rank(t))[0, 1]) if np.ptp(x) else None,
        "T_q95": float(np.quantile(t, 0.95)), "T_min": float(t.min()),
        "T_median": float(np.median(t)), "T_max": float(t.max()),
        "rho_null": rn["median"], "rho_repeat": rr["median"],
        "criterion": n.criterion(rn["median"], rr["median"])["verdict"],
        "T": {n.row_key(r): [int(m), float(v)] for (r, _), m, v in zip(data, count, t)},
    }
    full = [i for i, m in enumerate(count) if k and m >= k]
    if len(full) > 2:
        entry["rows_reaching_K"] = len(full)
        entry["T_min_max_rows_reaching_K"] = [float(t[full].min()), float(t[full].max())]
    if k:
        entry["tokens_to_Kth_gene_max"] = max(tokens[k])
        entry["tokens_to_Kth_gene_median"] = float(np.median(tokens[k]))
    result["K"][str(k or "all")] = entry

with open(out, "w") as fh:
    json.dump(result, fh, indent=1)
for k, e in result["K"].items():
    print("K =", k, {a: (round(b, 3) if isinstance(b, float) else b)
                     for a, b in e.items() if a != "T"})
print("T at K=500:", {a: (b[0], round(b[1], 2)) for a, b in result["K"]["500"]["T"].items()})
