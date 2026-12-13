#!/usr/bin/env python3
"""Runner for the first CellGemma GPU pass on a shared Tesla T4 (step S3).

Written 2026-12-04 on the GPU host, against the model card and config of the
pinned commit 6212145e0131d3744171739ea5232afc6aaa7c76, downloaded locally.
Not written from memory: the prompt format, the ExpressionDecoder architecture
and the reconstruction are transcribed from that commit's README.md.

Gates come from protocol/GATES-T4-CELLGEMMA-PHASE2.md (committed alone, before
this file). This runner adds the *operational definitions* the gate file left
open -- how |z| is computed, and which genes make up the proliferation,
interferon and PRC2-target sets. Those definitions are fixed at this commit,
before any output exists, and are listed in OPERATIONAL_DEFINITIONS below so a
reviewer can see exactly what was chosen and when.

Every output is labelled `4-bit NF4, UNVERIFIED`: the quantisation fidelity
gate cannot be run on a T4 (see the gate file, section 6).

Usage:
    python3 sim/t4_cellgemma_runner.py --selftest          # mock, no GPU, no model
    python3 sim/t4_cellgemma_runner.py --stage controls    # S4
    python3 sim/t4_cellgemma_runner.py --stage known       # S5
"""

from __future__ import annotations

import argparse
import functools
import hashlib
import json
import os
import subprocess
import sys
import threading
import time
from dataclasses import dataclass, field, asdict
from typing import Callable, Sequence

import numpy as np

# Where the pinned snapshot lives. Set CELLGEMMA_DIR; there is deliberately no
# absolute default, because a host path is an identity string
# (program/WRITER-INSTRUCTIONS.md, blocking requirement 8).
MODEL_DIR = os.environ.get("CELLGEMMA_DIR", "")
MODEL_ID = "google/cellgemma-e4b"
PINNED_COMMIT = "6212145e0131d3744171739ea5232afc6aaa7c76"
QUANTISATION = "4-bit NF4, UNVERIFIED"

# AGENTS.md: at least 4,300 MiB free VRAM on the shared T4 at all times.
VRAM_FLOOR_MIB = 4300
T4_TOTAL_MIB = 15360
# Hard cap, enforced by PyTorch itself (set_per_process_memory_fraction) so a
# mistake makes *this* process OOM rather than starve another service. 9,000 MiB
# still leaves more than the 4,300 MiB floor free on a 15,360 MiB T4, which is
# why the floor holds even with llama-server stopped
# (see docs/T4-GPU-SERVICE-RESTORE.md).
GPU_CAP_MIB = 9000
CPU_CAP_GIB = 18
PLE_WEIGHT_KEY = "model.embed_tokens_per_layer.weight"

# Verbatim from the pinned commit's README.md. Do not reword: the model was
# trained on this exact preamble.
PREAMBLE = (
    "Examine how the single-cell sample, captured in 'Source:', responds "
    "transcriptionally to the perturbation under the stated experimental "
    "conditions. You are given the dataset-wide average prediction in 'Mean "
    "Global prediction:' and you need to predict the residual from that mean "
    "to the true final expression."
)

TOP_K_SOURCE = 1000
TEMPERATURE = 0.7
MAX_NEW_TOKENS = 8192
# Sampling at a non-zero temperature makes each row stochastic. Fixing and
# RECORDING the seed is what lets a row be re-run exactly; the S4 outputs
# recorded none, so they cannot be reproduced even on the same weights.
DECODE_SEED = 20261204

# --- Gate thresholds, from protocol/GATES-T4-CELLGEMMA-PHASE2.md -------------
Z_THRESHOLD = 2.0
RESIDUAL_LFC_THRESHOLD = 0.15
MIN_NAMED_GENES_FOR_Z = 10
KNOWN_ANSWER_PASS_NUMBER = 4  # of 5
PROLIF_DIRECTION_THRESHOLD = -0.15

OPERATIONAL_DEFINITIONS = {
    "fixed_at": "2026-12-04, at this runner's commit, before any output existed",
    "status": (
        "NOT in the S2 gate file. These are the runner's own operational "
        "definitions, needed to make the gate computable. A reviewer who "
        "disagrees with them must re-run, not re-score."
    ),
    "z": (
        "The model names a set of genes. residual_vec is zero for every gene it "
        "does not name, so a standard deviation over all ~18k genes would be "
        "dominated by structural zeros. z is therefore computed over the named "
        "genes only: z_g = residual_g / (1.4826 * MAD(residual over named "
        "genes)). Fewer than 10 named genes: the row is uninformative, not "
        "cleared. MAD of exactly 0: the row is uninformative, not cleared."
    ),
    "clears_rival": (
        "At least one named gene with |z| >= 2.0 AND |residual| >= 0.15. "
        "residual is the predicted expression minus the mean-shift baseline, "
        "which is the model's own baseline, not zero."
    ),
    "axis_delta": (
        "The mean residual over the genes of a named set that the model actually "
        "named. Genes it did not name contribute nothing (they are not scored as "
        "zeros), and the count of scored genes is reported alongside the value."
    ),
}

# Gene sets. Fixed at this commit. Intersected with the decoder's gene list at
# run time; the intersection size is recorded in every output.
PROLIFERATION_GENES = [
    "MKI67", "PCNA", "TOP2A", "TYMS", "RRM2", "CCNB1", "CCND1", "CDK1",
    "AURKB", "MCM2", "MCM7", "NPM1", "NCL", "MYC",
]
INTERFERON_GENES = [
    "STAT1", "STAT2", "IRF1", "IRF9", "ISG15", "MX1", "MX2", "OAS1", "OAS2",
    "IFIT1", "IFIT2", "IFIT3", "IFI6", "IFI35", "JAK1", "JAK2",
]
PRC2_TARGET_GENES = [
    "HOXA9", "HOXA10", "HOXA11", "HOXB4", "HOXB13", "HOXD10", "CDKN2A",
    "CDKN1A", "GATA4", "MYT1", "WT1", "PAX6",
]
LINEAGE_MARKERS_K562 = ["HBG1", "HBG2"]


# ---------------------------------------------------------------- VRAM guard

def gpu_compute_processes() -> list[str]:
    """Other processes holding the GPU, as `nvidia-smi` reports them."""
    out = subprocess.run(
        ["nvidia-smi", "--query-compute-apps=pid,used_memory",
         "--format=csv,noheader"],
        capture_output=True, text=True, check=True).stdout.strip()
    mine = str(os.getpid())
    return [ln for ln in out.splitlines()
            if ln.strip() and not ln.split(",")[0].strip() == mine]


