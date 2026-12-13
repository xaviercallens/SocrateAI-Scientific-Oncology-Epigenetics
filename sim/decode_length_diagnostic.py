#!/usr/bin/env python3
"""G3 diagnostic: does the token limit (700) cut the gene list, and how often does a decode end early?

Written 2026-12-13 by a language model (Claude). Not human-checked. Exploratory, descriptive, CPU only: reads the raw
decode files of finished runs and counts. No model, no observed data, no verdict. Standard library only.

    python3 -I -B sim/decode_length_diagnostic.py LABEL=ROWS_DIR [LABEL=ROWS_DIR ...] [--keep 250] [--out FILE.json]

For each run: rows read, share that hit max_new_tokens, distinct signed genes per decode (median, p10, min, max),
tokens per gene, share with at least KEEP genes (KEEP = 250, the number the analysis keeps), and the "early stop"
count: decodes with fewer than KEEP genes, split into very short (< 50 genes) and others, with the commonest
generated-token counts of the short ones. A row file is `*.raw.json` with body.raw_text and body.decode.
"""
import collections
import glob
import json
import os
import statistics as st
import sys


def genes(text):
    return {t[1:].upper() for t in text.split() if t[:1] in "+-" and len(t) > 1}


def one(label, d, keep):
    g, tk, hit, short_tokens, ctx = [], [], 0, collections.Counter(), collections.Counter()
    for f in sorted(glob.glob(os.path.join(d, "*.raw.json"))):
        try:
            b = json.load(open(f, encoding="utf-8"))["body"]
        except Exception:
            continue
        n = len(genes(b["raw_text"]))
        t = int(b["decode"]["generated_tokens"])
        g.append(n)
        tk.append(t)
        hit += str(b["decode"].get("hit_max_new_tokens")) == "True"
        if n < keep:
            short_tokens[t] += 1
            ctx[b["fingerprint"]["row_id"].rsplit("_", 1)[-1]] += 1
    if not g:
        return {"label": label, "rows": 0}
    s = sorted(g)
    low = [x for x in g if x < keep]
    return {"label": label, "rows": len(g), "share_hit_max_new_tokens": round(hit / len(g), 3),
            "distinct_genes": {"median": st.median(g), "p10": s[len(s) // 10], "min": s[0], "max": s[-1]},
            "tokens_per_gene_median": round(st.median(tk) / max(1, st.median(g)), 2),
            "share_with_at_least_keep_genes": round(1 - len(low) / len(g), 3), "keep": keep,
            "rows_below_keep": len(low), "rows_below_50_genes": sum(1 for x in g if x < 50),
            "commonest_generated_tokens_of_short_rows": short_tokens.most_common(5),
            "context_suffix_of_short_rows": ctx.most_common(4)}


def main(a):
    keep = int(a[a.index("--keep") + 1]) if "--keep" in a else 250
    out = a[a.index("--out") + 1] if "--out" in a else None
    items = [x for x in a if "=" in x and not x.startswith("--")]
    if not items:
        print(__doc__)
        return 2
    res = [one(*x.split("=", 1), keep) for x in items]
    for r in res:
        print(json.dumps(r, ensure_ascii=False))
    if out:
        json.dump(res, open(out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    return 0


def selftest():
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        def w(name, text, toks, hit):
            json.dump({"body": {"raw_text": text, "decode": {"generated_tokens": toks, "hit_max_new_tokens": hit},
                                "fingerprint": {"row_id": name}}}, open(os.path.join(d, name + ".raw.json"), "w"))
        w("A_c0", " ".join(("+" if i % 2 else "-") + f"G{i}" for i in range(300)), 700, True)
        w("B_c0", "+X1 +X2", 5, False)
        r = one("t", d, 250)
        ok = (r["rows"] == 2 and r["rows_below_keep"] == 1 and r["rows_below_50_genes"] == 1
              and r["share_hit_max_new_tokens"] == 0.5 and r["commonest_generated_tokens_of_short_rows"] == [(5, 1)])
        print("SELFTEST:", "pass" if ok else "FAIL", r)
        return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(selftest() if sys.argv[1:] == ["selftest"] else main(sys.argv[1:]))
