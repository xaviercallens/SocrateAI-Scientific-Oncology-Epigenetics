#!/usr/bin/env python3
"""OncoGraph on the machine's Redis (fast graph index and cache) and ChromaDB (semantic search over statements).

    python3 -I ontology/stores.py redis-load            # graph into Redis DB 9, keys prefixed "oncograph:"
    python3 -I ontology/stores.py redis-rollup CURIE    # specialise/generalise answered from Redis
    python3 -I ontology/stores.py redis-check           # Redis answers == in-memory answers for every concept
    CHROMA_PY -I ontology/stores.py chroma-index        # needs the chromadb package (AutoevolveAI venv has it)
    CHROMA_PY -I ontology/stores.py search "query" [-k 5]
    CHROMA_PY -I ontology/stores.py chroma-check        # retrieval sanity queries
    CHROMA_PY -I ontology/stores.py chroma-index-docs BUNDLE_DIR   # result-text sections of an open bundle (ontology/open_bundle.py)
    CHROMA_PY -I ontology/stores.py search-docs "query" [-k 5]
    CHROMA_PY -I ontology/stores.py chroma-index-latent latent_embeddings.npz   # model hidden states + text baseline (392 iPSC genes)
    CHROMA_PY -I ontology/stores.py latent-neighbours GENE [-k 10]   # nearest genes, latent vs text, overlap
with CHROMA_PY=~/xdev/AutoevolveAI/.venv/bin/python

Rules: the Redis server is shared (other projects, ~390k keys, no password). This module uses only DB 9 and the
prefix "oncograph:", refuses to load if DB 9 holds foreign keys, never calls FLUSHDB/FLUSHALL. Redis client is a
stdlib RESP socket (no redis-py needed). Chroma uses its cached local all-MiniLM-L6-v2 ONNX model (no network) and
its own folder, not the other projects' collections. Semantic similarity finds candidates; it proves nothing:
every hit is shown with its design, limits, tier and the leakage notes of the graph.
Drafted 2026-12-09 by a language model; not human-reviewed.
"""
import os
import socket
import sys
import pathlib
import time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import oncograph as og

HOST, PORT, DB, P = os.environ.get("ONCO_REDIS_HOST", "127.0.0.1"), int(os.environ.get("ONCO_REDIS_PORT", "6379")), int(os.environ.get("ONCO_REDIS_DB", "9")), "oncograph:"
CHROMA_DIR = os.environ.get("ONCO_CHROMA_DIR", "/mnt/data/xdev-cache/oncograph_chroma")
COLLECTION = "oncograph_v1"


class Resp:
    """Minimal Redis client: enough for SELECT, PING, HSET, SADD, SMEMBERS, HGETALL, SCAN, DEL, SET, GET."""
    def __init__(self):
        self.s = socket.create_connection((HOST, PORT), 3)
        self.f = self.s.makefile("rb")
        self.cmd("SELECT", str(DB))

    def cmd(self, *a):
        a = [x if isinstance(x, bytes) else str(x).encode() for x in a]
        self.s.sendall(b"*%d\r\n" % len(a) + b"".join(b"$%d\r\n%s\r\n" % (len(x), x) for x in a))
        return self._read()

    def pipeline(self, cmds):
        buf = b""
        for a in cmds:
            a = [x if isinstance(x, bytes) else str(x).encode() for x in a]
            buf += b"*%d\r\n" % len(a) + b"".join(b"$%d\r\n%s\r\n" % (len(x), x) for x in a)
        self.s.sendall(buf)
        return [self._read() for _ in cmds]

    def _read(self):
        line = self.f.readline().rstrip(b"\r\n")
        t, rest = line[:1], line[1:]
        if t == b"+": return rest.decode()
        if t == b"-": raise RuntimeError(rest.decode())
        if t == b":": return int(rest)
        if t == b"$":
            n = int(rest)
            if n < 0: return None
            d = self.f.read(n + 2)[:-2]
            return d.decode("utf-8", "replace")
        if t == b"*":
            n = int(rest)
            return None if n < 0 else [self._read() for _ in range(n)]
        raise RuntimeError("bad reply " + repr(line))


