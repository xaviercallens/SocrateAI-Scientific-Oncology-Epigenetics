#!/usr/bin/env python3
"""G1c — semantic literature screen (protocol/PREREG-G1c-semantic-screen.md).

Broad PubMed retrieval through NCBI E-utilities, then ranking of every
abstract against one fixed probe text with a sentence-embedding model from
Hugging Face. Raw abstracts are cached outside the repository.

    PYTHONPATH=<site-packages with transformers> python3 sim/lit_screen.py \
        > results/lit_screen_g1c_log.txt

Environment: LIT_CACHE (cache directory), HF cache via HF_HOME. Downloads
are anonymous. Needs torch and transformers.
"""
from __future__ import annotations

import json
import os
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

QUERIES = {
    "Sa": ("DNA methylation mathematical model", 300),
    "Sb": ("DNA methylation maintenance model stochastic", 300),
    "Sc": ("epigenetic memory bistability model", 300),
    "Sd": ("CpG methylation inheritance model collaboration OR cooperative", 300),
    "Decoy": ("hip fracture surgery outcome", 40),
}
MODEL = "NeuML/pubmedbert-base-embeddings"
REVISION = "b79526d6ef3645e0df4530322e266f24c829f5ef"
PROBE = ("We prove analytically that the deterministic mean-field model of DNA "
         "methylation maintenance with collaboration between CpG sites is bistable, "
         "and we derive the exact parameter region of bistability in closed form.")
KNOWN = {"24288373": "Haerter et al.", "32613387": "Utsey and Keener"}
# G1d: another probe and known-item set can be given without changing the corpus.
if os.environ.get("LIT_PROBE"):
    PROBE = os.environ["LIT_PROBE"]
    KNOWN = dict(kv.split("=", 1) for kv in os.environ.get("LIT_KNOWN", "").split(";") if kv)
TAG = os.environ.get("LIT_TAG", "g1c")
TOP_READ, TOP_CONTROL = 30, 60
CACHE = Path(os.environ.get("LIT_CACHE", "/mnt/data/xdev-cache/elenchus-lit"))
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"


def get(url: str) -> bytes:
    for attempt in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "elenchus-lit-screen"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except Exception:
            time.sleep(2 + 3 * attempt)
    raise SystemExit(f"BLOCKED: no answer from {url[:80]}")


def esearch(term: str, retmax: int) -> tuple[list[str], int]:
    f = CACHE / ("esearch_" + urllib.parse.quote(term, safe="") + f"_{retmax}.json")
    if not f.exists():
        q = urllib.parse.urlencode({"db": "pubmed", "term": term, "retmax": retmax,
                                    "sort": "relevance", "retmode": "json",
                                    "tool": "elenchus-lit-screen"})
        f.write_bytes(get(EUTILS + "esearch.fcgi?" + q))
        time.sleep(0.4)
    d = json.loads(f.read_text())["esearchresult"]
    return d["idlist"], int(d["count"])


def efetch(pmids: list[str]) -> dict[str, dict]:
    out: dict[str, dict] = {}
    todo = [p for p in pmids if not (CACHE / f"rec_{p}.json").exists()]
    for i in range(0, len(todo), 100):
        chunk = todo[i:i + 100]
        q = urllib.parse.urlencode({"db": "pubmed", "id": ",".join(chunk), "retmode": "xml",
                                    "tool": "elenchus-lit-screen"})
        root = ET.fromstring(get(EUTILS + "efetch.fcgi?" + q))
        seen = set()
        for art in root.iter("PubmedArticle"):
            pmid = art.findtext(".//PMID")
            title = "".join(art.find(".//ArticleTitle").itertext()) if art.find(".//ArticleTitle") is not None else ""
            abstract = " ".join("".join(a.itertext()) for a in art.iter("AbstractText"))
            year = art.findtext(".//JournalIssue/PubDate/Year") or (art.findtext(".//PubDate/MedlineDate") or "")[:4]
            journal = art.findtext(".//Journal/ISOAbbreviation") or ""
            (CACHE / f"rec_{pmid}.json").write_text(json.dumps(
                {"pmid": pmid, "title": title, "abstract": abstract, "year": year, "journal": journal}))
            seen.add(pmid)
        for p in chunk:
            if p not in seen:
                (CACHE / f"rec_{p}.json").write_text(json.dumps(
                    {"pmid": p, "title": "", "abstract": "", "year": "", "journal": ""}))
        time.sleep(0.4)
    for p in pmids:
        out[p] = json.loads((CACHE / f"rec_{p}.json").read_text())
    return out


