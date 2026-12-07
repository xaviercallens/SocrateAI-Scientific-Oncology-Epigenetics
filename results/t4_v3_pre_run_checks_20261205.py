"""Three checks on the draft run: short answers at 250 genes, repeat
correlations, and when the lowest free memory happened."""
import datetime as dt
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
counts, reps = {}, []
for f in sorted(glob.glob(os.path.join(run, "out/rows/*.raw.json"))):
    key = os.path.basename(f)[:-9]
    body = json.load(open(f))
    body = body.get("body", body)
    text, n = v.truncate(body["raw_text"], vocab)
    counts[key] = n
    if key.startswith("NULL_OR_01"):
        reps.append(v.runner.reconstruct(text, genes, c["ctrl"], c["baseline"], dec)[1].astype(float))
short = {k: x for k, x in counts.items() if x < v.MIN_KEPT}
print(f"rows {len(counts)} | genes kept min {min(counts.values())} | under 240: {len(short)} {short}")
print("repeat pair correlations:",
      [round(float(np.corrcoef(a, b)[0, 1]), 3) for a, b in itertools.combinations(reps, 2)])
for f in sorted(glob.glob(os.path.join(run, "*.log"))):
    lows = []
    for line in open(f, errors="ignore"):
        m = re.search(r"free\D{0,12}?(\d{3,5})", line)
        if m:
            lows.append((int(m.group(1)), line.strip()[:170]))
    for _, line in sorted(lows)[:3]:
        print(os.path.basename(f), "|", line)
