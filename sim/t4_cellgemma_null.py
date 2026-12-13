#!/usr/bin/env python3
"""Section 1 null calibration of protocol/GATES-T4-CELLGEMMA-V2-PROPOSAL.md.

Written 2026-12-04 by a language model (Claude). Not human-checked. The
self-test uses a stand-in model and a mock decoder: no number it prints says
anything about CellGemma.

What it does: plans the 20 null rows, generates them one at a time through the
EXISTING runner (sim/t4_cellgemma_runner.py is imported, not copied), writes
each row to disk as soon as it exists, resumes from those files, and computes
the prior vector p, rho_null, rho_repeat and the abandonment criterion.

It grades nothing and licenses nothing. Every output is a MODEL PREDICTION.

Every choice this file makes that the proposal does not state is listed in
RESOLUTIONS and copied into every manifest.

Usage (sim dir: --sim-dir, else $T4_SIM_DIR, else this file's directory):
    python3 -I -B t4_cellgemma_null.py --selftest
    python3 -I -B t4_cellgemma_null.py --plan                       # inputs only, no weights
    python3 -I -B t4_cellgemma_null.py --run --precision bf16 --out-dir D \\
        --fidelity-result F.json
    python3 -I -B t4_cellgemma_null.py --analyse --out-dir D
CELLGEMMA_DIR must point at the pinned snapshot for --plan, --run, --analyse.
"""
from __future__ import annotations

import argparse
import ast
import contextlib
import fcntl
import hashlib
import io
import itertools
import json
import os
import re
import site
import sys
import tempfile
import time
from dataclasses import asdict
from typing import Callable

# -I keeps the script's and the current directory off sys.path, which is what
# is wanted when reading downloaded files, but it also hides the user's own
# site-packages, where torch lives on this host. Put just that one directory
# back, ahead of the system packages as in a normal start.
if sys.flags.isolated and site.getusersitepackages() not in sys.path:
    sys.path.insert(next((i for i, d in enumerate(sys.path)
                          if d.endswith("-packages")), len(sys.path)),
                    site.getusersitepackages())

import numpy as np

# Importing from sim/ must not leave __pycache__ beside files a running job
# hash-checks.
sys.dont_write_bytecode = True

runner = None      # sim/t4_cellgemma_runner.py, bound by import_sim()
baselines = None   # sim/t4_cellgemma_baselines.py

GATE_FILE = "protocol/GATES-T4-CELLGEMMA-V2-PROPOSAL.md"

# Quoted from the proposal, section 1. Not this module's to choose.
ABANDON_FACTOR = 0.9          # abandon if rho_null >= 0.9 * rho_repeat
N_OR_NULLS = 12
N_SCRAMBLED = 4
N_EXTRA_REPEATS = 3
N_ROWS = 20

# Set by main() before anything reads it; "nf4" is runner.load_model's default.
PRECISION = "nf4"

# OR1A1 is one side of the paired contrast KA2-02, so it cannot also be a null.
NOT_A_NULL = ("OR1A1",)

K562 = "k562"
CELL_IDX = 0
DMSO_ID = "DMSO_VEHICLE_NULL"
OR_REGEX = re.compile(r"OR\d{1,2}[A-Z]{1,2}\d{1,2}P?")
BOOTSTRAP_DRAWS = 10_000
BOOTSTRAP_SEED = 20261204

# Kept out of the scrambled donor and recipient pools, in addition to every gene
# in the runner's own gene sets and lineage markers.
EXTRA_EXCLUDED = (
    "KLF1", "TAL1", "GATA1", "LMO2", "NFE2", "OR1A1", "GYPB", "HEMGN",
    "DNMT1", "UHRF1", "MYC", "GAPDH", "JAK1", "EZH2",
)

RESOLUTIONS = {
    "R01_which_ORs": "Eligible = full match of OR<n><letters><n>[P], zero "
        "expression in k562 control cell 0, KG sentence present. 12 taken in "
        "ascending sha256(seed_base:null-or:SYMBOL) order. NOT gene-list order "
        "(it clusters one family) and not by name. The proposal's count of 310 "
        "came from a looser prefix rule that also admits non-olfactory genes.",
    "R02_scrambled": "Donors: expressed (>0) in k562 cell 0, with a KG "
        "sentence, not an OR, not in the excluded list. Recipients (the symbol "
        "shown): ZERO expression in that cell, with a KG sentence, not OR*, not "
        "excluded, so the row does not knock down a gene seen in the control. "
        "Zero in one cell does not prove the gene is silent in K562. Hash "
        "order. Every whole-token occurrence of the donor symbol is replaced; a "
        "recipient already named in the donor sentence is skipped. Panel genes "
        "outside the excluded list are not screened out.",
    "R03_which_null_repeated": "The first drawn OR. Its original draw is "
        "repeat 0; three more rows are repeat 1..3: 4 draws, 6 pairs, and the "
        "total is 12 + 4 + 1 + 3 = 20.",
    "R04_dmso": "DMSO runs on the tahoe decoder, whose gene list differs from "
        "k562 in size and order. It is generated and reported, and is NOT in p, "
        "rho_null, rho_repeat or T_j. So the k562 null ensemble is 16 distinct "
        "inputs, not 20. The DMSO text is read out of the runner's source.",
    "R05_p": "p = mean residual over all 19 k562 rows, repeats included: the "
        "face-value reading of 'the mean null residual vector' over the null "
        "rows. The repeated null therefore carries 4/19 of the weight. The "
        "mean over the 16 distinct inputs is reported as a variant.",
    "R06_correlation": "Pearson, over the full decoder gene vector (unnamed "
        "genes are 0). Union-of-named-genes is reported as a variant.",
    "R07_rho_null": "'Different nulls': median over all pairs of the 16 "
        "distinct k562 inputs, repeat 0 only (120 pairs).",
    "R08_rho_repeat": "Median over the 6 pairs of the 4 draws of one null.",
    "R09_undefined": "A pair with a constant vector has no correlation: it is "
        "left out and counted, never imputed. No defined pair, or "
        "rho_repeat <= 0, gives NOT_EVALUABLE, never a pass.",
    "R10_completeness": "The criterion is evaluated only with all 20 rows.",
    "R11_truncation_and_dumps": "Rows that hit max_new_tokens or exceed the "
        "10% gene cap stay in the calibration and are counted.",
    "R12_T_j": "Leave-one-out over the 19 k562 rows, excluding only row j "
        "(a repeated null keeps its 3 sibling draws in p, which can shrink its "
        "T). n is 19, not the 20 of section 2 and owner decision (b): a note "
        "against (b), not a resolution. Variant: 16 distinct inputs. "
        "baselines.project_out; numpy linear quantile as baselines.r3_prior; "
        "order statistics and a bootstrap interval (this file's proposal).",
    "R13_null_contrast": "Section 1 does not define the null contrast "
        "distribution R4 needs. Reported as a PROPOSAL: all pairs of distinct "
        "k562 nulls, p excluding both. The pairs are not independent.",
    "R14_cell_and_sampling": "Control cell 0; temperature 0.7 for every row "
        "(the runner's constant); seeds = runner.row_seed(row_id, repeat).",
    "R15_quantisation": "--precision, recorded in the identity of every row. A "
        "fidelity comparison file must exist first (decision a: 'after (e)'); "
        "its verdict is recorded, not acted on. bf16 loads through "
        "runner.load_kwargs, the named suspension of the AGENTS.md floor.",
    "R16_breach": "On a headroom breach the row in flight is discarded and the "
        "run stops. Resuming needs --resume-after-breach REASON, recorded.",
    "R18_out_of_memory": "A row that runs out of GPU memory under the PyTorch "
        "cap (watchdog floor not breached) is marked, skipped and never retried "
        "in the same directory (same seed, same result). The calibration is then "
        "INCOMPLETE and the criterion is not evaluated.",
    "R19_or1a1": "OR1A1 is excluded from the null draw (it is an arm of KA2-02).",
    "R17_no_grading": "runner.score_row (the v1 rival gate) is not called: "
        "this run produces no graded output.",
}


