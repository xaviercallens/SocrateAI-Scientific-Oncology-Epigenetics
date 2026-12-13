"""Draft null rows only, CPU: how often would meaningless rows, relabelled as
OR1A1 / KLF1 / TAL1, pass the version-3 gates? Also draft decode speed and VRAM."""
import glob, itertools, json, os, re, sys

os.environ["CUDA_VISIBLE_DEVICES"] = ""
sys.dont_write_bytecode = True
sim = "/mnt/disks/disk-socrateai-local-1/cellgemma_runs/v3_6082d7c/frozen/sim"
md = "/mnt/disks/disk-socrateai-local-1/cellgemma_hf/cellgemma-e4b-6212145e"
run = "/mnt/disks/disk-socrateai-local-1/cellgemma_runs/calib_993b01b"
sys.path.insert(0, sim)
import t4_cellgemma_v3 as v
import numpy as np

os.environ["CELLGEMMA_DIR"] = md
v.runner.MODEL_DIR = md
_, ctx, _ = v.load_all(md)
c = ctx["k562"]
genes, vocab = list(c["genes"]), set(c["genes"])
dec, _ = v.runner.load_decoder("k562")
vec, tok, sec, decodes = {}, [], [], []
for f in sorted(glob.glob(os.path.join(run, "out/rows/*.raw.json"))):
    key = os.path.basename(f)[:-9]
    body = json.load(open(f))
    body = body.get("body", body)
    d = body.get("decode") or {}
    decodes.append(sorted(d))
    s = d.get("seconds_generate", d.get("seconds"))
    if "generated_tokens" in d and s:
        tok.append(d["generated_tokens"])
        sec.append(s)
    if key.startswith("DMSO"):
        continue
    text, _n = v.truncate(body["raw_text"], vocab)
    vec[key] = v.runner.reconstruct(text, genes, c["ctrl"], c["baseline"], dec)[1].astype(float)
print("k562 draft rows", len(vec), "| timed rows", len(tok), "| decode keys", decodes[:1])
if tok:
    print(f"tokens/s overall {sum(tok) / sum(sec):.1f}")
mins = []
for f in glob.glob(os.path.join(run, "*.log")):
    mins += [int(x) for x in re.findall(r"free[=_a-z]*=?\s*(\d{3,5})", open(f, errors="ignore").read())]
print("draft log lowest free MiB values:", sorted(set(mins))[:5])

idx = [genes.index(g) for g in v.REQUIRED]
keys = list(vec)
distinct = [k for k in keys if k.endswith("__r0")]
signs = {k: v.sense_check(vec[k], idx)["verdict"] == "PASS" for k in distinct}
res = {}
for a, b in itertools.permutations(distinct, 2):
    out = {a.split("__")[0], b.split("__")[0]}
    rest = [k for k in keys if k.split("__")[0] not in out]
    p = np.mean([vec[k] for k in rest], axis=0)
    rd = [vec[k] for k in rest if k.endswith("__r0")]
    r4 = v.baselines.r4_contrast(vec[a], vec[b], p, idx, [], v.n.contrast_T(rd))["verdict"] == "PASS"
    lad = v.baselines.ladder(vec[b], c["ctrl"], p, v.n.loo_T([vec[k] for k in rest]))
    r3 = lad["gates"][0]["verdict"] == "PASS"
    dd = vec[a] - vec[b]
    res[a, b] = (r4, r3, signs[b], int(sum(dd[i] > 0 for i in idx)))
x = list(res.values())
m = len(x)
print("distinct rows", len(distinct), "ordered pairs", m)
print("R4 %.3f | R3 %.3f | signs %.3f | all three %.3f" % (
    sum(r[0] for r in x) / m, sum(r[1] for r in x) / m, sum(r[2] for r in x) / m,
    sum(r[0] and r[1] and r[2] for r in x) / m))
print("share of pairs with N of 4 genes higher in A:",
      {k: round(sum(r[3] == k for r in x) / m, 3) for k in range(5)})
tot = hit = 0
for a, k, t in itertools.permutations(distinct, 3):
    K, T = res[a, k], res[a, t]
    ok = K[0] and ((K[1] and K[2]) or (T[0] and T[1] and T[2]))
    tot += 1
    hit += ok
print(f"whole run passed by meaningless triples: {hit}/{tot} = {hit / tot:.4f}")