def gpu_free_mib() -> int:
    out = subprocess.run(
        ["nvidia-smi", "--query-gpu=memory.free", "--format=csv,noheader,nounits"],
        capture_output=True, text=True, check=True,
    ).stdout.strip().splitlines()[0]
    return int(out)


class HeadroomBreach(RuntimeError):
    """Free VRAM fell below the AGENTS.md floor. The run stops; it does not retry."""


class VramWatchdog:
    """Polls free VRAM. On a breach it records it and sets a stop flag.

    The gate file replaces the plan's 'two out-of-memory events' rule with
    'any headroom breach stops the run'.
    """

    def __init__(self, floor_mib: int = VRAM_FLOOR_MIB, period_s: float = 1.0):
        self.floor_mib = floor_mib
        self.period_s = period_s
        self.breached = False
        self.min_free_mib: int | None = None
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None

    def _loop(self) -> None:
        while not self._stop.wait(self.period_s):
            try:
                free = gpu_free_mib()
            except Exception:
                continue
            if self.min_free_mib is None or free < self.min_free_mib:
                self.min_free_mib = free
            if free < self.floor_mib:
                self.breached = True
                self._stop.set()

    def __enter__(self) -> "VramWatchdog":
        self.min_free_mib = gpu_free_mib()
        self._thread = threading.Thread(target=self._loop, daemon=True)
        self._thread.start()
        return self

    def __exit__(self, *exc) -> None:
        self._stop.set()
        if self._thread is not None:
            self._thread.join(timeout=5)

    def check(self) -> None:
        if self.breached:
            raise HeadroomBreach(
                f"free VRAM fell below {self.floor_mib} MiB "
                f"(minimum seen {self.min_free_mib} MiB); run stopped"
            )


# --------------------------------------------------------------- prompt side

def top_genes(v: np.ndarray, genes: Sequence[str], k: int = TOP_K_SOURCE) -> str:
    """Top-k expressed genes, highest first. Transcribed from the model card.

    Sorted with `argsort(-v, kind="stable")`, NOT `argsort(v)[::-1]`. The
    S4 run recorded a defect this fixes: 23 genes tie at HBG1's exact
    expression value, and under an unstable sort which of them lands inside the
    top 1,000 varies between runs, so the gate file's lineage rank was not
    reproducible. Negating before a stable sort breaks ties by gene index, so
    the same input always yields the same prompt -- which also means the two
    sides of the quantisation comparison are fed byte-identical prompts.
    """
    ranked = [genes[i] for i in np.argsort(-v, kind="stable") if v[i] > 0]
    return " ".join(ranked[:k])


def build_prompt(perturbation_text: str, genes: Sequence[str],
                 ctrl_expr: np.ndarray, baseline: np.ndarray) -> str:
    return (
        f"{PREAMBLE}\n\n{perturbation_text}\n\n"
        f"Source: {top_genes(ctrl_expr, genes)}\n\n"
        f"Mean Global prediction: {top_genes(baseline, genes)}\n"
        "Target: "
    )


def parse_genes(text: str, gene_to_idx: dict) -> tuple[list[str], list[str]]:
    tokens = text.split()
    up = [t[1:].upper() for t in tokens if t.startswith("+")]
    down = [t[1:].upper() for t in tokens if t.startswith("-")]
    return ([g for g in up if g in gene_to_idx],
            [g for g in down if g in gene_to_idx])


# --------------------------------------------------------------- decoder side

def build_decoder(input_dim: int, hidden_dims: Sequence[int], max_exp_arg: float = 88.0):
    """ExpressionDecoder, transcribed from the pinned commit's README.md."""
    import torch
    from torch import nn

    class ExpressionDecoder(nn.Module):
        def __init__(self, input_dim, hidden_dims, max_exp_arg=88.0):
            super().__init__()
            self.input_dim = input_dim
            self.max_exp_arg = max_exp_arg
            self.bn0 = nn.BatchNorm1d(input_dim + 1)
            layers, d = [self.bn0], input_dim + 1
            for h in hidden_dims:
                layers += [nn.Linear(d, h), nn.ReLU()]
                d = h
            self.mlp = nn.Sequential(*layers, nn.Linear(d, 1))

        def forward(self, features, control_expression):
            eps, ctrl = 1e-6, control_expression.view(-1, 1)
            x = self.mlp(torch.cat([features, ctrl], dim=1))
            ctrl_safe = ctrl - torch.where(x >= 0, eps, -eps)
            exp_term = (x / ctrl_safe).clamp(max=self.max_exp_arg)
            neg_delta = ctrl_safe * (torch.exp(exp_term) - 1.0)
            return torch.where(x > 0, x, neg_delta) + eps

    return ExpressionDecoder(input_dim, hidden_dims, max_exp_arg)


def load_decoder(name: str):
    import safetensors.torch
    import torch

    base = os.path.join(MODEL_DIR, "decoders", name)
    cfg = json.load(open(os.path.join(base, "config.json")))
    dec = build_decoder(cfg["input_dim"], cfg["hidden_dims"])
    dec.load_state_dict(safetensors.torch.load_file(os.path.join(base, "model.safetensors")))
    mean_deltas = json.load(open(os.path.join(base, "mean_delta_global.json")))
    return dec.eval(), mean_deltas


def load_control_cell(controls_all: dict, dataset: str, cell_idx: int,
                      mean_deltas: dict):
    controls = controls_all[dataset]
    genes = [g.upper() for g in controls["genes"]]
    cell = controls["cells"][cell_idx]
    ctrl_expr = np.array(cell["expression"], dtype=np.float32)
    md = {k.upper(): float(v) for k, v in mean_deltas.items()}
    mean_vec = np.array([md[g] for g in genes], dtype=np.float32)
    baseline = np.maximum(0.0, ctrl_expr + mean_vec)
    return genes, ctrl_expr, baseline


def reconstruct(text: str, genes: Sequence[str], ctrl_expr: np.ndarray,
                baseline: np.ndarray, decoder):
    """Returns (predicted_expr, residual_vec, up, down). Model card logic."""
    import torch

    gene_to_idx = {g: i for i, g in enumerate(genes)}
    up, down = parse_genes(text, gene_to_idx)
    residual_vec = np.zeros_like(baseline)
    if up or down:
        task_oh = [0.0] * 7 + [1.0]  # mean_global residual task
        feats, ctrl_vals, idxs = [], [], []
        for is_up, g_list in ((1.0, up), (0.0, down)):
            for rank, g in enumerate(g_list):
                idx = gene_to_idx[g]
                feats.append([is_up, float(rank), float(len(up)), float(len(down))] + task_oh)
                ctrl_vals.append(baseline[idx])
                idxs.append(idx)
        with torch.no_grad():
            deltas = decoder(torch.tensor(feats), torch.tensor(ctrl_vals))
        residual_vec[idxs] = deltas.cpu().numpy().flatten()
    predicted_expr = baseline + residual_vec
    return predicted_expr, residual_vec, up, down