class Refusal(RuntimeError):
    """The run must not proceed as asked."""


def import_sim(sim_dir: str) -> None:
    global runner, baselines
    sim_dir = os.path.abspath(sim_dir)
    if not os.path.isfile(os.path.join(sim_dir, "t4_cellgemma_runner.py")):
        raise Refusal(f"no t4_cellgemma_runner.py in {sim_dir!r}; pass --sim-dir")
    sys.path.insert(0, sim_dir)
    import t4_cellgemma_baselines as b
    import t4_cellgemma_runner as r
    runner, baselines = r, b


# ------------------------------------------------------------------ small io

def sha_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha_file(path: str) -> str | None:
    if not os.path.isfile(path):
        return None
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def canonical(obj) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()


def atomic_write(path: str, obj: dict) -> None:
    """tmp + fsync + rename + fsync of the directory."""
    d = os.path.dirname(path)
    fd, tmp = tempfile.mkstemp(dir=d, suffix=".tmp")
    with os.fdopen(fd, "w") as fh:
        json.dump(obj, fh, indent=1)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, path)
    dfd = os.open(d, os.O_RDONLY)
    try:
        os.fsync(dfd)
    finally:
        os.close(dfd)


def write_checkpoint(path: str, body: dict) -> None:
    atomic_write(path, {"body": body, "body_sha256": sha_bytes(canonical(body))})


def read_checkpoint(path: str, fingerprint: dict) -> dict | None:
    """None if absent or damaged (damaged files are set aside). A readable
    checkpoint from different code or inputs is refused, never overwritten."""
    if not os.path.exists(path):
        return None
    try:
        with open(path) as fh:
            wrapped = json.load(fh)
        body = wrapped["body"]
        if sha_bytes(canonical(body)) != wrapped["body_sha256"]:
            raise ValueError("body hash mismatch")
    except (ValueError, KeyError, TypeError) as ex:
        aside = f"{path}.corrupt-{time.time_ns()}"
        os.replace(path, aside)
        print(f"WARNING damaged checkpoint set aside: {aside} ({ex})", flush=True)
        return None
    if body.get("fingerprint") != fingerprint:
        diff = sorted(k for k in set(fingerprint) | set(body.get("fingerprint", {}))
                      if fingerprint.get(k) != body.get("fingerprint", {}).get(k))
        raise Refusal(f"checkpoint {path} was made under different {diff}; "
                      f"use a new --out-dir rather than mixing runs")
    return body


# ---------------------------------------------------------------------- plan

def dmso_text() -> str:
    """The runner defines the DMSO null inside main(), so it cannot be
    imported. Read the literal out of its source instead of retyping it."""
    with open(runner.__file__) as fh:
        tree = ast.parse(fh.read())
    for node in ast.walk(tree):
        if (isinstance(node, ast.Tuple) and len(node.elts) == 3
                and isinstance(node.elts[0], ast.Constant)
                and node.elts[0].value == "P2N_04"
                and isinstance(node.elts[2], ast.Lambda)):
            return ast.literal_eval(node.elts[2].body)
    raise Refusal("the runner no longer defines P2N_04; cannot read the DMSO text")


def hash_order(symbols, tag: str) -> list[str]:
    return sorted(symbols, key=lambda g: sha_bytes(
        f"{runner.DECODE_SEED}:{tag}:{g}".encode()))


def partner_set(sentence: str, own: str) -> set:
    out = set()
    for line in sentence.strip().split("\n"):
        t = line.split()
        if len(t) >= 3:
            out.update((t[0], t[-1]))
    out.discard(own)
    return out


def jaccard_summary(sets: list[set]) -> dict:
    v = [len(a & b) / len(a | b) for a, b in itertools.combinations(sets, 2) if a | b]
    if not v:
        return {"n_pairs": 0}
    return {"n_pairs": len(v), "min": min(v), "median": float(np.median(v)),
            "max": max(v)}


def load_inputs(model_dir: str) -> tuple[dict, dict]:
    with open(os.path.join(model_dir, "controls_sample.json")) as fh:
        controls = json.load(fh)
    with open(os.path.join(model_dir, "kg_sentences.json")) as fh:
        kg = json.load(fh)
    return controls, kg


def build_plan(controls: dict, kg: dict) -> tuple[list[dict], dict]:
    genes = [g.upper() for g in controls[K562]["genes"]]
    expr = np.array(controls[K562]["cells"][CELL_IDX]["expression"], np.float32)
    zero = {g for g, e in zip(genes, expr) if e == 0.0 and g in kg}
    loose = {g for g in zero if g.startswith("OR") and len(g) > 3
             and any(c.isdigit() for c in g)}
    eligible = {g for g in zero if OR_REGEX.fullmatch(g)} - set(NOT_A_NULL)
    if len(eligible) < N_OR_NULLS:
        raise Refusal(f"only {len(eligible)} eligible olfactory receptors")
    ors = hash_order(eligible, "null-or")[:N_OR_NULLS]

    excluded = set(EXTRA_EXCLUDED) | set(runner.PROLIFERATION_GENES) \
        | set(runner.INTERFERON_GENES) | set(runner.PRC2_TARGET_GENES) \
        | set(runner.LINEAGE_MARKERS_K562)
    pool = {g for g, e in zip(genes, expr)
            if e > 0 and g in kg and g not in excluded and not OR_REGEX.fullmatch(g)}
    donors = hash_order(pool, "scramble-donor")[:N_SCRAMBLED]
    silent = {g for g in zero if g not in excluded and not g.startswith("OR")}
    recipients = hash_order(silent, "scramble-recipient")
    if len(donors) < N_SCRAMBLED:
        raise Refusal("scramble pool too small")

    rows: list[dict] = []

    def add(row_id, repeat, kind, decoder, text, **extra):
        rows.append({"row_id": row_id, "repeat": repeat, "kind": kind,
                     "decoder": decoder, "perturbation_text": text,
                     "seed": runner.row_seed(row_id, repeat), **extra})

    or_text = [f"Gene knockdown: {runner.kg_sentence(kg, g)}" for g in ors]
    for rep in range(1 + N_EXTRA_REPEATS):
        add("NULL_OR_01", rep, "or_zero_expression", K562, or_text[0], symbol=ors[0])
    for i in range(1, N_OR_NULLS):
        add(f"NULL_OR_{i + 1:02d}", 0, "or_zero_expression", K562, or_text[i],
            symbol=ors[i])
    scrambled_sets = []
    used: set = set()
    for i, donor in enumerate(donors):
        sentence = runner.kg_sentence(kg, donor)
        named = set(sentence.split())
        rec = next((g for g in recipients if g not in named and g not in used), None)
        if rec is None:
            raise Refusal(f"no admissible recipient for donor {donor}")
        used.add(rec)
        new = re.sub(rf"(?<!\S){re.escape(donor)}(?!\S)", lambda _m: rec, sentence)
        scrambled_sets.append(partner_set(new, rec))
        add(f"NULL_SCR_{i + 1:02d}", 0, "scrambled_kg", K562,
            f"Gene knockdown: {new}", symbol=rec, donor=donor)
    add(DMSO_ID, 0, "vehicle", "tahoe", dmso_text())

    assert len(rows) == N_ROWS, len(rows)
    info = {
        "eligible_or_strict": len(eligible),
        "eligible_or_loose_prefix_rule": len(loose),
        "loose_rule_extra_symbols": sorted(loose - eligible - set(NOT_A_NULL)),
        "excluded_from_null_draw": list(NOT_A_NULL),
        "or_nulls": ors, "scramble_donor_pool": len(pool),
        "scramble_recipient_pool": len(silent),
        "sentence_lines": {r["row_id"]: len(r["perturbation_text"].splitlines())
                           for r in rows if r["repeat"] == 0},
        "scrambled": [{"donor": r["donor"], "recipient": r["symbol"]}
                      for r in rows if r["kind"] == "scrambled_kg"],
        "input_similarity_caveat": (
            "Jaccard similarity of knowledge-graph partner sets between nulls. "
            "Similar inputs raise rho_null whatever the model does, which "
            "pushes the criterion toward abandonment."),
        "or_partner_jaccard": jaccard_summary(
            [partner_set(kg[g], g) for g in ors]),
        "scrambled_partner_jaccard": jaccard_summary(scrambled_sets),
    }
    return rows, info


