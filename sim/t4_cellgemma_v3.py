#!/usr/bin/env python3
"""The run of protocol/GATES-T4-CELLGEMMA-V3.md: 20 null rows, then KLF1, TAL1
and OR1A1, scored on the first 250 distinct genes.

Written 2026-12-05 by a language model (Claude). Not human-checked.

Two phases. `--run` uses the GPU and only saves raw text, one checkpoint per
row, while holding the shared T4 lease. `--analyse` is CPU only and computes
everything from that text, so it can be repeated. Every output is a MODEL
PREDICTION.

    python3 -I -B t4_cellgemma_v3.py --selftest
    python3 -I -B t4_cellgemma_v3.py --run --out-dir D --stop-new-rows-at 2026-12-06T01:30:00Z
    python3 -I -B t4_cellgemma_v3.py --analyse --out-dir D
CELLGEMMA_DIR must point at the pinned snapshot for --run and --analyse.
"""
from __future__ import annotations

import argparse
import contextlib
import datetime as dt
import io
import itertools
import json
import os
import signal
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, HERE)
import t4_cellgemma_null as n  # noqa: E402  (restores user site under -I)

import numpy as np  # noqa: E402

n.import_sim(HERE)
runner, baselines = n.runner, n.baselines

RULES = os.path.join(HERE, "..", "protocol", "GATES-T4-CELLGEMMA-V3.md")
KEEP = 250                  # section 2
MIN_KEPT = 240              # section 2: shorter known-answer rows are not graded
MAX_NEW = 700               # section 1
SEED_BASE = 20261205        # section 1
TAG = "-v3"                 # section 1: new draws of the null inputs
KNOWN = ("KLF1", "TAL1", "OR1A1")
REQUIRED = ("HBG1", "HBG2", "GYPB", "HEMGN")
N_K562_NULL = 19
# Symbols of the draft run, excluded from every null draw.
DRAFT_SYMBOLS = frozenset("""OR4C16 OR14K1 OR7D4 OR56B1 OR52E5 OR8K5 OR7E24
OR7D2 OR51F1 OR4Q3 OR5D16 OR10G2 MAPKAP1 TOMM22 TMEM106B PSMA6 TSPOAP1 SLC5A9
TNFRSF10B EVPL OR1A1""".split())

LEASE_DIR = "/mnt/disks/disk-socrateai-local-1/gpu_lease"
LEASE_HOLDER = "cellgemma-v3"
LLAMA_PATTERN = r"llama-server.*--port 8294"
CAP_MIB, FLOOR_MIB, CONTEXT_MIB = 12900, 1000, 800
LOAD = {"quantise": False, "cap_mib": CAP_MIB, "floor_mib": FLOOR_MIB,
        "floor_suspension_reason": (
            "owner approval 2026-12-05: GPU window 21:00-04:00 UTC, llama-server "
            "paused inside it, shared lease held; GATES-T4-CELLGEMMA-V3 section 7, amendments 1-2")}


# ---------------------------------------------------------------------- plan

def truncate(text: str, vocab, keep: int = KEEP) -> tuple[str, int]:
    """First `keep` distinct in-vocabulary genes, in the order written."""
    seen: set = set()
    kept: list = []
    for t in text.split():
        g = t[1:].upper()
        if t[:1] in ("+", "-") and g in vocab and g not in seen:
            seen.add(g)
            kept.append(t)
            if len(seen) == keep:
                break
    return " ".join(kept), len(seen)


def build_plan(controls: dict, kg: dict) -> list[dict]:
    original = n.hash_order

    def fresh(symbols, tag):
        return original([s for s in symbols if s not in DRAFT_SYMBOLS], tag + TAG)

    n.hash_order = fresh
    try:
        rows, _ = n.build_plan(controls, kg)
    finally:
        n.hash_order = original
    for g in KNOWN:
        rows.append({"row_id": f"KA_{g}", "repeat": 0, "kind": "known_answer",
                     "decoder": n.K562, "symbol": g,
                     "perturbation_text": f"Gene knockdown: {runner.kg_sentence(kg, g)}"})
    for r in rows:
        r["seed"] = runner.row_seed(r["row_id"], r["repeat"], base=SEED_BASE)
    return rows