# ------------------------------------------------------------------- scoring

@dataclass
class RowResult:
    perturbation_id: str
    decoder: str
    perturbation_text_head: str
    n_named_up: int
    n_named_down: int
    n_named_in_vocab: int
    mad_residual: float
    max_abs_z: float
    max_abs_residual: float
    clears_rival: bool
    uninformative_reason: str | None
    axis_deltas: dict = field(default_factory=dict)
    raw_text_head: str = ""
    raw_text_sha256: str = ""
    decode: dict = field(default_factory=dict)
    seconds_generate: float = 0.0


def robust_sigma(x: np.ndarray) -> float:
    med = float(np.median(x))
    return float(1.4826 * np.median(np.abs(x - med)))


def score_row(perturbation_id: str, decoder_name: str, perturbation_text: str,
              genes: Sequence[str], residual_vec: np.ndarray,
              up: Sequence[str], down: Sequence[str], raw_text: str,
              gene_sets: dict[str, Sequence[str]] | None = None) -> RowResult:
    gene_to_idx = {g: i for i, g in enumerate(genes)}
    named = list(up) + list(down)
    named_idx = np.array([gene_to_idx[g] for g in named], dtype=int) if named else np.array([], int)
    vals = residual_vec[named_idx] if named_idx.size else np.array([], np.float32)

    reason: str | None = None
    sigma = 0.0
    max_abs_z = 0.0
    max_abs_res = float(np.max(np.abs(vals))) if vals.size else 0.0
    clears = False

    if vals.size < MIN_NAMED_GENES_FOR_Z:
        reason = f"only {vals.size} named genes in vocabulary (need {MIN_NAMED_GENES_FOR_Z})"
    else:
        sigma = robust_sigma(vals)
        if sigma == 0.0:
            reason = "MAD of residuals over named genes is exactly 0"
        else:
            z = vals / sigma
            max_abs_z = float(np.max(np.abs(z)))
            clears = bool(np.any((np.abs(z) >= Z_THRESHOLD) &
                                 (np.abs(vals) >= RESIDUAL_LFC_THRESHOLD)))

    axis = {}
    for set_name, gset in (gene_sets or {}).items():
        scored = [g for g in gset if g in named]
        idx = np.array([gene_to_idx[g] for g in scored], dtype=int) if scored else np.array([], int)
        axis[set_name] = {
            "n_in_set": len(gset),
            "n_named_and_scored": len(scored),
            "mean_residual": float(np.mean(residual_vec[idx])) if idx.size else None,
            "genes_scored": scored,
        }

    return RowResult(
        perturbation_id=perturbation_id,
        decoder=decoder_name,
        perturbation_text_head=perturbation_text[:120],
        n_named_up=len(up), n_named_down=len(down), n_named_in_vocab=len(named),
        mad_residual=sigma, max_abs_z=max_abs_z, max_abs_residual=max_abs_res,
        clears_rival=clears, uninformative_reason=reason, axis_deltas=axis,
        raw_text_head=raw_text[:200],
        raw_text_sha256=hashlib.sha256(raw_text.encode()).hexdigest(),
    )


def lineage_marker_check(genes: Sequence[str], ctrl_expr: np.ndarray,
                         markers: Sequence[str] = LINEAGE_MARKERS_K562) -> dict:
    """Gate file section 5: HBG1 and HBG2 must be in the top 1,000 sent."""
    ranked = [genes[i] for i in np.argsort(-ctrl_expr, kind="stable")
              if ctrl_expr[i] > 0]
    top = ranked[:TOP_K_SOURCE]
    ranks = {m: (top.index(m) + 1 if m in top else None) for m in markers}
    # How many genes share each marker's exact value. A rank backed by a large
    # tie group is reproducible only because the sort is stable, and a reader
    # is entitled to know that rather than reading the rank as a measurement.
    ties = {m: int(np.sum(ctrl_expr == ctrl_expr[list(genes).index(m)]))
            for m in markers if m in genes}
    return {"markers": ranks, "tie_group_size": ties,
            "sort": "argsort(-v, kind='stable'), ties broken by gene index",
            "pass": all(v is not None for v in ranks.values())}


# ----------------------------------------------------------------- model side