def row_key(row: dict) -> str:
    return f"{row['row_id']}__r{row['repeat']}"


def prepare(model_dir: str, controls: dict, rows: list[dict]) -> dict:
    """Per-decoder genes/control/baseline and each row's prompt hash. CPU only."""
    ctx: dict = {}
    for row in rows:
        d = row["decoder"]
        if d not in ctx:
            base = os.path.join(model_dir, "decoders", d)
            with open(os.path.join(base, "mean_delta_global.json")) as fh:
                md = json.load(fh)
            genes, ctrl, mean_base = runner.load_control_cell(controls, d, CELL_IDX, md)
            ctx[d] = {"genes": genes, "ctrl": ctrl, "baseline": mean_base,
                      "files": {n: sha_file(os.path.join(base, n)) for n in
                                ("config.json", "model.safetensors",
                                 "mean_delta_global.json")}}
        c = ctx[d]
        row["prompt"] = runner.build_prompt(row["perturbation_text"], c["genes"],
                                            c["ctrl"], c["baseline"])
        row["prompt_sha256"] = sha_bytes(row["prompt"].encode())
    rep = {r["prompt_sha256"] for r in rows if r["row_id"] == "NULL_OR_01"}
    if len(rep) != 1:
        raise Refusal("repeats of one null do not share one prompt")
    return ctx


def code_identity(model_dir: str) -> dict:
    return {
        "null_runner_sha256": sha_file(os.path.abspath(__file__)),
        "runner_sha256": runner.runner_sha256(),
        "baselines_sha256": baselines.self_sha256(),
        "model_commit": runner.PINNED_COMMIT,
        "quantisation": runner.quantisation_label(PRECISION),
        "temperature": runner.TEMPERATURE,
        "max_new_tokens": runner.MAX_NEW_TOKENS,
        "cell_idx": CELL_IDX,
        "controls_sha256": sha_file(os.path.join(model_dir, "controls_sample.json")),
        "kg_sha256": sha_file(os.path.join(model_dir, "kg_sentences.json")),
    }


def fingerprint(identity: dict, ctx: dict, row: dict) -> dict:
    return {**identity, "row_id": row["row_id"], "repeat": row["repeat"],
            "decoder": row["decoder"], "decoder_files": ctx[row["decoder"]]["files"],
            "prompt_sha256": row["prompt_sha256"], "decode_seed": row["seed"]}


def read_fidelity(path: str | None) -> dict:
    if not path or not os.path.isfile(path):
        raise Refusal("owner decision (a) is 'yes, after (e)': pass "
                      "--fidelity-result with the finished comparison JSON")
    with open(path) as fh:
        d = json.load(fh)
    try:
        gate = d["verdict"]["committed_gate"]
        _ = gate["pass"], d["header"]["comparison"]
    except (KeyError, TypeError):
        raise Refusal(f"{path} is not a fidelity comparison output")
    return {"file": os.path.basename(path), "sha256": sha_file(path),
            "committed_gate": gate}


def build_manifest(model_dir: str, rows, info, ctx, identity) -> dict:
    return {
        "identity": identity,
        "gate_file": GATE_FILE,
        "resolutions": RESOLUTIONS,
        "plan_info": info,
        "rows": [{k: v for k, v in r.items() if k != "prompt"} for r in rows],
        "decoder_files": {d: c["files"] for d, c in ctx.items()},
    }


# ----------------------------------------------------------------------- run