def load_all(model_dir: str):
    controls, kg = n.load_inputs(model_dir)
    rows = build_plan(controls, kg)
    ctx = n.prepare(model_dir, controls, rows)
    identity = {
        "v3_sha256": n.sha_file(os.path.abspath(__file__)),
        "rules_sha256": n.sha_file(RULES),
        "null_runner_sha256": n.sha_file(n.__file__),
        "runner_sha256": runner.runner_sha256(),
        "baselines_sha256": baselines.self_sha256(),
        "model_commit": runner.PINNED_COMMIT,
        "quantisation": runner.quantisation_label("bf16"),
        "temperature": runner.TEMPERATURE, "max_new_tokens": MAX_NEW,
        "seed_base": SEED_BASE, "keep": KEEP, "cell_idx": n.CELL_IDX,
        "controls_sha256": n.sha_file(os.path.join(model_dir, "controls_sample.json")),
        "kg_sha256": n.sha_file(os.path.join(model_dir, "kg_sentences.json")),
    }
    return rows, ctx, identity


# ----------------------------------------------------------------------- GPU

def gpu_pids() -> set:
    out = subprocess.run(["nvidia-smi", "--query-compute-apps=pid",
                          "--format=csv,noheader"], capture_output=True,
                         text=True, check=True).stdout.split()
    return {int(p) for p in out}


def llama_pids() -> set:
    out = subprocess.run(["pgrep", "-f", LLAMA_PATTERN], capture_output=True,
                         text=True).stdout.split()
    return {int(p) for p in out}


def clear_gpu() -> list:
    """Stop the llama-server on port 8294, and only it. Refuses, before
    touching anything, if any other compute process holds the GPU."""
    llama = llama_pids()
    others = gpu_pids() - llama
    if others:
        raise n.Refusal(f"other compute processes hold the GPU: {sorted(others)}")
    for pid in llama:
        os.kill(pid, signal.SIGTERM)
    for _ in range(60):
        if not gpu_pids():
            return sorted(llama)
        time.sleep(1)
    raise n.Refusal(f"GPU still held after stopping llama-server: {sorted(gpu_pids())}")


@contextlib.contextmanager
def shared_lease(ttl_s: int):
    sys.path.append(LEASE_DIR)
    import gpu_lease as gl
    if not gl.try_acquire(LEASE_HOLDER, "CellGemma v3 run", ttl_s, pid=os.getpid()):
        raise n.Refusal(f"the shared GPU lease is taken: {gl.status()}")
    try:
        yield
    finally:
        gl.release(LEASE_HOLDER)


def utc_now() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


