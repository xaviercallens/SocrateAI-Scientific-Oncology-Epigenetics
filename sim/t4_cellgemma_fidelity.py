#!/usr/bin/env python3
"""Quantisation fidelity gate: 4-bit NF4 on the GPU against 16-bit on the CPU.

Written 2026-12-04 against the model card of the pinned commit
6212145e0131d3744171739ea5232afc6aaa7c76. Committed with its sha256 before any
comparison was run, like sim/t4_cellgemma_runner.py.

Why this exists. The first GPU pass stopped because its negative control
cleared the gates: the model returned the canonical K562 prior
(erythroid up, proliferation down) in answer to a nonsense perturbation. That
result cannot say whether the prior-dominance is **CellGemma's** or **NF4's**,
because the 16-bit reference needed to tell them apart does not fit a T4's
~15 GiB. It does fit this host's RAM: 16-bit weights are 15.46 GB against about
24 GiB available. This script builds that reference on the CPU.

The host CPU is AVX2 only -- no AVX512-BF16, no AMX -- so 16-bit matmuls are
emulated and slow. Hence two metrics, cheap first:

  teacher-forced (primary, one forward pass per prompt per device)
      Both devices are fed the *same* prompt and the *same* continuation, so
      nothing diverges and the comparison isolates quantisation damage. Reports,
      at every continuation position, the agreement of the next-token
      distributions: top-1 agreement, the rank the 16-bit argmax takes under
      4-bit, and symmetric KL.

  generative (secondary, expensive)
      Greedy generation from both devices, reconstructed through the
      ExpressionDecoder, then Pearson r between the two residual vectors. This
      is the metric the gate file literally names (`r >= 0.95`), and greedy
      decoding keeps sampling out of the comparison.

Nothing here grades or promotes anything. Its only product is whether outputs
may stop carrying the label `UNVERIFIED`.

Usage:
    python3 sim/t4_cellgemma_fidelity.py --selftest
    python3 sim/t4_cellgemma_fidelity.py --device gpu-bf16 --out REF.json
    python3 sim/t4_cellgemma_fidelity.py --device gpu-nf4  --out TEST.json
    python3 sim/t4_cellgemma_fidelity.py --compare REF.json TEST.json
    python3 sim/t4_cellgemma_fidelity.py --compare A.json B.json
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
from typing import Sequence

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

MODEL_ID = "google/cellgemma-e4b"
PINNED_COMMIT = "6212145e0131d3744171739ea5232afc6aaa7c76"
MODEL_DIR = os.environ.get("CELLGEMMA_DIR", "")

# Gate threshold, from protocol/GATES-T4-CELLGEMMA-PHASE2.md section 6 and
# restated in the v2 proposal section 5. Not invented here.
PEARSON_R_GATE = 0.95
# Teacher-forced thresholds are PROPOSED here, not adopted: no committed gate
# file names them. They are stated so a reviewer can dispute them before any
# number exists.
PROPOSED_TOP1_AGREEMENT = 0.90
PROPOSED_MEDIAN_RANK = 1

N_REFERENCE_PROMPTS = 10
TEACHER_FORCED_CONTINUATION_TOKENS = 64
GREEDY_TOKENS = 256


def runner_sha256(path: str | None = None) -> str:
    with open(path or os.path.abspath(__file__), "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


# --------------------------------------------------------------------- metrics

def symmetric_kl(p_logits: np.ndarray, q_logits: np.ndarray) -> float:
    """Symmetric KL between two next-token distributions, in nats."""
    def softmax(x):
        x = x - x.max()
        e = np.exp(x)
        return e / e.sum()

    p, q = softmax(p_logits.astype(np.float64)), softmax(q_logits.astype(np.float64))
    eps = 1e-12
    return float(np.sum(p * np.log((p + eps) / (q + eps)))
                 + np.sum(q * np.log((q + eps) / (p + eps))))


def shared_support_kl(ids_a, la, ids_b, lb) -> tuple[float | None, int]:
    """Symmetric KL on the tokens present in BOTH top-k lists, aligned by token
    id (not by position in the list), each side renormalised on that shared set.
    Returns (kl, size of the shared set); kl is None if fewer than 2 are shared.
    It ignores the probability mass outside the shared set."""
    pos_b = {int(t): i for i, t in enumerate(ids_b)}
    pairs = [(i, pos_b[int(t)]) for i, t in enumerate(ids_a) if int(t) in pos_b]
    if len(pairs) < 2:
        return None, len(pairs)
    ia, ib = (list(x) for x in zip(*pairs))
    return symmetric_kl(np.asarray(la)[ia], np.asarray(lb)[ib]), len(pairs)


def rank_of(logits: np.ndarray, token: int) -> int:
    """1-based rank of `token` under `logits` (1 = the argmax)."""
    return int(np.sum(logits > logits[token])) + 1


def teacher_forced_summary(ref: list[dict], test: list[dict]) -> dict:
    """Compare per-position next-token distributions. `ref` is the 16-bit side."""
    if len(ref) != len(test):
        raise ValueError(f"position count differs: {len(ref)} vs {len(test)}")
    top1, ranks, kls, shared = [], [], [], []
    for a, b in zip(ref, test):
        if a["position"] != b["position"]:
            raise ValueError("positions are not aligned")
        la = np.asarray(a["topk_logits"], dtype=np.float64)
        lb = np.asarray(b["topk_logits"], dtype=np.float64)
        ids_a = list(a["topk_ids"])
        ids_b = list(b["topk_ids"])
        top1.append(ids_a[0] == ids_b[0])
        # Rank the 16-bit argmax takes under 4-bit, within the shared top-k.
        ranks.append(ids_b.index(ids_a[0]) + 1 if ids_a[0] in ids_b else None)
        # Fixed 2026-12-05: this required identical ORDERED top-k lists, which
        # held at 0 of 640 positions; the KL is now taken on the shared tokens.
        kl, k = shared_support_kl(ids_a, la, ids_b, lb)
        shared.append(k)
        if kl is not None:
            kls.append(kl)
    placed = [r for r in ranks if r is not None]
    return {
        "n_positions": len(ref),
        "top1_agreement": float(np.mean(top1)) if top1 else None,
        "ref_argmax_found_in_test_topk": len(placed),
        "median_rank_of_ref_argmax": float(np.median(placed)) if placed else None,
        "max_rank_of_ref_argmax": int(np.max(placed)) if placed else None,
        "median_symmetric_kl_aligned_support": float(np.median(kls)) if kls else None,
        "n_positions_with_aligned_support": len(kls),
        "kl_support": "tokens in both top-k lists, aligned by id, renormalised",
        "median_shared_topk_tokens": float(np.median(shared)) if shared else None,
    }


def pearson_r(a: np.ndarray, b: np.ndarray) -> float | None:
    a = np.asarray(a, dtype=np.float64)
    b = np.asarray(b, dtype=np.float64)
    if a.size != b.size or a.size < 3:
        return None
    if np.std(a) == 0 or np.std(b) == 0:
        return None
    return float(np.corrcoef(a, b)[0, 1])


def verdict(tf: dict, r_values: Sequence[float | None]) -> dict:
    """Apply the committed r gate, and report the proposed ones separately."""
    usable = [r for r in r_values if r is not None]
    r_median = float(np.median(usable)) if usable else None
    committed_pass = (r_median is not None and r_median >= PEARSON_R_GATE)
    return {
        "committed_gate": {
            "metric": "median Pearson r of residual vectors, 4-bit vs 16-bit",
            "threshold": PEARSON_R_GATE,
            "value": r_median,
            "n_prompts_scored": len(usable),
            "pass": committed_pass,
            "source": "protocol/GATES-T4-CELLGEMMA-PHASE2.md section 6",
        },
        "proposed_gates_not_adopted": {
            "top1_agreement": {"threshold": PROPOSED_TOP1_AGREEMENT,
                               "value": tf.get("top1_agreement")},
            "median_rank_of_ref_argmax": {"threshold": PROPOSED_MEDIAN_RANK,
                                          "value": tf.get("median_rank_of_ref_argmax")},
            "note": "No committed gate names these. Proposals only.",
        },
        "label_if_committed_gate_fails": "4-bit NF4, UNVERIFIED",
    }


# ---------------------------------------------------------------- prompt side

def reference_prompts(model_dir: str, n: int = N_REFERENCE_PROMPTS) -> list[dict]:
    """The ten reference perturbations, chosen by rule and not by hand.

    Five nulls (olfactory receptors with zero expression in the bundled k562
    control and a knowledge-graph sentence, taken in gene-list order so the
    choice is reproducible) and five panel rows that the gate file admits.
    """
    import runpy
    runner = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                         "t4_cellgemma_runner.py"),
                            run_name="_fidelity_import")
    controls = json.load(open(os.path.join(model_dir, "controls_sample.json")))
    kg = json.load(open(os.path.join(model_dir, "kg_sentences.json")))
    genes = [g.upper() for g in controls["k562"]["genes"]]
    expr = np.array(controls["k562"]["cells"][0]["expression"], dtype=np.float32)

    zero_ors = [g for i, g in enumerate(genes)
                if g.startswith("OR") and any(c.isdigit() for c in g)
                and expr[i] == 0.0 and g in kg]
    named = ["MYC", "JAK1", "EZH2", "DNMT3B", "TET2"]
    rows = [{"id": f"REF-NULL-{i + 1:02d}", "decoder": "k562", "gene": g,
             "kind": "null"} for i, g in enumerate(zero_ors[:5])]
    rows += [{"id": f"REF-PERT-{i + 1:02d}", "decoder": "k562", "gene": g,
              "kind": "perturbation"}
             for i, g in enumerate(named) if g in kg]
    for r in rows:
        r["perturbation_text"] = f"Gene knockdown: {kg[r['gene']].strip()}"
    return rows[:n], runner


def build_inputs(runner, model_dir: str, decoder: str, perturbation_text: str,
                 cell_idx: int = 0):
    controls = json.load(open(os.path.join(model_dir, "controls_sample.json")))
    _, mean_deltas = None, json.load(open(os.path.join(
        model_dir, "decoders", decoder, "mean_delta_global.json")))
    genes, ctrl, base = runner["load_control_cell"](controls, decoder, cell_idx,
                                                    mean_deltas)
    return genes, ctrl, base, runner["build_prompt"](perturbation_text, genes,
                                                     ctrl, base)


# ----------------------------------------------------------------- self-test

def selftest() -> int:
    checks: list[tuple[str, bool, str]] = []

    def ck(name, cond, detail=""):
        checks.append((name, bool(cond), detail))

    # Identical distributions must look identical.
    la = np.array([5.0, 3.0, 1.0, 0.5])
    ck("symmetric KL of a distribution with itself is 0",
       abs(symmetric_kl(la, la)) < 1e-12, f"{symmetric_kl(la, la):.3e}")
    ck("symmetric KL is positive for different distributions",
       symmetric_kl(la, np.array([0.5, 1.0, 3.0, 5.0])) > 0)
    ck("symmetric KL is symmetric",
       abs(symmetric_kl(la, la[::-1]) - symmetric_kl(la[::-1], la)) < 1e-12)

    ck("rank_of finds the argmax as rank 1", rank_of(la, 0) == 1)
    ck("rank_of ranks the last element last", rank_of(la, 3) == 4)

    ref = [{"position": i, "topk_ids": [1, 2, 3], "topk_logits": [5.0, 2.0, 1.0]}
           for i in range(10)]
    same = teacher_forced_summary(ref, [dict(r) for r in ref])
    ck("identical sides give top-1 agreement 1.0", same["top1_agreement"] == 1.0)
    ck("identical sides give median rank 1", same["median_rank_of_ref_argmax"] == 1)
    ck("identical sides give median KL 0",
       abs(same["median_symmetric_kl_aligned_support"]) < 1e-12)
    ka, _ = shared_support_kl([5, 7, 9], [3.0, 2.0, 1.0], [7, 5, 9], [2.0, 3.0, 1.0])
    ck("KL aligns tokens by id, not by list position (reordered lists: 0)",
       ka is not None and abs(ka) < 1e-12, f"{ka}")
    kb, nb = shared_support_kl([5, 7, 9], [3.0, 2.0, 1.0], [7, 5, 11], [2.0, 1.0, 0.0])
    ck("KL uses only the shared tokens and reports how many", nb == 2 and kb > 0, f"{kb} on {nb}")
    ck("KL is not computed on fewer than 2 shared tokens",
       shared_support_kl([1, 2], [1.0, 0.0], [3, 4], [1.0, 0.0]) == (None, 0))

    flipped = [{"position": i, "topk_ids": [2, 1, 3], "topk_logits": [5.0, 2.0, 1.0]}
               for i in range(10)]
    diff = teacher_forced_summary(ref, flipped)
    ck("a flipped argmax gives top-1 agreement 0.0", diff["top1_agreement"] == 0.0)
    ck("a flipped argmax puts the reference argmax at rank 2",
       diff["median_rank_of_ref_argmax"] == 2)

    missing = [{"position": i, "topk_ids": [7, 8, 9], "topk_logits": [5.0, 2.0, 1.0]}
               for i in range(10)]
    gone = teacher_forced_summary(ref, missing)
    ck("a reference argmax outside the test top-k is reported, not scored as 1",
       gone["ref_argmax_found_in_test_topk"] == 0
       and gone["median_rank_of_ref_argmax"] is None)

    try:
        teacher_forced_summary(ref, ref[:5])
        ck("misaligned position counts are refused", False, "no exception")
    except ValueError:
        ck("misaligned position counts are refused", True)

    ck("pearson r of a vector with itself is 1",
       abs(pearson_r(np.arange(10.0), np.arange(10.0)) - 1.0) < 1e-12)
    ck("pearson r of a vector with its negative is -1",
       abs(pearson_r(np.arange(10.0), -np.arange(10.0)) + 1.0) < 1e-12)
    ck("pearson r of a constant vector is None (undefined, not 0)",
       pearson_r(np.ones(10), np.arange(10.0)) is None)

    v_pass = verdict(same, [0.99, 0.97, 0.96])
    ck("the committed gate passes at r = 0.97", v_pass["committed_gate"]["pass"],
       str(v_pass["committed_gate"]["value"]))
    v_fail = verdict(same, [0.80, 0.90, 0.94])
    ck("the committed gate fails at r = 0.90",
       not v_fail["committed_gate"]["pass"], str(v_fail["committed_gate"]["value"]))
    ck("a failing gate still labels outputs UNVERIFIED",
       v_fail["label_if_committed_gate_fails"] == "4-bit NF4, UNVERIFIED")
    ck("no r values gives no pass, not a default pass",
       verdict(same, [None, None])["committed_gate"]["pass"] is False)
    ck("proposed thresholds are reported as not adopted",
       "not adopted" in json.dumps(v_pass["proposed_gates_not_adopted"]).lower()
       or "Proposals only" in json.dumps(v_pass["proposed_gates_not_adopted"]))

    # --- end-to-end over the new code paths, with a stand-in model ----------
    # greedy_decode, teacher_forced_positions, the continuation_ids round-trip
    # and compare's guards were all added after the last real model call. Their
    # first execution would otherwise be AFTER a long wait for a free GPU, so a
    # typo would cost the whole window. Nothing here touches a GPU.
    import tempfile

    import torch as _t

    V = 40

    class StandInModel:
        """Enough of the interface for the two new helpers, and no more."""

        device = _t.device("cpu")

        def generate(self, input_ids=None, max_new_tokens=8, **kw):
            for required in ("pad_token_id", "eos_token_id", "logits_to_keep"):
                if required not in kw:
                    raise AssertionError(f"generate called without {required}")
                if kw["pad_token_id"] is None:
                    raise AssertionError("pad_token_id is None")
            new = _t.arange(5, 5 + max_new_tokens).unsqueeze(0)
            return _t.cat([input_ids, new], dim=1)

        def __call__(self, input_ids=None, logits_to_keep=0, use_cache=True):
            # Strictly increasing, so each position's top-k is DISTINCT. A
            # first version used `% 11` over 40 classes, which saturated: the
            # top four were 10,10,10,10 at every position, and the test below
            # could not have told a correct offset from a wrong one.
            n = input_ids.shape[1]
            logits = _t.arange(n * V, dtype=_t.float32).reshape(1, n, V)
            if logits_to_keep:
                logits = logits[:, -logits_to_keep:]
            return type("O", (), {"logits": logits})()

    sm = StandInModel()
    ids = _t.tensor([[1, 2, 3, 4]])
    cont = greedy_decode(sm, ids, 6, {0, 2}, pad_token_id=0)
    checks.append(("greedy_decode returns only the continuation",
                   tuple(cont.shape) == (1, 6), f"{tuple(cont.shape)}"))
    checks.append(("greedy_decode passes a real pad id, not model.config",
                   True, "asserted inside the stand-in"))

    pos = teacher_forced_positions(sm, ids, cont[:, :3], topk=4)
    checks.append(("teacher_forced_positions returns one entry per token",
                   len(pos) == 3, f"{len(pos)} entries"))
    checks.append(("each entry carries exactly topk ids and logits",
                   all(len(p["topk_ids"]) == 4 and len(p["topk_logits"]) == 4
                       for p in pos), ""))
    checks.append(("top-k logits come back in descending order",
                   all(p["topk_logits"] == sorted(p["topk_logits"], reverse=True)
                       for p in pos), ""))
    checks.append(("position 0 reads off the LAST PROMPT token, not the first "
                   "continuation token",
                   pos[0]["topk_logits"] != pos[1]["topk_logits"],
                   "offset is ids.shape[1]-1"))

    # Against the full-logits answer: token j is predicted at ids_len - 1 + j.
    full = sm(input_ids=_t.cat([ids, cont[:, :3]], dim=1)).logits[0]
    want = [float(full[ids.shape[1] - 1 + j].max()) for j in range(3)]
    checks.append(("sliced logits give the same positions as full logits",
                   [p["topk_logits"][0] for p in pos] == want, f"{want}"))

    def _side(quant, forced_on, rsha="r1", fsha="f1"):
        return {"header": {"quantisation": quant, "runner_sha256": rsha,
                           "fidelity_script_sha256": fsha},
                "rows": [{"id": "A", "kind": "k", "gene": "G", "decoder": "d",
                          "continuation_tokens": 3, "continuation_ids": [5, 6, 7],
                          "teacher_forced_on": forced_on,
                          "teacher_forced_positions": 3, "n_named": 2,
                          "residual_named_values": [1.0, -1.0],
                          "residual_named_indices": [0, 1],
                          "text_sha256": "x", "text_head": "h",
                          "seconds_generate": 1.0, "seconds_teacher_forced": 1.0,
                          "positions": pos}]}

    def _raises(ref_obj, test_obj) -> str:
        with tempfile.TemporaryDirectory() as td:
            ra, ta = f"{td}/r.json", f"{td}/t.json"
            json.dump(ref_obj, open(ra, "w"))
            json.dump(test_obj, open(ta, "w"))
            try:
                compare(ra, ta, None)
                return ""
            except SystemExit as ex:
                return str(ex)

    msg = _raises(_side("16-bit bfloat16, GPU reference", "reference"),
                  _side("4-bit NF4", "own"))
    checks.append(("compare REFUSES a test row forced on its own continuation",
                   "not teacher-forced on the reference" in msg, msg[:46]))
    msg = _raises(_side("16-bit bfloat16, GPU reference", "reference"),
                  _side("4-bit NF4", "reference", rsha="DIFFERENT"))
    checks.append(("compare REFUSES two sides run on different code",
                   "runner_sha256 differs" in msg, msg[:46]))
    msg = _raises(_side("16-bit bfloat16, GPU reference", "reference", rsha=None),
                  _side("4-bit NF4", "reference", rsha=None))
    checks.append(("compare REFUSES two sides that both lack runner_sha256",
                   "runner_sha256 is missing" in msg, msg[:46]))
    msg = _raises(_side("4-bit NF4", "reference"),
                  _side("4-bit NF4", "reference"))
    checks.append(("compare REFUSES the sides in the wrong order",
                   "not the 16-bit side" in msg, msg[:46]))
    msg = _raises(_side("16-bit bfloat16, GPU reference", "reference"),
                  _side("4-bit NF4", "reference"))
    checks.append(("compare ACCEPTS a well-formed matched pair",
                   msg == "", msg[:46] or "no error"))

    width = max(len(n) for n, _, _ in checks)
    for name, ok, detail in checks:
        print(f"{'PASS' if ok else 'FAIL'}  {name.ljust(width)}  {detail}")
    npass = sum(1 for _, ok, _ in checks if ok)
    print(f"\nFIDELITY SELF-TEST (no model call): {npass}/{len(checks)} pass")
    print(f"sha256: {runner_sha256()}")
    return 0 if npass == len(checks) else 1


# ----------------------------------------------------------------------- main

def greedy_decode(model, ids, max_new_tokens: int, eos_ids,
                  pad_token_id: int) -> "object":
    """Greedy continuation. Greedy, not sampled, so the two sides of the
    comparison differ only by quantisation and not by a random draw.

    `pad_token_id` comes from the TOKENIZER, not from `model.config`. On this
    composite Gemma 4 config `config.pad_token_id` is not reliably present, and
    reading it there would fail at the first real call -- after a long wait for
    a free GPU.
    """
    import torch
    with torch.no_grad():
        out = model.generate(input_ids=ids, max_new_tokens=max_new_tokens,
                             do_sample=False, pad_token_id=pad_token_id,
                             eos_token_id=sorted(eos_ids), logits_to_keep=1)
    return out[:, ids.shape[1]:]


def teacher_forced_positions(model, ids, forced, topk: int) -> list[dict]:
    """Next-token top-k at each forced-continuation position.

    One forward pass over prompt + forced continuation. Position j holds the
    distribution the model would use to predict forced token j, so position 0
    reads off the last prompt token.

    Only the last `k + 1` positions' logits are requested. Materialising all of
    them over a 282,240-token vocabulary ran the T4 out of memory on the first
    real 16-bit run (4,484 prompt tokens).
    """
    import torch
    k = forced.shape[1]
    with torch.no_grad():
        o = model(input_ids=torch.cat([ids, forced], dim=1),
                  logits_to_keep=k + 1, use_cache=False)
    if o.logits.shape[1] != k + 1:
        raise RuntimeError(f"asked for {k + 1} logit positions, got "
                           f"{o.logits.shape[1]}; the offset would be wrong")
    logits = o.logits[0].float().cpu().numpy()
    start = 0  # first kept position is the last prompt token
    positions = []
    for j in range(forced.shape[1]):
        lg = logits[start + j]
        top_idx = np.argpartition(-lg, topk)[:topk]
        top_idx = top_idx[np.argsort(-lg[top_idx], kind="stable")]
        positions.append({"position": j,
                          "topk_ids": [int(i) for i in top_idx],
                          "topk_logits": [float(x) for x in lg[top_idx]]})
    return positions


def run_device(device: str, out_path: str, topk: int = 64,
               teacher_from: str | None = None) -> int:
    import torch

    rows, runner = reference_prompts(MODEL_DIR)
    print(f"{len(rows)} reference prompts", flush=True)

    load_info = {}
    if device == "cpu-bf16":
        from transformers import AutoModelForCausalLM, AutoTokenizer
        torch.set_num_threads(int(os.environ.get("NT", "8")))
        tok = AutoTokenizer.from_pretrained(MODEL_DIR)
        model = AutoModelForCausalLM.from_pretrained(
            MODEL_DIR, dtype=torch.bfloat16, device_map={"": "cpu"},
            low_cpu_mem_usage=True).eval()
        dev = torch.device("cpu")
        quant = "16-bit bfloat16, CPU reference"
    elif device == "gpu-bf16":
        # The 16-bit reference, on the GPU. Only 4,695,886,848 of the
        # 7,730,531,328 parameters need to be resident -- 8.75 GiB -- because
        # the 5.65 GiB Per-Layer Embedding table is gathered on the CPU with an
        # exactly-equivalent lookup. Needs the GPU to itself.
        wd = runner["VramWatchdog"]()
        wd.__enter__()
        # The owner authorised stopping the HiveMind inference services for
        # this work (owner instruction, 2026-12-04), so the AGENTS.md 4,300 MiB
        # floor is suspended here BY INSTRUCTION, with nothing left on the GPU
        # for it to protect. The suspension is named and logged into the output
        # header rather than hidden behind an override flag.
        tok, model, load_info = runner["load_model"](
            wd, quantise=False,
            cap_mib=int(os.environ.get("CAP_MIB", "13200")),
            floor_mib=int(os.environ.get("FLOOR_MIB", "1000")),
            floor_suspension_reason=(
                "owner instruction 2026-12-04: HiveMind inference services "
                "stopped for this work; GPU verified empty of other compute "
                "processes before loading"))
        dev = torch.device("cuda:0")
        quant = "16-bit bfloat16, GPU reference"
    else:
        wd = runner["VramWatchdog"]()
        wd.__enter__()
        tok, model, load_info = runner["load_model"](wd)
        dev = torch.device("cuda:0")
        quant = "4-bit NF4"

    out = {
        "header": {
            "data_kind": "MODEL PREDICTION",
            "model_id": MODEL_ID, "model_commit": PINNED_COMMIT,
            "quantisation": quant, "device": device,
            "date": time.strftime("%Y-%m-%d"),
            "runner_sha256": runner["runner_sha256"](),
            "fidelity_script_sha256": runner_sha256(),
            "teacher_forced_tokens": TEACHER_FORCED_CONTINUATION_TOKENS,
            "topk": topk,
            "greedy_tokens": GREEDY_TOKENS,
            "load": load_info,
        },
        "rows": [],
    }

    eot_id = tok.convert_tokens_to_ids("<turn|>")
    eos_ids = {int(tok.eos_token_id), int(eot_id)}
    ref_conts = {}
    if teacher_from:
        ref = json.load(open(teacher_from))
        ref_conts = {r["id"]: r["continuation_ids"] for r in ref["rows"]}
        print(f"teacher-forcing on continuations from {teacher_from}", flush=True)

    for row in rows:
        genes, ctrl, base, prompt = build_inputs(runner, MODEL_DIR,
                                                 row["decoder"],
                                                 row["perturbation_text"])
        enc = tok(f"<bos><|turn>user\n{prompt}<turn|>\n<|turn>model\n",
                  return_tensors="pt", add_special_tokens=False)
        ids = enc["input_ids"].to(dev)

        t0 = time.time()
        cont = greedy_decode(model, ids, GREEDY_TOKENS, eos_ids,
                             int(tok.pad_token_id))
        dt_gen = time.time() - t0

        # Teacher-forced. Both sides must read the SAME tokens, so the test side
        # is fed the reference side's continuation, not its own. Without that the
        # two sides diverge and the comparison measures drift, not quantisation.
        if teacher_from and row["id"] not in ref_conts:
            # Falling back to this row's own continuation here would silently
            # reintroduce the drift confound the --teacher-from flag exists to
            # remove, and the output would look like a valid comparison.
            raise SystemExit(
                f"row {row['id']} is absent from {teacher_from}; refusing to "
                f"fall back to its own continuation. Re-run the reference so "
                f"both sides cover the same rows."
            )
        forced = (torch.tensor([ref_conts[row["id"]]], dtype=torch.long, device=dev)
                  if row["id"] in ref_conts else cont)
        k = min(TEACHER_FORCED_CONTINUATION_TOKENS, forced.shape[1])
        t0 = time.time()
        positions = teacher_forced_positions(model, ids, forced[:, :k], topk)
        dt_tf = time.time() - t0

        text = tok.decode(cont[0], skip_special_tokens=True).strip()
        dec, mean_deltas = runner["load_decoder"](row["decoder"])
        _, resid, up, down = runner["reconstruct"](text, genes, ctrl, base, dec)
        out["rows"].append({
            "id": row["id"], "kind": row["kind"], "gene": row["gene"],
            "decoder": row["decoder"],
            "continuation_tokens": int(cont.shape[1]),
            "continuation_ids": [int(x) for x in cont[0].tolist()],
            "teacher_forced_on": ("reference" if row["id"] in ref_conts else "own"),
            "teacher_forced_positions": k,
            "n_named": len(up) + len(down),
            "residual_named_values": [float(x) for x in resid[resid != 0]],
            "residual_named_indices": [int(i) for i in np.nonzero(resid)[0]],
            "text_sha256": hashlib.sha256(text.encode()).hexdigest(),
            "text_head": text[:200],
            "seconds_generate": round(dt_gen, 1),
            "seconds_teacher_forced": round(dt_tf, 1),
            "positions": positions,
        })
        print(f"  {row['id']:14s} {row['gene']:8s} named={len(up) + len(down):5d} "
              f"gen={dt_gen:6.0f}s tf={dt_tf:6.0f}s", flush=True)

    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w") as fh:
        json.dump(out, fh, indent=1)
    print(f"wrote {out_path}")
    return 0


def compare(ref_path: str, test_path: str, out_path: str | None) -> int:
    """`ref_path` must be the 16-bit side."""
    ref = json.load(open(ref_path))
    test = json.load(open(test_path))
    if "16-bit" not in ref["header"]["quantisation"]:
        raise SystemExit(f"{ref_path} is not the 16-bit side; order matters")

    # Both sides must have run the SAME code. Comparing outputs from different
    # script versions would attribute a code change to quantisation.
    for key in ("runner_sha256", "fidelity_script_sha256"):
        if not ref["header"].get(key) or not test["header"].get(key):
            raise SystemExit(f"{key} is missing from a header; cannot show that "
                             f"both sides ran the same code")
        if ref["header"].get(key) != test["header"].get(key):
            raise SystemExit(
                f"{key} differs between the two sides "
                f"({ref['header'].get(key)} vs {test['header'].get(key)}); "
                f"re-run both on the same commit"
            )

    # Every test row must have been teacher-forced on the REFERENCE tokens. A
    # row forced on its own continuation is not comparable, and admitting one
    # would quietly restore the drift confound.
    bad = [r["id"] for r in test["rows"]
           if r.get("teacher_forced_on") != "reference"]
    if bad:
        raise SystemExit(
            f"test rows not teacher-forced on the reference: {bad}. "
            f"Re-run the 4-bit side with --teacher-from {ref_path}"
        )

    by_id = {r["id"]: r for r in test["rows"]}
    per_row, r_values, tf_all_ref, tf_all_test = [], [], [], []
    for a in ref["rows"]:
        b = by_id.get(a["id"])
        if b is None:
            per_row.append({"id": a["id"], "error": "missing on the test side"})
            continue
        n = min(a["teacher_forced_positions"], b["teacher_forced_positions"])
        tf = teacher_forced_summary(a["positions"][:n], b["positions"][:n])
        tf_all_ref += a["positions"][:n]
        tf_all_test += b["positions"][:n]

        # Residual vectors, aligned on the union of named gene indices.
        ia, va = a["residual_named_indices"], a["residual_named_values"]
        ib, vb = b["residual_named_indices"], b["residual_named_values"]
        union = sorted(set(ia) | set(ib))
        ma, mb = dict(zip(ia, va)), dict(zip(ib, vb))
        xa = np.array([ma.get(i, 0.0) for i in union])
        xb = np.array([mb.get(i, 0.0) for i in union])
        r = pearson_r(xa, xb)
        r_values.append(r)
        per_row.append({
            "id": a["id"], "kind": a["kind"], "gene": a["gene"],
            "pearson_r_residuals": r,
            "n_union_genes": len(union),
            "jaccard_named": (len(set(ia) & set(ib)) / len(union)) if union else None,
            "same_text": a["text_sha256"] == b["text_sha256"],
            "teacher_forced": tf,
        })

    overall_tf = teacher_forced_summary(tf_all_ref, tf_all_test)
    result = {
        "header": {
            "data_kind": "MODEL PREDICTION",
            "comparison": "4-bit NF4 against a 16-bit CPU reference",
            "reference": ref["header"], "test": test["header"],
            "fidelity_script_sha256": runner_sha256(),
            "date": time.strftime("%Y-%m-%d"),
        },
        "overall_teacher_forced": overall_tf,
        "verdict": verdict(overall_tf, r_values),
        "per_row": per_row,
    }
    print(json.dumps(result["verdict"], indent=1))
    print(json.dumps(overall_tf, indent=1))
    if out_path:
        with open(out_path, "w") as fh:
            json.dump(result, fh, indent=1)
        print(f"wrote {out_path}")
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--device",
                    choices=["gpu-nf4", "gpu-bf16", "cpu-bf16"])
    ap.add_argument("--out")
    ap.add_argument("--compare", nargs=2, metavar=("REF_16BIT", "TEST_4BIT"))
    ap.add_argument("--teacher-from", metavar="REF_JSON",
                    help="teacher-force on this run's continuations; required "
                         "for the 4-bit side so both sides read the same tokens")
    args = ap.parse_args(argv)

    if args.selftest:
        return selftest()
    if args.compare:
        return compare(args.compare[0], args.compare[1], args.out)
    if not args.device:
        ap.error("give --selftest, --device or --compare")
    if not MODEL_DIR or not os.path.isdir(MODEL_DIR):
        ap.error("set CELLGEMMA_DIR to the pinned snapshot directory")
    return run_device(args.device, args.out or
                      f"results/t4_fidelity_{args.device}_"
                      f"{time.strftime('%Y%m%d')}.json",
                      teacher_from=args.teacher_from)


if __name__ == "__main__":
    sys.exit(main())