def run_calibration(model_dir: str, out_dir: str, make_gen: Callable,
                    load_decoder: Callable, fidelity: dict,
                    resume_after_breach: str | None = None,
                    watchdog_period_s: float = 1.0) -> int:
    """make_gen(watchdog, decode_log) -> (generate(prompt, call_seed), info).
    It is called only if at least one row still needs generating.
    Returns 0 when all rows are on disk, 3 on a headroom breach."""
    rows_dir = os.path.join(out_dir, "rows")
    os.makedirs(rows_dir, exist_ok=True)
    with open(os.path.join(out_dir, ".lock"), "w") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            raise Refusal(f"another process holds {out_dir}")

        breach_path = os.path.join(out_dir, "BREACH.json")
        if os.path.exists(breach_path):
            if not resume_after_breach:
                raise Refusal(f"{breach_path} exists: a headroom breach stopped "
                              f"this run; --resume-after-breach REASON to go on")
            with open(breach_path) as fh:
                rec = json.load(fh)
            rec["resumed_because"] = resume_after_breach
            atomic_write(os.path.join(out_dir, f"breach-{time.time_ns()}.json"), rec)
            os.remove(breach_path)

        controls, kg = load_inputs(model_dir)
        rows, info = build_plan(controls, kg)
        ctx = prepare(model_dir, controls, rows)
        del kg
        identity = code_identity(model_dir)
        manifest = build_manifest(model_dir, rows, info, ctx, identity)
        mpath = os.path.join(out_dir, "manifest.json")
        if os.path.exists(mpath):
            with open(mpath) as fh:
                old = json.load(fh)
            if canonical(old) != canonical(manifest):
                diff = sorted(k for k in set(old) | set(manifest)
                              if old.get(k) != manifest.get(k))
                raise Refusal(f"manifest differs in {diff}; use a new --out-dir")
        else:
            atomic_write(mpath, manifest)

        todo, oom_before = [], []
        for row in rows:
            fp = fingerprint(identity, ctx, row)
            key = row_key(row)
            if read_checkpoint(os.path.join(rows_dir, key + ".oom.json"), fp) is not None:
                oom_before.append(key)
                continue
            if read_checkpoint(os.path.join(rows_dir, key + ".row.json"), fp) is None:
                raw = read_checkpoint(os.path.join(rows_dir, key + ".raw.json"), fp)
                todo.append((row, fp, raw))
        print(f"{N_ROWS - len(todo) - len(oom_before)}/{N_ROWS} rows already on "
              f"disk, {len(oom_before)} marked out of memory", flush=True)
        if not todo:
            return 0

        session = {"started": time.strftime("%Y-%m-%dT%H:%M:%S"),
                   "precision": PRECISION, "fidelity": fidelity, "rows_done": [],
                   "rows_out_of_memory": []}
        spath = os.path.join(out_dir, f"session-{time.time_ns()}.json")
        decoders: dict = {}
        if any(raw is None for _, _, raw in todo):
            # Someone else already holds the headroom: nothing of ours is
            # loaded, so this is a refusal to start, not a breach of this run.
            free_mib = runner.gpu_free_mib()
            floor = runner.load_kwargs(PRECISION).get("floor_mib",
                                                      runner.VRAM_FLOOR_MIB)
            if free_mib < floor:
                raise Refusal(f"model not loaded: only {free_mib} MiB free, already "
                              f"below the {floor} MiB floor")
        wd = runner.VramWatchdog(period_s=watchdog_period_s)

        def mark_breach(ex):
            atomic_write(breach_path, {"error": f"{type(ex).__name__}: {ex}",
                                       "min_free_mib": wd.min_free_mib,
                                       "at": time.strftime("%Y-%m-%dT%H:%M:%S")})
        try:
            with wd:
                gen, log = None, []
                if any(raw is None for _, _, raw in todo):
                    t0 = time.monotonic()
                    gen, load_info = make_gen(wd, log)
                    session["load"] = load_info
                    session["seconds_load"] = round(time.monotonic() - t0, 1)
                    wd.check()
                    atomic_write(spath, session)
                for row, fp, raw in todo:
                    key = row_key(row)
                    c = ctx[row["decoder"]]
                    wd.check()
                    if raw is None:
                        n_before = len(log)
                        t0 = time.monotonic()
                        oom = None
                        try:
                            text = gen(row["prompt"], call_seed=row["seed"])
                        except Exception as ex:
                            if type(ex).__name__ != "OutOfMemoryError" or wd.breached:
                                raise
                            oom = f"{type(ex).__name__}: {ex}"[:500]
                        if oom is not None:
                            # Outside the except block: the traceback no longer
                            # holds the tensors of the failed call.
                            release_gpu_cache()
                            write_checkpoint(
                                os.path.join(rows_dir, key + ".oom.json"),
                                {"fingerprint": fp, "error": oom,
                                 "at": time.strftime("%Y-%m-%dT%H:%M:%S")})
                            session["rows_out_of_memory"].append(key)
                            atomic_write(spath, session)
                            print(f"{key:24s} OUT OF MEMORY, row skipped", flush=True)
                            continue
                        seconds = round(time.monotonic() - t0, 1)
                        wd.check()      # a breach during decode discards the row
                        if len(log) != n_before + 1 or log[-1]["decode_seed"] != row["seed"]:
                            raise Refusal(f"{key}: no matching decode record")
                        raw = {"fingerprint": fp, "raw_text": text,
                               "raw_text_sha256": sha_bytes(text.encode()),
                               "decode": {**log[-1], "seconds_generate": seconds},
                               "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S")}
                        # On disk before anything else can fail.
                        write_checkpoint(os.path.join(rows_dir, key + ".raw.json"), raw)
                    if row["decoder"] not in decoders:
                        decoders[row["decoder"]] = load_decoder(row["decoder"])
                    dec, _ = decoders[row["decoder"]]
                    _, resid, up, down = runner.reconstruct(
                        raw["raw_text"], c["genes"], c["ctrl"], c["baseline"], dec)
                    if not np.all(np.isfinite(resid)):
                        raise Refusal(f"{key}: non-finite residual")
                    idx = np.nonzero(resid)[0]
                    body = {**raw, "kind": row["kind"], "symbol": row.get("symbol"),
                            "n_genes": len(c["genes"]),
                            "n_named_up": len(up), "n_named_down": len(down),
                            "n_unique_nonzero": int(idx.size),
                            "named_fraction": idx.size / len(c["genes"]),
                            "residual_indices": [int(i) for i in idx],
                            "residual_values": [float(resid[i]) for i in idx]}
                    wd.check()
                    write_checkpoint(os.path.join(rows_dir, key + ".row.json"), body)
                    session["rows_done"].append(key)
                    session["vram_min_free_mib"] = wd.min_free_mib
                    atomic_write(spath, session)
                    d = body["decode"]
                    print(f"{key:24s} {row['decoder']:6s} named={idx.size:6d} "
                          f"gen_tokens={d['generated_tokens']} "
                          f"capped={d['hit_max_new_tokens']} "
                          f"{d['seconds_generate']}s", flush=True)
        except runner.HeadroomBreach as ex:
            if not wd.breached:
                # load_model's pre-flight said no (not enough free VRAM). Nothing
                # was breached, so no marker: free the GPU and start again.
                raise Refusal(f"model not loaded: {ex}")
            mark_breach(ex)
            print(f"STOP headroom breach: {ex}", flush=True)
            return 3
        except BaseException as ex:
            # A breach can surface as something else first (a CUDA OOM during
            # generate, before wd.check() runs). It still has to leave a marker.
            if wd.breached:
                mark_breach(ex)
            raise
        return 0


def release_gpu_cache() -> None:
    import gc

    import torch
    gc.collect()
    if torch.cuda.is_initialized():
        torch.cuda.empty_cache()


def read_json_files(out_dir: str, prefix: str) -> list:
    out = []
    for name in sorted(os.listdir(out_dir)):
        if name.startswith(prefix) and name.endswith(".json"):
            with open(os.path.join(out_dir, name)) as fh:
                out.append(json.load(fh))
    return out


# ------------------------------------------------------------------ analysis

def pearson(a: np.ndarray, b: np.ndarray, union_only: bool = False) -> float | None:
    if union_only:
        m = (a != 0) | (b != 0)
        a, b = a[m], b[m]
    if a.size < 3 or np.ptp(a) == 0 or np.ptp(b) == 0:
        return None
    return float(np.corrcoef(a, b)[0, 1])


def median_rho(pairs, union_only: bool = False) -> dict:
    v = [pearson(a, b, union_only) for a, b in pairs]
    ok = [x for x in v if x is not None]
    return {"median": float(np.median(ok)) if ok else None,
            "n_pairs": len(v), "n_undefined": len(v) - len(ok),
            "min": min(ok) if ok else None, "max": max(ok) if ok else None,
            "values": v}


def criterion(rho_null: float | None, rho_repeat: float | None) -> dict:
    out = {"rule": f"abandon if rho_null >= {ABANDON_FACTOR} * rho_repeat",
           "rho_null": rho_null, "rho_repeat": rho_repeat}
    if rho_null is None or rho_repeat is None:
        return {**out, "verdict": "NOT_EVALUABLE", "reason": "undefined correlation"}
    if rho_repeat <= 0:
        return {**out, "verdict": "NOT_EVALUABLE",
                "reason": "rho_repeat <= 0: repeats of one input do not agree, so "
                          "the 0.9 ratio has no meaning"}
    thr = ABANDON_FACTOR * rho_repeat
    return {**out, "threshold": thr,
            "verdict": "ABANDON" if rho_null >= thr else "NOT_ABANDONED"}


def loo_T(vectors: list[np.ndarray]) -> np.ndarray:
    total = np.sum(vectors, axis=0)
    return np.array([baselines.project_out(r, (total - r) / (len(vectors) - 1))[1]
                     for r in vectors])


def contrast_T(vectors: list[np.ndarray]) -> np.ndarray:
    total = np.sum(vectors, axis=0)
    n = len(vectors)
    return np.array([baselines.project_out(a - b, (total - a - b) / (n - 2))[1]
                     for a, b in itertools.combinations(vectors, 2)])


def quantile_report(t: np.ndarray) -> dict:
    s = np.sort(t)
    q = baselines.NULL_QUANTILE
    rng = np.random.default_rng(BOOTSTRAP_SEED)
    boot = np.quantile(s[rng.integers(0, len(s), (BOOTSTRAP_DRAWS, len(s)))], q, axis=1)
    return {"n": len(s), "quantile": q, "value_linear": float(np.quantile(s, q)),
            "second_largest": float(s[-2]), "largest": float(s[-1]),
            "bootstrap_95pct_interval": [float(np.quantile(boot, 0.025)),
                                         float(np.quantile(boot, 0.975))],
            "bootstrap_draws": BOOTSTRAP_DRAWS, "bootstrap_seed": BOOTSTRAP_SEED,
            "warning": "an upper quantile from this few nulls is very noisy; the "
                       "bootstrap cannot see beyond the largest value observed"}