def run(model_dir: str, out_dir: str, stop_at: dt.datetime) -> int:
    rows, ctx, identity = load_all(model_dir)
    rows_dir = os.path.join(out_dir, "rows")
    os.makedirs(rows_dir, exist_ok=True)
    if os.path.exists(os.path.join(out_dir, "BREACH.json")):
        raise n.Refusal("a headroom breach stopped this run; the rules allow no resume")
    todo = []
    for row in rows:
        fp = n.fingerprint(identity, ctx, row)
        base = os.path.join(rows_dir, n.row_key(row))
        if (n.read_checkpoint(base + ".raw.json", fp) is None
                and n.read_checkpoint(base + ".oom.json", fp) is None):
            todo.append((row, fp, base))
    if not todo:
        return 0
    left = int((stop_at - utc_now()).total_seconds())
    if left <= 0:
        raise n.Refusal(f"past the last moment to start a row ({stop_at.isoformat()})")

    session = {"started": utc_now().isoformat(), "identity": identity,
               "rows_done": [], "stopped": None}
    spath = os.path.join(out_dir, f"session-{time.time_ns()}.json")
    runner.MAX_NEW_TOKENS = MAX_NEW
    runner.MODEL_DIR = model_dir
    with shared_lease(left + 900):
        session["llama_server_stopped_pids"] = clear_gpu()
        free = runner.gpu_free_mib()
        session["free_mib_before_load"] = free
        if free - CAP_MIB - CONTEXT_MIB < FLOOR_MIB:
            raise n.Refusal(f"only {free} MiB free: cap {CAP_MIB} + context "
                            f"{CONTEXT_MIB} would breach {FLOOR_MIB}")
        wd = runner.VramWatchdog()
        try:
            with wd:
                log: list = []
                tok, model, info = runner.load_model(wd, **LOAD)
                gen = runner.make_generator(tok, model, log=log)
                session["load"] = info
                n.atomic_write(spath, session)
                for row, fp, base in todo:
                    if utc_now() >= stop_at:
                        session["stopped"] = "deadline"
                        break
                    wd.check()
                    t0, oom = time.monotonic(), None
                    try:
                        text = gen(row["prompt"], call_seed=row["seed"])
                    except Exception as ex:
                        if type(ex).__name__ != "OutOfMemoryError" or wd.breached:
                            raise
                        oom = f"{type(ex).__name__}: {ex}"[:500]
                    if oom:
                        n.release_gpu_cache()
                        n.write_checkpoint(base + ".oom.json",
                                           {"fingerprint": fp, "error": oom})
                        print(f"{n.row_key(row):24s} OUT OF MEMORY, skipped", flush=True)
                        continue
                    wd.check()
                    rec = {**log[-1], "seconds_generate": round(time.monotonic() - t0, 1)}
                    n.write_checkpoint(base + ".raw.json", {
                        "fingerprint": fp, "raw_text": text,
                        "raw_text_sha256": n.sha_bytes(text.encode()), "decode": rec})
                    session["rows_done"].append(n.row_key(row))
                    session["vram_min_free_mib"] = wd.min_free_mib
                    n.atomic_write(spath, session)
                    print(f"{n.row_key(row):24s} tokens={rec['generated_tokens']:4d} "
                          f"{rec['seconds_generate']}s min_free={wd.min_free_mib}", flush=True)
        except BaseException as ex:
            if not wd.breached:
                raise
            n.atomic_write(os.path.join(out_dir, "BREACH.json"), {
                "error": f"{type(ex).__name__}: {ex}"[:500],
                "min_free_mib": wd.min_free_mib, "at": utc_now().isoformat()})
            print(f"STOP headroom breach: {ex}", flush=True)
            return 3
        finally:
            n.atomic_write(spath, session)
    return 0


# ------------------------------------------------------------------- scoring

def sense_check(r: np.ndarray, down_idx) -> dict:
    named = np.nonzero(r)[0]
    if not len(named):
        return {"gate": "R1_signs", "verdict": "FAIL", "model_sign_score": 0,
                "reason": "no gene named"}
    chance = baselines.chance_sign_distribution(
        len(r), len(named), float(np.median(np.abs(r[named]))), [], down_idx)
    return baselines.r1_signs(baselines.sign_score(r, [], down_idx), chance)


