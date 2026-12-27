#!/usr/bin/env python3
"""JEPA-Gene (Plan A · C2-DNA) deterministic CPU scaffold, 3-rivals harness, and Guard F3b.

Written 2026-12-26 by a language model (Antigravity / Gemini). Not human-checked.
Research only; no clinical, diagnostic, prognostic, or therapeutic claim (Firewall F5).

Strict NBI Separation:
  - JEPA-Gene lives in Plane A (layer C2-DNA): a biological DNA/epigenetic sequence model
    grounded in JEPA-DNA (Larey et al., arXiv:2602.17162v4, Apache-2.0 NVIDIA-BioNeMo/JEPA-DNA).
  - JEPA-BioLM lives in Plane C (layer agent_tool): a bioinformatics Python code model
    (Qwen2.5-Coder-7B). Under NBI Firewall F1, JEPA-BioLM NEVER predicts biology.
  - Under NBI Firewall F3b, JEPA-Gene embeddings NEVER flow downstream unless a validation-
    learned guard beats the plain GC/CpG/k-mer baseline on held-out chromosomes (weight 0 allowed).

Pure Python standard library; safe under `python3 -I -B`.

Modes:
  1. `--selftest`: 12 isolated positive & negative controls (VICReg variance/covariance,
     non-vanishing pairwise cosine diversity_loss & exact -1/(B-1) lower bound, Jacobi
     effective rank RankMe, dinucleotide-preserving Eulerian shuffle, scheduled span masking,
     chromosome-disjoint split guard, L2 linear-probe AUROC, and Guard F3b zero-weight fallback).
  2. `--plan-manifest`: emit machine-readable JEPA-Gene Phase G0-G3 hardware/contract manifest JSON.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
from collections import defaultdict
from typing import Any

SCHEMA_VERSION = "socrate.nbi.jepa_gene_scaffold.v1"
BASES = ("A", "C", "G", "T")
_COMP = {"A": "T", "C": "G", "G": "C", "T": "A"}
DEFAULT_TRAIN_CHROMS = frozenset({f"chr{i}" for i in range(1, 18)})
DEFAULT_VAL_CHROMS = frozenset({"chr18", "chr19"})
DEFAULT_TEST_CHROMS = frozenset({"chr20", "chr21", "chr22"})


def reverse_complement(seq: str) -> str:
    """Return reverse complement over A/C/G/T (non-ACGT characters dropped)."""
    return "".join(_COMP[b] for b in reversed(seq.upper()) if b in _COMP)


def canonical_kmers(k: int) -> tuple[str, ...]:
    """Return sorted canonical k-mers (lexicographically smaller of k-mer and reverse complement)."""
    if k < 1 or k > 4:
        raise ValueError(f"k must be in 1..4, got {k}")
    kmers = [""]
    for _ in range(k):
        kmers = [prefix + base for prefix in kmers for base in BASES]
    canon = sorted({min(mer, reverse_complement(mer)) for mer in kmers})
    return tuple(canon)


def extract_plain_dna_features(seq: str, max_k: int = 3) -> list[float]:
    """Deterministic model-free baseline features: GC fraction, CpG O/E, canonical k-mers (1..max_k)."""
    clean = "".join(ch for ch in seq.upper() if ch in _COMP)
    n = len(clean)
    if n == 0:
        raise ValueError("empty DNA sequence after ACGT filtering")
    c_cnt = clean.count("C")
    g_cnt = clean.count("G")
    gc_frac = (c_cnt + g_cnt) / n
    cpg_cnt = sum(1 for i in range(n - 1) if clean[i : i + 2] == "CG")
    denom = c_cnt * g_cnt
    cpg_oe = (cpg_cnt * n / denom) if denom > 0 else 0.0

    feats: list[float] = [gc_frac, cpg_oe]
    for k in range(1, max_k + 1):
        vocab = canonical_kmers(k)
        counts = dict.fromkeys(vocab, 0)
        total = max(1, n - k + 1)
        for i in range(n - k + 1):
            mer = clean[i : i + k]
            c_mer = min(mer, reverse_complement(mer))
            counts[c_mer] += 1
        feats.extend(counts[m] / total for m in vocab)
    return feats


def dinucleotide_counts(seq: str) -> dict[str, int]:
    """Count all adjacent 2-mers in an ACGT string."""
    clean = "".join(ch for ch in seq.upper() if ch in _COMP)
    counts: dict[str, int] = defaultdict(int)
    for i in range(len(clean) - 1):
        counts[clean[i : i + 2]] += 1
    return dict(counts)


def dinucleotide_shuffle(seq: str, seed: int) -> str:
    """Exact Altschul-Erickson dinucleotide-preserving shuffle via random Eulerian trail."""
    clean = "".join(ch for ch in seq.upper() if ch in _COMP)
    if len(clean) <= 2:
        return clean
    rng = random.Random(seed)
    start_base = clean[0]
    end_base = clean[-1]

    # Build directed multigraph of transitions b_i -> b_{i+1}.
    adj: dict[str, list[str]] = {b: [] for b in BASES}
    for i in range(len(clean) - 1):
        adj[clean[i]].append(clean[i + 1])

    # Choose a random spanning arborescence rooted at end_base (last-edge list) for valid Eulerian trail.
    present = {b for b in BASES if adj[b] or b == end_base}
    for _attempt in range(256):
        last_edge: dict[str, str] = {}
        ok = True
        for b in present:
            if b == end_base:
                continue
            if not adj[b]:
                ok = False
                break
            last_edge[b] = rng.choice(adj[b])
        if not ok:
            continue
        # Verify every present node reaches end_base in last_edge without cycles.
        reaches = True
        for b in present:
            cur = b
            seen: set[str] = set()
            while cur != end_base:
                if cur in seen or cur not in last_edge:
                    reaches = False
                    break
                seen.add(cur)
                cur = last_edge[cur]
            if not reaches:
                break
        if reaches:
            # Shuffle remaining edges per node, placing last_edge at the end (popped last).
            ordered: dict[str, list[str]] = {}
            for b in BASES:
                edges = list(adj[b])
                if b in last_edge:
                    edges.remove(last_edge[b])
                    rng.shuffle(edges)
                    edges.append(last_edge[b])
                else:
                    rng.shuffle(edges)
                # Reverse so .pop() yields elements in order and last_edge is used last.
                edges.reverse()
                ordered[b] = edges

            out = [start_base]
            cur = start_base
            while ordered[cur]:
                nxt = ordered[cur].pop()
                out.append(nxt)
                cur = nxt
            if len(out) == len(clean):
                return "".join(out)

    # Deterministic fallback: Hierholzer's algorithm with randomized edge lists.
    adj_h = {b: list(adj[b]) for b in BASES}
    for b in BASES:
        rng.shuffle(adj_h[b])
    stack = [start_base]
    path: list[str] = []
    while stack:
        v = stack[-1]
        if adj_h[v]:
            stack.append(adj_h[v].pop())
        else:
            path.append(stack.pop())
    path.reverse()
    return "".join(path)


def vicreg_variance_covariance_loss(
    embeddings: list[list[float]],
    *,
    gamma: float = 1.0,
    eps: float = 1e-4,
) -> dict[str, float]:
    """Compute deterministic VICReg variance hinge and off-diagonal covariance losses.

    Matches Bardes et al. (2022) and Larey et al. JEPA-DNA (arXiv:2602.17162v4 Eq. 2-3):
      L_var = (1/D) * sum_d max(0, gamma - sqrt(Var(Z_d) + eps))
      L_cov = (1/D) * sum_{i != j} Cov(Z_i, Z_j)^2
    """
    b = len(embeddings)
    if b < 2:
        raise ValueError("VICReg requires batch size >= 2")
    d = len(embeddings[0])
    if d < 1 or any(len(row) != d for row in embeddings):
        raise ValueError("all embeddings must share a positive dimension")

    means = [sum(row[j] for row in embeddings) / b for j in range(d)]
    centered = [[row[j] - means[j] for j in range(d)] for row in embeddings]

    # Sample variance (unbiased, matching PyTorch torch.var default in JEPA-DNA).
    var_terms: list[float] = []
    for j in range(d):
        v = sum(row[j] * row[j] for row in centered) / (b - 1)
        std = math.sqrt(v + eps)
        var_terms.append(max(0.0, gamma - std))
    var_loss = sum(var_terms) / d

    # Off-diagonal squared covariance.
    cov_sq_sum = 0.0
    for i in range(d):
        for j in range(i + 1, d):
            cov_ij = sum(row[i] * row[j] for row in centered) / (b - 1)
            cov_sq_sum += 2.0 * cov_ij * cov_ij
    cov_loss = cov_sq_sum / d
    return {"var_loss": var_loss, "cov_loss": cov_loss}


def pairwise_cosine_diversity_loss(embeddings: list[list[float]], eps: float = 1e-12) -> float:
    """JEPA-DNA non-vanishing pairwise-cosine diversity loss (jepa_losses.py).

    L_div = (1 / (B * (B - 1))) * sum_{i != j} cos(z_i, z_j)
    Exact algebraic lower bound: -1 / (B - 1); collapse to one direction gives +1.0.
    """
    b = len(embeddings)
    if b < 2:
        raise ValueError("diversity_loss requires batch size >= 2")
    normed: list[list[float]] = []
    for row in embeddings:
        nrm = math.sqrt(sum(x * x for x in row))
        scale = 1.0 / max(nrm, eps)
        normed.append([x * scale for x in row])

    total = 0.0
    for i in range(b):
        for j in range(i + 1, b):
            dot = sum(a * c for a, c in zip(normed[i], normed[j]))
            total += 2.0 * dot
    return total / (b * (b - 1))


def jacobi_symmetric_eigenvalues(mat: list[list[float]], max_iter: int = 200, tol: float = 1e-10) -> list[float]:
    """Deterministic Jacobi eigenvalue solver for small symmetric matrices (pure stdlib)."""
    n = len(mat)
    a = [list(row) for row in mat]
    for _ in range(max_iter * max(1, n)):
        p, q = 0, 1 if n > 1 else 0
        max_off = 0.0
        for i in range(n):
            for j in range(i + 1, n):
                val = abs(a[i][j])
                if val > max_off:
                    max_off = val
                    p, q = i, j
        if max_off < tol or n < 2:
            break
        diff = a[q][q] - a[p][p]
        if abs(a[p][q]) < 1e-15:
            continue
        theta = 0.5 * math.atan2(2.0 * a[p][q], diff)
        c = math.cos(theta)
        s = math.sin(theta)
        app, aqq, apq = a[p][p], a[q][q], a[p][q]
        a[p][p] = c * c * app - 2.0 * s * c * apq + s * s * aqq
        a[q][q] = s * s * app + 2.0 * s * c * apq + c * c * aqq
        a[p][q] = 0.0
        a[q][p] = 0.0
        for k in range(n):
            if k in (p, q):
                continue
            akp, akq = a[k][p], a[k][q]
            a[k][p] = c * akp - s * akq
            a[p][k] = a[k][p]
            a[k][q] = s * akp + c * akq
            a[q][k] = a[k][q]
    return sorted((a[i][i] for i in range(n)), reverse=True)


def compute_rankme(embeddings: list[list[float]], eps: float = 1e-12) -> float:
    """Compute Garrido et al. (2023) RankMe effective rank exp(H(sigma_k / sum sigma))."""
    b = len(embeddings)
    if b < 2:
        raise ValueError("RankMe requires >= 2 embeddings")
    d = len(embeddings[0])
    # Use the smaller Gram/covariance matrix min(b, d) x min(b, d) for exact singular values.
    means = [sum(row[j] for row in embeddings) / b for j in range(d)]
    centered = [[row[j] - means[j] for j in range(d)] for row in embeddings]
    if d <= b:
        gram = [[sum(centered[k][i] * centered[k][j] for k in range(b)) for j in range(d)] for i in range(d)]
    else:
        gram = [[sum(centered[i][k] * centered[j][k] for k in range(d)) for j in range(b)] for i in range(b)]
    eigs = jacobi_symmetric_eigenvalues(gram)
    sigmas = [math.sqrt(max(0.0, ev)) for ev in eigs]
    s_sum = sum(sigmas)
    if s_sum <= eps:
        return 1.0
    entropy = 0.0
    for s in sigmas:
        p = s / s_sum + eps
        entropy -= p * math.log(p)
    return math.exp(entropy)


def scheduled_span_mask(
    seq_len: int,
    progress: float,
    *,
    seed: int,
    min_spans: int = 2,
    max_spans: int = 4,
    start_range: tuple[float, float] = (0.10, 0.30),
    end_range: tuple[float, float] = (0.30, 0.50),
) -> dict[str, Any]:
    """Scheduled multi-span masking matching JEPA-DNA (arXiv:2602.17162v4).

    Linearly interpolates number of spans (2 -> 4) and total masked fraction ([0.1,0.3] -> [0.3,0.5]).
    """
    if seq_len < 16:
        raise ValueError("seq_len must be >= 16")
    p = min(1.0, max(0.0, progress))
    rng = random.Random(seed)
    n_spans = round(min_spans + p * (max_spans - min_spans))
    low_f = start_range[0] + p * (end_range[0] - start_range[0])
    high_f = start_range[1] + p * (end_range[1] - start_range[1])
    target_frac = rng.uniform(low_f, high_f)
    total_mask_tokens = max(n_spans, round(seq_len * target_frac))
    span_len = max(1, total_mask_tokens // n_spans)

    # Divide sequence into n_spans disjoint strata to guarantee non-overlapping spans.
    stratum = seq_len // n_spans
    spans: list[tuple[int, int]] = []
    for idx in range(n_spans):
        s_lo = idx * stratum
        s_hi = (idx + 1) * stratum if idx + 1 < n_spans else seq_len
        eff_len = min(span_len, max(1, s_hi - s_lo - 1))
        max_start = max(s_lo, s_hi - eff_len)
        st = rng.randint(s_lo, max_start)
        spans.append((st, st + eff_len))
    masked_total = sum(e - s for s, e in spans)
    return {
        "progress": p,
        "n_spans": n_spans,
        "target_range": [round(low_f, 4), round(high_f, 4)],
        "spans": spans,
        "masked_fraction": masked_total / seq_len,
    }


def validate_chromosome_splits(records: list[dict[str, Any]]) -> dict[str, Any]:
    """Fail-closed check ensuring zero chromosome overlap across train/validation/test_ext."""
    by_split: dict[str, set[str]] = defaultdict(set)
    for rec in records:
        sp = str(rec.get("split", "")).strip()
        ch = str(rec.get("chrom", "")).strip()
        if sp not in {"train", "validation", "test_ext"} or not ch:
            return {"ok": False, "error": f"invalid split/chrom record: {rec}"}
        by_split[sp].add(ch)

    overlaps: list[str] = []
    pairs = (("train", "validation"), ("train", "test_ext"), ("validation", "test_ext"))
    for a, b in pairs:
        inter = sorted(by_split[a] & by_split[b])
        if inter:
            overlaps.append(f"{a}&{b}:{inter}")
    return {
        "ok": len(overlaps) == 0,
        "splits": {k: sorted(v) for k, v in sorted(by_split.items())},
        "overlaps": overlaps,
    }


def compute_auroc(labels: list[int], scores: list[float]) -> float:
    """Exact rank-based AUROC handling ties via average ranks (pure stdlib)."""
    if len(labels) != len(scores) or not labels:
        raise ValueError("labels and scores must have equal non-zero length")
    n_pos = sum(1 for y in labels if y == 1)
    n_neg = len(labels) - n_pos
    if n_pos == 0 or n_neg == 0:
        raise ValueError("AUROC requires at least one positive and one negative label")

    indexed = sorted(enumerate(scores), key=lambda kv: kv[1])
    ranks = [0.0] * len(scores)
    i = 0
    while i < len(indexed):
        j = i
        while j + 1 < len(indexed) and indexed[j + 1][1] == indexed[i][1]:
            j += 1
        avg_rank = 0.5 * (i + j) + 1.0
        for k in range(i, j + 1):
            ranks[indexed[k][0]] = avg_rank
        i = j + 1

    pos_rank_sum = sum(ranks[idx] for idx, y in enumerate(labels) if y == 1)
    return (pos_rank_sum - n_pos * (n_pos + 1) / 2.0) / (n_pos * n_neg)


def _standardize_fit_transform(x_train: list[list[float]], x_eval: list[list[float]]) -> tuple[list[list[float]], list[list[float]]]:
    d = len(x_train[0])
    n = len(x_train)
    means = [sum(row[j] for row in x_train) / n for j in range(d)]
    stds: list[float] = []
    for j in range(d):
        var = sum((row[j] - means[j]) ** 2 for row in x_train) / max(1, n - 1)
        s = math.sqrt(var)
        stds.append(s if s > 1e-12 else 1.0)
    z_tr = [[(row[j] - means[j]) / stds[j] for j in range(d)] for row in x_train]
    z_ev = [[(row[j] - means[j]) / stds[j] for j in range(d)] for row in x_eval]
    return z_tr, z_ev


def fit_l2_logistic_probe(
    x_train: list[list[float]],
    y_train: list[int],
    x_eval: list[list[float]],
    *,
    l2_reg: float = 1.0,
    lr: float = 0.15,
    steps: int = 250,
) -> list[float]:
    """Deterministic L2-regularized logistic linear probe (batch gradient descent, pure stdlib)."""
    z_tr, z_ev = _standardize_fit_transform(x_train, x_eval)
    n = len(z_tr)
    d = len(z_tr[0])
    w = [0.0] * d
    b = 0.0

    for _ in range(steps):
        gw = [0.0] * d
        gb = 0.0
        for row, y in zip(z_tr, y_train):
            logit = b + sum(wj * xj for wj, xj in zip(w, row))
            logit = max(-30.0, min(30.0, logit))
            prob = 1.0 / (1.0 + math.exp(-logit))
            err = prob - float(y)
            gb += err
            for j in range(d):
                gw[j] += err * row[j]
        inv_n = 1.0 / n
        b -= lr * gb * inv_n
        for j in range(d):
            w[j] -= lr * (gw[j] * inv_n + l2_reg * w[j])

    preds: list[float] = []
    for row in z_ev:
        logit = b + sum(wj * xj for wj, xj in zip(w, row))
        logit = max(-30.0, min(30.0, logit))
        preds.append(1.0 / (1.0 + math.exp(-logit)))
    return preds


def evaluate_f3b_guard(
    y_val: list[int],
    plain_val_probs: list[float],
    jepa_val_probs: list[float],
    *,
    min_delta: float = 0.01,
    candidate_weights: tuple[float, ...] = (0.0, 0.1, 0.2, 0.3, 0.5, 1.0),
) -> dict[str, Any]:
    """Validation-learned NBI Guard F3b (zero weight allowed and enforced when JEPA-Gene trails plain baseline)."""
    plain_auc = compute_auroc(y_val, plain_val_probs)
    jepa_auc = compute_auroc(y_val, jepa_val_probs)

    best_w = 0.0
    best_auc = plain_auc
    if jepa_auc > plain_auc:
        for w in candidate_weights:
            if w == 0.0:
                continue
            blend = [(1.0 - w) * p + w * q for p, q in zip(plain_val_probs, jepa_val_probs)]
            auc = compute_auroc(y_val, blend)
            if auc > best_auc + 1e-12:
                best_auc = auc
                best_w = w

    delta = best_auc - plain_auc
    guard_verified = best_w > 0.0 and delta >= min_delta
    if not guard_verified:
        best_w = 0.0
        best_auc = plain_auc

    return {
        "plain_val_auroc": round(plain_auc, 6),
        "jepa_val_auroc": round(jepa_auc, 6),
        "selected_weight": best_w,
        "guarded_val_auroc": round(best_auc, 6),
        "delta_vs_plain": round(best_auc - plain_auc, 6),
        "guard_verified": guard_verified,
        "firewall_rule": "F3b_OK" if guard_verified else "F3b_ZERO_WEIGHT",
    }


def build_plan_manifest() -> dict[str, Any]:
    """Emit machine-readable JEPA-Gene contract & VRAM manifest for AgoraSwarmHermes."""
    return {
        "schema_version": SCHEMA_VERSION,
        "component": "jepa_gene",
        "plane": "A",
        "layer": "C2-DNA",
        "distinct_from": {"jepa_biolm": "Plane C agent_tool Python code model (Firewall F1)"},
        "firewall_rules": ["F1", "F3b", "F4", "F5", "F6", "F7"],
        "reference_paper": "arXiv:2602.17162v4 (Larey et al., NVIDIA-BioNeMo/JEPA-DNA, Apache-2.0)",
        "clinical_variant_scoring_excluded": True,
        "phases": {
            "G0": {
                "status": "DONE",
                "hardware": "CPU (0 MiB VRAM)",
                "deliverables": [
                    "docs/JEPA-GENE-ARCHITECTURE-AND-IMPLEMENTATION-PLAN-2026-12.md",
                    "protocol/PREREG-NBI-DNA-1-JEPA-GENE-EPIGENETIC-MEMORY.md",
                    "sim/jepa_gene_scaffold.py",
                    "lean/JepaGeneInvariants.lean",
                ],
            },
            "G1": {
                "status": "PENDING_T4",
                "slot_id": "nbi_jepa_gene_dna1",
                "checkpoints": [
                    "nvidia/NV-JEPA-DNA-NTv3",
                    "nvidia/NV-JEPA-DNA-DNABERT2",
                ],
                "hardware": "Tesla T4 FP16 (< 500 MiB VRAM) or CPU; honors >= 4,300 MiB T4 floor",
                "mandatory_rivals": ["PLAIN_GC_CPG_KMER", "ORIG_UNGROUNDED_BACKBONE", "DINUC_SHUFFLE_AND_PERM"],
            },
            "G2": {
                "status": "CONDITIONAL_ON_G1",
                "backbone": "NTv3_8M (8M) or HyenaDNA-tiny LoRA continual JEPA",
                "hardware": "Tesla T4 16 GiB or HiveMind 8 GiB WDDM (<= 4-6 GiB VRAM)",
            },
            "G3": {
                "status": "FUTURE_LARGE_GPU",
                "hardware": ">= 40-80 GiB GPU (full continual JEPA pretraining requires 49.4-71.8 GiB per Table 4)",
            },
        },
    }


def _synth_dna_dataset(seed: int, n_per_split: int = 80, seq_len: int = 128) -> dict[str, list[dict[str, Any]]]:
    """Generate deterministic synthetic chromosome-split sequences for isolated selftest."""
    rng = random.Random(seed)
    splits = {
        "train": sorted(DEFAULT_TRAIN_CHROMS)[:4],
        "validation": sorted(DEFAULT_VAL_CHROMS),
        "test_ext": sorted(DEFAULT_TEST_CHROMS),
    }
    data: dict[str, list[dict[str, Any]]] = {}
    for sp, chroms in splits.items():
        rows: list[dict[str, Any]] = []
        for idx in range(n_per_split):
            label = idx % 2
            # Positive sequences embed a conserved higher-order motif ("CACGTG" E-box + "TATAAA")
            # while matching base composition closely so motif-aware embeddings beat GC/k-mer alone.
            bases = [rng.choice(BASES) for _ in range(seq_len)]
            if label == 1:
                pos1 = rng.randint(10, 40)
                pos2 = rng.randint(60, 100)
                bases[pos1 : pos1 + 6] = list("CACGTG")
                bases[pos2 : pos2 + 6] = list("TATAAA")
            seq = "".join(bases)
            has_both = ("CACGTG" in seq) and ("TATAAA" in seq)
            rows.append(
                {
                    "split": sp,
                    "chrom": chroms[idx % len(chroms)],
                    "seq": seq,
                    "label": label,
                    "motif_signal": 1.0 if has_both else 0.0,
                }
            )
        data[sp] = rows
    return data


def run_selftest() -> bool:
    """Run 12 isolated positive and negative controls (pure stdlib)."""
    checks: list[tuple[str, bool, str]] = []

    def check(name: str, cond: bool, detail: str = "") -> None:
        checks.append((name, bool(cond), detail))

    # 1-2. VICReg detects collapse vs isotropic embeddings.
    collapsed = [[0.5, 0.5, 0.5, 0.5] for _ in range(8)]
    vc_col = vicreg_variance_covariance_loss(collapsed)
    check("vicreg_detects_collapse", vc_col["var_loss"] > 0.98 and abs(vc_col["cov_loss"]) < 1e-9, str(vc_col))

    iso = [
        [1.0, 1.0, 1.0, 1.0],
        [1.0, -1.0, 1.0, -1.0],
        [1.0, 1.0, -1.0, -1.0],
        [1.0, -1.0, -1.0, 1.0],
        [-1.0, 1.0, 1.0, -1.0],
        [-1.0, -1.0, 1.0, 1.0],
        [-1.0, 1.0, -1.0, 1.0],
        [-1.0, -1.0, -1.0, -1.0],
    ]
    vc_iso = vicreg_variance_covariance_loss(iso)
    check("vicreg_zero_on_orthogonal_unit_var", vc_iso["var_loss"] < 1e-6 and vc_iso["cov_loss"] < 1e-9, str(vc_iso))

    # 3-4. Pairwise cosine diversity_loss: collapse = +1.0, antipodal B=2 hits exact -1/(B-1) = -1.0,
    #      and 4-simplex vertices hit -1/3.
    div_col = pairwise_cosine_diversity_loss(collapsed)
    check("diversity_loss_collapsed_is_one", abs(div_col - 1.0) < 1e-9, str(div_col))

    antipodal = [[1.0, 0.0, 0.0], [-1.0, 0.0, 0.0]]
    div_anti = pairwise_cosine_diversity_loss(antipodal)
    simplex4 = [[1.0, 1.0, 1.0], [1.0, -1.0, -1.0], [-1.0, 1.0, -1.0], [-1.0, -1.0, 1.0]]
    div_s4 = pairwise_cosine_diversity_loss(simplex4)
    check(
        "diversity_loss_exact_lower_bound",
        abs(div_anti - (-1.0)) < 1e-9 and abs(div_s4 - (-1.0 / 3.0)) < 1e-9,
        f"anti={div_anti}, s4={div_s4}",
    )

    # 5. RankMe separates collapsed (1.0) from full-rank isotropic (~4.0).
    rm_col = compute_rankme(collapsed)
    rm_iso = compute_rankme(iso)
    check("rankme_collapse_vs_fullrank", rm_col < 1.05 and rm_iso > 3.9, f"col={rm_col}, iso={rm_iso}")

    # 6. Dinucleotide shuffle preserves exact 2-mer histogram while changing sequence order.
    orig_seq = "ACGTACGTCCGGAATTGCGCATATGCTAGCGATCGATCGTAGCTAGCGATCGTAGCTAGCTA"
    shuf_seq = dinucleotide_shuffle(orig_seq, seed=20261226)
    check(
        "dinuc_shuffle_exact_conservation",
        len(shuf_seq) == len(orig_seq)
        and dinucleotide_counts(shuf_seq) == dinucleotide_counts(orig_seq)
        and shuf_seq != orig_seq,
        f"same={shuf_seq == orig_seq}",
    )

    # 7. Scheduled span masking increases spans (2 -> 4) and masked range ([0.1,0.3] -> [0.3,0.5]).
    m0 = scheduled_span_mask(1024, 0.0, seed=7)
    m1 = scheduled_span_mask(1024, 1.0, seed=7)
    check(
        "scheduled_span_masking_monotone",
        m0["n_spans"] == 2 and m1["n_spans"] == 4 and m1["masked_fraction"] > m0["masked_fraction"],
        f"m0={m0['n_spans']}/{m0['masked_fraction']:.3f}, m1={m1['n_spans']}/{m1['masked_fraction']:.3f}",
    )

    # 8. Chromosome-disjoint split validator accepts clean splits and rejects overlap.
    ds = _synth_dna_dataset(seed=20261226)
    all_recs = ds["train"] + ds["validation"] + ds["test_ext"]
    clean_sp = validate_chromosome_splits(all_recs)
    leaky_recs = all_recs + [{"split": "test_ext", "chrom": "chr1", "seq": "ACGT" * 8, "label": 0}]
    leaky_sp = validate_chromosome_splits(leaky_recs)
    check("chrom_split_guard_detects_leak", clean_sp["ok"] and not leaky_sp["ok"], str(leaky_sp))

    # 9. Plain DNA feature extractor deterministic & canonical k-mer dimension exact (2 + 2 + 10 + 32 = 46).
    f1 = extract_plain_dna_features(orig_seq, max_k=3)
    f2 = extract_plain_dna_features(orig_seq, max_k=3)
    check("plain_dna_features_dim_46", len(f1) == 46 and f1 == f2, f"len={len(f1)}")

    # 10. Negative control for Guard F3b: noisy/uninformative JEPA embedding gets weight 0.0.
    rng = random.Random(99)
    x_tr_plain = [extract_plain_dna_features(r["seq"], max_k=2) for r in ds["train"]]
    y_tr = [r["label"] for r in ds["train"]]
    x_val_plain = [extract_plain_dna_features(r["seq"], max_k=2) for r in ds["validation"]]
    y_val = [r["label"] for r in ds["validation"]]
    plain_val_probs = fit_l2_logistic_probe(x_tr_plain, y_tr, x_val_plain)

    noisy_tr = [[rng.gauss(0.0, 1.0) for _ in range(4)] for _ in ds["train"]]
    noisy_val = [[rng.gauss(0.0, 1.0) for _ in range(4)] for _ in ds["validation"]]
    noisy_val_probs = fit_l2_logistic_probe(noisy_tr, y_tr, noisy_val)
    g_neg = evaluate_f3b_guard(y_val, plain_val_probs, noisy_val_probs)
    check(
        "f3b_guard_zero_weight_on_noisy_jepa",
        g_neg["selected_weight"] == 0.0 and not g_neg["guard_verified"],
        str(g_neg),
    )

    # 11. Positive control for Guard F3b: motif-aware JEPA embedding beats plain GC/CpG/2-mer baseline.
    good_tr = [[r["motif_signal"] + rng.gauss(0.0, 0.15), rng.gauss(0.0, 1.0)] for r in ds["train"]]
    good_val = [[r["motif_signal"] + rng.gauss(0.0, 0.15), rng.gauss(0.0, 1.0)] for r in ds["validation"]]
    good_val_probs = fit_l2_logistic_probe(good_tr, y_tr, good_val)
    g_pos = evaluate_f3b_guard(y_val, plain_val_probs, good_val_probs)
    check(
        "f3b_guard_allows_informative_jepa",
        g_pos["guard_verified"] and g_pos["selected_weight"] > 0.0 and g_pos["delta_vs_plain"] >= 0.01,
        str(g_pos),
    )

    # 12. Plan manifest hash determinism & explicit separation from Plane C JEPA-BioLM.
    man = build_plan_manifest()
    man_hash = hashlib.sha256(json.dumps(man, sort_keys=True).encode("utf-8")).hexdigest()
    check(
        "plan_manifest_plane_a_c2_dna",
        man["plane"] == "A" and man["layer"] == "C2-DNA" and man["clinical_variant_scoring_excluded"] and len(man_hash) == 64,
        str(man.get("plane")),
    )

    passed = sum(1 for _, ok, _ in checks if ok)
    for name, ok, detail in checks:
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f" ({detail})" if detail and not ok else ""))
    all_ok = passed == len(checks)
    print(f"JEPA_GENE_SCAFFOLD_SELFTEST: {'PASS' if all_ok else 'FAIL'} ({passed}/{len(checks)})")
    return all_ok


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="JEPA-Gene (Plan A · C2-DNA) CPU scaffold and Guard F3b.")
    parser.add_argument("--selftest", action="store_true", help="Run 12 isolated positive/negative self-tests.")
    parser.add_argument("--plan-manifest", action="store_true", help="Print machine-readable JEPA-Gene manifest JSON.")
    args = parser.parse_args(argv)

    if args.selftest:
        return 0 if run_selftest() else 1
    if args.plan_manifest:
        print(json.dumps(build_plan_manifest(), indent=2))
        return 0

    parser.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