def analyse(model_dir: str, out_dir: str) -> dict:
    controls, kg = load_inputs(model_dir)
    rows, info = build_plan(controls, kg)
    ctx = prepare(model_dir, controls, rows)
    identity = code_identity(model_dir)
    have: dict = {}
    for row in rows:
        body = read_checkpoint(os.path.join(out_dir, "rows", row_key(row) + ".row.json"),
                               fingerprint(identity, ctx, row))
        if body is not None:
            have[row_key(row)] = (row, body)

    head = runner.header("null_calibration", PRECISION)
    head.pop("operational_definitions", None)      # those are v1's
    head.update({"gate_file": GATE_FILE, "gate_status": "PROPOSAL, not adopted",
                 "graded": False, "identity": identity})
    head["lineage_check_k562"] = runner.lineage_marker_check(
        ctx[K562]["genes"], ctx[K562]["ctrl"])
    head["gate_file_sha256"] = sha_file(os.path.join(
        os.path.dirname(runner.__file__), "..", GATE_FILE))
    result = {"header": head, "n_rows_complete": len(have), "n_rows_planned": N_ROWS,
              "plan_info": info, "resolutions": RESOLUTIONS,
              "sessions": read_json_files(out_dir, "session-"),
              "headroom_breaches": read_json_files(out_dir, "breach-")
              + read_json_files(out_dir, "BREACH"),
              "rows_out_of_memory": sorted(
                  row_key(r) for r in rows if os.path.exists(os.path.join(
                      out_dir, "rows", row_key(r) + ".oom.json")))}

    result["rows"] = [
        {"key": k, "kind": r["kind"], "symbol": r.get("symbol"), "decoder": r["decoder"],
         "n_unique_nonzero": b["n_unique_nonzero"], "named_fraction": b["named_fraction"],
         "exceeds_gene_cap": b["named_fraction"] > baselines.MAX_NAMED_FRACTION,
         "decode": b["decode"], "raw_text_sha256": b["raw_text_sha256"]}
        for k, (r, b) in have.items()]
    frac = [x["named_fraction"] for x in result["rows"] if x["decoder"] == K562]
    result["gene_count_distribution_k562"] = None if not frac else {
        "n": len(frac), "min": min(frac), "median": float(np.median(frac)),
        "max": max(frac), "cap": baselines.MAX_NAMED_FRACTION,
        "n_above_cap": sum(f > baselines.MAX_NAMED_FRACTION for f in frac)}
    result["n_rows_hit_max_new_tokens"] = sum(
        bool(x["decode"]["hit_max_new_tokens"]) for x in result["rows"])

    if len(have) < N_ROWS:
        result["status"] = f"INCOMPLETE {len(have)}/{N_ROWS}"
        result["abandonment"] = {"verdict": "NOT_EVALUATED",
                                 "reason": "rows are missing"}
        atomic_write(os.path.join(out_dir, "null_calibration.json"), result)
        return result

    def dense(body):
        v = np.zeros(body["n_genes"], np.float64)
        v[body["residual_indices"]] = body["residual_values"]
        return v

    k562 = [(r, dense(b)) for r, b in have.values() if r["decoder"] == K562]
    distinct = [v for r, v in k562 if r["repeat"] == 0]
    repeats = [v for r, v in k562 if r["row_id"] == "NULL_OR_01"]
    allv = [v for _, v in k562]

    def variant(null_pairs, union_only=False):
        rn = median_rho(null_pairs, union_only)
        rr = median_rho(list(itertools.combinations(repeats, 2)), union_only)
        return {"rho_null": rn, "rho_repeat": rr,
                "criterion": criterion(rn["median"], rr["median"])}

    def of_kind(kind):
        return list(itertools.combinations(
            [v for r, v in k562 if r["repeat"] == 0 and r["kind"] == kind], 2))

    primary = variant(list(itertools.combinations(distinct, 2)))
    literal19 = [(a, b) for (ra, a), (rb, b) in itertools.combinations(k562, 2)
                 if ra["row_id"] != rb["row_id"]]
    variants = {
        "union_of_named_genes": variant(list(itertools.combinations(distinct, 2)), True),
        "all_19_k562_rows": variant(literal19),
        "olfactory_nulls_only": variant(of_kind("or_zero_expression")),
        "scrambled_nulls_only": variant(of_kind("scrambled_kg")),
    }
    p = np.mean(allv, axis=0)
    p16 = np.mean(distinct, axis=0)
    genes = ctx[K562]["genes"]
    pbuf = io.BytesIO()
    np.savez(pbuf, p=p, p_16_distinct_inputs=p16, genes=np.array(genes))
    ppath = os.path.join(out_dir, "prior_p_k562.npz")
    with open(ppath + ".tmp", "wb") as fh:
        fh.write(pbuf.getvalue())
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(ppath + ".tmp", ppath)
    top = np.argsort(-np.abs(p), kind="stable")[:30]

    result.update({
        "status": "COMPLETE",
        "n_k562_rows": len(allv), "n_distinct_k562_inputs": len(distinct),
        "n_repeat_draws": len(repeats),
        "prior_p": {"file": "prior_p_k562.npz", "sha256": sha_file(ppath),
                    "norm": float(np.linalg.norm(p)),
                    "n_rows_averaged": len(allv),
                    "norm_16_distinct_inputs": float(np.linalg.norm(p16)),
                    "n_nonzero": int(np.count_nonzero(p)),
                    "top30_by_magnitude": [[genes[i], float(p[i])] for i in top
                                           if p[i] != 0]},
        "primary": primary,
        "abandonment": primary["criterion"],
        "variants_not_decisive": variants,
        "variants_disagreeing_with_primary": sorted(
            k for k, v in variants.items()
            if v["criterion"]["verdict"] != primary["criterion"]["verdict"]),
        "null_T_leave_one_out": {
            "row_keys": [row_key(r) for r, _ in k562],
            "values": loo_T(allv).tolist(), **quantile_report(loo_T(allv))},
        "null_T_leave_one_out_16_distinct_variant": {
            "values": loo_T(distinct).tolist(), **quantile_report(loo_T(distinct))},
        "null_contrast_T_PROPOSED_not_adopted": {
            "values": contrast_T(distinct).tolist(),
            **quantile_report(contrast_T(distinct)),
            "dependence": "pairs share rows; the effective n is far below n"},
        "meaning": "NOT_ABANDONED licenses nothing; it only does not end the "
                   "line of work. No row here is graded.",
    })
    atomic_write(os.path.join(out_dir, "null_calibration.json"), result)
    return result


# ------------------------------------------------------------------ self-test

class _Enc(dict):
    def to(self, device):
        return self