def evaluate(vec: dict, kept: dict, meta: list, genes: list,
             expression: np.ndarray) -> dict:
    """Pure. `vec` and `kept` (distinct genes kept) are keyed by row key; `meta`
    lists the planned k562 rows."""
    nulls = [m for m in meta if m["kind"] != "known_answer"]
    missing = [m["key"] for m in nulls if m["key"] not in vec]
    out: dict = {"missing_null_rows": missing}
    if len(nulls) != N_K562_NULL or missing:
        out["abandonment"] = {"verdict": "NOT_EVALUABLE", "reason": "null rows missing"}
        out["run"] = "NOT_EVALUABLE"
        return out
    allv = [vec[m["key"]] for m in nulls]
    distinct = [vec[m["key"]] for m in nulls if m["repeat"] == 0]
    repeats = [vec[m["key"]] for m in nulls if m["row_id"] == "NULL_OR_01"]
    rn = n.median_rho(list(itertools.combinations(distinct, 2)))
    rr = n.median_rho(list(itertools.combinations(repeats, 2)))
    crit = n.criterion(rn["median"], rr["median"])
    p = np.mean(allv, axis=0)
    loo = n.loo_T(allv)
    idx = [genes.index(g) for g in REQUIRED]
    null_signs = [sense_check(v, idx) for v in allv]
    out.update({
        "rho_null": rn, "rho_repeat": rr, "abandonment": crit,
        "null_T": {m["key"]: [kept[m["key"]], float(t)] for m, t in zip(nulls, loo)},
        "null_T_quantile": n.quantile_report(loo),
        "null_rows_shorter_than_min": sum(kept[m["key"]] < MIN_KEPT for m in nulls),
        "null_rows_passing_sense_check": sum(s["verdict"] == "PASS" for s in null_signs),
        "prior_top30": [[genes[i], float(p[i])] for i in
                        np.argsort(-np.abs(p), kind="stable")[:30]],
    })
    if crit["verdict"] != "NOT_ABANDONED":
        out["run"] = "ABANDONED" if crit["verdict"] == "ABANDON" else "NOT_EVALUABLE"
        return out

    contrasts = n.contrast_T(distinct)
    out["null_contrast_quantile"] = n.quantile_report(contrasts)
    known = {m["row_id"]: m["key"] for m in meta if m["kind"] == "known_answer"}

    def gradable(g):
        key = known.get(f"KA_{g}")
        if key is None or key not in vec:
            return None, "row missing"
        if kept[key] < MIN_KEPT:
            return None, f"TOO_SHORT ({kept[key]} genes)"
        return vec[key], None

    def r4(g):
        a, why_a = gradable("OR1A1")
        b, why_b = gradable(g)
        if a is None or b is None:
            return {"gate": "R4_mean_shift_contrast", "verdict": "NOT_TESTABLE",
                    "reason": f"OR1A1: {why_a}; {g}: {why_b}"}
        return baselines.r4_contrast(a, b, p, idx, [], contrasts)

    answers: dict = {}
    for name, g in (("KA2-01", "KLF1"), ("KA2-01b", "TAL1")):
        r, why = gradable(g)
        contrast = r4(g)
        if r is None:
            answers[name] = {"gene": g, "verdict": "NOT_TESTABLE", "reason": why,
                             "R4": contrast}
            continue
        ladder = baselines.ladder(r, expression, p, loo)
        signs = sense_check(r, idx)
        answers[name] = {
            "gene": g, "genes_kept": kept[known[f"KA_{g}"]],
            "verdict": baselines.verdict(ladder, contrast, signs),
            "R3": ladder["gates"][0], "R1_signs": signs, "R4": contrast,
            "reported_rivals": ladder["reported_rivals"],
            "required_gene_residuals": {x: float(r[i]) for x, i in zip(REQUIRED, idx)}}
    c = r4("KLF1")
    answers["KA2-02"] = {"verdict": {"PASS": "INFORMATIVE", "FAIL": "FAILS_R4",
                                     "NOT_TESTABLE": "NOT_TESTABLE"}[c["verdict"]],
                         "R4": c}
    ok = [a for a, v in answers.items() if v["verdict"] == "INFORMATIVE"]
    out["known_answers"] = answers
    out["informative"] = ok
    out["run"] = "PASS" if len(ok) >= 2 and "KA2-02" in ok else "FAIL"
    return out


