"""Audit of OrgaGemma's knowledge-graph claims against the pinned kg_sentences.json.
CPU only, no model weights.  Usage: python3 -I -B kg_audit.py --selftest | --run OUT.json
Nulls (fixed before the first real run): (1) shuffled partner: second gene permuted among the
curated edges' second genes; (2) degree-matched: second gene replaced by a random gene of the
same global-degree decile.  A pair is 'present' at several strengths: focal-forward (line 'a rel b'
in entry a), either-focal (that or 'b rel a' in entry b), both-focal, anywhere (unordered pair in
any line, including lines between two neighbours of a third gene)."""
import sys, json, csv, random, hashlib, collections
KG = "/mnt/disks/disk-socrateai-local-1/cellgemma_hf/cellgemma-e4b-6212145e/kg_sentences.json"
RES = __import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)), "..", "results", "")
KEYS = ("a_to_b", "either_focal", "both_focal", "anywhere")


def parse(kg):
    focal = collections.defaultdict(set)
    directed, undirected, rels = set(), set(), collections.Counter()
    nlines = bad = 0
    focal_lines = {}
    for g, text in kg.items():
        n = 0
        for line in text.strip().split("\n")[1:]:
            p = line.split()
            if len(p) != 3:
                bad += 1
                continue
            a, r, b = p
            nlines += 1
            rels[r] += 1
            directed.add((a, b))
            undirected.add(frozenset((a, b)))
            if a == g:
                focal[g].add(b)
                n += 1
        focal_lines[g] = n
    return dict(focal=focal, directed=directed, undirected=undirected, rels=rels,
                nlines=nlines, bad=bad, focal_lines=focal_lines, nodes=set(kg))


def presence(P, a, b):
    fwd = b in P["focal"].get(a, ())
    rev = a in P["focal"].get(b, ())
    return dict(a_to_b=fwd, b_to_a=rev, either_focal=fwd or rev,
                both_focal=fwd and rev, anywhere=frozenset((a, b)) in P["undirected"])


def nulls(P, edges, reps, seed):
    rng = random.Random(seed)
    deg = collections.Counter()
    for pr in P["undirected"]:
        for g in pr:
            deg[g] += 1
    ranked = sorted(P["nodes"], key=lambda g: (deg[g], g))
    dec = {g: i * 10 // len(ranked) for i, g in enumerate(ranked)}
    pools = collections.defaultdict(list)
    for g in ranked:
        pools[dec[g]].append(g)
    obs = {k: sum(presence(P, a, b)[k] for a, b in edges) for k in KEYS}
    out = {"observed": obs, "n_edges": len(edges), "reps": reps, "seed": seed}
    for name in ("shuffled_partner", "degree_matched"):
        tot = {k: [] for k in KEYS}
        for _ in range(reps):
            if name == "shuffled_partner":
                bs = [b for _, b in edges]
                rng.shuffle(bs)
            else:
                bs = [rng.choice(pools[dec[b]]) if b in dec else b for _, b in edges]
            pr = [presence(P, a, b) if a != b else dict.fromkeys(KEYS, False)
                  for (a, _), b in zip(edges, bs)]
            for k in KEYS:
                tot[k].append(sum(x[k] for x in pr))
        out[name] = {k: dict(mean_hits=sum(v) / reps, max_hits=max(v),
                             p_ge_observed=(1 + sum(x >= obs[k] for x in v)) / (1 + reps))
                     for k, v in tot.items()}
    return out


def selftest():
    kg = {"A": "A\nA functional B\nA functional C\nB functional C", "B": "B\nB functional A",
          "C": "C\nC functional D", "D": "D\nD functional C", "E": "E"}
    P = parse(kg)
    assert P["nlines"] == 6 and P["bad"] == 0 and len(P["directed"]) == 6 and len(P["undirected"]) == 4
    assert presence(P, "A", "B")["both_focal"]
    x = presence(P, "A", "C")
    assert x["a_to_b"] and not x["b_to_a"]
    x = presence(P, "B", "C")
    assert x["anywhere"] and not x["either_focal"]
    assert not presence(P, "A", "FAKEGENE999")["anywhere"]
    assert not presence(P, "A", "E")["anywhere"]
    # null test needs several genes per degree decile: 40 disjoint pairs, every degree 1
    big = {}
    for i in range(40):
        big[f"x{i}"] = f"x{i}\nx{i} functional y{i}"
        big[f"y{i}"] = f"y{i}\ny{i} functional x{i}"
    Q = parse(big)
    n = nulls(Q, [(f"x{i}", f"y{i}") for i in range(10)], 200, 1)
    assert n["observed"]["both_focal"] == 10
    assert n["degree_matched"]["both_focal"]["mean_hits"] < 2
    assert n["shuffled_partner"]["both_focal"]["mean_hits"] < 3
    print("SELFTEST PASS")


def run(out):
    raw = open(KG, "rb").read()
    P = parse(json.loads(raw))
    counts = dict(sha256=hashlib.sha256(raw).hexdigest(), bytes=len(raw), n_nodes=len(P["nodes"]),
                  triple_lines=P["nlines"], malformed_lines=P["bad"], unique_directed=len(P["directed"]),
                  unique_undirected=len(P["undirected"]), relations=dict(P["rels"]),
                  max_focal_lines=max(P["focal_lines"].values()),
                  focal_lines_total=sum(P["focal_lines"].values()),
                  entries_at_20=sum(v == 20 for v in P["focal_lines"].values()),
                  entries_with_0=sum(v == 0 for v in P["focal_lines"].values()))
    claimed = dict(n_nodes=19881, triple_lines=1248735, focal_lines_total=275482,
                   unique_directed=445122, unique_undirected=298778)
    counts["claim_match"] = {k: counts[k] == v for k, v in claimed.items()}
    with open(RES + "ext_d26_orgagemma_lr_edges.psv") as fh:
        d26 = [(r["ligand"], r["receptor"], r["edge_id"]) for r in csv.DictReader(fh, delimiter="|")]
    g = json.load(open(RES + "ext_d27_orgagemma_multi_organ_atlas.json"))["cellgemma_kg_organ_grounding"]
    d27 = [(r["a"], r["b"], r["edge_id"]) for r in g["verified_edges"] + g["dropped_edge_records"]]
    res = {"counts": counts}
    for name, E in (("d26", d26), ("d27", d27)):
        rows = [dict(edge_id=i, a=a, b=b, in_nodes=[a in P["nodes"], b in P["nodes"]], **presence(P, a, b))
                for a, b, i in E]
        pairs = [(a, b) for a, b, i in E if i != "E41_PROBE"]
        res[name] = {"rows": rows, "nulls_excluding_absent_probe": nulls(P, pairs, 10000, 20261204)}
    json.dump(res, open(out, "w"), indent=1)
    print(json.dumps(counts, indent=1))
    for name in ("d26", "d27"):
        R = res[name]
        print(name, len(R["rows"]), "rows")
        print(json.dumps(R["nulls_excluding_absent_probe"]))
        for r in R["rows"]:
            if not r["both_focal"]:
                print("  not-both:", r["edge_id"], r["a"], r["b"], {k: r[k] for k in ("a_to_b", "b_to_a", "anywhere")})
    for a, b in (("CD274", "CTLA4"), ("IFNG", "JAK1"), ("TGFB1", "ACTA2")):
        print(a, b, presence(P, a, b))


if __name__ == "__main__":
    selftest()
    if sys.argv[1] == "--run":
        run(sys.argv[2])