def own_keys(r):
    cur, out = "0", []
    while True:
        cur, ks = r.cmd("SCAN", cur, "MATCH", P + "*", "COUNT", 1000)
        out += ks
        if cur == "0":
            return out


def redis_load():
    r = Resp()
    total = r.cmd("DBSIZE")
    mine = own_keys(r)
    if total != len(mine):
        raise SystemExit(f"STOP: Redis DB {DB} holds {total - len(mine)} keys outside the prefix {P!r}; choose another ONCO_REDIS_DB")
    for i in range(0, len(mine), 500):
        r.cmd("DEL", *mine[i:i + 500])
    g = og.load()
    cmds = []
    for nid, n in g.nodes.items():
        h = {"label": n["label"], "kind": n["kind"], "labels": ",".join(sorted(n["labels"]))}
        for k in ("curie", "verified", "direction", "tier", "package", "pmid", "doi", "design", "limits", "statement"):
            if n.get(k): h[k] = n[k]
        cmds.append(["HSET", P + "n:" + nid] + [x for kv in h.items() for x in kv])
    for s, rel, d, _ in g.edges:
        cmds.append(["SADD", f"{P}out:{rel}:{s}", d])
        cmds.append(["SADD", f"{P}in:{rel}:{d}", s])
        if rel in ("IS_A", "INSTANCE_OF"):
            cmds.append(["SADD", P + "children:" + d, s])
            cmds.append(["SADD", P + "parents:" + s, d])
        if rel == "ABOUT":
            cmds.append(["SADD", P + "about:" + d, s])
    cmds.append(["HSET", P + "meta", "loaded_at", time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "nodes", len(g.nodes), "edges", len(g.edges)])
    for i in range(0, len(cmds), 2000):
        r.pipeline(cmds[i:i + 2000])
    print(f"loaded {len(g.nodes)} nodes, {len(g.edges)} edges into Redis DB {DB} ({len(own_keys(r))} keys, prefix {P})")


def redis_descendants(r, c):
    seen, todo = set(), [c]
    while todo:
        for x in r.cmd("SMEMBERS", P + "children:" + todo.pop()):
            if x not in seen:
                seen.add(x); todo.append(x)
    return seen


def redis_rollup(r, c):
    below = {c} | redis_descendants(r, c)
    ev = {}
    for k in below:
        items = []
        for src in r.cmd("SMEMBERS", P + "about:" + k):
            h = r.cmd("HGETALL", P + "n:" + src); d = dict(zip(h[::2], h[1::2]))
            items.append((src, "own" if "Claim" in d.get("labels", "") else "cohort" if "Cohort" in d.get("labels", "") else "external", d.get("direction", "")))
        ev[k] = sorted(items)
    return ev


def redis_check():
    r = Resp(); g = og.load(); bad = 0
    for c in g.nodes:
        if "Concept" not in g.nodes[c]["labels"] and "ProgramSlot" not in g.nodes[c]["labels"]:
            continue
        a = {k: sorted(v) for k, v in redis_rollup(r, c).items() if v}
        b = {k: sorted(v) for k, v in g.rollup(c)["at_or_below"].items() if v}
        if a != b:
            bad += 1; print("MISMATCH", c)
    print("REDIS CHECK:", "PASS (Redis rollup == in-memory rollup for every concept)" if not bad else f"FAIL ({bad})")
    return 0 if not bad else 1


def _texts(g):
    for nid, n in g.nodes.items():
        if "Claim" in n["labels"] or "ExternalResult" in n["labels"]:
            yield nid, n.get("statement", ""), n
        elif "Concept" in n["labels"] and n["label"]:
            yield nid, (n["label"] + ". " + n.get("note", "")).strip(), n