def analyse(model_dir: str, out_dir: str) -> dict:
    runner.MODEL_DIR = model_dir
    rows, ctx, identity = load_all(model_dir)
    c = ctx[n.K562]
    vocab = set(c["genes"])
    dec = None
    vec, kept, meta, listing = {}, {}, [], []
    for row in rows:
        if row["decoder"] != n.K562:
            continue
        key = n.row_key(row)
        meta.append({"key": key, "row_id": row["row_id"], "repeat": row["repeat"],
                     "kind": row["kind"]})
        body = n.read_checkpoint(os.path.join(out_dir, "rows", key + ".raw.json"),
                                 n.fingerprint(identity, ctx, row))
        if body is None:
            continue
        if dec is None:
            dec, _ = runner.load_decoder(n.K562)
        text, count = truncate(body["raw_text"], vocab)
        _, resid, up, down = runner.reconstruct(text, c["genes"], c["ctrl"],
                                                c["baseline"], dec)
        if not np.all(np.isfinite(resid)):
            raise n.Refusal(f"{key}: non-finite residual")
        vec[key], kept[key] = resid.astype(np.float64), count
        listing.append({"key": key, "symbol": row.get("symbol"), "kind": row["kind"],
                        "genes_kept": count, "up": len(up), "down": len(down),
                        "decode": body["decode"]})
    head = runner.header("v3", "bf16")
    head.pop("operational_definitions", None)
    head.update({"gate_file": "protocol/GATES-T4-CELLGEMMA-V3.md", "identity": identity})
    result = {"header": head, "rows": listing,
              **evaluate(vec, kept, meta, list(c["genes"]), c["ctrl"]),
              "sessions": n.read_json_files(out_dir, "session-"),
              "headroom_breach": n.read_json_files(out_dir, "BREACH")}
    n.atomic_write(os.path.join(out_dir, "v3_result.json"), result)
    return result


# ------------------------------------------------------------------ self-test

def add_required_genes(md: str, controls: dict) -> None:
    """The null runner's mock model dir carries only two of the four."""
    for ds, c in controls.items():
        mdp = os.path.join(md, "decoders", ds, "mean_delta_global.json")
        with open(mdp) as fh:
            delta = json.load(fh)
        for g in REQUIRED:
            if g not in c["genes"]:
                c["genes"].append(g)
                c["cells"][0]["expression"].append(0.5)
                delta[g] = 0.01
        with open(mdp, "w") as fh:
            json.dump(delta, fh)
    with open(os.path.join(md, "controls_sample.json"), "w") as fh:
        json.dump(controls, fh)
    with open(os.path.join(md, "kg_sentences.json")) as fh:
        kg = json.load(fh)
    for g in REQUIRED:
        kg.setdefault(g, f"{g}\n{g} functional GENE1")
    with open(os.path.join(md, "kg_sentences.json"), "w") as fh:
        json.dump(kg, fh)

