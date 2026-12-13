#!/usr/bin/env python3
"""Open bundle of OncoGraph: the graph and the result texts in plain, tool-neutral files, ready for any graph or vector database.

Written 2026-12-12 by a language model (Claude). Not human-checked. Research infrastructure; no clinical use.
Standard library only.

    python3 -I -B ontology/open_bundle.py build OUT_DIR       # nodes.jsonl, edges.jsonl, docs.jsonl, MANIFEST.json
    python3 -I -B ontology/open_bundle.py check OUT_DIR       # re-hash and re-count; checks that no private marker is present
    python3 -I -B ontology/open_bundle.py selftest

Files (UTF-8, one JSON object per line):
  nodes.jsonl  id, labels, label, kind, props (claims, cohorts, populations, concepts, external results)
  edges.jsonl  src, rel, dst, props (IS_A, ABOUT, USES, REPRODUCES, FOLLOWS, DRAWN_FROM, ...)
  docs.jsonl   doc_id, source path, section title, text, sha256 of the text: sections of the results facts files
               (the "facts.md" hand-backs of this programme). Only files named below are read; memos, notes to
               people and the private working documents are NOT read.
How to load: Neo4j (`oncograph.py export-neo4j` writes the CSV and Cypher), Chroma / Qdrant / LanceDB / pgvector
(embed `text`, store `doc_id` and the metadata), or any JSON-lines reader. `MANIFEST.json` records the git commit, the sha256
and the count of every file. Embeddings are NOT part of the bundle: they depend on the model, which is recorded by whoever
builds them (see ontology/stores.py for the local Chroma build, MiniLM ONNX).
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import oncograph as og  # noqa: E402

DOC_GLOBS = ["results/*_facts.md"]
PRIVATE_MARKERS = [re.compile(p) for p in (r"/home/\w+", r"/mnt/", r"[\w.+-]+@[\w-]+\.[\w.]+", r"(?i)dr\.? maurin", r"(?i)aur[eé]lia callens", r"ghp_[A-Za-z0-9]{20,}")]
MAX_CHARS = 2500


def sections(text):
    """Split a markdown file at level 1 to 3 headings; long sections are cut at blank lines."""
    parts, title, buf = [], "", []
    for ln in text.splitlines():
        if re.match(r"^#{1,3} ", ln):
            if buf:
                parts.append((title, "\n".join(buf).strip()))
            title, buf = ln.lstrip("# ").strip(), []
        else:
            buf.append(ln)
    if buf:
        parts.append((title, "\n".join(buf).strip()))
    out = []
    for t, body in parts:
        if not body:
            continue
        chunk = ""
        for para in body.split("\n\n"):
            if chunk and len(chunk) + len(para) > MAX_CHARS:
                out.append((t, chunk.strip()))
                chunk = ""
            chunk += para + "\n\n"
        if chunk.strip():
            out.append((t, chunk.strip()))
    return out


def jl(path, rows):
    with open(path, "w", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n")


def sha(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


def build(out):
    out = pathlib.Path(out)
    out.mkdir(parents=True, exist_ok=True)
    g = og.load()
    nodes = [{"id": i, "labels": sorted(n["labels"]), "label": n["label"], "kind": n["kind"],
              "props": {k: v for k, v in n.items() if k not in ("labels", "label", "kind")}} for i, n in sorted(g.nodes.items())]
    edges = [{"src": s, "rel": r, "dst": d, "props": p} for s, r, d, p in g.edges]
    docs, skipped = [], []
    for pat in DOC_GLOBS:
        for f in sorted(ROOT.glob(pat)):
            text = f.read_text(encoding="utf-8")
            bad = [m.pattern for m in PRIVATE_MARKERS if m.search(text)]
            rel = str(f.relative_to(ROOT))
            if bad:
                skipped.append({"file": rel, "markers": bad})
                continue
            for k, (title, body) in enumerate(sections(text)):
                docs.append({"doc_id": f"{rel}#{k}", "source": rel, "section": title, "text": body, "sha256": hashlib.sha256(body.encode()).hexdigest()})
    jl(out / "nodes.jsonl", nodes)
    jl(out / "edges.jsonl", edges)
    jl(out / "docs.jsonl", docs)
    try:
        commit = subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True).strip()
    except Exception:
        commit = "unknown"
    man = {"written_by": "a language model (Claude), not reviewed by a human", "git_commit": commit, "licence": "code MIT; text CC BY 4.0 as the repository",
           "files": {n: {"sha256": sha(out / n), "count": c} for n, c in (("nodes.jsonl", len(nodes)), ("edges.jsonl", len(edges)), ("docs.jsonl", len(docs)))},
           "doc_files_read": sorted({d["source"] for d in docs}), "doc_files_skipped_private_marker": skipped}
    (out / "MANIFEST.json").write_text(json.dumps(man, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(f"nodes {len(nodes)}  edges {len(edges)}  docs {len(docs)} from {len(man['doc_files_read'])} files; skipped {len(skipped)}")
    return 0


def check(out):
    out = pathlib.Path(out)
    man = json.loads((out / "MANIFEST.json").read_text(encoding="utf-8"))
    bad = []
    for n, m in man["files"].items():
        txt = (out / n).read_text(encoding="utf-8")
        if sha(out / n) != m["sha256"]:
            bad.append(f"{n}: hash differs")
        if len(txt.splitlines()) != m["count"]:
            bad.append(f"{n}: count differs")
        for p in PRIVATE_MARKERS:
            if p.search(txt):
                bad.append(f"{n}: private marker {p.pattern}")
    ids = {json.loads(l)["id"] for l in (out / "nodes.jsonl").read_text(encoding="utf-8").splitlines()}
    for l in (out / "edges.jsonl").read_text(encoding="utf-8").splitlines():
        e = json.loads(l)
        if e["src"] not in ids or e["dst"] not in ids:
            bad.append(f"edge to unknown node: {e['src']} {e['rel']} {e['dst']}")
            break
    print("CHECK:", "PASS" if not bad else "FAIL")
    for b in bad[:10]:
        print(" ", b)
    return 0 if not bad else 1


def selftest():
    import tempfile
    ok = True
    secs = sections("# T\nintro\n\n## A\n" + ("para\n\n" * 1500) + "## B\nend\n")
    c1 = len(secs) > 3 and all(len(b) <= MAX_CHARS + 50 for _, b in secs)
    print(("PASS" if c1 else "FAIL"), " long sections are cut under the size limit,", len(secs), "chunks")
    c2 = any(p.search("mail me at a.b@example.org") for p in PRIVATE_MARKERS) and any(p.search("see /home/someone/x") for p in PRIVATE_MARKERS)
    print(("PASS" if c2 else "FAIL"), " private markers catch an address and a home path")
    with tempfile.TemporaryDirectory() as d:
        build(d)
        r = check(d)
        c3 = r == 0
        print(("PASS" if c3 else "FAIL"), " build then check on this repository")
        n = pathlib.Path(d) / "docs.jsonl"
        n.write_text(n.read_text(encoding="utf-8") + "{}\n", encoding="utf-8")
        import io, contextlib
        with contextlib.redirect_stdout(io.StringIO()):
            c4 = check(d) == 1
        print(("PASS" if c4 else "FAIL"), " a modified file is refused")
    ok = c1 and c2 and c3 and c4
    print("\nOPEN BUNDLE SELF-TEST:", "all pass" if ok else "FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["selftest"]:
        sys.exit(selftest())
    if a[:1] == ["build"] and len(a) == 2:
        sys.exit(build(a[1]))
    if a[:1] == ["check"] and len(a) == 2:
        sys.exit(check(a[1]))
    print(__doc__)
    sys.exit(2)