@functools.lru_cache(maxsize=1)
def cpu_gather_ple_class():
    """Build the CPU-gather Per-Layer Embedding class.

    A factory, so `import torch` stays lazy and this file remains importable
    without it. The class must subclass `nn.Module`: PyTorch refuses to accept
    anything else as a child module, which is how the first attempt failed.

    Why this class exists, measured rather than assumed: the model's
    `embed_tokens_per_layer` is a single `nn.Embedding(282240, 10752)` holding
    3,034,644,480 parameters = 5.65 GiB in 16-bit. bitsandbytes quantises
    `nn.Linear`, not embeddings, so it stays 16-bit, and the module is in
    `_no_split_modules`, so it cannot be divided. Two consequences were
    measured on this host:

      * `device_map="auto"` puts the *whole model* on the CPU, at both a
        5,000 MiB and a 4,000 MiB cap, because that one module never fits.
      * Assigning it to `"cpu"` in an explicit map is not enough either:
        accelerate's offload hook copies the module's whole weight to the
        execution device before each forward, which tried to allocate 5.65 GiB
        and raised CUDA OOM.

    The module's forward is `F.embedding(ids, weight) * embed_scale`, so the
    gather can be done on the CPU and only the gathered rows moved to the GPU:
    about 96 MiB for a 4,484-token prefill, about 21 KiB per decode step.
    `assert_equivalent` checks this against an independent computation on the
    same weight and requires *exact* equality, not closeness.
    """
    import torch
    import torch.nn.functional as F
    from torch import nn

    class CpuGatherPLE(nn.Module):
        def __init__(self, weight, scale: float, padding_idx, device):
            super().__init__()
            # A plain tensor attribute, deliberately neither a parameter nor a
            # registered buffer, so nothing moves it off the CPU.
            self.w = weight
            self.scale = scale
            self.padding_idx = padding_idx
            self.out_device = device
            self.num_embeddings, self.embedding_dim = weight.shape

        def forward(self, input_ids):
            out = F.embedding(input_ids.to("cpu"), self.w, self.padding_idx)
            return (out * self.scale).to(self.out_device, non_blocking=True)

        def assert_equivalent(self) -> dict:
            # Probe ids must stay inside the table, whatever its size: the
            # first rows, the last row, and a couple of interior ones.
            n = self.num_embeddings
            cand = [0, 1, 2, n // 3, n // 2, n - 2, n - 1]
            ids = torch.tensor([sorted({i for i in cand if 0 <= i < n})],
                               dtype=torch.long)
            got = self(ids.to(self.out_device)).float().cpu()
            ref = (F.embedding(ids, self.w, self.padding_idx) * self.scale).float()
            if not bool(torch.equal(got, ref)):
                raise RuntimeError(
                    "CPU-gather Per-Layer Embedding is not exactly equivalent to "
                    "the reference lookup (max abs diff "
                    f"{float((got - ref).abs().max()):.3e}); refusing to run"
                )
            return {"exact": True, "max_abs_diff": 0.0,
                    "probe_shape": list(got.shape)}

    return CpuGatherPLE


def load_model(watchdog: VramWatchdog, quantise: bool = True,
               cap_mib: int | None = None, floor_mib: int | None = None,
               floor_suspension_reason: str | None = None):
    """Explicit device map, CPU-gather PLE table, 4-bit NF4 or 16-bit.

    `quantise=False` gives the **16-bit reference** the quantisation fidelity
    gate needs. The v1 gate file said that reference "cannot be run on the T4",
    reasoning from the 14.40 GiB total against ~15 GiB of VRAM. That reasoning
    was incomplete: 5.65 GiB of the total is the Per-Layer Embedding table,
    which this runner already keeps on the CPU with an exactly-equivalent
    gather. The weights that must actually be resident are
    7,730,531,328 - 3,034,644,480 = 4,695,886,848 parameters, which is
    **8.75 GiB in 16-bit** and does fit. So the gate is runnable here, and
    comparing 16-bit to NF4 through this same code path is cleaner than
    comparing a GPU run to a CPU one, because only the quantisation differs.
    """
    import safetensors.torch
    import torch
    from accelerate.hooks import remove_hook_from_module
    from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig

    cap = cap_mib if cap_mib is not None else GPU_CAP_MIB
    floor = VRAM_FLOOR_MIB if floor_mib is None else floor_mib
    if floor < VRAM_FLOOR_MIB:
        # Lowering the AGENTS.md floor is an owner decision, never this code's.
        # It is allowed only with a stated reason AND only when the GPU holds no
        # other compute process, so there is nothing left for the floor to
        # protect. Both conditions are checked here, not assumed by the caller.
        if not floor_suspension_reason:
            raise HeadroomBreach(
                f"a floor of {floor} MiB is below the AGENTS.md {VRAM_FLOOR_MIB} "
                f"MiB floor and no suspension reason was given; refusing"
            )
        others = gpu_compute_processes()
        if others:
            raise HeadroomBreach(
                f"refusing to suspend the {VRAM_FLOOR_MIB} MiB floor while other "
                f"compute processes hold the GPU: {others}"
            )
    free = gpu_free_mib()
    if free - cap < floor:
        raise HeadroomBreach(
            f"only {free} MiB free; a {cap} MiB cap would leave "
            f"{free - cap} MiB, below the {floor} MiB floor"
        )
    watchdog.floor_mib = floor
    # Hard cap: PyTorch refuses allocations past this, so an error here starves
    # this process and nothing else.
    torch.cuda.set_per_process_memory_fraction(cap / T4_TOTAL_MIB, 0)

    cfg = json.load(open(os.path.join(MODEL_DIR, "config.json")))
    device_map = {
        "model.embed_tokens_per_layer": "cpu",
        "model.per_layer_model_projection": 0,
        "model.per_layer_projection_norm": 0,
        "model.embed_tokens": 0,
        "model.norm": 0,
        "model.rotary_emb": 0,
        "lm_head": 0,
    }
    for i in range(cfg["num_hidden_layers"]):
        device_map[f"model.layers.{i}"] = 0

    kwargs = {}
    if quantise:
        kwargs["quantization_config"] = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_quant_type="nf4",
            bnb_4bit_compute_dtype=torch.bfloat16,
            bnb_4bit_use_double_quant=True,
            llm_int8_enable_fp32_cpu_offload=True,
        )
    tok = AutoTokenizer.from_pretrained(MODEL_DIR)
    model = AutoModelForCausalLM.from_pretrained(
        MODEL_DIR,
        device_map=device_map,
        dtype=torch.bfloat16,
        **kwargs,
    ).eval()
    watchdog.check()

    # Replace the offloaded PLE table with a CPU gather of the real weight.
    orig = model.model.embed_tokens_per_layer
    scale = getattr(orig, "embed_scale", None)
    derived = float(cfg["hidden_size_per_layer_input"]) ** 0.5
    if scale is None or getattr(scale, "is_meta", False) or scale.numel() == 0:
        scale_val = derived
    else:
        scale_val = float(scale.reshape(-1)[0].item())
    if abs(scale_val - derived) > 1e-6:
        raise RuntimeError(
            f"embed_scale {scale_val} does not match sqrt(hidden_size_per_layer_"
            f"input) {derived}; the architecture is not what this runner assumes"
        )
    shard = json.load(open(os.path.join(MODEL_DIR, "model.safetensors.index.json"))
                      )["weight_map"][PLE_WEIGHT_KEY]
    with safetensors.torch.safe_open(os.path.join(MODEL_DIR, shard),
                                     framework="pt", device="cpu") as fh:
        ple_w = fh.get_tensor(PLE_WEIGHT_KEY)
    remove_hook_from_module(orig, recurse=True)
    ple = cpu_gather_ple_class()(ple_w, scale_val, orig.padding_idx,
                                 torch.device("cuda:0"))
    equiv = ple.assert_equivalent()
    model.model.embed_tokens_per_layer = ple
    watchdog.check()
    import torch as _torch
    return tok, model, {
        "ple_equivalence": equiv,
        "embed_scale": scale_val,
        "gpu_cap_mib": cap,
        "quantisation": "4-bit NF4" if quantise else "16-bit bfloat16",
        "gpu_weights_mib": round(_torch.cuda.memory_allocated() / 2**20),
        "vram_floor_mib_enforced": floor,
        "agents_md_floor_mib": VRAM_FLOOR_MIB,
        "floor_suspension_reason": floor_suspension_reason,
    }


def row_seed(row_id: str, repeat: int = 0, base: int = DECODE_SEED) -> int:
    """A seed fixed by row identity, NOT by call order.

    Section 1's abandonment criterion compares `rho_null` against
    `rho_repeat`, the correlation between **repeats of the same null**. A
    single seed re-applied before every call would make those repeats
    byte-identical, forcing `rho_repeat = 1.0` and turning a measured baseline
    into the constant 0.9 -- which would destroy the one criterion written to
    be able to end this line of work. Deriving the seed from (base, row id,
    repeat index) keeps repeats genuinely different while leaving every row
    re-runnable from its recorded seed, whatever order the rows ran in.
    """
    h = hashlib.sha256(f"{base}:{row_id}:{repeat}".encode()).digest()
    return int.from_bytes(h[:4], "big")