class _StandInTok:
    """Maps a prompt to an id derived from its hash; decodes ids to +G / -G."""
    pad_token_id = 0
    eos_token_id = 1

    def __init__(self, genes):
        self.genes = genes

    def __call__(self, text, **kw):
        import torch
        h = int.from_bytes(hashlib.sha256(text.encode()).digest()[:6], "big")
        return _Enc(input_ids=torch.tensor([[h]], dtype=torch.long))

    def convert_tokens_to_ids(self, t):
        return 2

    def decode(self, ids, **kw):
        return " ".join(("+" if int(i) % 2 == 0 else "-") + self.genes[int(i) // 2]
                        for i in ids)


class _StandInModel:
    """A fake decoder-only model. `input_weight` says how much its gene choice
    depends on the prompt; the sampling noise comes from torch's RNG, so the
    runner's real seeding path is what makes repeats differ."""
    device = "cpu"

    def __init__(self, n_genes, input_weight, noise):
        self.n, self.w, self.noise = n_genes, input_weight, noise

    def generate(self, input_ids=None, **kw):
        import torch
        prior = np.random.default_rng(1).normal(size=self.n)
        own = np.random.default_rng(int(input_ids[0, 0])).normal(size=self.n)
        score = prior + self.w * own + self.noise * torch.randn(self.n).numpy()
        order = np.argsort(-np.abs(score), kind="stable")[:60]
        out = torch.tensor([[2 * int(i) + (0 if score[i] > 0 else 1) for i in order]])
        return torch.cat([input_ids, out], dim=1)


def _mock_model_dir(d: str) -> dict:
    ors = [f"OR{i}A{j}" for i in range(1, 6) for j in range(1, 6)]
    traps = ["ORAI3", "ORM1", "ORM2", "ORC1"]
    expressed = [f"GENE{i}" for i in range(260)] + ["MYC", "KLF1", "TAL1"]
    expressed += [f"SILENT{i}" for i in range(20)]     # zero expression below
    genes = ors + traps + expressed + list(runner.LINEAGE_MARKERS_K562)
    rng = np.random.default_rng(3)
    controls, kg = {}, {}
    for ds, g in (("k562", genes), ("tahoe", list(reversed(genes)) + ["TAHOEONLY"])):
        e = [0.0 if x.startswith(("OR", "SILENT"))
             else float(rng.random() * 2 + 0.01) for x in g]
        controls[ds] = {"genes": g, "cells": [{"expression": e}]}
        os.makedirs(os.path.join(d, "decoders", ds))
        with open(os.path.join(d, "decoders", ds, "mean_delta_global.json"), "w") as fh:
            json.dump({x: float(rng.normal(0, 0.05)) for x in g}, fh)
    for i, x in enumerate(genes):
        a, b = genes[(i + 31) % len(genes)], genes[(i + 77) % len(genes)]
        kg[x] = f"{x}\n{x} functional {a}\n{b} functional {x}\n{x}X functional {a}"
    for name, obj in (("controls_sample.json", controls), ("kg_sentences.json", kg)):
        with open(os.path.join(d, name), "w") as fh:
            json.dump(obj, fh)
    return controls


def selftest() -> int:
    global PRECISION
    os.environ["CUDA_VISIBLE_DEVICES"] = ""
    import torch

    results: list = []

    def ck(name, cond, detail=""):
        results.append((name, bool(cond)))
        print(f"{'PASS' if cond else 'FAIL'}  {name:66s} {detail}")

    def refused(fn) -> str:
        try:
            fn()
        except Refusal as ex:
            return str(ex)
        return ""

    free = {"mib": 12000}
    orig_free, orig_load = runner.gpu_free_mib, runner.load_model

    def no_load(*a, **k):
        raise AssertionError("self-test must never load the model")

    runner.gpu_free_mib = lambda: free["mib"]     # no nvidia-smi, no GPU
    runner.load_model = no_load

    class MockDecoder:
        def __call__(self, feats, ctrl_vals):
            sign = feats[:, 0] * 2 - 1
            return sign / (1 + feats[:, 1] / 20.0)

    quiet = contextlib.redirect_stdout

    try:
        with tempfile.TemporaryDirectory() as tmp:
            md = os.path.join(tmp, "model")
            os.makedirs(md)
            controls = _mock_model_dir(md)
            genes = {k: [g.upper() for g in v["genes"]] for k, v in controls.items()}

            def load_decoder(name):
                return MockDecoder(), {}

            def factory(weight, noise, calls, fail_at=None, breach_at=None):
                def make(wd, log):
                    # The REAL runner.make_generator, over a stand-in model. The
                    # first len(k562) gene names serve both decoders.
                    tok = _StandInTok(genes["k562"])
                    model = _StandInModel(len(genes["k562"]), weight, noise)
                    real = runner.make_generator(tok, model, log=log)

                    def gen(prompt, call_seed=None):
                        calls.append(call_seed)
                        if fail_at == len(calls):
                            raise KeyboardInterrupt("simulated crash")
                        if breach_at == len(calls):
                            free["mib"] = 100
                            time.sleep(0.15)
                        return real(prompt, call_seed=call_seed)

                    return gen, {"stand_in": True}
                return make

            fid = {"file": "mock", "committed_gate": {"pass": False}}

            def run(out, make, **kw):
                with quiet(io.StringIO()):
                    return run_calibration(md, out, make, load_decoder, fid,
                                           watchdog_period_s=0.01, **kw)

            def ana(out):
                with quiet(io.StringIO()):
                    return analyse(md, out)

            # -- plan
            c, kg = load_inputs(md)
            rows, info = build_plan(c, kg)
            kinds = [r["kind"] for r in rows if r["repeat"] == 0]
            ck("plan has 20 rows: 12 OR + 4 scrambled + 1 DMSO + 3 repeats",
               len(rows) == 20 and kinds.count("or_zero_expression") == 12
               and kinds.count("scrambled_kg") == 4 and kinds.count("vehicle") == 1
               and sum(r["repeat"] > 0 for r in rows) == 3)
            ck("OR rule rejects ORAI3, ORM1, ORM2, ORC1 look-alikes",
               info["loose_rule_extra_symbols"] == ["ORAI3", "ORC1", "ORM1", "ORM2"],
               str(info["loose_rule_extra_symbols"]))
            ck("the plan is deterministic", build_plan(c, kg)[0] == rows)
            ck("every seed is runner.row_seed(row_id, repeat), all distinct",
               all(r["seed"] == runner.row_seed(r["row_id"], r["repeat"]) for r in rows)
               and len({r["seed"] for r in rows}) == 20)
            scr = [r for r in rows if r["kind"] == "scrambled_kg"]
            ck("scrambled rows carry the recipient symbol and no donor token",
               all(r["donor"] not in r["perturbation_text"].split()
                   and r["symbol"] in r["perturbation_text"].split() for r in scr))
            zeros = {g for g, v in zip(c["k562"]["genes"],
                                       c["k562"]["cells"][0]["expression"]) if v == 0}
            ck("recipients are unexpressed in the control, donors are expressed",
               all(r["symbol"] in zeros and r["donor"] not in zeros for r in scr),
               str([(r["donor"], r["symbol"]) for r in scr]))
            ck("known-answer genes never donate or receive",
               not {x for r in scr for x in (r["donor"], r["symbol"])}
               & set(EXTRA_EXCLUDED))
            ck("DMSO text is read from the runner source",
               rows[-1]["perturbation_text"].startswith("Drug name: DMSO"),
               repr(rows[-1]["perturbation_text"][:40]))

            # -- a model that reads its input, end to end
            full = os.path.join(tmp, "full")
            calls: list = []
            ck("uninterrupted run completes", run(full, factory(1.5, 0.3, calls)) == 0
               and len(calls) == 20, f"{len(calls)} generations")
            a = ana(full)
            ck("input-reading stand-in is NOT_ABANDONED",
               a["status"] == "COMPLETE" and a["abandonment"]["verdict"] == "NOT_ABANDONED",
               f"rho_null={a['primary']['rho_null']['median']:.3f} "
               f"rho_repeat={a['primary']['rho_repeat']['median']:.3f}")
            ck("rho_null uses 120 pairs of 16 inputs, rho_repeat 6 pairs",
               a["n_distinct_k562_inputs"] == 16
               and a["primary"]["rho_null"]["n_pairs"] == 120
               and a["primary"]["rho_repeat"]["n_pairs"] == 6)
            ck("repeats of one null are not identical",
               a["primary"]["rho_repeat"]["max"] < 1.0)
            bodies = {}
            for f in os.listdir(os.path.join(full, "rows")):
                if f.endswith(".row.json"):
                    with open(os.path.join(full, "rows", f)) as fh:
                        bodies[f] = json.load(fh)["body"]
            rep = [b for f, b in bodies.items() if f.startswith("NULL_OR_01__")]
            ck("the four repeats share one prompt hash and four texts",
               len({b["fingerprint"]["prompt_sha256"] for b in rep}) == 1
               and len({b["raw_text_sha256"] for b in rep}) == 4)
            need = {"prompt_tokens", "generated_tokens", "max_new_tokens",
                    "hit_max_new_tokens", "decode_seed", "temperature", "do_sample",
                    "seconds_generate"}
            ck("every row logs a full decode record and its raw text",
               all(need <= set(b["decode"]) and b["raw_text"] for b in bodies.values()))
            z = np.load(os.path.join(full, "prior_p_k562.npz"))
            hand = np.zeros(len(genes["k562"]))
            for f, b in bodies.items():
                if b["fingerprint"]["decoder"] == "k562":
                    v = np.zeros_like(hand)
                    v[b["residual_indices"]] = b["residual_values"]
                    hand += v / 19
            ck("p equals a hand-computed mean of the 19 k562 rows",
               np.allclose(z["p"], hand, rtol=0, atol=1e-12))
            ck("T_j covers 19 rows, with the 16-input variant beside it",
               a["null_T_leave_one_out"]["n"] == 19
               and a["null_T_leave_one_out_16_distinct_variant"]["n"] == 16)
            ck("DMSO is generated but outside p and the correlations",
               bodies[DMSO_ID + "__r0.row.json"]["n_genes"] == len(genes["tahoe"])
               and len(z["p"]) == len(genes["k562"]))
            ck("the output is labelled a prediction, ungraded, proposal gates",
               a["header"]["data_kind"] == "MODEL PREDICTION"
               and a["header"]["graded"] is False
               and a["header"]["gate_file"] == GATE_FILE
               and "operational_definitions" not in a["header"])

            # -- a model that ignores its input
            flat = os.path.join(tmp, "flat")
            run(flat, factory(0.0, 0.3, []))
            b = ana(flat)
            ck("input-ignoring stand-in is ABANDON",
               b["abandonment"]["verdict"] == "ABANDON",
               f"rho_null={b['primary']['rho_null']['median']:.3f} "
               f"rho_repeat={b['primary']['rho_repeat']['median']:.3f}")

            # -- crash and resume
            cr = os.path.join(tmp, "crash")
            first: list = []
            try:
                run(cr, factory(1.5, 0.3, first, fail_at=8))
                ck("the simulated crash propagates", False)
            except KeyboardInterrupt:
                ck("the simulated crash propagates", True)
            ck("analysis of a partial run refuses to judge",
               ana(cr)["status"] == "INCOMPLETE 7/20"
               and ana(cr)["abandonment"]["verdict"] == "NOT_EVALUATED")
            second: list = []
            run(cr, factory(1.5, 0.3, second))
            ck("resume generates only the 13 missing rows", len(second) == 13,
               f"{len(second)} generations")
            r = ana(cr)
            ck("resumed p, rho_null and rho_repeat equal the uninterrupted run",
               r["prior_p"]["norm"] == a["prior_p"]["norm"]
               and r["primary"] == a["primary"]
               and np.array_equal(np.load(os.path.join(cr, "prior_p_k562.npz"))["p"],
                                  z["p"]))
            third: list = []
            ck("a finished run loads no model at all",
               run(cr, factory(1.5, 0.3, third)) == 0 and not third)

            # -- crash after generation, before reconstruction
            rc = os.path.join(tmp, "recon")
            calls = []

            def bad_decoder(name):
                raise OSError("simulated decoder failure")

            try:
                with quiet(io.StringIO()):
                    run_calibration(md, rc, factory(1.5, 0.3, calls), bad_decoder, fid)
            except OSError:
                pass
            later: list = []
            run(rc, factory(1.5, 0.3, later))
            ck("a generated text survives a decoder failure and is not redone",
               len(calls) == 1 and len(later) == 19 and ana(rc)["primary"] == a["primary"],
               f"{len(calls)} + {len(later)} generations")

            # -- headroom breach
            br = os.path.join(tmp, "breach")
            calls = []
            code = run(br, factory(1.5, 0.3, calls, breach_at=4))
            n_done = len([f for f in os.listdir(os.path.join(br, "rows"))
                          if f.endswith(".json")])
            ck("a VRAM breach stops the run and discards the row in flight",
               code == 3 and len(calls) == 4 and n_done == 6,
               f"exit {code}, {n_done} files = 3 rows x (raw, row)")
            free["mib"] = 12000
            ck("resuming after a breach is refused without a reason",
               "headroom breach" in refused(lambda: run(br, factory(1.5, 0.3, []))))
            more: list = []
            ck("with a recorded reason it resumes the remaining 17",
               run(br, factory(1.5, 0.3, more), resume_after_breach="self-test") == 0
               and len(more) == 17
               and any(f.startswith("breach-") for f in os.listdir(br)))

            # -- refusal at load is not a breach
            nl = os.path.join(tmp, "noload")

            def no_room(wd, log):
                raise runner.HeadroomBreach("stand-in: pre-flight refused")

            msg = refused(lambda: run(nl, no_room))
            ck("a pre-flight refusal at load leaves no breach marker",
               "model not loaded" in msg
               and not os.path.exists(os.path.join(nl, "BREACH.json")))

            ob = os.path.join(tmp, "oom")

            def oom_while_breached(wd, log):
                def gen(prompt, call_seed=None):
                    free["mib"] = 100
                    time.sleep(0.15)
                    raise RuntimeError("stand-in CUDA out of memory")
                return gen, {}

            try:
                run(ob, oom_while_breached)
                raised = False
            except RuntimeError:
                raised = True
            ck("a breach that surfaces as another error still leaves a marker",
               raised and os.path.exists(os.path.join(ob, "BREACH.json")))
            free["mib"] = 3000
            low = os.path.join(tmp, "low")
            msg = refused(lambda: run(low, factory(1.5, 0.3, [])))
            free["mib"] = 12000
            ck("starting below the floor is refused, with no breach marker",
               "already below" in msg
               and not os.path.exists(os.path.join(low, "BREACH.json")))

            # -- integrity
            victim = os.path.join(cr, "rows", "NULL_OR_03__r0.row.json")
            with open(victim, "w") as fh:
                fh.write('{"body": ')
            os.remove(victim.replace(".row.", ".raw."))
            fix: list = []
            run(cr, factory(1.5, 0.3, fix))
            ck("a truncated checkpoint is set aside and only that row redone",
               len(fix) == 1 and ana(cr)["primary"] == a["primary"])
            with open(victim) as fh:
                w = json.load(fh)
            w["body"]["fingerprint"]["runner_sha256"] = "0" * 64
            w["body_sha256"] = sha_bytes(canonical(w["body"]))
            atomic_write(victim, w)
            msg = refused(lambda: run(cr, factory(1.5, 0.3, [])))
            ck("a checkpoint from different code is refused",
               "runner_sha256" in msg, msg[-70:])
            mp = os.path.join(full, "manifest.json")
            with open(mp) as fh:
                m = json.load(fh)
            m["identity"]["temperature"] = 0.1
            atomic_write(mp, m)
            ck("a changed manifest is refused",
               "manifest differs" in refused(lambda: run(full, factory(1.5, 0.3, []))))
            ck("no fidelity result means no run",
               "after (e)" in refused(lambda: read_fidelity(None)))

            # -- out of memory on one row
            class OutOfMemoryError(RuntimeError):
                pass

            def oom_on(n, calls):
                inner = factory(1.5, 0.3, [])

                def make(wd, log):
                    real, info_ = inner(wd, log)

                    def gen(prompt, call_seed=None):
                        calls.append(call_seed)
                        if len(calls) == n:
                            raise OutOfMemoryError("simulated")
                        return real(prompt, call_seed=call_seed)

                    return gen, info_
                return make

            om = os.path.join(tmp, "oom_row")
            calls = []
            code = run(om, oom_on(5, calls))
            r_om = ana(om)
            ck("an out-of-memory row is marked and the other rows still run",
               code == 0 and len(calls) == N_ROWS and r_om["n_rows_complete"] == 19
               and len(r_om["rows_out_of_memory"]) == 1)
            ck("an incomplete calibration is not judged",
               r_om["abandonment"]["verdict"] == "NOT_EVALUATED")
            again: list = []
            run(om, factory(1.5, 0.3, again))
            ck("a resume does not retry the out-of-memory row", again == [])

            # -- main() itself, 16-bit path, stand-ins for GPU, model, decoder
            seen: dict = {}
            saved = (runner.load_model, runner.load_decoder, runner.VramWatchdog,
                     runner.MODEL_DIR, os.environ.get("CELLGEMMA_DIR"), PRECISION)
            real_wd = runner.VramWatchdog

            def fake_load(wd, **kw):
                seen.update(kw)
                return (_StandInTok(genes["k562"]),
                        _StandInModel(len(genes["k562"]), 1.5, 0.3), {"stand_in": True})

            try:
                runner.load_model = fake_load
                runner.load_decoder = load_decoder
                runner.VramWatchdog = lambda period_s=0.01: real_wd(period_s=0.01)
                os.environ["CELLGEMMA_DIR"] = md
                free["mib"] = 14900
                fpath = os.path.join(tmp, "fid.json")
                with open(fpath, "w") as fh:
                    json.dump({"header": {"comparison": "mock"},
                               "verdict": {"committed_gate": {"pass": False}}}, fh)
                mo = os.path.join(tmp, "main16")
                sd = os.path.dirname(runner.__file__)
                with quiet(io.StringIO()):
                    rc = main(["--run", "--precision", "bf16", "--out-dir", mo,
                               "--sim-dir", sd, "--fidelity-result", fpath])
                    PRECISION = "nf4"
                    rc2 = main(["--analyse", "--out-dir", mo, "--sim-dir", sd])
                with open(os.path.join(mo, "null_calibration.json")) as fh:
                    res16 = json.load(fh)
                ck("main --run --precision bf16 completes end to end",
                   rc == 0 and res16["status"] == "COMPLETE", f"rc={rc}")
                ck("bf16 loads through runner.load_kwargs",
                   seen == runner.load_kwargs("bf16"))
                ck("a 16-bit result is labelled 16-bit and keeps the fidelity verdict",
                   "16-bit" in res16["header"]["quantisation"]
                   and res16["sessions"][0]["fidelity"]["committed_gate"]["pass"] is False)
                ck("--analyse reads the precision from the manifest",
                   rc2 == 0 and PRECISION == "bf16")
                with quiet(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                    rc3 = main(["--run", "--out-dir", mo, "--sim-dir", sd,
                                "--fidelity-result", fpath])
                ck("a 4-bit run refuses a 16-bit directory", rc3 == 2, f"rc={rc3}")
            finally:
                (runner.load_model, runner.load_decoder, runner.VramWatchdog,
                 runner.MODEL_DIR, env, PRECISION) = saved
                free["mib"] = 12000
                if env is None:
                    os.environ.pop("CELLGEMMA_DIR", None)
                else:
                    os.environ["CELLGEMMA_DIR"] = env

            # -- arithmetic edges
            v = np.arange(10.0)
            und = median_rho([(v, np.zeros(10)), (v, v)])
            ck("a constant vector gives an undefined pair, counted, not imputed",
               und["n_undefined"] == 1 and und["values"][0] is None)
            ck("rho_repeat <= 0 or undefined is NOT_EVALUABLE, never a pass",
               criterion(0.1, -0.2)["verdict"] == "NOT_EVALUABLE"
               and criterion(0.1, None)["verdict"] == "NOT_EVALUABLE")
            ck("the boundary rho_null == 0.9 * rho_repeat abandons",
               criterion(0.9 * 0.5, 0.5)["verdict"] == "ABANDON"
               and criterion(0.449, 0.5)["verdict"] == "NOT_ABANDONED")
            e = [np.array([1.0, 0, 0]), np.array([1.0, 1, 0]), np.array([1.0, -1, 0])]
            ck("leave-one-out T excludes the row from its own prior",
               np.allclose(loo_T(e), [0.0, np.sqrt(1.8), np.sqrt(1.8)]),
               "by hand: [0, sqrt(1.8), sqrt(1.8)] = " + str(loo_T(e).round(3)))
            ck("no file is left half-written",
               not any(f.endswith(".tmp") for _, _, fs in os.walk(tmp) for f in fs))
    finally:
        runner.gpu_free_mib, runner.load_model = orig_free, orig_load

    ck("CUDA was never initialised", not torch.cuda.is_initialized())

    n_ok = sum(ok for _, ok in results)
    print(f"\nNULL-RUNNER SELF-TEST (stand-in model, mock decoder, no GPU, no "
          f"weights): {n_ok}/{len(results)} pass")
    print(f"null runner sha256: {sha_file(os.path.abspath(__file__))}")
    print(f"runner sha256:      {runner.runner_sha256()}")
    print(f"baselines sha256:   {baselines.self_sha256()}")
    return 0 if n_ok == len(results) else 1


def manifest_precision(out_dir: str | None) -> str:
    path = os.path.join(out_dir or "", "manifest.json")
    if not os.path.isfile(path):
        raise Refusal(f"no manifest.json in {out_dir!r}")
    with open(path) as fh:
        q = json.load(fh)["identity"]["quantisation"]
    for p in ("nf4", "bf16"):
        if runner.quantisation_label(p) == q:
            return p
    raise Refusal(f"unknown quantisation in manifest: {q!r}")


# ----------------------------------------------------------------------- main

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--selftest", action="store_true")
    mode.add_argument("--plan", action="store_true")
    mode.add_argument("--run", action="store_true")
    mode.add_argument("--analyse", action="store_true")
    ap.add_argument("--sim-dir", default=os.environ.get("T4_SIM_DIR")
                    or os.path.dirname(os.path.abspath(__file__)))
    ap.add_argument("--out-dir")
    ap.add_argument("--fidelity-result")
    ap.add_argument("--precision", choices=["nf4", "bf16"],
                    help="--run defaults to nf4; --analyse reads the manifest")
    ap.add_argument("--resume-after-breach", metavar="REASON")
    args = ap.parse_args(argv)

    try:
        import_sim(args.sim_dir)
        if args.selftest:
            return selftest()
        model_dir = os.environ.get("CELLGEMMA_DIR", "")
        if not os.path.isdir(model_dir):
            ap.error("set CELLGEMMA_DIR to the pinned snapshot directory")
        runner.MODEL_DIR = model_dir
        global PRECISION
        PRECISION = args.precision or (manifest_precision(args.out_dir)
                                       if args.analyse else "nf4")
        if args.plan:
            controls, kg = load_inputs(model_dir)
            rows, info = build_plan(controls, kg)
            prepare(model_dir, controls, rows)
            for r in rows:
                print(f"{row_key(r):24s} {r['decoder']:6s} {r['kind']:19s} "
                      f"{r.get('symbol') or '-':10s} seed={r['seed']:10d} "
                      f"prompt={r['prompt_sha256'][:12]}")
            print(json.dumps(info, indent=1))
            return 0
        if not args.out_dir:
            ap.error("--out-dir is required")
        if args.analyse:
            res = analyse(model_dir, args.out_dir)
        else:
            fidelity = read_fidelity(args.fidelity_result)

            def make_gen(wd, log):
                tok, model, info = runner.load_model(
                    wd, **runner.load_kwargs(PRECISION))
                return runner.make_generator(tok, model, log=log), info

            code = run_calibration(model_dir, args.out_dir, make_gen,
                                   runner.load_decoder, fidelity,
                                   args.resume_after_breach)
            res = analyse(model_dir, args.out_dir)
            if code:
                print(res["status"])
                return code
        print(res["status"])
        print(json.dumps(res["abandonment"], indent=1))
        return 0
    except Refusal as ex:
        print(f"REFUSED: {ex}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