def chroma_index():
    import chromadb
    g = og.load()
    cl = chromadb.PersistentClient(path=CHROMA_DIR)
    try: cl.delete_collection(COLLECTION)
    except Exception: pass
    col = cl.create_collection(COLLECTION, metadata={"hnsw:space": "cosine", "embedding": "chroma default all-MiniLM-L6-v2 (local ONNX)"})
    ids, docs, metas = [], [], []
    for nid, text, n in _texts(g):
        if not text: continue
        kind = "claim" if "Claim" in n["labels"] else "external" if "ExternalResult" in n["labels"] else "concept"
        ids.append(nid); docs.append(text)
        metas.append({"kind": kind, "direction": n.get("direction", ""), "tier": n.get("tier", ""), "pmid": n.get("pmid", ""), "label": n["label"][:120]})
    for i in range(0, len(ids), 128):
        col.add(ids=ids[i:i + 128], documents=docs[i:i + 128], metadatas=metas[i:i + 128])
    print(f"indexed {len(ids)} texts in {CHROMA_DIR}/{COLLECTION}")


DOCS_COLLECTION = "oncograph_docs_v1"


def chroma_index_docs(bundle_dir):
    """Index the result-text sections of an open bundle (ontology/open_bundle.py build DIR) into a second collection."""
    import chromadb
    import json
    with open(os.path.join(bundle_dir, "docs.jsonl"), encoding="utf-8") as f:
        rows = [json.loads(line) for line in f]
    cl = chromadb.PersistentClient(path=CHROMA_DIR)
    try: cl.delete_collection(DOCS_COLLECTION)
    except Exception: pass
    col = cl.create_collection(DOCS_COLLECTION, metadata={"hnsw:space": "cosine", "embedding": "chroma default all-MiniLM-L6-v2 (local ONNX)"})
    for i in range(0, len(rows), 128):
        b = rows[i:i + 128]
        col.add(ids=[r["doc_id"] for r in b], documents=[r["text"] for r in b],
                metadatas=[{"source": r["source"], "section": r["section"][:120], "sha256": r["sha256"]} for r in b])
    print(f"indexed {len(rows)} sections in {CHROMA_DIR}/{DOCS_COLLECTION}")


LATENT_COLLECTIONS = {"last": "oncograph_latent_last_v1", "text": "oncograph_latent_text3gram_v1"}


def _latent_vectors(npz_path):
    """Centred last-layer hidden states (as in the registered probe) and the hashed 3-gram text vectors of the same sentences."""
    import numpy as np
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sim"))
    import cellgemma_latent_probe as lp
    with np.load(npz_path, allow_pickle=False) as z:
        genes, sents, last = [str(g) for g in z["genes"]], [str(s) for s in z["sentences"]], z["last"].astype("float64")
    last = last - last.mean(axis=0, keepdims=True)
    text = lp.text_embedding(sents)
    text = text - text.mean(axis=0, keepdims=True)
    return genes, {"last": last, "text": text}


def chroma_index_latent(npz_path):
    """CellGemma hidden states of the 392 iPSC gene sentences (latent probe, 2026-12-13) and their text baseline, one collection each."""
    import chromadb
    import hashlib
    genes, vecs = _latent_vectors(npz_path)
    with open(npz_path, "rb") as f:
        sha = hashlib.sha256(f.read()).hexdigest()
    cl = chromadb.PersistentClient(path=CHROMA_DIR)
    for key, name in LATENT_COLLECTIONS.items():
        try: cl.delete_collection(name)
        except Exception: pass
        col = cl.create_collection(name, metadata={"hnsw:space": "cosine", "source_sha256": sha,
                                                   "what": "CellGemma e4b 6212145e last hidden layer, mean over tokens, centred" if key == "last" else "hashed character 3-grams of the same sentence, no model, centred"})
        col.add(ids=genes, embeddings=[v.tolist() for v in vecs[key]], metadatas=[{"gene": g, "kind": key} for g in genes])
        print(f"indexed {len(genes)} genes in {name}")


def latent_neighbours(gene, k=10):
    """Nearest genes in the model's latent space and in the text baseline, with their overlap."""
    import chromadb
    cl = chromadb.PersistentClient(path=CHROMA_DIR)
    out = {}
    for key, name in LATENT_COLLECTIONS.items():
        col = cl.get_collection(name)
        e = col.get(ids=[gene.upper()], include=["embeddings"])["embeddings"]
        if e is None or len(e) == 0:
            print(f"{gene}: not in {name}"); return None
        r = col.query(query_embeddings=[list(e[0])], n_results=k + 1)
        out[key] = [i for i in r["ids"][0] if i != gene.upper()][:k]
        print(f"{key:5s}: " + " ".join(out[key]))
    print(f"overlap: {len(set(out['last']) & set(out['text']))} of {k}")
    return out