def embed(texts: list[str]):
    import torch
    from transformers import AutoModel, AutoTokenizer
    tok = AutoTokenizer.from_pretrained(MODEL, revision=REVISION, token=False)
    model = AutoModel.from_pretrained(MODEL, revision=REVISION, token=False).eval()
    vecs = []
    with torch.no_grad():
        for i in range(0, len(texts), 16):
            b = tok(texts[i:i + 16], padding=True, truncation=True, max_length=512, return_tensors="pt")
            h = model(**b).last_hidden_state
            m = b["attention_mask"].unsqueeze(-1).float()
            v = (h * m).sum(1) / m.sum(1)
            vecs.append(torch.nn.functional.normalize(v, dim=1))
    return torch.cat(vecs)


def main() -> int:
    CACHE.mkdir(parents=True, exist_ok=True)
    print(f"SEMANTIC LITERATURE SCREEN — run {TAG}")
    print(f"  model {MODEL} @ {REVISION}")
    print(f"  probe: {PROBE}\n")
    source: dict[str, list[str]] = {}
    for qid, (term, n) in QUERIES.items():
        ids, count = esearch(term, n)
        print(f"  {qid}: '{term}' -> {count} hits in PubMed, {len(ids)} retrieved")
        for p in ids:
            source.setdefault(p, []).append(qid)
    recs = efetch(list(source))
    corpus = [p for p in source if recs[p]["abstract"].strip()]
    decoys = {p for p in corpus if source[p] == ["Decoy"]}
    print(f"\n  distinct records {len(source)} ; with abstract {len(corpus)} ; "
          f"decoy-only {len(decoys)} ; non-decoy {len(corpus) - len(decoys)}")

    texts = [PROBE] + [recs[p]["title"] + " " + recs[p]["abstract"] for p in corpus]
    E = embed(texts)
    self_score = float(E[0] @ E[0])
    scores = (E[1:] @ E[0]).tolist()
    order = sorted(range(len(corpus)), key=lambda i: -scores[i])
    rank = {corpus[i]: r + 1 for r, i in enumerate(order)}

    print("\nCONTROLS")
    ok = True
    c = abs(self_score - 1.0) <= 1e-3
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] model sanity: probe against itself = {self_score:.4f}")
    for p, name in KNOWN.items():
        r = rank.get(p)
        c = r is not None and r <= TOP_CONTROL
        ok &= c
        print(f"[{'PASS' if c else 'FAIL'}] known item {name} (PMID {p}): "
              f"{'not in corpus' if r is None else f'rank {r} of {len(corpus)}'} (needs <= {TOP_CONTROL})")
    dr = sorted(rank[p] for p in decoys)
    med = dr[len(dr) // 2] if dr else None
    c = bool(dr) and dr[0] > TOP_CONTROL and med > len(corpus) / 2
    ok &= c
    print(f"[{'PASS' if c else 'FAIL'}] decoys: best rank {dr[0] if dr else None}, median rank {med} "
          f"of {len(corpus)} (needs best > {TOP_CONTROL}, median in bottom half)")

    print(f"\nTOP {TOP_READ} NON-DECOY ABSTRACTS (to be read and classified by the agent)")
    print("rank | score | PMID | year | journal | found by | title")
    top = []
    for i in order:
        p = corpus[i]
        if p in decoys:
            continue
        top.append(p)
        r = recs[p]
        print(f"{len(top):>2} | {scores[i]:.3f} | {p} | {r['year']} | {r['journal']} | "
              f"{','.join(source[p])} | {r['title'][:150]}")
        if len(top) == TOP_READ:
            break
    (CACHE / f"{TAG}_top.json").write_text(json.dumps([recs[p] for p in top], indent=1))
    print(f"\nCONTROLS {'PASSED' if ok else 'FAILED'}")
    print("The verdict needs the agent's reading of the abstracts above.")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