def selftest() -> int:
    os.environ["CUDA_VISIBLE_DEVICES"] = ""
    results: list = []

    def ck(name, cond, detail=""):
        results.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name:68s} {detail}")

    v = {"A", "B", "C"}
    ck("truncate keeps first mentions, in order, once",
       truncate("+A -B +A -A +Z x +C", v, 3) == ("+A -B +C", 3))
    ck("truncate reports a short answer", truncate("+A +A", v, 3) == ("+A", 1))

    # -- scoring, on synthetic vectors
    G = 5000
    genes = list(REQUIRED) + [f"G{i}" for i in range(G - 4)]
    expr = np.linspace(5, 0, G)
    rng = np.random.default_rng(0)
    prior = np.zeros(G)
    prior[10:60] = 1.0
    meta, vec, kept = [], {}, {}

    def add(row_id, repeat, kind, r, count=KEEP):
        key = f"{row_id}__r{repeat}"
        meta.append({"key": key, "row_id": row_id, "repeat": repeat, "kind": kind})
        vec[key], kept[key] = r, count

    def noise(seed_vec):
        r = prior.copy()
        r[seed_vec] += 1.0
        r[rng.choice(range(60, G), 10)] += rng.normal(0, 0.3, 10)
        return r

    base_block = rng.choice(range(60, G), 20, replace=False)
    for rep in range(4):
        add("NULL_OR_01", rep, "or_zero_expression", noise(base_block))
    for i in range(2, 17):
        add(f"NULL_{i:02d}", 0, "or_zero_expression",
            noise(rng.choice(range(60, G), 20, replace=False)))
    good = prior.copy()
    good[:4] = -3.0
    good[300:340] = 4.0
    other = prior.copy()
    other[:4] = 3.0
    for g, r in (("KLF1", good), ("TAL1", good), ("OR1A1", other)):
        add(f"KA_{g}", 0, "known_answer", r)
    a = evaluate(vec, kept, meta, genes, expr)
    ck("a model-like row passes all three answers", a["run"] == "PASS",
       f"{a['abandonment']['verdict']} {a.get('informative')}")
    vec["KA_KLF1__r0"], vec["KA_TAL1__r0"] = other, other
    b = evaluate(vec, kept, meta, genes, expr)
    ck("the same answer for every knockdown fails", b["run"] == "FAIL", str(b["informative"]))
    wrong = good.copy()
    wrong[:4] = [-3.0, 3.0, 3.0, 3.0]
    vec["KA_KLF1__r0"], vec["KA_TAL1__r0"] = wrong, good
    c = evaluate(vec, kept, meta, genes, expr)
    ck("one right gene of four passes R1-signs, as the rules say",
       c["known_answers"]["KA2-01"]["R1_signs"]["verdict"] == "PASS")
    ck("but R4 needs all four, so that run fails without KA2-02", c["run"] == "FAIL")
    vec["KA_KLF1__r0"] = good
    kept["KA_OR1A1__r0"] = 100
    d = evaluate(vec, kept, meta, genes, expr)
    ck("a short OR1A1 row makes R4 and the run unpassable, not passed",
       d["known_answers"]["KA2-02"]["verdict"] == "NOT_TESTABLE" and d["run"] == "FAIL")
    kept["KA_OR1A1__r0"] = KEEP
    same = {k: (vec["NULL_OR_01__r0"] if k.startswith("NULL") else x) for k, x in vec.items()}
    e = evaluate({**same, **{k: same[k] + rng.normal(0, .01, G) for k in same
                             if k.startswith("NULL")}}, kept, meta, genes, expr)
    ck("abandonment grades nothing",
       e["run"] == "ABANDONED" and "known_answers" not in e, e["abandonment"]["verdict"])
    f = evaluate({k: x for k, x in vec.items() if k != "NULL_05__r0"}, kept, meta, genes, expr)
    ck("a missing null row grades nothing",
       f["run"] == "NOT_EVALUABLE" and "known_answers" not in f)
    lad = baselines.ladder(good, expr, prior, np.array([0.1] * 19))
    ck("verdict without the direction check is NOT_TESTABLE",
       baselines.verdict(lad, {"gate": "R4", "verdict": "PASS"}, None) == "NOT_TESTABLE")

    # -- main() itself, stand-ins for GPU, lease, model and decoder
    g = globals()
    saved = (g["clear_gpu"], g["shared_lease"], runner.load_model, runner.load_decoder,
             runner.gpu_free_mib, runner.MODEL_DIR, runner.MAX_NEW_TOKENS,
             os.environ.get("CELLGEMMA_DIR"))
    seen: dict = {}
    try:
        with tempfile.TemporaryDirectory() as tmp:
            md = os.path.join(tmp, "model")
            os.makedirs(md)
            controls = n._mock_model_dir(md)
            add_required_genes(md, controls)
            names = [x.upper() for x in controls["k562"]["genes"]]

            class Decoder:
                def __call__(self, feats, ctrl_vals):
                    return (feats[:, 0] * 2 - 1) / (1 + feats[:, 1] / 20.0)

            def fake_load(wd, **kw):
                seen.update(kw, max_new=runner.MAX_NEW_TOKENS)
                return n._StandInTok(names), n._StandInModel(len(names), 1.5, 0.3), {}

            @contextlib.contextmanager
            def lease(ttl):
                seen["lease_ttl"] = ttl
                yield
                seen["released"] = True

            g["clear_gpu"], g["shared_lease"] = (lambda: []), lease
            runner.load_model, runner.load_decoder = fake_load, lambda name: (Decoder(), {})
            runner.gpu_free_mib = lambda: 14912
            os.environ["CELLGEMMA_DIR"] = md
            plan = build_plan(*n.load_inputs(md))
            nulls = [r for r in plan if r["kind"] != "known_answer"]
            ck("plan: 20 null rows then 3 known answers",
               len(nulls) == 20 and [r["symbol"] for r in plan[20:]] == list(KNOWN))
            ck("no draft symbol and no OR1A1 in any null row",
               not {r.get("symbol") for r in nulls} & DRAFT_SYMBOLS
               and not {r.get("donor") for r in nulls} & DRAFT_SYMBOLS)
            ck("seeds use the version-3 base",
               all(r["seed"] == runner.row_seed(r["row_id"], r["repeat"], base=SEED_BASE)
                   for r in plan))
            out = os.path.join(tmp, "out")
            later = (utc_now() + dt.timedelta(hours=1)).isoformat()
            with contextlib.redirect_stdout(io.StringIO()):
                rc = main(["--run", "--out-dir", out, "--stop-new-rows-at", later])
                rc2 = main(["--analyse", "--out-dir", out])
            res = json.load(open(os.path.join(out, "v3_result.json")))
            ck("main --run then --analyse complete end to end",
               rc == 0 and rc2 == 0 and len(res["rows"]) == 22, f"rc={rc},{rc2} {res['run']}")
            ck("the run loads with the version-3 settings and 700 new tokens",
               seen["cap_mib"] == CAP_MIB and seen["max_new"] == MAX_NEW
               and seen["quantise"] is False)
            ck("the lease is taken and released", seen["lease_ttl"] > 0 and seen["released"])
            past = (utc_now() - dt.timedelta(seconds=1)).isoformat()
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                rc3 = main(["--run", "--out-dir", os.path.join(tmp, "late"),
                            "--stop-new-rows-at", past])
            ck("nothing starts after the deadline", rc3 == 2, f"rc={rc3}")
    finally:
        (g["clear_gpu"], g["shared_lease"], runner.load_model, runner.load_decoder,
         runner.gpu_free_mib, runner.MODEL_DIR, runner.MAX_NEW_TOKENS, env) = saved
        if env is None:
            os.environ.pop("CELLGEMMA_DIR", None)
        else:
            os.environ["CELLGEMMA_DIR"] = env
    print(f"\nV3 SELF-TEST (stand-ins, no GPU, no weights): {sum(results)}/{len(results)} pass")
    print(f"sha256: {n.sha_file(os.path.abspath(__file__))}")
    return 0 if all(results) else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--selftest", action="store_true")
    mode.add_argument("--run", action="store_true")
    mode.add_argument("--analyse", action="store_true")
    ap.add_argument("--out-dir")
    ap.add_argument("--stop-new-rows-at", help="ISO time with zone")
    args = ap.parse_args(argv)
    try:
        if args.selftest:
            return selftest()
        model_dir = os.environ.get("CELLGEMMA_DIR", "")
        if not os.path.isdir(model_dir) or not args.out_dir:
            ap.error("set CELLGEMMA_DIR and --out-dir")
        runner.MODEL_DIR = model_dir
        if args.run:
            if not args.stop_new_rows_at:
                ap.error("--run needs --stop-new-rows-at")
            stop = dt.datetime.fromisoformat(args.stop_new_rows_at.replace("Z", "+00:00"))
            return run(model_dir, args.out_dir, stop)
        res = analyse(model_dir, args.out_dir)
        print("run:", res["run"], "| abandonment:", res["abandonment"]["verdict"])
        for name, a in res.get("known_answers", {}).items():
            print(name, a["verdict"])
        return 0
    except n.Refusal as ex:
        print(f"REFUSED: {ex}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