def make_generator(tok, model, seed: int = DECODE_SEED,
                   log: list | None = None) -> Callable[..., str]:
    """Sampling generator, seeded, with its token counts recorded.

    `do_sample=True` at a non-zero temperature makes every row stochastic. The
    S4 outputs did not record a seed, so they cannot be reproduced exactly even
    on the same weights -- a defect this closes. The seed is re-applied before
    EACH call, so a row's output depends on its own prompt and the seed alone,
    not on how many rows preceded it in the process.

    `log` receives one entry per call with the prompt and generated token
    counts. A truncated generation and a complete one are different events, and
    a reader cannot tell them apart from the decoded text.
    """
    import torch

    def generate(prompt: str, call_seed: int | None = None) -> str:
        inputs = tok(
            f"<bos><|turn>user\n{prompt}<turn|>\n<|turn>model\n",
            return_tensors="pt", add_special_tokens=False,
        ).to(model.device)
        eot_id = tok.convert_tokens_to_ids("<turn|>")
        used_seed = seed if call_seed is None else call_seed
        torch.manual_seed(used_seed)
        with torch.no_grad():
            out = model.generate(
                **inputs, max_new_tokens=MAX_NEW_TOKENS, do_sample=True,
                temperature=TEMPERATURE, pad_token_id=tok.pad_token_id,
                eos_token_id=[tok.eos_token_id, eot_id],
                # Only the last position's logits are needed. Without this the
                # prefill materialises 4,484 x 282,240 logits and OOMs.
                logits_to_keep=1,
            )
        n_prompt = int(inputs["input_ids"].shape[1])
        n_gen = int(out.shape[1]) - n_prompt
        if log is not None:
            log.append({
                "prompt_tokens": n_prompt, "generated_tokens": n_gen,
                "max_new_tokens": MAX_NEW_TOKENS,
                "hit_max_new_tokens": n_gen >= MAX_NEW_TOKENS,
                "decode_seed": used_seed, "temperature": TEMPERATURE,
                "do_sample": True,
            })
        return tok.decode(out[0, n_prompt:], skip_special_tokens=True).strip()

    return generate


# --------------------------------------------------------------------- stages

def kg_sentence(kg: dict, gene: str) -> str:
    if gene not in kg:
        raise KeyError(f"{gene} has no knowledge-graph sentence; the model card "
                       f"requires one for gene perturbations")
    return kg[gene].strip()


def load_kwargs(precision: str) -> dict:
    """Arguments of load_model for a precision. "nf4" is the approved default.

    "bf16" needs the AGENTS.md floor suspended, so it goes through the named
    suspension path: load_model still refuses if any other process holds the GPU.
    """
    if precision == "nf4":
        return {}
    if precision == "bf16":
        return {"quantise": False, "cap_mib": 13200, "floor_mib": 1000,
                "floor_suspension_reason": (
                    "owner instruction 2026-12-04: HiveMind stopped and CellGemma "
                    "given T4 priority; GPU verified empty before loading")}
    raise ValueError(f"unknown precision {precision!r}")


def quantisation_label(precision: str) -> str:
    return QUANTISATION if precision == "nf4" else "16-bit bfloat16, unquantised"


def header(stage: str, precision: str = "nf4") -> dict:
    return {
        "data_kind": "MODEL PREDICTION",
        "note": "A prediction is never called an observation.",
        "model_id": MODEL_ID,
        "model_commit": PINNED_COMMIT,
        "quantisation": quantisation_label(precision),
        "date": time.strftime("%Y-%m-%d"),
        "stage": stage,
        "gate_file": "protocol/GATES-T4-CELLGEMMA-PHASE2.md",
        "runner_sha256": runner_sha256(),
        "grade": "E0 (writer-reported) until reproduced from the S7 manifest",
        "operational_definitions": OPERATIONAL_DEFINITIONS,
    }


def write_output(path: str, out: dict) -> None:
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path + ".tmp", "w") as fh:
        json.dump(out, fh, indent=1)
    os.replace(path + ".tmp", path)


def _main_end_to_end() -> tuple[bool, str]:
    """Run main() itself with stand-ins for the GPU, model and decoder.

    The first full-length real row crashed AFTER generation, on a line of
    main() that no test executed. This executes all of it.
    """
    import contextlib
    import io
    import tempfile

    g = globals()
    saved = {k: g[k] for k in ("MODEL_DIR", "load_model", "make_generator",
                               "load_decoder", "VramWatchdog")}
    genes = _mock_genes()

    class Watchdog:
        min_free_mib = 9999

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            return None

        def check(self):
            return None

    def fake_generator(tok, model, log=None, **kw):
        def gen(prompt, call_seed=None):
            log.append({"decode_seed": call_seed, "generated_tokens": 4})
            return f"+{genes[0]} -{genes[1]}"
        return gen

    try:
        with tempfile.TemporaryDirectory() as td:
            json.dump({"k562": {"genes": genes, "cells": [
                {"expression": [float(len(genes) - i) for i in range(len(genes))]}]}},
                open(os.path.join(td, "controls_sample.json"), "w"))
            json.dump({"OR4F5": "a sentence."},
                      open(os.path.join(td, "kg_sentences.json"), "w"))
            g.update(MODEL_DIR=td, VramWatchdog=Watchdog,
                     load_model=lambda wd, **kw: (None, object(), {}),
                     make_generator=fake_generator,
                     load_decoder=lambda name: (build_decoder(12, [32, 32, 32]).eval(),
                                                {x: 0.0 for x in genes}))
            path = os.path.join(td, "o.json")
            with contextlib.redirect_stdout(io.StringIO()):
                rc = main(["--stage", "probe", "--precision", "bf16", "--out", path])
            row = json.load(open(path))["rows"][0]
        ok = rc == 0 and row["decode"]["decode_seed"] == row_seed(row["perturbation_id"])
        return ok, f"rc={rc} named={row['n_named_in_vocab']}"
    except Exception as ex:
        return False, f"{type(ex).__name__}: {ex}"[:120]
    finally:
        g.update(saved)