def search_docs(q, k=5):
    import chromadb
    col = chromadb.PersistentClient(path=CHROMA_DIR).get_collection(DOCS_COLLECTION)
    r = col.query(query_texts=[q], n_results=k)
    for i, d, m, dist in zip(r["ids"][0], r["documents"][0], r["metadatas"][0], r["distances"][0]):
        print(f"{dist:.3f}  {i}  [{m['section']}]\n      {d[:220].replace(chr(10), ' ')}")
    return r["ids"][0]


def search(q, k=5, kinds=("claim", "external")):
    import chromadb
    g = og.load()
    col = chromadb.PersistentClient(path=CHROMA_DIR).get_collection(COLLECTION)
    res = col.query(query_texts=[q], n_results=k, where={"kind": {"$in": list(kinds)}})
    notes = {}
    for _lvl, rule, text in g.leak_check():
        for nid in g.nodes:
            if nid in text and "Claim" in g.nodes[nid]["labels"]:
                notes.setdefault(nid, []).append(f"{rule}: {text[:110]}")
    out = []
    for nid, dist in zip(res["ids"][0], res["distances"][0]):
        n = g.nodes[nid]
        concepts = [d for d, _ in g.out(nid, "ABOUT")]
        out.append({"id": nid, "distance": round(dist, 3), "kind": "own" if "Claim" in n["labels"] else "external", "direction": n.get("direction"),
                    "tier": n.get("tier"), "limits": n.get("limits", ""), "concepts": [(c, g.nodes[c]["label"] if c in g.nodes else "") for c in concepts],
                    "ancestors": sorted({a for c in concepts for a in g.ancestors(c)})[:6], "leak_notes": notes.get(nid, []), "statement": n.get("statement", "")})
    return out


def show(hits):
    for h in hits:
        print(f"[{h['distance']}] {h['id']}  ({h['kind']}, {h['direction']}, tier {h['tier']})")
        print("   ", h["statement"][:220])
        if h["limits"]: print("    limits:", h["limits"])
        print("    concepts:", "; ".join(f"{c} {label}" for c, label in h["concepts"])[:200])
        for n in h["leak_notes"]: print("    LEAK-RULE", n)


def chroma_check():
    tests = [("aspirin and colon cancer incidence", "ext:rothwell2010"), ("curvature at the tumour stroma boundary within patients", "own:D214_wp"),
             ("HPV vaccine cervical cancer", "ext:lei2020"), ("same data null shuffle OrgaGemma", "own:D223_null"), ("imatinib BCR-ABL chronic myeloid leukemia", "ext:druker2001")]
    ok = 0
    for q, want in tests:
        got = [h["id"] for h in search(q, 3)]
        good = want in got; ok += good
        print(("PASS " if good else "FAIL ") + q, "->", got)
    print(f"CHROMA CHECK: {ok}/{len(tests)} (top-3 contains the expected result)")
    return 0 if ok == len(tests) else 1


def main(a):
    c = a[1] if len(a) > 1 else ""
    if c == "redis-load": redis_load()
    elif c == "redis-rollup":
        for k, v in sorted(redis_rollup(Resp(), a[2]).items()):
            for e in v: print(k, e)
    elif c == "redis-check": return redis_check()
    elif c == "chroma-index": chroma_index()
    elif c == "search": show(search(a[2], int(a[a.index("-k") + 1]) if "-k" in a else 5))
    elif c == "chroma-check": return chroma_check()
    elif c == "chroma-index-docs": chroma_index_docs(a[2])
    elif c == "chroma-index-latent": chroma_index_latent(a[2])
    elif c == "latent-neighbours": latent_neighbours(a[2], int(a[a.index("-k") + 1]) if "-k" in a else 10)
    elif c == "search-docs": search_docs(a[2], int(a[a.index("-k") + 1]) if "-k" in a else 5)
    else: print(__doc__); return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