def runner_sha256() -> str:
    with open(os.path.abspath(__file__), "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


# ------------------------------------------------------------------ self-test

def _mock_genes(n: int = 60) -> list[str]:
    base = (PROLIFERATION_GENES + INTERFERON_GENES + PRC2_TARGET_GENES
            + LINEAGE_MARKERS_K562)
    extra = [f"FILLER{i}" for i in range(n)]
    return list(dict.fromkeys(base + extra))


def selftest() -> int:
    """Mock data only. No GPU, no model, no network."""
    checks: list[tuple[str, bool, str]] = []

    def ck(name: str, cond: bool, detail: str = "") -> None:
        checks.append((name, bool(cond), detail))

    genes = _mock_genes()
    gene_to_idx = {g: i for i, g in enumerate(genes)}
    rng = np.random.default_rng(20261204)
    ctrl = rng.random(len(genes)).astype(np.float32) * 2.0
    # Put the lineage markers high so the marker check can pass.
    for m in LINEAGE_MARKERS_K562:
        ctrl[gene_to_idx[m]] = 9.0
    baseline = np.maximum(0.0, ctrl + rng.normal(0, 0.1, len(genes)).astype(np.float32))

    # 1. Prompt structure, in the model card's exact order.
    p = build_prompt("Drug name: Panobinostat", genes, ctrl, baseline)
    ck("prompt starts with the verbatim preamble", p.startswith(PREAMBLE))
    ck("prompt sections in card order",
       p.index("Source:") < p.index("Mean Global prediction:") < p.index("Target: "))
    ck("prompt ends with 'Target: '", p.endswith("Target: "))
    ck("no system prompt or think token",
       "<|think|>" not in p and "system" not in p.lower())

    # 2. Parsing: unknown genes dropped, signs split, order kept.
    up, down = parse_genes("+MKI67 +NOTAGENE -TOP2A +pcna -ZZZZ", gene_to_idx)
    ck("parse keeps known up genes in order", up == ["MKI67", "PCNA"], str(up))
    ck("parse keeps known down genes", down == ["TOP2A"], str(down))

    # 3. Decoder reconstruction, with the real architecture but mock weights.
    dec = build_decoder(12, [32, 32, 32]).eval()
    text = " ".join(f"+{g}" for g in PROLIFERATION_GENES[:7]) + " " + \
           " ".join(f"-{g}" for g in INTERFERON_GENES[:7])
    pred, resid, u, d = reconstruct(text, genes, ctrl, baseline, dec)
    ck("reconstruction touches only named genes",
       int(np.sum(resid != 0)) == len(u) + len(d),
       f"{int(np.sum(resid != 0))} vs {len(u) + len(d)}")
    ck("predicted expression is baseline plus residual",
       bool(np.allclose(pred, baseline + resid)))
    ck("predicted expression stays non-negative", bool(np.all(pred >= 0)))

    # 4. Gate arithmetic, on planted residuals rather than model output.
    gsets = {"proliferation": PROLIFERATION_GENES, "interferon": INTERFERON_GENES}

    planted = np.zeros(len(genes), np.float32)
    named = PROLIFERATION_GENES[:12]
    for i, g in enumerate(named):
        planted[gene_to_idx[g]] = 0.01 * (1 + i)
    planted[gene_to_idx[named[0]]] = 5.0  # one clear outlier
    r = score_row("MOCK_CLEAR", "k562", "mock", genes, planted, named, [], "x", gsets)
    ck("a planted outlier clears the rival", r.clears_rival,
       f"z={r.max_abs_z:.2f} res={r.max_abs_residual:.3f}")

    flat = np.zeros(len(genes), np.float32)
    for g in named:
        flat[gene_to_idx[g]] = 0.20  # above the LFC floor, but no spread
    r2 = score_row("MOCK_FLAT", "k562", "mock", genes, flat, named, [], "x", gsets)
    ck("a flat response does not clear the rival (MAD 0)",
       (not r2.clears_rival) and r2.uninformative_reason is not None,
       str(r2.uninformative_reason))

    small = np.zeros(len(genes), np.float32)
    for i, g in enumerate(named):
        small[gene_to_idx[g]] = 0.001 * (1 + i)
    small[gene_to_idx[named[0]]] = 0.05  # big z, residual below 0.15
    r3 = score_row("MOCK_SMALL", "k562", "mock", genes, small, named, [], "x", gsets)
    ck("a large z with a sub-threshold residual does not clear",
       not r3.clears_rival, f"z={r3.max_abs_z:.2f} res={r3.max_abs_residual:.4f}")

    r4 = score_row("MOCK_FEW", "k562", "mock", genes, planted, named[:3], [], "x", gsets)
    ck("too few named genes is uninformative, not cleared",
       (not r4.clears_rival) and "named genes" in (r4.uninformative_reason or ""),
       str(r4.uninformative_reason))

    # 5. Axis delta only scores genes the model named.
    ck("axis delta counts only named genes",
       r.axis_deltas["proliferation"]["n_named_and_scored"] == 12
       and r.axis_deltas["interferon"]["n_named_and_scored"] == 0,
       json.dumps({k: v["n_named_and_scored"] for k, v in r.axis_deltas.items()}))
    ck("axis delta is None when nothing in the set was named",
       r.axis_deltas["interferon"]["mean_residual"] is None)

    # 6. Known-answer direction logic, both ways.
    down_prolif = np.zeros(len(genes), np.float32)
    for g in PROLIFERATION_GENES:
        down_prolif[gene_to_idx[g]] = -0.40
    rd = score_row("MOCK_MYC", "k562", "mock", genes, down_prolif,
                   [], list(PROLIFERATION_GENES), "x", gsets)
    md = rd.axis_deltas["proliferation"]["mean_residual"]
    ck("KA-T4-01 direction recognised when proliferation goes down",
       md is not None and md < PROLIF_DIRECTION_THRESHOLD, f"mean={md}")
    ru = score_row("MOCK_MYC_WRONG", "k562", "mock", genes, -down_prolif,
                   list(PROLIFERATION_GENES), [], "x", gsets)
    mu = ru.axis_deltas["proliferation"]["mean_residual"]
    ck("KA-T4-01 direction rejected when proliferation goes up",
       mu is not None and not (mu < PROLIF_DIRECTION_THRESHOLD), f"mean={mu}")

    # 7. Lineage-marker check, pass and fail.
    lm = lineage_marker_check(genes, ctrl)
    ck("lineage markers pass when highly expressed", lm["pass"], json.dumps(lm))
    sunk = ctrl.copy()
    for m in LINEAGE_MARKERS_K562:
        sunk[gene_to_idx[m]] = 0.0
    ck("lineage markers fail when absent",
       not lineage_marker_check(genes, sunk)["pass"])

    # 8. The headroom guard must refuse a load that would breach the floor.
    ck("GPU cap plus floor fits a 15,360 MiB T4",
       GPU_CAP_MIB + VRAM_FLOOR_MIB <= T4_TOTAL_MIB,
       f"{GPU_CAP_MIB}+{VRAM_FLOOR_MIB}<={T4_TOTAL_MIB}")
    wd = VramWatchdog()
    wd.breached = True
    wd.min_free_mib = 100
    try:
        wd.check()
        ck("watchdog raises on a breach", False, "no exception")
    except HeadroomBreach:
        ck("watchdog raises on a breach", True)

    # 8b. The CPU-gather PLE stand-in must be exactly equivalent, and must
    # refuse to run when it is not. Checked on a small mock table on the CPU.
    import torch
    import torch.nn.functional as F

    ple_cls = cpu_gather_ple_class()
    ck("the PLE stand-in is an nn.Module (PyTorch rejects anything else)",
       issubclass(ple_cls, torch.nn.Module))
    mock_w = torch.randn(64, 8, dtype=torch.float32)
    ple = ple_cls(mock_w, 16.0, 0, torch.device("cpu"))
    try:
        info = ple.assert_equivalent()
        ck("CPU-gather PLE is exactly equivalent to the reference lookup",
           info["exact"], json.dumps(info))
    except RuntimeError as ex:
        ck("CPU-gather PLE is exactly equivalent to the reference lookup",
           False, str(ex)[:120])
    ck("CPU-gather PLE applies embed_scale",
       bool(torch.equal(ple(torch.tensor([[3]])),
                        F.embedding(torch.tensor([[3]]), mock_w, 0) * 16.0)))

    class _Wrong(ple_cls):
        def forward(self, input_ids):
            return super().forward(input_ids) + 1.0

    try:
        _Wrong(mock_w, 16.0, 0, torch.device("cpu")).assert_equivalent()
        ck("a wrong PLE stand-in is refused", False, "no exception raised")
    except RuntimeError:
        ck("a wrong PLE stand-in is refused", True)

    ck("default precision loads with the AGENTS.md floor untouched",
       load_kwargs("nf4") == {}, f"{load_kwargs('nf4')}")
    ck("bf16 goes through the named floor-suspension path",
       load_kwargs("bf16")["quantise"] is False
       and bool(load_kwargs("bf16")["floor_suspension_reason"]), "")
    ck("a 16-bit header is not labelled 4-bit",
       "4-bit" not in header("probe", "bf16")["quantisation"]
       and "UNVERIFIED" in header("probe")["quantisation"], "")

    ok_main, why = _main_end_to_end()
    ck("main() runs end to end and writes the row with its decode record",
       ok_main, why)

    # 8z. Repeats of ONE null must get different seeds. Section 1's abandonment
    # criterion compares rho_null against rho_repeat, the correlation between
    # repeats of the same null. A single seed re-applied before every call
    # would make those repeats byte-identical, force rho_repeat = 1.0, and turn
    # a measured baseline into the constant 0.9 -- silently gutting the one
    # criterion written so the measurement can end this line of work.
    ck("repeats of one null get DIFFERENT seeds",
       len({row_seed("N_01", i) for i in range(3)}) == 3,
       f"{sorted(row_seed('N_01', i) for i in range(3))}")
    ck("different rows get different seeds",
       row_seed("N_01") != row_seed("N_02"), "")
    ck("a row's seed is fixed by identity, not by call order",
       row_seed("N_01", 2) == row_seed("N_01", 2), "re-derivable")
    ck("the seed base changes every seed (so a run can be re-rolled wholesale)",
       row_seed("N_01", 0, base=1) != row_seed("N_01", 0, base=2), "")

    # 8a. Ties must rank deterministically, and by gene index. This is the
    # recorded S4 defect: 23 genes tie at HBG1's exact value, so under an
    # unstable sort the lineage rank was not reproducible between runs.
    tied = np.array([5.0, 3.0, 5.0, 5.0, 1.0], dtype=np.float32)
    tied_genes = ["A", "B", "C", "D", "E"]
    first = top_genes(tied, tied_genes, k=5)
    ck("tied expression values rank by gene index, not arbitrarily",
       first == "A C D B E", f"{first!r}")
    ck("the tied ranking is identical on a repeat call",
       top_genes(tied, tied_genes, k=5) == first, "stable across calls")
    ck("reversing a stable ascending sort would NOT give this order",
       " ".join(tied_genes[i] for i in np.argsort(tied)[::-1]) != first,
       "which is why argsort(-v) is used instead")
    lin = lineage_marker_check(tied_genes, tied, markers=["A", "B"])
    ck("the lineage check reports each marker's tie-group size",
       lin["tie_group_size"] == {"A": 3, "B": 1}, f"{lin['tie_group_size']}")

    # 8b. The watchdog must honour a floor lowered AFTER __enter__, because
    # load_model sets watchdog.floor_mib only once its own checks have passed,
    # which is after run_device has entered the watchdog. If the poll compared
    # against the module constant instead of the attribute, an authorised
    # 16-bit run would raise a breach the moment its weights landed -- after a
    # long wait for a free GPU. Exercised here without touching a GPU.
    # Runs the real polling thread against a stand-in VRAM reading of 2,000 MiB,
    # which sits between the suspended floor (1,000) and the AGENTS.md one
    # (4,300), so the two cases give opposite answers and a constant-reading
    # bug cannot pass both.
    def watchdog_breaches(floor_after_enter: int) -> bool:
        orig = globals()["gpu_free_mib"]
        globals()["gpu_free_mib"] = lambda: 2000
        try:
            w = VramWatchdog(floor_mib=VRAM_FLOOR_MIB, period_s=0.01)
            with w:
                w.floor_mib = floor_after_enter   # what load_model does
                time.sleep(0.1)                   # several poll iterations
                return w.breached
        finally:
            globals()["gpu_free_mib"] = orig

    ck("watchdog honours a floor lowered after __enter__ (no false breach)",
       watchdog_breaches(1000) is False, "free 2000 vs suspended floor 1000")
    ck("watchdog still breaches when the lowered floor is itself crossed",
       watchdog_breaches(3000) is True, "free 2000 vs floor 3000")

    # 8c. Lowering the AGENTS.md floor is an owner decision. The code must
    # refuse it when no reason is given, whatever the caller passes.
    try:
        load_model(VramWatchdog(), floor_mib=100)
        ck("a floor below the AGENTS.md floor is refused without a reason",
           False, "no exception raised")
    except HeadroomBreach as ex:
        ck("a floor below the AGENTS.md floor is refused without a reason",
           "suspension reason" in str(ex), str(ex)[:80])
    except Exception as ex:  # no GPU, missing model: the check is inconclusive
        ck("a floor below the AGENTS.md floor is refused without a reason",
           False, f"inconclusive: {type(ex).__name__}")

    # 9. Every output carries its provenance header.
    h = header("selftest")
    ck("header declares MODEL PREDICTION", h["data_kind"] == "MODEL PREDICTION")
    ck("header declares unverified quantisation", "UNVERIFIED" in h["quantisation"])
    ck("header carries the pinned commit", h["model_commit"] == PINNED_COMMIT)
    ck("header carries this runner's hash", len(h["runner_sha256"]) == 64)

    width = max(len(n) for n, _, _ in checks)
    for name, ok, detail in checks:
        print(f"{'PASS' if ok else 'FAIL'}  {name.ljust(width)}  {detail}")
    npass = sum(1 for _, ok, _ in checks if ok)
    print(f"\nSELF-TEST (mock data, no model call): {npass}/{len(checks)} pass")
    print(f"runner sha256: {runner_sha256()}")
    return 0 if npass == len(checks) else 1


# ----------------------------------------------------------------------- main

def main(argv: Sequence[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--selftest", action="store_true",
                    help="run the mock-data self-test and exit (no GPU, no model)")
    ap.add_argument("--precision", choices=["nf4", "bf16"], default="nf4")
    ap.add_argument("--stage", choices=["controls", "known", "probe"],
                    help="controls = S4 negative controls, known = S5 known answers")
    ap.add_argument("--cell-idx", type=int, default=0)
    ap.add_argument("--out", default=None, help="output JSON path")
    args = ap.parse_args(argv)

    if args.selftest:
        return selftest()
    if not args.stage:
        ap.error("give --selftest or --stage")
    if not MODEL_DIR or not os.path.isdir(MODEL_DIR):
        ap.error("set CELLGEMMA_DIR to the directory holding the pinned "
                 f"{PINNED_COMMIT[:12]} snapshot (currently {MODEL_DIR!r})")

    controls_all = json.load(open(os.path.join(MODEL_DIR, "controls_sample.json")))
    kg = json.load(open(os.path.join(MODEL_DIR, "kg_sentences.json")))

    # Only decoders with native bundled controls (gate file section 7).
    if args.stage == "probe":
        # Resource probe only: does one full-length decode fit and how long does
        # it take? Never counted among the calibration or graded rows.
        rows = [("PROBE_ONLY_NOT_COUNTED", "k562",
                 lambda: f"Gene knockdown: {kg_sentence(kg, 'OR4F5')}")]
    elif args.stage == "controls":
        rows = [
            ("P2N_01", "k562", lambda: f"Gene knockdown: {kg_sentence(kg, 'OR1A1')}"),
            ("P2N_03", "k562", lambda: f"Gene knockdown: {kg_sentence(kg, 'GAPDH')}"),
            ("P2N_04", "tahoe", lambda: "Drug name: DMSO\nDrug SMILES: CS(C)=O\nConcentration: 0.1 %"),
        ]
    else:
        rows = [
            ("KA-T4-01", "k562", lambda: f"Gene knockdown: {kg_sentence(kg, 'MYC')}"),
            ("KA-T4-02", "k562", lambda: f"Gene knockdown: {kg_sentence(kg, 'JAK1')}"),
            ("KA-T4-03", "k562", lambda: f"Gene knockdown: {kg_sentence(kg, 'EZH2')}"),
            ("KA-T4-04", "tahoe",
             lambda: ("Drug name: Panobinostat\n"
                      "Drug SMILES: Cc1[nH]c2ccccc2c1CCNCc1ccc(/C=C/C(=O)NO)cc1\n"
                      "Concentration: 0.5 uM")),
            ("KA-T4-05", "tahoe",
             lambda: ("Drug name: Decitabine\n"
                      "Drug SMILES: NC1=NC(=O)N(C=N1)[C@H]1C[C@H](O)[C@@H](CO)O1\n"
                      "Concentration: 1.0 uM")),
        ]

    gene_sets = {
        "proliferation": PROLIFERATION_GENES,
        "interferon": INTERFERON_GENES,
        "prc2_targets": PRC2_TARGET_GENES,
    }

    out: dict = {"header": header(args.stage, args.precision), "rows": [],
                 "stopped": None}

    with VramWatchdog() as wd:
        out["header"]["vram_free_mib_at_start"] = wd.min_free_mib
        tok, model, load_info = load_model(wd, **load_kwargs(args.precision))
        out["header"]["load"] = load_info
        decode_log: list = []
        gen = make_generator(tok, model, log=decode_log)
        out["header"]["decode_seed_base"] = DECODE_SEED
        out["header"]["decode_seed_rule"] = (
            "sha256(base:row_id:repeat)[:4]; fixed by row identity, not call "
            "order, so repeats of one null differ and every row re-runs exactly"
        )
        placement: dict[str, int] = {}
        for v in getattr(model, "hf_device_map", {}).values():
            placement[str(v)] = placement.get(str(v), 0) + 1
        out["header"]["placement_counts"] = placement

        decoders: dict = {}
        path = args.out or (f"results/t4_cellgemma_{args.stage}_"
                            f"{time.strftime('%Y%m%d')}.json")
        for pid, dname, text_fn in rows:
            wd.check()
            if dname not in decoders:
                decoders[dname] = load_decoder(dname)
            dec, mean_deltas = decoders[dname]
            genes, ctrl, baseline = load_control_cell(controls_all, dname,
                                                      args.cell_idx, mean_deltas)
            if dname == "k562":
                out["header"].setdefault("lineage_check",
                                         lineage_marker_check(genes, ctrl))
            ptext = text_fn()
            t0 = time.time()
            raw = gen(build_prompt(ptext, genes, ctrl, baseline),
                      call_seed=row_seed(pid))
            seconds = time.time() - t0
            wd.check()
            _, resid, up, down = reconstruct(raw, genes, ctrl, baseline, dec)
            res = score_row(pid, dname, ptext, genes, resid, up, down, raw, gene_sets)
            # The decode record for THIS row: token counts, whether the
            # generation was truncated, and the seed it can be re-run from.
            if decode_log:
                res.decode = decode_log[-1]
            res.seconds_generate = round(seconds, 1)
            out["rows"].append(asdict(res))
            # Written after EVERY row: a crash must not lose finished rows.
            write_output(path, out)
            print(f"{pid:10s} {dname:6s} named={res.n_named_in_vocab:5d} "
                  f"z={res.max_abs_z:7.2f} res={res.max_abs_residual:8.4f} "
                  f"clears={res.clears_rival} {res.uninformative_reason or ''}")

            if args.stage == "controls" and res.clears_rival:
                out["stopped"] = (f"{pid} is a negative control and it cleared the "
                                  f"gates: FALSE_POSITIVE_ALARM. The run is "
                                  f"uninformative and stops here.")
                print("\nSTOP: " + out["stopped"])
                break

        out["header"]["vram_min_free_mib"] = wd.min_free_mib

    write_output(path, out)
    print(f"\nwrote {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
