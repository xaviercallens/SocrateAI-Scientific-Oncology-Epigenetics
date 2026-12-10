#!/usr/bin/env python3
"""Registered Phase-2 run script for OrgaSim-Topo (D234).

Protocol: protocol/ORGASIM-TOPO-PHASE2-PREREG.md (spec SHA-256 22cc2dcc...)
Reproduction rule: protocol/AMENDMENTS.md (2026-12-10)
Not human-checked. Research only.

CLI modes:
    python3 -I -B sim/run_d234_phase2.py --selftest
    python3 -I -B sim/run_d234_phase2.py --reproduce-only [--out-json PATH]
    python3 -I -B sim/run_d234_phase2.py --run-registered \\
        --confirm-owner-authorized-holdout --repro-passed [--out-json PATH]

Safety invariant:
  - --selftest makes ZERO network calls and reads ZERO human cohort data.
  - --reproduce-only runs strictly on synthetic simulated worlds (SEED=20261209234,
    B=200) and reads ZERO human cohort outcomes.
  - --run-registered refuses execution unless BOTH --confirm-owner-authorized-holdout
    AND --repro-passed are supplied, AND runs the inline --reproduce-only gate first,
    aborting with non-zero exit if ANY registered reproduction tolerance fails.
"""
from __future__ import annotations

import argparse
import contextlib
import hashlib
import io
import json
import math
import os
import sys
import time
import urllib.request
from collections import deque
from pathlib import Path
from typing import Any

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import numpy as np  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent
PROTOCOL_REL = "protocol/ORGASIM-TOPO-PHASE2-PREREG.md"
PROTOCOL_SPEC_SHA256 = "22cc2dcc6698fb62ada3f480df2aa236607d54b02fa7287e6816855b29029d32"

SEED = 20261209234
B_SIM = 200
BOOT_REGISTERED = 10000
N_GRID = (300, 600, 1000)
TARGET_COHORTS = ("bll_target_gdc", "coadread_dfci_2016", "ccrcc_sjuh_2023")
ALPHA_GRID = (0.04, 0.06, 0.08, 0.10, 0.12, 0.14, 0.16)
ALPHA_GRID_SIM = ALPHA_GRID
ALPHA_GRID_REG = (
    0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.08, 0.10, 0.12,
    0.15, 0.18, 0.22, 0.26, 0.30, 0.35, 0.40, 0.45, 0.48,
)
CBIO_API = "https://www.cbioportal.org/api"
UA = {"User-Agent": "Python-urllib/3.11", "Accept": "application/json"}
SILENT_CLASSES = frozenset(
    {"Silent", "Intron", "3'UTR", "5'UTR", "3'Flank", "5'Flank", "IGR", "RNA"}
)

# Canonical protocol specification (copied byte-for-byte from D234 / protocol doc)
PHASE2_PROTOCOL_SPEC: dict[str, Any] = {
    "protocol_id": "ORGASIM-TOPO-PHASE2-PREREG-D234",
    "status": "PROSPECTIVE_PROPOSAL_AWAITING_OWNER_APPROVAL_INTO_PROTOCOL",
    "human_outcomes_evaluated": 0,
    "target_cohorts": ["bll_target_gdc", "coadread_dfci_2016", "ccrcc_sjuh_2023"],
    "test_p1_counterfactual_50_50_split": {
        "d232_retrospective_disclosure": (
            "D232 ranked unweighted MI-k5 edges ascending by (ORC, BF, edge) "
            "and removed top k=3 on the full graph."
        ),
        "split_rule": (
            "Deterministic 50/50 split on sorted PATIENT_ID within stratum "
            "(even index -> Half A selection, odd index -> Half B evaluation)."
        ),
        "k_remove": 3,
        "primary_metric": (
            "Delta_ORC_vs_UnweightedBetweenness = "
            "delta_lam2(ORC_HalfA -> HalfB) - delta_lam2(UnweightedEdgeBetweenness_HalfA -> HalfB)"
        ),
        "secondary_metrics": [
            "delta_surv_orc_HalfB",
            "B=200 degree-sum-matched random 3-edge null on Half B",
        ],
        "pass_rule": (
            "One-sided Half B patient bootstrap p <= 0.05 "
            "(95% CI of Drop_ORC - Drop_EB > 0) AND BH-FDR q <= 0.05."
        ),
    },
    "test_p2_boundary_sheaf_and_random_panel": {
        "p2a_ricci_flow": (
            "RicciFlow_Cut - ExprDissim_Cut directly on same data "
            "(boundary recall, boundary AUROC, Fiedler ARI at q=20%)."
        ),
        "p2b_sheaf": (
            "O(d)_Sheaf - Scalar_Laplacian (E_lap - E_sheaf and K=3 diffusion contrast) "
            "fit on Half A, tested on Half B."
        ),
        "p2c_ll16_random_30gene_panel": (
            "Curated 30-gene panel vs B=200 quantile-bin expression/frequency-matched "
            "random 30-gene panels (#335 flag >= 50.0%)."
        ),
    },
    "test_p3_conformal_delta": {
        "primary_metric": (
            "Delta_matched_W_over_Marg = W/Marg(Topo) - W/Marg(Binary_NoTopo) "
            "at exact matched cov=0.900 (C0 width denominator)"
        ),
        "pass_rule": (
            "Paired 5-fold/bootstrap 95% CI strictly < 0 "
            "AND Winkler(Topo) < Winkler(Binary_NoTopo)."
        ),
    },
}

# Registered reproduction tolerances from protocol/AMENDMENTS.md (2026-12-10)
REPRO_TOLERANCES = {
    "r0_type1_max_n600": 0.05,
    "r0_type1_max_n1000": 0.05,
    "r1_power_target_n600": 0.74,
    "r1_power_target_n1000": 0.92,
    "r1_power_tol": 0.10,
}


class RefusalError(RuntimeError):
    """Raised when a safety, authorization, or reproduction gate refuses execution."""


def canonical_spec_sha256(spec: dict[str, Any]) -> str:
    raw = json.dumps(spec, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def verify_protocol_spec_on_disk() -> str:
    sha = canonical_spec_sha256(PHASE2_PROTOCOL_SPEC)
    if sha != PROTOCOL_SPEC_SHA256:
        raise RefusalError(f"Embedded spec sha256 mismatch: {sha} != {PROTOCOL_SPEC_SHA256}")
    proto_path = REPO_ROOT / PROTOCOL_REL
    if proto_path.exists():
        text = proto_path.read_text("utf-8")
        marker = "```json\n"
        if marker in text:
            body = text.split(marker, 1)[1].split("\n```", 1)[0]
            disk_sha = canonical_spec_sha256(json.loads(body))
            if disk_sha != PROTOCOL_SPEC_SHA256:
                raise RefusalError(
                    f"Protocol file {PROTOCOL_REL} spec sha256 mismatch: {disk_sha}"
                )
    return sha


def _http_get_json(url: str) -> Any:
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception:
            if attempt == 3:
                raise
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"GET failed: {url}")


def _http_post_json(url: str, payload: Any) -> Any:
    body = json.dumps(payload).encode("utf-8")
    headers = {**UA, "Content-Type": "application/json"}
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, data=body, headers=headers, method="POST")
            with urllib.request.urlopen(req, timeout=90) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception:
            if attempt == 3:
                raise
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"POST failed: {url}")


def norm_cdf(x: float) -> float:
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def t4_cdf(t: float) -> float:
    u = t / math.sqrt(4.0 + t * t)
    return 0.5 + 0.75 * u - 0.25 * (u ** 3)


# ---------------------------------------------------------------------------
# Exact Graph, Curvature, Hodge Chain-Complex, Sheaf, & Conformal Primitives
# ---------------------------------------------------------------------------
def brandes_eb(adj: list[set[int]]) -> dict[tuple[int, int], float]:
    """Exact Brandes unweighted edge betweenness centrality."""
    n = len(adj)
    eb: dict[tuple[int, int], float] = {}
    for s in range(n):
        stack: list[int] = []
        pred: list[list[int]] = [[] for _ in range(n)]
        sigma = [0.0] * n
        sigma[s] = 1.0
        dist = [-1] * n
        dist[s] = 0
        queue = deque([s])
        while queue:
            v = queue.popleft()
            stack.append(v)
            dv = dist[v]
            for w in adj[v]:
                if dist[w] < 0:
                    queue.append(w)
                    dist[w] = dv + 1
                if dist[w] == dv + 1:
                    sigma[w] += sigma[v]
                    pred[w].append(v)
        delta = [0.0] * n
        while stack:
            w = stack.pop()
            for v in pred[w]:
                c = (sigma[v] / sigma[w]) * (1.0 + delta[w])
                e = (v, w) if v < w else (w, v)
                eb[e] = eb.get(e, 0.0) + c
                delta[v] += c
    for e in eb:
        eb[e] *= 0.5
    return eb


def floyd_warshall(n: int, adj_len: list[dict[int, float]]) -> np.ndarray:
    D = np.full((n, n), 1e9, dtype=np.float64)
    np.fill_diagonal(D, 0.0)
    for u in range(n):
        for v, l_val in adj_len[u].items():
            D[u, v] = l_val
    for k in range(n):
        D = np.minimum(D, D[:, k : k + 1] + D[k : k + 1, :])
    return D


class _FlowCycle(Exception):
    """Raised instead of looping forever when the shortest-path search finds no path or a predecessor cycle."""


FLOW_QUANT = 1_000_000
PARTIAL_OUT: str | None = None  # if set, the cohorts finished so far are saved here after each cohort
FLOW_FALLBACKS: list[dict[str, Any]] = []
_SPFA_POP_CAP = 1_000_000


def _min_cost_flow(
    ul: list[int],
    vl: list[int],
    ru: dict[int, int],
    rv: dict[int, int],
    D: np.ndarray,
    req: int,
    quant: int | None,
) -> float:
    """Integer min-cost max-flow between two residual masses.
    quant=None: the original float costs. quant=Q: costs rounded to multiples of 1/Q (exact arithmetic);
    the total cost is returned in the original units."""
    nu, nv = len(ul), len(vl)
    src, snk = 0, nu + nv + 1
    g: list[list[Any]] = [[] for _ in range(snk + 1)]

    def ae(a: int, b: int, cap: int, cost: float) -> None:
        g[a].append([b, cap, cost, len(g[b])])
        g[b].append([a, 0, -cost, len(g[a]) - 1])

    def unit_cost(d: Any) -> float:
        return float(d) if quant is None else float(round(float(d) * quant))

    for i, x in enumerate(ul):
        ae(src, 1 + i, ru[x], 0.0)
    for j, y in enumerate(vl):
        ae(1 + nu + j, snk, rv[y], 0.0)
    for i, x in enumerate(ul):
        for j, y in enumerate(vl):
            ae(1 + i, 1 + nu + j, min(ru[x], rv[y]), unit_cost(D[x, y]))
    flow, tc = 0, 0.0
    while flow < req:
        dist = [1e18] * (snk + 1)
        pn = [-1] * (snk + 1)
        pe = [-1] * (snk + 1)
        inq = [False] * (snk + 1)
        dist[src] = 0.0
        q = deque([src])
        inq[src] = True
        pops = 0
        while q:
            pops += 1
            if pops > _SPFA_POP_CAP:
                raise _FlowCycle("shortest-path search did not settle")
            a = q.popleft()
            inq[a] = False
            da = dist[a]
            for ei, (b, cap, cost, _) in enumerate(g[a]):
                if cap > 0 and da + cost < dist[b] - 1e-12:
                    dist[b] = da + cost
                    pn[b] = a
                    pe[b] = ei
                    if not inq[b]:
                        q.append(b)
                        inq[b] = True
        if pn[snk] == -1:
            raise _FlowCycle(f"no augmenting path, flow {flow} of {req}")
        add = req - flow
        cur = snk
        steps = 0
        while cur != src:
            a = pn[cur]
            add = min(add, g[a][pe[cur]][1])
            cur = a
            steps += 1
            if steps > snk + 1:
                raise _FlowCycle("predecessor cycle in the shortest-path tree")
        cur = snk
        while cur != src:
            a = pn[cur]
            ei = pe[cur]
            rv_i = g[a][ei][3]
            g[a][ei][1] -= add
            g[cur][rv_i][1] += add
            cur = a
        flow += add
        tc += add * dist[snk]
    return tc if quant is None else tc / float(quant)


def weighted_orc(
    n: int,
    adj_aff: list[dict[int, float]],
    adj_len: list[dict[int, float]],
    edges: list[tuple[int, int]],
    idleness: float = 0.5,
    scale: int = 60000,
) -> dict[tuple[int, int], float]:
    """Exact weighted Ollivier-Ricci curvature via integer min-cost max-flow."""
    D = floyd_warshall(n, adj_len)
    out: dict[tuple[int, int], float] = {}
    half = int(round(idleness * scale))
    rem = scale - half
    dc: dict[int, dict[int, int]] = {}

    def mk(nd: int) -> dict[int, int]:
        if nd in dc:
            return dc[nd]
        nbrs = sorted(adj_aff[nd].items())
        tot = sum(a for _, a in nbrs)
        dm = {nd: half}
        al = [(k, rem * a / tot) for k, a in nbrs]
        ints = [int(math.floor(x)) for _, x in al]
        for i in sorted(
            range(len(al)), key=lambda i: (-(al[i][1] - ints[i]), al[i][0])
        )[: rem - sum(ints)]:
            ints[i] += 1
        for (k, _), val in zip(al, ints):
            if val > 0:
                dm[k] = dm.get(k, 0) + val
        dc[nd] = dm
        return dm

    for u, v in edges:
        if not adj_aff[u] or not adj_aff[v]:
            out[(u, v)] = 0.0
            continue
        pu, pv = mk(u), mk(v)
        ru: dict[int, int] = {}
        rv = dict(pv)
        for x, mx in pu.items():
            ov = min(mx, rv.get(x, 0))
            if mx - ov > 0:
                ru[x] = mx - ov
            if ov > 0:
                rv[x] -= ov
                if rv[x] == 0:
                    del rv[x]
        req = sum(ru.values())
        if req == 0:
            out[(u, v)] = 1.0
            continue
        ul, vl = sorted(ru), sorted(rv)
        try:
            tc = _min_cost_flow(ul, vl, ru, rv, D, req, None)
        except _FlowCycle as exc:
            # Float rounding with large costs (a length up to 1e4) can fake a negative cycle. Redo this edge with
            # costs rounded to an integer grid, where the arithmetic is exact. Edges that terminate are untouched.
            FLOW_FALLBACKS.append(
                {"edge": [int(u), int(v)], "reason": str(exc), "n_sources": len(ul), "n_sinks": len(vl)}
            )
            try:
                tc = _min_cost_flow(ul, vl, ru, rv, D, req, FLOW_QUANT)
            except _FlowCycle as exc2:
                raise RefusalError(f"weighted_orc: no exact flow at edge {u}-{v}: {exc2}") from exc2
        out[(u, v)] = 1.0 - (tc / float(scale)) / float(adj_len[u][v])
    return out


def balanced_forman(adj_sets: list[set[int]], edges: list[tuple[int, int]]) -> dict[tuple[int, int], float]:
    """Exact Balanced Forman curvature (Topping et al. 2022) on unweighted adjacency sets."""
    bf: dict[tuple[int, int], float] = {}
    for u, v in edges:
        du, dv = len(adj_sets[u]), len(adj_sets[v])
        if min(du, dv) <= 1:
            bf[(u, v)] = 0.0
            continue
        tri = adj_sets[u] & adj_sets[v]
        su = [
            w
            for w in adj_sets[u] - adj_sets[v] - {v}
            if any(x in adj_sets[v] and x != u and x not in adj_sets[u] for x in adj_sets[w])
        ]
        sv = [
            w
            for w in adj_sets[v] - adj_sets[u] - {u}
            if any(x in adj_sets[u] and x != v and x not in adj_sets[v] for x in adj_sets[w])
        ]
        gm = (
            max(
                max(sum(1 for x in sv if x in adj_sets[w]) for w in su),
                max(sum(1 for x in su if x in adj_sets[w]) for w in sv),
            )
            if su and sv
            else 1
        )
        bf[(u, v)] = (
            2.0 / du
            + 2.0 / dv
            - 2.0
            + 2.0 * len(tri) / max(du, dv)
            + len(tri) / min(du, dv)
            + ((len(su) + len(sv)) / (gm * max(du, dv)) if su and sv else 0.0)
        )
    return bf


def run_f5_unit_checks() -> dict[str, float]:
    """Exact analytic F5 checks on C_4, K_4, Z_{4x4} torus, and Z_{5x5} torus."""

    def torus(L: int) -> list[set[int]]:
        adj = [set() for _ in range(L * L)]
        for r in range(L):
            for c in range(L):
                for dr, dc in ((1, 0), (0, 1)):
                    u, v = r * L + c, ((r + dr) % L) * L + ((c + dc) % L)
                    adj[u].add(v)
                    adj[v].add(u)
        return adj

    c4 = [{1, 3}, {0, 2}, {1, 3}, {0, 2}]
    k4 = [{1, 2, 3}, {0, 2, 3}, {0, 1, 3}, {0, 1, 2}]
    t4, t5 = torus(4), torus(5)
    c4_aff = [{v: 1.0 for v in s} for s in c4]
    k4_aff = [{v: 1.0 for v in s} for s in k4]
    o_c4 = weighted_orc(4, c4_aff, c4_aff, [(0, 1)])[(0, 1)]
    o_k4 = weighted_orc(4, k4_aff, k4_aff, [(0, 1)])[(0, 1)]
    b_c4 = balanced_forman(c4, [(0, 1)])[(0, 1)]
    b_t4 = balanced_forman(t4, [(0, 1)])[(0, 1)]
    b_t5 = balanced_forman(t5, [(0, 1)])[(0, 1)]
    err = max(
        abs(b_c4 - 1.0),
        abs(o_c4 - 0.5),
        abs(b_t4 - 0.5),
        abs(b_t5 - 0.0),
        abs(o_k4 - 2.0 / 3.0),
    )
    return {
        "c4_bf": b_c4,
        "c4_orc": o_c4,
        "z4x4_torus_bf": b_t4,
        "z5x5_torus_bf": b_t5,
        "k4_orc": o_k4,
        "max_abs_error": float(err),
    }


def build_hodge_chain_complex(
    n: int, adj_sets: list[set[int]], edges: list[tuple[int, int]]
) -> dict[str, Any]:
    """Build 2-skeleton clique complex (V, E, T), boundary maps B1, B2, and Hodge L1."""
    edge_idx = {e: i for i, e in enumerate(edges)}
    tris: list[tuple[int, int, int]] = []
    for u, v in edges:
        common = adj_sets[u] & adj_sets[v]
        for w in common:
            if w > v:
                tris.append((u, v, w))
    tris.sort()

    ne, nt = len(edges), len(tris)
    B1 = np.zeros((n, ne), dtype=np.float64)
    for ei, (u, v) in enumerate(edges):
        B1[u, ei] = -1.0
        B1[v, ei] = 1.0

    B2 = np.zeros((ne, nt), dtype=np.float64)
    for ti, (u, v, w) in enumerate(tris):
        B2[edge_idx[(u, v)], ti] = 1.0
        B2[edge_idx[(v, w)], ti] = 1.0
        B2[edge_idx[(u, w)], ti] = -1.0

    b1_b2_max_abs = float(np.max(np.abs(B1 @ B2))) if (ne > 0 and nt > 0) else 0.0
    L0 = B1 @ B1.T
    L1_down = B1.T @ B1
    L1_up = B2 @ B2.T if nt > 0 else np.zeros((ne, ne), dtype=np.float64)
    L1 = L1_down + L1_up

    ev0 = np.linalg.eigvalsh(L0) if n > 0 else np.array([], dtype=np.float64)
    ev1 = np.linalg.eigvalsh(L1) if ne > 0 else np.array([], dtype=np.float64)
    beta_0 = int(np.sum(ev0 < 1e-9))
    beta_1 = int(np.sum(ev1 < 1e-9))
    planar_bound = max(0, 3 * n - 6)
    return {
        "n_vertices": n,
        "n_edges": ne,
        "n_triangles": nt,
        "planar_edge_bound": planar_bound,
        "non_planar": int(ne > planar_bound),
        "hodge_b1_b2_max_abs": b1_b2_max_abs,
        "l1_min_eig": float(ev1.min()) if ne > 0 else 0.0,
        "beta_0": beta_0,
        "beta_1": beta_1,
        "B1": B1,
        "B2": B2,
        "L1": L1,
    }


def lam2_edges(
    n: int,
    adj_aff: list[dict[int, float]],
    remove_edges: list[tuple[int, int]],
    unweighted: bool = False,
) -> float:
    L = np.zeros((n, n), dtype=np.float64)
    rset = set(remove_edges) | {(v, u) for u, v in remove_edges}
    for u in range(n):
        for v, w in adj_aff[u].items():
            if (u, v) not in rset:
                val = 1.0 if unweighted else w
                L[u, u] += val
                L[u, v] = -val
    return max(0.0, float(np.linalg.eigvalsh(L)[1]))


def split_half_indices(patient_ids: list[str]) -> tuple[np.ndarray, np.ndarray]:
    """Deterministic 50/50 split on sorted PATIENT_ID (even -> Half A, odd -> Half B)."""
    order = sorted(range(len(patient_ids)), key=lambda i: (patient_ids[i], i))
    half_a = np.array(order[0::2], dtype=int)
    half_b = np.array(order[1::2], dtype=int)
    return half_a, half_b


def bh_fdr(pvals: list[float]) -> list[float]:
    """Exact Benjamini-Hochberg step-up adjusted q-values."""
    m = len(pvals)
    if m == 0:
        return []
    order = sorted(range(m), key=lambda i: pvals[i])
    q = [1.0] * m
    running = 1.0
    for rank_idx in range(m - 1, -1, -1):
        orig_i = order[rank_idx]
        val = pvals[orig_i] * float(m) / float(rank_idx + 1)
        running = min(running, val)
        q[orig_i] = min(1.0, running)
    return q


def build_corr_graph(
    Z: np.ndarray, tau: float
) -> tuple[list[set[int]], list[dict[int, float]], list[dict[int, float]], list[tuple[int, int]]]:
    """Build weighted |corr| graph with threshold tau and minimum degree >= 2."""
    p = Z.shape[1]
    sd = np.std(Z, axis=0)
    if np.any(sd < 1e-12):
        # Safe correlation when any binary gene column is constant inside a subsample
        Zc = Z - np.mean(Z, axis=0, keepdims=True)
        norm = np.linalg.norm(Zc, axis=0)
        denom = np.outer(norm, norm)
        with np.errstate(divide="ignore", invalid="ignore"):
            R = np.where(denom > 1e-12, np.abs((Zc.T @ Zc) / denom), 0.0)
    else:
        R = np.abs(np.corrcoef(Z, rowvar=False))
    R = np.nan_to_num(R, nan=0.0, posinf=0.0, neginf=0.0)
    np.fill_diagonal(R, 0.0)

    adj_u: list[set[int]] = [set() for _ in range(p)]
    for i in range(p):
        for j in range(i + 1, p):
            if R[i, j] >= tau:
                adj_u[i].add(j)
                adj_u[j].add(i)
        if len(adj_u[i]) < 2:
            nbrs = sorted(
                [j for j in range(p) if j != i and j not in adj_u[i]],
                key=lambda j: (-R[i, j], j),
            )
            for j in nbrs[: 2 - len(adj_u[i])]:
                adj_u[i].add(j)
                adj_u[j].add(i)
    edges = sorted((u, v) for u in range(p) for v in adj_u[u] if u < v)
    adj_aff = [{v: max(float(R[u, v]), 1e-4) if sd[u] < 1e-12 or sd[v] < 1e-12 else float(R[u, v]) for v in adj_u[u]} for u in range(p)]
    adj_len = [{v: 1.0 / max(float(R[u, v]), 1e-4) for v in adj_u[u]} for u in range(p)]
    return adj_u, adj_aff, adj_len, edges


def eval_p1_halfB(
    ZB: np.ndarray,
    R_orc: list[tuple[int, int]],
    R_eb: list[tuple[int, int]],
    tau: float,
    rng: np.random.Generator,
    M_boot: int = 59,
) -> tuple[float, float, float, float]:
    """Evaluate Half A selected edges strictly on Half B (exact D234 estimator)."""
    p = ZB.shape[1]
    _, aaB, _, _ = build_corr_graph(ZB, tau)
    l0_w = lam2_edges(p, aaB, [], unweighted=False)
    d_orc_w = lam2_edges(p, aaB, R_orc, unweighted=False) - l0_w
    d_eb_w = lam2_edges(p, aaB, R_eb, unweighted=False) - l0_w
    obs_drop_diff = d_eb_w - d_orc_w

    l0_u = lam2_edges(p, aaB, [], unweighted=True)
    obs_drop_diff_unw = (
        lam2_edges(p, aaB, R_eb, unweighted=True) - l0_u
    ) - (lam2_edges(p, aaB, R_orc, unweighted=True) - l0_u)
    if set(R_orc) == set(R_eb):
        return 0.0, 0.5, 0.0, 0.0

    bd = np.empty(M_boot, dtype=np.float64)
    nz = len(ZB)
    for b in range(M_boot):
        bi = rng.integers(0, nz, size=nz)
        Zb = ZB[bi]
        sd = np.std(Zb, axis=0)
        if np.any(sd < 1e-12):
            Zc = Zb - np.mean(Zb, axis=0, keepdims=True)
            nm = np.linalg.norm(Zc, axis=0)
            dn = np.outer(nm, nm)
            with np.errstate(divide="ignore", invalid="ignore"):
                Rb = np.where(dn > 1e-12, np.abs((Zc.T @ Zc) / dn), 0.0)
        else:
            Rb = np.abs(np.corrcoef(Zb, rowvar=False))
        Rb = np.nan_to_num(Rb, nan=0.0, posinf=0.0, neginf=0.0)
        aab = [{v: float(Rb[u, v]) for v in aaB[u]} for u in range(p)]
        l0b = lam2_edges(p, aab, [], unweighted=False)
        bd[b] = (
            lam2_edges(p, aab, R_eb, unweighted=False) - l0b
        ) - (lam2_edges(p, aab, R_orc, unweighted=False) - l0b)
    se = float(np.std(bd, ddof=1))
    p_one = float((1.0 + np.sum(bd <= 0.0)) / float(M_boot + 1))
    return obs_drop_diff, p_one, se, obs_drop_diff_unw


def procrustes_o4(Z_A: np.ndarray, edges: list[tuple[int, int]]) -> dict[tuple[int, int], np.ndarray]:
    """Fit orthogonal O(d) restriction maps strictly on Half A."""
    Zc = Z_A - Z_A.mean(axis=0, keepdims=True)
    O_map: dict[tuple[int, int], np.ndarray] = {}
    for u, v in edges:
        C_uv = Zc[:, u, :].T @ Zc[:, v, :]
        U, _, Vt = np.linalg.svd(C_uv)
        Ouv = U @ Vt
        O_map[(u, v)] = Ouv
        O_map[(v, u)] = Ouv.T
    return O_map


def eval_sheaf_halfB(
    Z_B: np.ndarray,
    edges: list[tuple[int, int]],
    O_map: dict[tuple[int, int], np.ndarray],
    rng: np.random.Generator,
    M_boot: int = 35,
) -> tuple[float, float, float]:
    """Evaluate E_lap - E_sheaf strictly on Half B using Half A O(d) maps."""

    def dE(X0: np.ndarray) -> float:
        e_lap = float(np.mean([np.sum((X0[u] - X0[v]) ** 2) for u, v in edges]))
        e_shf = float(np.mean([np.sum((X0[u] - O_map[(u, v)] @ X0[v]) ** 2) for u, v in edges]))
        return e_lap - e_shf

    obs = dE(Z_B.mean(axis=0))
    bd = np.empty(M_boot, dtype=np.float64)
    for b in range(M_boot):
        bi = rng.integers(0, len(Z_B), size=len(Z_B))
        bd[b] = dE(Z_B[bi].mean(axis=0))
    se = float(np.std(bd, ddof=1))
    z = obs / max(se, 1e-9)
    return obs, 1.0 - norm_cdf(z), se


def fast_ridge_gcv(
    Xtr: np.ndarray, ytr: np.ndarray, Xca: np.ndarray, Xte: np.ndarray
) -> tuple[np.ndarray, np.ndarray]:
    """Exact GCV-tuned ridge regression (matches D234 verbatim)."""
    xm = Xtr.mean(0, keepdims=True)
    ym = float(ytr.mean())
    U, s, Vt = np.linalg.svd(Xtr - xm, full_matrices=False)
    s2 = s * s
    Uty = U.T @ (ytr - ym)
    best_a, best_m = 10.0, 1e18
    for a in (0.1, 1.0, 10.0, 100.0, 1000.0):
        w = s2 / (s2 + a)
        yc = U @ (w * Uty)
        h = np.sum((U * U) * w[None, :], axis=1)
        m = float(np.mean((((ytr - ym) - yc) / np.maximum(1.0 - h, 1e-8)) ** 2))
        if m < best_m:
            best_m, best_a = m, a
    beta = Vt.T @ ((s / (s2 + best_a)) * Uty)
    return ym + (Xca - xm) @ beta, ym + (Xte - xm) @ beta


def winkler_score(y: np.ndarray, lo: np.ndarray, hi: np.ndarray, alpha: float) -> float:
    width = hi - lo
    pen_lo = np.maximum(0.0, lo - y)
    pen_hi = np.maximum(0.0, y - hi)
    return float(np.mean(width + (2.0 / alpha) * (pen_lo + pen_hi)))


def eval_conformal_delta(X_bin: np.ndarray, X_topo: np.ndarray, y: np.ndarray) -> tuple[float, float]:
    """Exact D234 5-fold split-conformal delta at matched cov = 0.900."""
    n = len(y)
    folds = np.arange(n) % 5
    res_c0: dict[float, list[tuple[float, float]]] = {al: [] for al in ALPHA_GRID}
    res_bin: dict[float, list[tuple[float, float]]] = {al: [] for al in ALPHA_GRID}
    res_top: dict[float, list[tuple[float, float]]] = {al: [] for al in ALPHA_GRID}
    fold_deltas = []
    for f in range(5):
        te = folds == f
        tr = np.flatnonzero(~te)
        prop = tr[np.arange(len(tr)) % 4 != 0]
        cal = tr[np.arange(len(tr)) % 4 == 0]
        p_bc, p_bt = fast_ridge_gcv(X_bin[prop], y[prop], X_bin[cal], X_bin[te])
        p_tc, p_tt = fast_ridge_gcv(X_topo[prop], y[prop], X_topo[cal], X_topo[te])
        yca, yte = y[cal], y[te]
        nca = len(yca)
        sb = np.abs(yca - p_bc)
        st = np.abs(yca - p_tc)
        f_w0 = f_wb = f_wt = 1.0
        for al in ALPHA_GRID:
            ql = min(1.0, math.ceil((1.0 - al) * (nca + 1)) / float(nca))
            lo0, hi0 = float(np.quantile(yca, al / 2.0)), float(np.quantile(yca, 1.0 - al / 2.0))
            qb = float(np.quantile(sb, ql, method="higher"))
            qt = float(np.quantile(st, ql, method="higher"))
            res_c0[al].append((float(np.mean((yte >= lo0) & (yte <= hi0))), hi0 - lo0))
            res_bin[al].append((float(np.mean((yte >= p_bt - qb) & (yte <= p_bt + qb))), 2.0 * qb))
            res_top[al].append((float(np.mean((yte >= p_tt - qt) & (yte <= p_tt + qt))), 2.0 * qt))
            if al == 0.10:
                f_w0, f_wb, f_wt = hi0 - lo0, 2.0 * qb, 2.0 * qt
        fold_deltas.append((f_wt - f_wb) / max(f_w0, 1e-8))

    def match_w(res_d: dict[float, list[tuple[float, float]]]) -> float:
        cs = np.array([np.mean([x[0] for x in res_d[al]]) for al in ALPHA_GRID])
        ws = np.array([np.mean([x[1] for x in res_d[al]]) for al in ALPHA_GRID])
        ord_c = np.argsort(cs)
        return float(np.interp(0.90, cs[ord_c], ws[ord_c]))

    w0, wb, wt = match_w(res_c0), match_w(res_bin), match_w(res_top)
    delta_wm = (wt - wb) / w0
    se_fold = float(np.std(fold_deltas, ddof=1) / math.sqrt(5.0))
    return delta_wm, t4_cdf(delta_wm / max(se_fold, 1e-9))


def _strict_bracket_interp(
    alphas: tuple[float, ...] | list[float],
    covs: np.ndarray,
    widths: np.ndarray,
    winklers: np.ndarray,
    target_cov: float = 0.90,
) -> dict[str, Any]:
    """Strictly bracket target_cov between consecutive alpha grid points (ZERO extrapolation)."""
    m = len(alphas)
    width_monotone_ok = all(widths[i] >= widths[i + 1] - 1e-12 for i in range(m - 1))
    cov_monotone_ok = all(covs[i] >= covs[i + 1] - 1e-12 for i in range(m - 1))
    in_range = bool(float(np.min(covs)) <= target_cov + 1e-12 and float(np.max(covs)) >= target_cov - 1e-12)

    cand_dec: list[int] = []
    cand_any: list[int] = []
    for i in range(m - 1):
        c0, c1 = float(covs[i]), float(covs[i + 1])
        if c0 >= target_cov - 1e-12 and c1 <= target_cov + 1e-12 and c0 >= c1 - 1e-12:
            cand_dec.append(i)
        if min(c0, c1) - 1e-12 <= target_cov <= max(c0, c1) + 1e-12:
            cand_any.append(i)

    chosen_pool = cand_dec if cand_dec else cand_any
    if not in_range or not chosen_pool:
        return {
            "bracket_ok": False,
            "grid_monotone_ok": bool(width_monotone_ok),
            "width_monotone_ok": bool(width_monotone_ok),
            "cov_monotone_ok": bool(cov_monotone_ok),
            "bracket_pair": None,
            "bracket_alphas": None,
            "lam": None,
            "alpha_star": None,
            "matched_width": None,
            "matched_winkler": None,
        }

    # Prefer consecutive bracket closest to nominal alpha = 0.10
    best_i = min(chosen_pool, key=lambda idx: abs(0.5 * (alphas[idx] + alphas[idx + 1]) - 0.10))
    c0, c1 = float(covs[best_i]), float(covs[best_i + 1])
    if abs(c1 - c0) < 1e-12:
        lam = 0.0
    else:
        lam = float(np.clip((target_cov - c0) / (c1 - c0), 0.0, 1.0))

    alpha_star = float(alphas[best_i] + lam * (alphas[best_i + 1] - alphas[best_i]))
    matched_width = float(widths[best_i] + lam * (widths[best_i + 1] - widths[best_i]))
    matched_winkler = float(winklers[best_i] + lam * (winklers[best_i + 1] - winklers[best_i]))
    return {
        "bracket_ok": True,
        "grid_monotone_ok": bool(width_monotone_ok),
        "width_monotone_ok": bool(width_monotone_ok),
        "cov_monotone_ok": bool(cov_monotone_ok),
        "bracket_pair": [best_i, best_i + 1],
        "bracket_alphas": [float(alphas[best_i]), float(alphas[best_i + 1])],
        "lam": lam,
        "alpha_star": alpha_star,
        "matched_width": matched_width,
        "matched_winkler": matched_winkler,
    }


def _fit_topo_spec(M_prop: np.ndarray, tau: float = 0.08) -> tuple[list[tuple[int, int]], np.ndarray]:
    """Fit P3 co-alteration graph, weighted ORC, top-5 negative edges, and degrees strictly on prop."""
    p = M_prop.shape[1]
    au, aa, al, edges = build_corr_graph(M_prop.astype(np.float64), tau)
    orc = weighted_orc(p, aa, al, edges)
    top_neg = sorted(edges, key=lambda e: (orc[e], e))[: min(5, len(edges))]
    deg = np.array([len(au[i]) for i in range(p)], dtype=np.float64)
    deg_w = deg / max(float(deg.sum()), 1.0)
    return top_neg, deg_w


def _transform_p3_features(
    M_sub: np.ndarray, top_neg: list[tuple[int, int]], deg_w: np.ndarray
) -> tuple[np.ndarray, np.ndarray]:
    """Transform a split using strictly training-fitted topology specification (zero leakage)."""
    drv_cnt = M_sub.sum(axis=1, keepdims=True)
    X_bin = np.hstack([M_sub, drv_cnt])
    topo_cols = [M_sub[:, u] * M_sub[:, v] for u, v in top_neg]
    topo_cols.append(M_sub @ deg_w)
    X_topo = np.hstack([X_bin, np.column_stack(topo_cols)])
    return X_bin, X_topo


def _run_conformal_sweep_and_boot(
    fold_records: list[dict[str, Any]],
    n: int,
    alpha_grid: tuple[float, ...],
    seed: int = SEED,
    n_boot: int = BOOT_REGISTERED,
    boot_chunk: int = 500,
) -> dict[str, Any]:
    """Strict-bracketing cov=0.900 conformal aggregation & paired patient bootstrap (no extrapolation)."""
    m_al = len(alpha_grid)
    arm_names = ("C0_NoModel_Marginal", "Binary_NoTopo", "Topo")
    sweep: dict[str, dict[str, np.ndarray]] = {
        arm: {
            "cov": np.zeros((5, m_al), dtype=np.float64),
            "width": np.zeros((5, m_al), dtype=np.float64),
            "winkler": np.zeros((5, m_al), dtype=np.float64),
        }
        for arm in arm_names
    }

    lo0_mat = np.zeros((5, m_al), dtype=np.float64)
    hi0_mat = np.zeros((5, m_al), dtype=np.float64)
    qb_mat = np.zeros((5, m_al), dtype=np.float64)
    qt_mat = np.zeros((5, m_al), dtype=np.float64)

    for f, rec in enumerate(fold_records):
        yca, yte = rec["yca"], rec["yte"]
        p_bc, p_bt = rec["p_bc"], rec["p_bt"]
        p_tc, p_tt = rec["p_tc"], rec["p_tt"]
        nca = len(yca)
        sb = np.abs(yca - p_bc)
        st = np.abs(yca - p_tc)
        for ai, al in enumerate(alpha_grid):
            ql = min(1.0, math.ceil((1.0 - al) * (nca + 1)) / float(nca))
            lo0 = float(np.quantile(yca, al / 2.0))
            hi0 = float(np.quantile(yca, 1.0 - al / 2.0))
            qb = float(np.quantile(sb, ql, method="higher"))
            qt = float(np.quantile(st, ql, method="higher"))
            lo0_mat[f, ai], hi0_mat[f, ai] = lo0, hi0
            qb_mat[f, ai], qt_mat[f, ai] = qb, qt

            lo_c0_arr = np.full(len(yte), lo0)
            hi_c0_arr = np.full(len(yte), hi0)
            lo_b_arr, hi_b_arr = p_bt - qb, p_bt + qb
            lo_t_arr, hi_t_arr = p_tt - qt, p_tt + qt

            sweep["C0_NoModel_Marginal"]["cov"][f, ai] = float(np.mean((yte >= lo0) & (yte <= hi0)))
            sweep["C0_NoModel_Marginal"]["width"][f, ai] = hi0 - lo0
            sweep["C0_NoModel_Marginal"]["winkler"][f, ai] = winkler_score(yte, lo_c0_arr, hi_c0_arr, al)

            sweep["Binary_NoTopo"]["cov"][f, ai] = float(np.mean((yte >= lo_b_arr) & (yte <= hi_b_arr)))
            sweep["Binary_NoTopo"]["width"][f, ai] = 2.0 * qb
            sweep["Binary_NoTopo"]["winkler"][f, ai] = winkler_score(yte, lo_b_arr, hi_b_arr, al)

            sweep["Topo"]["cov"][f, ai] = float(np.mean((yte >= lo_t_arr) & (yte <= hi_t_arr)))
            sweep["Topo"]["width"][f, ai] = 2.0 * qt
            sweep["Topo"]["winkler"][f, ai] = winkler_score(yte, lo_t_arr, hi_t_arr, al)

    nom_idx = alpha_grid.index(0.10) if 0.10 in alpha_grid else int(np.argmin(np.abs(np.array(alpha_grid) - 0.10)))
    arms_out: dict[str, dict[str, Any]] = {}
    interps: dict[str, dict[str, Any]] = {}
    for arm in arm_names:
        cs = sweep[arm]["cov"].mean(axis=0)
        ws = sweep[arm]["width"].mean(axis=0)
        wks = sweep[arm]["winkler"].mean(axis=0)
        itp = _strict_bracket_interp(alpha_grid, cs, ws, wks, target_cov=0.90)
        interps[arm] = itp
        arms_out[arm] = {
            "matched_cov": 0.90,
            "bracket_ok": itp["bracket_ok"],
            "grid_monotone_ok": itp["grid_monotone_ok"],
            "width_monotone_ok": itp["width_monotone_ok"],
            "cov_monotone_ok": itp["cov_monotone_ok"],
            "bracket_alphas": itp["bracket_alphas"],
            "matched_alpha": itp["alpha_star"],
            "matched_width": itp["matched_width"],
            "matched_winkler": itp["matched_winkler"],
            "nom_010_cov": float(cs[nom_idx]),
            "nom_010_width": float(ws[nom_idx]),
            "nom_010_winkler": float(wks[nom_idx]),
            "sweep_min_cov": float(cs.min()),
            "sweep_max_cov": float(cs.max()),
        }

    bracket_ok_all = all(interps[a]["bracket_ok"] for a in arm_names)
    grid_monotone_ok_all = all(interps[a]["grid_monotone_ok"] for a in arm_names)
    if not (bracket_ok_all and grid_monotone_ok_all):
        for arm in arm_names:
            arms_out[arm]["matched_w_over_marg"] = None
        return {
            "n_patients": n,
            "alpha_grid": [float(a) for a in alpha_grid],
            "bracket_ok": bool(bracket_ok_all),
            "grid_monotone_ok": bool(grid_monotone_ok_all),
            "arms": arms_out,
            "delta_matched_w_over_marg": None,
            "delta_matched_winkler": None,
            "fold_deltas": [],
            "se_fold": None,
            "ci95_delta_wm_fold": None,
            "p_one_t4": 1.0,
            "n_boot": n_boot,
            "ci95_delta_wm_boot": None,
            "p_one_boot": 1.0,
            "winkler_diff_boot_ci95": None,
            "winkler_improved": False,
            "ci_hi_lt_0": False,
        }

    w0 = max(float(arms_out["C0_NoModel_Marginal"]["matched_width"]), 1e-12)
    for arm in arm_names:
        arms_out[arm]["matched_w_over_marg"] = float(arms_out[arm]["matched_width"]) / w0

    delta_wm = float(arms_out["Topo"]["matched_w_over_marg"] - arms_out["Binary_NoTopo"]["matched_w_over_marg"])
    delta_wk = float(arms_out["Topo"]["matched_winkler"] - arms_out["Binary_NoTopo"]["matched_winkler"])

    # Compute exact matched-0.900 per-patient widths & Winkler using consecutive bracketing alphas
    i0, i0p = interps["C0_NoModel_Marginal"]["bracket_pair"]
    l0 = float(interps["C0_NoModel_Marginal"]["lam"])
    ib, ibp = interps["Binary_NoTopo"]["bracket_pair"]
    lb = float(interps["Binary_NoTopo"]["lam"])
    ab = float(interps["Binary_NoTopo"]["alpha_star"])
    it, itp_idx = interps["Topo"]["bracket_pair"]
    lt = float(interps["Topo"]["lam"])
    at = float(interps["Topo"]["alpha_star"])

    w0_oof = np.zeros(n, dtype=np.float64)
    wb_oof = np.zeros(n, dtype=np.float64)
    wt_oof = np.zeros(n, dtype=np.float64)
    wk_bin_oof = np.zeros(n, dtype=np.float64)
    wk_top_oof = np.zeros(n, dtype=np.float64)
    fold_deltas: list[float] = []

    for f, rec in enumerate(fold_records):
        te_idx = rec["te_idx"]
        yte = rec["yte"]
        p_bt, p_tt = rec["p_bt"], rec["p_tt"]

        w0_lo = hi0_mat[f, i0] - lo0_mat[f, i0]
        w0_hi = hi0_mat[f, i0p] - lo0_mat[f, i0p]
        w0_f = w0_lo + l0 * (w0_hi - w0_lo)

        qb_f = qb_mat[f, ib] + lb * (qb_mat[f, ibp] - qb_mat[f, ib])
        qt_f = qt_mat[f, it] + lt * (qt_mat[f, itp_idx] - qt_mat[f, it])
        wb_f, wt_f = 2.0 * qb_f, 2.0 * qt_f

        w0_oof[te_idx] = w0_f
        wb_oof[te_idx] = wb_f
        wt_oof[te_idx] = wt_f

        lo_b, hi_b = p_bt - qb_f, p_bt + qb_f
        lo_t, hi_t = p_tt - qt_f, p_tt + qt_f
        wk_bin_oof[te_idx] = wb_f + (2.0 / ab) * (np.maximum(0.0, lo_b - yte) + np.maximum(0.0, yte - hi_b))
        wk_top_oof[te_idx] = wt_f + (2.0 / at) * (np.maximum(0.0, lo_t - yte) + np.maximum(0.0, yte - hi_t))
        fold_deltas.append((wt_f - wb_f) / max(w0_f, 1e-8))

    se_fold = float(np.std(fold_deltas, ddof=1) / math.sqrt(5.0))
    t_crit_4 = 2.7764451051977987
    ci95_fold = [float(delta_wm - t_crit_4 * se_fold), float(delta_wm + t_crit_4 * se_fold)]
    p_one_t4 = float(t4_cdf(delta_wm / max(se_fold, 1e-9)))

    # B=10,000 paired patient bootstrap directly on matched-0.900 Delta_W/Marg and matched-0.900 Winkler
    rng = np.random.default_rng(seed)
    wk_diff_oof = wk_top_oof - wk_bin_oof
    dwm_chunks: list[np.ndarray] = []
    dwk_chunks: list[np.ndarray] = []
    for start in range(0, n_boot, boot_chunk):
        b_ch = min(boot_chunk, n_boot - start)
        idx = rng.integers(0, n, size=(b_ch, n))
        off = np.arange(b_ch)[:, None] * n
        W = np.bincount((off + idx).ravel(), minlength=b_ch * n).reshape(b_ch, n).astype(np.float64)
        w0_b = np.maximum((W @ w0_oof) / float(n), 1e-12)
        wb_b = (W @ wb_oof) / float(n)
        wt_b = (W @ wt_oof) / float(n)
        dwm_chunks.append((wt_b - wb_b) / w0_b)
        dwk_chunks.append((W @ wk_diff_oof) / float(n))

    boot_dwm = np.concatenate(dwm_chunks)
    boot_dwk = np.concatenate(dwk_chunks)
    ci95_boot_dwm = [float(np.quantile(boot_dwm, 0.025)), float(np.quantile(boot_dwm, 0.975))]
    p_one_boot = float((1.0 + np.sum(boot_dwm >= 0.0)) / float(n_boot + 1))
    ci95_boot_dwk = [float(np.quantile(boot_dwk, 0.025)), float(np.quantile(boot_dwk, 0.975))]

    return {
        "n_patients": n,
        "alpha_grid": [float(a) for a in alpha_grid],
        "bracket_ok": True,
        "grid_monotone_ok": True,
        "arms": arms_out,
        "delta_matched_w_over_marg": delta_wm,
        "delta_matched_winkler": delta_wk,
        "fold_deltas": [float(x) for x in fold_deltas],
        "se_fold": se_fold,
        "ci95_delta_wm_fold": ci95_fold,
        "p_one_t4": p_one_t4,
        "n_boot": n_boot,
        "boot_se_dwm": float(np.std(boot_dwm, ddof=1)),
        "ci95_delta_wm_boot": ci95_boot_dwm,
        "p_one_boot": p_one_boot,
        "winkler_diff_boot_ci95": ci95_boot_dwk,
        "winkler_improved": bool(arms_out["Topo"]["matched_winkler"] < arms_out["Binary_NoTopo"]["matched_winkler"]),
        "ci_hi_lt_0": bool(ci95_boot_dwm[1] < 0.0),
    }


def eval_conformal_full(
    X_bin: np.ndarray,
    X_topo: np.ndarray,
    y: np.ndarray,
    seed: int = SEED,
    n_boot: int = BOOT_REGISTERED,
    alpha_grid: tuple[float, ...] = ALPHA_GRID_REG,
) -> dict[str, Any]:
    """Full Test P3 evaluation on pre-assembled features with strict cov=0.900 bracketing & bootstrap."""
    n = len(y)
    folds = np.arange(n) % 5
    fold_records: list[dict[str, Any]] = []
    for f in range(5):
        te = folds == f
        te_idx = np.flatnonzero(te)
        tr = np.flatnonzero(~te)
        prop = tr[np.arange(len(tr)) % 4 != 0]
        cal = tr[np.arange(len(tr)) % 4 == 0]
        p_bc, p_bt = fast_ridge_gcv(X_bin[prop], y[prop], X_bin[cal], X_bin[te])
        p_tc, p_tt = fast_ridge_gcv(X_topo[prop], y[prop], X_topo[cal], X_topo[te])
        fold_records.append(
            {
                "te_idx": te_idx,
                "yca": y[cal],
                "yte": y[te],
                "p_bc": p_bc,
                "p_bt": p_bt,
                "p_tc": p_tc,
                "p_tt": p_tt,
            }
        )
    return _run_conformal_sweep_and_boot(fold_records, n=n, alpha_grid=alpha_grid, seed=seed, n_boot=n_boot)


def eval_conformal_registered(
    M_panel: np.ndarray,
    y: np.ndarray,
    tau: float = 0.08,
    seed: int = SEED,
    n_boot: int = BOOT_REGISTERED,
    alpha_grid: tuple[float, ...] = ALPHA_GRID_REG,
) -> dict[str, Any]:
    """Strictly inductive Test P3: graph/ORC/top_neg/deg fitted strictly inside each fold's prop split."""
    n = len(y)
    folds = np.arange(n) % 5
    fold_records: list[dict[str, Any]] = []
    fold_top_edges: list[list[list[int]]] = []
    for f in range(5):
        te = folds == f
        te_idx = np.flatnonzero(te)
        tr = np.flatnonzero(~te)
        prop = tr[np.arange(len(tr)) % 4 != 0]
        cal = tr[np.arange(len(tr)) % 4 == 0]

        # Fit co-alteration topology STRICTLY inside prop (zero cal or te leakage)
        top_neg_f, deg_w_f = _fit_topo_spec(M_panel[prop], tau=tau)
        fold_top_edges.append([[u, v] for u, v in top_neg_f])
        Xb_p, Xt_p = _transform_p3_features(M_panel[prop], top_neg_f, deg_w_f)
        Xb_c, Xt_c = _transform_p3_features(M_panel[cal], top_neg_f, deg_w_f)
        Xb_t, Xt_t = _transform_p3_features(M_panel[te], top_neg_f, deg_w_f)

        p_bc, p_bt = fast_ridge_gcv(Xb_p, y[prop], Xb_c, Xb_t)
        p_tc, p_tt = fast_ridge_gcv(Xt_p, y[prop], Xt_c, Xt_t)
        fold_records.append(
            {
                "te_idx": te_idx,
                "yca": y[cal],
                "yte": y[te],
                "p_bc": p_bc,
                "p_bt": p_bt,
                "p_tc": p_tc,
                "p_tt": p_tt,
            }
        )
    out = _run_conformal_sweep_and_boot(fold_records, n=n, alpha_grid=alpha_grid, seed=seed, n_boot=n_boot)
    out["inductive_fold_only_graph"] = True
    out["fold_selected_top_neg_edges"] = fold_top_edges
    return out


# ---------------------------------------------------------------------------
# Simulated Worlds & Reproduction Gate (exact D234 RNG sequence)
# ---------------------------------------------------------------------------
def make_r0_chol() -> np.ndarray:
    S = np.eye(30, dtype=np.float64)
    for c0 in (0, 15):
        for i in range(c0, c0 + 15):
            for j in range(i + 1, c0 + 15):
                S[i, j] = S[j, i] = 0.52
    for u, v in [(0, 15), (3, 18), (6, 21), (9, 24)]:
        S[u, v] = S[v, u] = 0.42
    ev = np.linalg.eigvalsh(S)
    assert ev.min() > 0.05, f"R0 non-PD: {ev.min()}"
    return np.linalg.cholesky(S)


def make_r1_chol(w_strong: float = 0.36) -> np.ndarray:
    Sigma = np.eye(30, dtype=np.float64)
    for u in range(1, 15):
        Sigma[0, u] = Sigma[u, 0] = 0.36
        Sigma[15, u + 15] = Sigma[u + 15, 15] = 0.36
    for u in range(1, 15):
        for step in (1, 2):
            v = 1 + ((u - 1 + step) % 14)
            Sigma[u, v] = Sigma[v, u] = 0.52
            Sigma[u + 15, v + 15] = Sigma[v + 15, u + 15] = 0.52
    for u, v in [(0, 15), (0, 16), (0, 17), (1, 15), (2, 15)]:
        Sigma[u, v] = Sigma[v, u] = 0.24
    for u, v in [(5, 20), (9, 24), (13, 28)]:
        Sigma[u, v] = Sigma[v, u] = w_strong
    ev, V = np.linalg.eigh(Sigma)
    ev = np.maximum(ev, 0.08)
    Sigma = V @ np.diag(ev) @ V.T
    d = np.sqrt(np.diag(Sigma))
    Sigma /= np.outer(d, d)
    return np.linalg.cholesky(Sigma)


def check_repro_tolerances(sim_cells: dict[str, dict[str, float]]) -> dict[str, Any]:
    """Verify registered D234 reproduction tolerances from protocol/AMENDMENTS.md."""
    t1_600 = float(sim_cells["R0_Null_Baseline_Only__n600"]["split_type1_rate"])
    t1_1000 = float(sim_cells["R0_Null_Baseline_Only__n1000"]["split_type1_rate"])
    pwr_600 = float(sim_cells["R1_Planted_Weighted_Bridge__n600"]["split_power"])
    pwr_1000 = float(sim_cells["R1_Planted_Weighted_Bridge__n1000"]["split_power"])

    tol = REPRO_TOLERANCES["r1_power_tol"]
    checks = {
        "r0_type1_n600": {
            "observed": t1_600,
            "rule": f"<= {REPRO_TOLERANCES['r0_type1_max_n600']:.2f}",
            "pass": bool(t1_600 <= REPRO_TOLERANCES["r0_type1_max_n600"] + 1e-12),
        },
        "r0_type1_n1000": {
            "observed": t1_1000,
            "rule": f"<= {REPRO_TOLERANCES['r0_type1_max_n1000']:.2f}",
            "pass": bool(t1_1000 <= REPRO_TOLERANCES["r0_type1_max_n1000"] + 1e-12),
        },
        "r1_power_n600": {
            "observed": pwr_600,
            "target": REPRO_TOLERANCES["r1_power_target_n600"],
            "abs_diff": abs(pwr_600 - REPRO_TOLERANCES["r1_power_target_n600"]),
            "tol": tol,
            "pass": bool(abs(pwr_600 - REPRO_TOLERANCES["r1_power_target_n600"]) <= tol + 1e-12),
        },
        "r1_power_n1000": {
            "observed": pwr_1000,
            "target": REPRO_TOLERANCES["r1_power_target_n1000"],
            "abs_diff": abs(pwr_1000 - REPRO_TOLERANCES["r1_power_target_n1000"]),
            "tol": tol,
            "pass": bool(abs(pwr_1000 - REPRO_TOLERANCES["r1_power_target_n1000"]) <= tol + 1e-12),
        },
    }
    all_pass = all(c["pass"] for c in checks.values())
    return {"repro_gate_pass": all_pass, "checks": checks}


def run_reproduce_only(
    b_sim: int = B_SIM,
    seed: int = SEED,
    include_sheaf_conformal: bool = True,
    verbose: bool = True,
) -> dict[str, Any]:
    """Run exact D234 simulated worlds (ZERO human outcomes read) and verify tolerances."""
    t0 = time.time()
    spec_sha = verify_protocol_spec_on_disk()
    f5 = run_f5_unit_checks()
    if f5["max_abs_error"] >= 1e-4:
        raise RefusalError(f"F5 unit check failed: {f5}")

    rng = np.random.default_rng(seed)
    Lc0 = make_r0_chol()
    Lc1 = make_r1_chol(w_strong=0.36)
    sim_cells: dict[str, dict[str, float]] = {}

    for reg, Lc, is_null in (
        ("R0_Null_Baseline_Only", Lc0, True),
        ("R1_Planted_Weighted_Bridge", Lc1, False),
    ):
        for n in N_GRID:
            tau = max(0.26, 3.4 / math.sqrt(n // 2)) if is_null else 0.14
            ts = time.time()
            drop_diffs, p_splits, drop_unws, p_unsplit_rands = [], [], [], []
            for _ in range(b_sim):
                Z = rng.standard_normal((n, 30)) @ Lc.T
                ZA, ZB = Z[: n // 2], Z[n // 2 :]
                auA, aaA, alA, edA = build_corr_graph(ZA, tau)
                ebA = brandes_eb(auA)
                orcA = weighted_orc(30, aaA, alA, edA)
                R_orc = sorted(edA, key=lambda e: (orcA[e], e))[:3]
                R_eb = sorted(edA, key=lambda e: (-ebA[e], e))[:3]
                d_w, p_s, _, d_u = eval_p1_halfB(ZB, R_orc, R_eb, tau, rng, M_boot=59)
                drop_diffs.append(d_w)
                p_splits.append(p_s)
                drop_unws.append(d_u)

                if is_null:
                    auF, aaF, alF, edF = build_corr_graph(Z, tau)
                    orcF = weighted_orc(30, aaF, alF, edF)
                    R_orc_F = sorted(edF, key=lambda e: (orcF[e], e))[:3]
                    dsum_F = sum(len(auF[u]) + len(auF[v]) for u, v in R_orc_F)
                    l0_F = lam2_edges(30, aaF, [], unweighted=True)
                    obs_drop_F = l0_F - lam2_edges(30, aaF, R_orc_F, unweighted=True)
                    rnd_hits = 0
                    rnd_cnt = 0
                    for _ in range(800):
                        pick = [edF[int(idx)] for idx in rng.choice(len(edF), size=3, replace=False)]
                        if abs(sum(len(auF[u]) + len(auF[v]) for u, v in pick) - dsum_F) <= 6:
                            rnd_drop = l0_F - lam2_edges(30, aaF, pick, unweighted=True)
                            if rnd_drop >= obs_drop_F - 1e-12:
                                rnd_hits += 1
                            rnd_cnt += 1
                            if rnd_cnt >= 29:
                                break
                    p_unsplit_rands.append((rnd_hits + 1) / float(rnd_cnt + 1))

            key = f"{reg}__n{n}"
            if is_null:
                metrics = {
                    "split_drop_diff_mean": float(np.mean(drop_diffs)),
                    "split_drop_diff_sd": float(np.std(drop_diffs, ddof=0)),
                    "split_p_mean": float(np.mean(p_splits)),
                    "split_type1_rate": float(np.mean(np.array(p_splits) <= 0.05)),
                    "unsplit_rand_pass_rate": float(np.mean(np.array(p_unsplit_rands) <= 0.05)),
                }
            else:
                pwr = float(np.mean(np.array(p_splits) <= 0.05))
                metrics = {
                    "split_drop_diff_mean": float(np.mean(drop_diffs)),
                    "split_drop_diff_sd": float(np.std(drop_diffs, ddof=0)),
                    "split_power": pwr,
                    "unweighted_drop_diff_mean": float(np.mean(drop_unws)),
                    "unweighted_power": float(np.mean(np.array(drop_unws) > 0.05)),
                }
            sim_cells[key] = metrics
            if verbose:
                print(
                    f"[repro] {key} done in {time.time() - ts:.1f}s -> {metrics}",
                    file=sys.stderr,
                    flush=True,
                )

    if include_sheaf_conformal:
        adj_sh: list[set[int]] = [set() for _ in range(30)]
        for c0 in (0, 15):
            for i in range(c0, c0 + 15):
                for step in (1, 2, 3):
                    j = c0 + ((i - c0 + step) % 15)
                    adj_sh[i].add(j)
                    adj_sh[j].add(i)
        for u, v in [(0, 15), (3, 18), (6, 21), (9, 24), (12, 27)]:
            adj_sh[u].add(v)
            adj_sh[v].add(u)
        edges_sh = sorted((u, v) for u in range(30) for v in adj_sh[u] if u < v)
        R_so4 = np.array(
            [[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]], dtype=np.float64
        )
        mu_base = np.array([1.0, 0.5, -0.5, 0.3], dtype=np.float64)

        for reg, R_true, shift_v, is_null in (
            ("R0_Isotropic_Stalk", np.eye(4), 0.0, True),
            ("R2_Planted_Heterophilic_Od_Sheaf", R_so4, 0.4, False),
        ):
            for n in N_GRID:
                gains, ps = [], []
                for _ in range(b_sim):
                    f_lat = rng.standard_normal((n, 4)) * 0.8
                    Z = np.zeros((n, 30, 4), dtype=np.float64)
                    for u in range(15):
                        Z[:, u, :] = mu_base[None, :] + f_lat + rng.standard_normal((n, 4)) * 1.0
                    for v in range(15, 30):
                        Z[:, v, :] = (
                            R_true
                            @ (
                                mu_base[None, :]
                                + shift_v * np.array([1, -1, 1, -1])[None, :]
                                + f_lat
                            ).T
                        ).T + rng.standard_normal((n, 4)) * 1.0
                    ZA, ZB = Z[: n // 2], Z[n // 2 :]
                    O_map = procrustes_o4(ZA, edges_sh)
                    d_e, p_e, _ = eval_sheaf_halfB(ZB, edges_sh, O_map, rng, M_boot=30)
                    gains.append(d_e)
                    ps.append(p_e)
                key = f"{reg}__n{n}"
                sim_cells[key] = {
                    "sheaf_gain_mean": float(np.mean(gains)),
                    "sheaf_gain_sd": float(np.std(gains, ddof=0)),
                    ("sheaf_type1_rate" if is_null else "sheaf_power"): float(
                        np.mean(np.array(ps) <= 0.05)
                    ),
                }

        for reg, is_null in (("R0_Conformal_Null", True), ("R3_Planted_Topo_Conformal", False)):
            for n in N_GRID:
                dwms, ps_c = [], []
                for _ in range(b_sim):
                    M = (rng.random((n, 30)) < 0.25).astype(float)
                    tfeat = np.column_stack(
                        [
                            M[:, 0] * M[:, 15],
                            M[:, 1] * M[:, 16],
                            M[:, 2] * M[:, 17],
                            M[:, 3] * M[:, 18],
                            M.sum(1),
                        ]
                    )
                    X_bin = np.hstack([M, M.sum(1, keepdims=True)])
                    X_top = np.hstack([X_bin, tfeat])
                    y_lin = 0.8 * M[:, 0] + 0.6 * M[:, 15] + 0.5 * M[:, 1] + 0.4 * M[:, 2]
                    if is_null:
                        y = y_lin + rng.normal(0, 0.8, size=n)
                    else:
                        y = (
                            y_lin
                            + 1.4
                            * (M[:, 0] * M[:, 15] + M[:, 1] * M[:, 16] + M[:, 2] * M[:, 17])
                            + rng.normal(0, 0.6, size=n)
                        )
                    dwm, pc = eval_conformal_delta(X_bin, X_top, y)
                    dwms.append(dwm)
                    ps_c.append(pc)
                key = f"{reg}__n{n}"
                sim_cells[key] = {
                    "delta_wm_mean": float(np.mean(dwms)),
                    "delta_wm_sd": float(np.std(dwms, ddof=0)),
                    ("conformal_type1_rate" if is_null else "conformal_power"): float(
                        np.mean(np.array(ps_c) <= 0.05)
                    ),
                }

    gate = check_repro_tolerances(sim_cells)
    return {
        "mode": "reproduce_only",
        "protocol_file": PROTOCOL_REL,
        "protocol_specification_sha256": spec_sha,
        "human_outcomes_evaluated": 0,
        "seed": seed,
        "b_sim": b_sim,
        "n_grid": list(N_GRID),
        "f5_exact_unit_checks": f5,
        "simulated_cells": sim_cells,
        "repro_tolerances": REPRO_TOLERANCES,
        "repro_checks": gate["checks"],
        "repro_gate_pass": gate["repro_gate_pass"],
        "runtime_seconds": round(time.time() - t0, 2),
    }


# ---------------------------------------------------------------------------
# Registered Phase-2 Cohort Pipeline (P1, P2 descriptive, P3, BH-FDR)
# Only invoked under --run-registered --confirm-owner-authorized-holdout --repro-passed
# AFTER inline --reproduce-only passes all registered tolerances.
# ---------------------------------------------------------------------------
def _select_top30_panel_on_half_a(
    M_full: np.ndarray, gene_names: list[str], half_a: np.ndarray, k_genes: int = 30
) -> list[int]:
    """Select top-k most frequently altered genes strictly on Half A (no Half B leakage)."""
    freqs_a = M_full[half_a].mean(axis=0)
    ranked = sorted(range(len(gene_names)), key=lambda j: (-float(freqs_a[j]), gene_names[j]))
    return ranked[: min(k_genes, len(ranked))]


def compute_outside_panel_tmb(
    nonsyn_total: np.ndarray, C_full: np.ndarray, panel_cols: list[int]
) -> np.ndarray:
    """Compute non-circular log1p(nonsyn mutations strictly OUTSIDE the predictor panel) (03-2)."""
    panel_counts = C_full[:, panel_cols].sum(axis=1)
    outside = np.maximum(0.0, nonsyn_total - panel_counts)
    return np.log1p(outside)


def _eval_p1_registered_cohort(
    M_panel: np.ndarray,
    patient_ids: list[str],
    gene_names: list[str],
    seed: int,
    tau: float = 0.08,
    m_boot: int = BOOT_REGISTERED,
    b_null: int = 200,
) -> dict[str, Any]:
    """Run Test P1 (50/50 split ORC vs UnweightedEdgeBetweenness) on a single cohort."""
    half_a, half_b = split_half_indices(patient_ids)
    p = M_panel.shape[1]
    ZA, ZB = M_panel[half_a].astype(np.float64), M_panel[half_b].astype(np.float64)

    auA, aaA, alA, edA = build_corr_graph(ZA, tau)
    ebA = brandes_eb(auA)
    orcA = weighted_orc(p, aaA, alA, edA)
    R_orc = sorted(edA, key=lambda e: (orcA[e], e))[:3]
    R_eb = sorted(edA, key=lambda e: (-ebA[e], e))[:3]

    auB, aaB, alB, edB = build_corr_graph(ZB, tau)
    hodge_b = build_hodge_chain_complex(p, auB, edB)

    l0_w = lam2_edges(p, aaB, [], unweighted=False)
    d_orc_w = lam2_edges(p, aaB, R_orc, unweighted=False) - l0_w
    d_eb_w = lam2_edges(p, aaB, R_eb, unweighted=False) - l0_w
    obs_drop_diff = float(d_eb_w - d_orc_w)

    # Half B patient bootstrap (B=10,000 in registered mode) using fast exact Laplacian masks
    rng = np.random.default_rng(seed)
    nz = len(ZB)
    boot_diffs = np.empty(m_boot, dtype=np.float64)
    if set(R_orc) == set(R_eb):
        boot_diffs[:] = 0.0
        p_one = 0.5
        ci95 = [0.0, 0.0]
    else:
        mask_b = np.zeros((p, p), dtype=np.float64)
        for u in range(p):
            for v in aaB[u]:
                mask_b[u, v] = 1.0
        mask_eb = mask_b.copy()
        for u, v in R_eb:
            mask_eb[u, v] = 0.0
            mask_eb[v, u] = 0.0
        mask_orc = mask_b.copy()
        for u, v in R_orc:
            mask_orc[u, v] = 0.0
            mask_orc[v, u] = 0.0

        diag_idx = np.arange(p)
        for b in range(m_boot):
            bi = rng.integers(0, nz, size=nz)
            Zb = ZB[bi]
            Zc = Zb - np.mean(Zb, axis=0, keepdims=True)
            nm = np.linalg.norm(Zc, axis=0)
            dn = np.outer(nm, nm)
            with np.errstate(divide="ignore", invalid="ignore"):
                Rb = np.where(dn > 1e-12, np.abs((Zc.T @ Zc) / dn), 0.0)
            Rb = np.nan_to_num(Rb, nan=0.0, posinf=0.0, neginf=0.0)

            A_eb = Rb * mask_eb
            L_eb = -A_eb
            L_eb[diag_idx, diag_idx] = A_eb.sum(axis=1)
            l_eb = max(0.0, float(np.linalg.eigvalsh(L_eb)[1]))

            A_orc = Rb * mask_orc
            L_orc = -A_orc
            L_orc[diag_idx, diag_idx] = A_orc.sum(axis=1)
            l_orc = max(0.0, float(np.linalg.eigvalsh(L_orc)[1]))
            boot_diffs[b] = l_eb - l_orc

        p_one = float((1.0 + np.sum(boot_diffs <= 0.0)) / float(m_boot + 1))
        ci95 = [float(np.quantile(boot_diffs, 0.025)), float(np.quantile(boot_diffs, 0.975))]

    # Secondary 1: surviving-edge weighted-ORC shift on Half B
    orcB_orig = weighted_orc(p, aaB, alB, edB)
    surv_edges = [e for e in edB if e not in set(R_orc)]
    rset_orc = set(R_orc) | {(v, u) for u, v in R_orc}
    aaB_after = [{v: w for v, w in aaB[u].items() if (u, v) not in rset_orc} for u in range(p)]
    alB_after = [{v: l for v, l in alB[u].items() if (u, v) not in rset_orc} for u in range(p)]
    orcB_after = weighted_orc(p, aaB_after, alB_after, surv_edges)
    delta_surv_orc = (
        float(np.mean([orcB_after[e] - orcB_orig[e] for e in surv_edges])) if surv_edges else 0.0
    )

    # Secondary 2: B=200 degree-sum-matched random 3-edge null on Half B
    deg_sum_target = sum(len(auB[u]) + len(auB[v]) for u, v in R_orc)
    rnd_drops: list[float] = []
    if len(edB) >= 3:
        for tol in (0, 2, 4, 8, 16, 100):
            if len(rnd_drops) >= b_null:
                break
            for _ in range(b_null * 20):
                if len(rnd_drops) >= b_null:
                    break
                pick = [edB[int(i)] for i in rng.choice(len(edB), size=3, replace=False)]
                dsum = sum(len(auB[u]) + len(auB[v]) for u, v in pick)
                if abs(dsum - deg_sum_target) <= tol:
                    rnd_drops.append(l0_w - lam2_edges(p, aaB, pick, unweighted=False))
    obs_drop_orc = float(-d_orc_w)
    rnd_null_mean = float(np.mean(rnd_drops)) if rnd_drops else 0.0
    rnd_null_p = (
        float((1 + sum(1 for x in rnd_drops if x >= obs_drop_orc - 1e-12)) / float(len(rnd_drops) + 1))
        if rnd_drops
        else 1.0
    )

    return {
        "n_patients": len(patient_ids),
        "n_half_a": int(len(half_a)),
        "n_half_b": int(len(half_b)),
        "m_boot": m_boot,
        "panel_genes": gene_names,
        "selected_orc_edges_half_a": [[gene_names[u], gene_names[v]] for u, v in R_orc],
        "selected_eb_edges_half_a": [[gene_names[u], gene_names[v]] for u, v in R_eb],
        "lam2_half_b_orig": float(l0_w),
        "delta_lam2_orc_half_b": float(d_orc_w),
        "delta_lam2_eb_half_b": float(d_eb_w),
        "obs_drop_diff_orc_minus_eb": obs_drop_diff,
        "boot_se": float(np.std(boot_diffs, ddof=1)),
        "boot_ci95": ci95,
        "p_one_sided": p_one,
        "ci_lo_gt_0": bool(ci95[0] > 0.0),
        "secondary_delta_surv_orc_half_b": delta_surv_orc,
        "secondary_deg_matched_rnd_null": {
            "b_draws": len(rnd_drops),
            "obs_drop_orc": obs_drop_orc,
            "null_mean_drop": rnd_null_mean,
            "p_emp": rnd_null_p,
        },
        "hodge_half_b": {
            k: hodge_b[k]
            for k in (
                "n_vertices",
                "n_edges",
                "n_triangles",
                "planar_edge_bound",
                "non_planar",
                "hodge_b1_b2_max_abs",
                "beta_0",
                "beta_1",
            )
        },
    }


def _adjusted_rand_index(labels_true: np.ndarray, labels_pred: np.ndarray) -> float:
    """Exact Hubert-Arabie Adjusted Rand Index (pure NumPy)."""
    n = len(labels_true)
    if n < 2:
        return 0.0
    _, c_idx = np.unique(labels_true, return_inverse=True)
    _, k_idx = np.unique(labels_pred, return_inverse=True)
    nc, nk = int(c_idx.max()) + 1, int(k_idx.max()) + 1
    cont = np.zeros((nc, nk), dtype=np.float64)
    np.add.at(cont, (c_idx, k_idx), 1.0)

    def comb2(x: np.ndarray | float) -> Any:
        return x * (x - 1.0) * 0.5

    sum_ij = float(np.sum(comb2(cont)))
    sum_c = float(np.sum(comb2(cont.sum(axis=1))))
    sum_k = float(np.sum(comb2(cont.sum(axis=0))))
    tot = float(comb2(float(n)))
    if tot <= 0.0:
        return 0.0
    expected = (sum_c * sum_k) / tot
    max_idx = 0.5 * (sum_c + sum_k)
    denom = max_idx - expected
    if abs(denom) < 1e-12:
        return 0.0
    return float((sum_ij - expected) / denom)


def _auroc_1d(scores: np.ndarray, is_pos: np.ndarray) -> float:
    """Exact Mann-Whitney AUROC with ties counted 0.5."""
    yb = np.asarray(is_pos, dtype=bool)
    np_ = int(yb.sum())
    nn_ = len(yb) - np_
    if np_ == 0 or nn_ == 0:
        return 0.5
    r_sc = np.round(scores, 12)
    order = np.argsort(r_sc, kind="mergesort")
    s_sc = r_sc[order]
    diff = np.empty(len(s_sc), dtype=bool)
    diff[0] = True
    diff[1:] = s_sc[1:] != s_sc[:-1]
    starts = np.flatnonzero(diff)
    ends = np.empty_like(starts)
    ends[:-1] = starts[1:]
    ends[-1] = len(s_sc)
    ranks_sorted = np.repeat(0.5 * (starts + ends + 1.0), ends - starts)
    conc = float(ranks_sorted[yb[order]].sum()) - 0.5 * np_ * (np_ + 1.0)
    return conc / float(np_ * nn_)


def _fiedler_partition(
    n: int, edges: list[tuple[int, int]], edge_aff: dict[tuple[int, int], float]
) -> np.ndarray:
    """Binary partition by median of Fiedler eigenvector (2nd smallest eigenvector of Laplacian)."""
    L = np.zeros((n, n), dtype=np.float64)
    for u, v in edges:
        w = float(edge_aff.get((u, v), 0.0))
        if w > 0.0:
            L[u, u] += w
            L[v, v] += w
            L[u, v] -= w
            L[v, u] -= w
    _, vecs = np.linalg.eigh(L)
    v2 = vecs[:, 1]
    return (v2 >= float(np.median(v2))).astype(int)


def _eval_p2a_ricci_flow(
    X_samples: np.ndarray,
    group_labels: np.ndarray,
    n_steps: int = 15,
    cut_q: float = 0.20,
    k_nn: int = 8,
    step_size: float = 0.25,
    max_samples: int = 160,
) -> dict[str, Any]:
    """Descriptive P2a: RicciFlow_Cut - ExprDissim_Cut (boundary recall, AUROC, Fiedler ARI at q=20%)."""
    n_all = len(X_samples)
    if n_all < 16 or len(np.unique(group_labels)) < 2:
        return {"status": "SKIPPED_INSUFFICIENT_SAMPLES_OR_GROUPS"}

    if n_all > max_samples:
        order = sorted(range(n_all), key=lambda i: (int(group_labels[i]), i))
        pick = np.linspace(0, n_all - 1, max_samples, dtype=int)
        sub_idx = np.array([order[i] for i in pick], dtype=int)
        X_sub = X_samples[sub_idx]
        g_sub = group_labels[sub_idx]
    else:
        X_sub = X_samples
        g_sub = group_labels

    n = len(X_sub)
    mu = np.mean(X_sub, axis=0, keepdims=True)
    sd = np.maximum(np.std(X_sub, axis=0, keepdims=True), 1e-6)
    Xs = (X_sub - mu) / sd
    sq = np.sum(Xs * Xs, axis=1, keepdims=True)
    dmat = np.sqrt(np.maximum(0.0, sq + sq.T - 2.0 * (Xs @ Xs.T)))
    np.fill_diagonal(dmat, np.inf)

    k_eff = min(k_nn, n - 1)
    adj_u: list[set[int]] = [set() for _ in range(n)]
    for i in range(n):
        nbrs = np.argsort(dmat[i], kind="mergesort")[:k_eff]
        for j in nbrs:
            j_i = int(j)
            adj_u[i].add(j_i)
            adj_u[j_i].add(i)
    edges = sorted((u, v) for u in range(n) for v in adj_u[u] if u < v)
    if len(edges) < 5:
        return {"status": "SKIPPED_SPARSE_GRAPH"}

    raw_len = {e: max(float(dmat[e[0], e[1]]), 1e-4) for e in edges}
    is_bnd = np.array([g_sub[u] != g_sub[v] for u, v in edges], dtype=bool)
    n_bnd = int(is_bnd.sum())
    if n_bnd == 0 or n_bnd == len(edges):
        return {"status": "SKIPPED_NO_BOUNDARY_CONTRAST"}

    n_cut = max(1, int(round(cut_q * len(edges))))
    raw_scores = np.array([raw_len[e] for e in edges], dtype=np.float64)
    med_d = max(float(np.median(raw_scores)), 1e-4)

    # Plain baseline: ExprDissim_Cut
    ed_order = sorted(range(len(edges)), key=lambda i: (-raw_scores[i], edges[i]))
    ed_cut_set = set(ed_order[:n_cut])
    ed_bnd_recall = float(sum(1 for i in ed_cut_set if is_bnd[i]) / float(n_bnd))
    ed_bnd_auroc = float(_auroc_1d(raw_scores, is_bnd))
    ed_keep_edges = [edges[i] for i in range(len(edges)) if i not in ed_cut_set]
    ed_keep_aff = {e: math.exp(-raw_len[e] / med_d) for e in ed_keep_edges}
    ed_fiedler_ari = float(_adjusted_rand_index(g_sub, _fiedler_partition(n, ed_keep_edges, ed_keep_aff)))

    # Geometric method: Discrete Ricci Flow + Surgery (constant total-weight renormalization)
    w_len = dict(raw_len)
    w_init_sum = float(sum(w_len.values()))
    max_weight_drift = 0.0
    for _ in range(n_steps):
        adj_len_cur: list[dict[int, float]] = [{} for _ in range(n)]
        adj_aff_cur: list[dict[int, float]] = [{} for _ in range(n)]
        for (u, v), l_val in w_len.items():
            adj_len_cur[u][v] = adj_len_cur[v][u] = l_val
            aff_val = 1.0 / max(l_val, 1e-6)
            adj_aff_cur[u][v] = adj_aff_cur[v][u] = aff_val
        orc = weighted_orc(n, adj_aff_cur, adj_len_cur, edges, idleness=0.5, scale=10000)
        for e in edges:
            w_len[e] = max(1e-6, w_len[e] * (1.0 - step_size * orc[e]))
        cur_sum = float(sum(w_len.values()))
        scale_f = w_init_sum / max(cur_sum, 1e-12)
        for e in edges:
            w_len[e] *= scale_f
        max_weight_drift = max(max_weight_drift, abs(float(sum(w_len.values())) - w_init_sum))

    rf_scores = np.array([w_len[e] for e in edges], dtype=np.float64)
    rf_order = sorted(range(len(edges)), key=lambda i: (-rf_scores[i], edges[i]))
    rf_cut_set = set(rf_order[:n_cut])
    rf_bnd_recall = float(sum(1 for i in rf_cut_set if is_bnd[i]) / float(n_bnd))
    rf_bnd_auroc = float(_auroc_1d(rf_scores, is_bnd))
    rf_keep_edges = [edges[i] for i in range(len(edges)) if i not in rf_cut_set]
    rf_med = max(float(np.median(rf_scores)), 1e-4)
    rf_keep_aff = {e: math.exp(-w_len[e] / rf_med) for e in rf_keep_edges}
    rf_fiedler_ari = float(_adjusted_rand_index(g_sub, _fiedler_partition(n, rf_keep_edges, rf_keep_aff)))

    return {
        "n_samples_flow": n,
        "n_edges": len(edges),
        "n_boundary_edges": n_bnd,
        "n_steps": n_steps,
        "cut_q": cut_q,
        "n_cut_edges": n_cut,
        "max_weight_drift": float(max_weight_drift),
        "ed_bnd_recall": ed_bnd_recall,
        "rf_bnd_recall": rf_bnd_recall,
        "delta_bnd_recall_rf_minus_ed": float(rf_bnd_recall - ed_bnd_recall),
        "ed_bnd_auroc": ed_bnd_auroc,
        "rf_bnd_auroc": rf_bnd_auroc,
        "delta_bnd_auroc_rf_minus_ed": float(rf_bnd_auroc - ed_bnd_auroc),
        "ed_fiedler_ari": ed_fiedler_ari,
        "rf_fiedler_ari": rf_fiedler_ari,
        "delta_fiedler_ari_rf_minus_ed": float(rf_fiedler_ari - ed_fiedler_ari),
    }


def _eval_p2b_sheaf_k3(
    Z_A: np.ndarray,
    Z_B: np.ndarray,
    edges: list[tuple[int, int]],
    O_map: dict[tuple[int, int], np.ndarray],
    rng: np.random.Generator,
    m_boot: int = 200,
    k_steps: int = 3,
    alpha_diff: float = 0.25,
    group_labels_b: np.ndarray | None = None,
) -> dict[str, Any]:
    """Descriptive P2b: O(d) Sheaf vs Scalar Laplacian (E_lap - E_sheaf AND K=3 diffusion contrast)."""
    d_e, p_e, se_e = eval_sheaf_halfB(Z_B, edges, O_map, rng, M_boot=m_boot)
    p_nodes, d_stalk = Z_B.shape[1], Z_B.shape[2]
    max_orth_err = (
        max(float(np.max(np.abs(O.T @ O - np.eye(d_stalk)))) for O in O_map.values())
        if O_map
        else 0.0
    )

    adj: list[list[int]] = [[] for _ in range(p_nodes)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    def diffuse_k(X_init: np.ndarray, use_sheaf: bool) -> np.ndarray:
        X = X_init.copy()
        for _ in range(k_steps):
            X_next = X.copy()
            for u in range(p_nodes):
                nbrs = adj[u]
                if not nbrs:
                    continue
                acc = np.zeros(d_stalk, dtype=np.float64)
                for v in nbrs:
                    xv = (O_map[(u, v)] @ X[v]) if use_sheaf else X[v]
                    acc += xv - X[u]
                X_next[u] = X[u] + alpha_diff * (acc / float(len(nbrs)))
            X = X_next
        return X

    X0 = Z_B.mean(axis=0)
    X_scal_k3 = diffuse_k(X0, use_sheaf=False)
    X_shf_k3 = diffuse_k(X0, use_sheaf=True)

    e_lap_k3 = float(np.mean([np.sum((X_scal_k3[u] - X_scal_k3[v]) ** 2) for u, v in edges]))
    e_shf_k3 = float(np.mean([np.sum((X_shf_k3[u] - O_map[(u, v)] @ X_shf_k3[v]) ** 2) for u, v in edges]))

    # Contrast ratio after K=3 diffusion (2-group sample contrast if available, else Fiedler node communities)
    contrast_mode = "fiedler_node_community"
    if group_labels_b is not None and len(group_labels_b) == len(Z_B):
        uniq_g = sorted(set(int(x) for x in group_labels_b if int(x) >= 0))
        if len(uniq_g) >= 2:
            m0 = group_labels_b == uniq_g[0]
            m1 = group_labels_b == uniq_g[1]
            if int(m0.sum()) >= 5 and int(m1.sum()) >= 5:
                contrast_mode = "half_b_two_group_stalk_contrast"
                Xg0, Xg1 = Z_B[m0].mean(axis=0), Z_B[m1].mean(axis=0)
                disp = max(float(np.sqrt(np.mean((Z_B - X0[None, :, :]) ** 2))), 1e-8)
                raw_ratio = float(np.sqrt(np.mean((Xg0 - Xg1) ** 2)) / disp)
                scal_k3_ratio = float(
                    np.sqrt(np.mean((diffuse_k(Xg0, False) - diffuse_k(Xg1, False)) ** 2)) / disp
                )
                shf_k3_ratio = float(
                    np.sqrt(np.mean((diffuse_k(Xg0, True) - diffuse_k(Xg1, True)) ** 2)) / disp
                )
    if contrast_mode == "fiedler_node_community":
        part = _fiedler_partition(p_nodes, edges, {e: 1.0 for e in edges})

        def _comm_ratio(X_arr: np.ndarray) -> float:
            inter = [float(np.sum((X_arr[u] - X_arr[v]) ** 2)) for u, v in edges if part[u] != part[v]]
            intra = [float(np.sum((X_arr[u] - X_arr[v]) ** 2)) for u, v in edges if part[u] == part[v]]
            if not inter or not intra:
                return 1.0
            return float(np.mean(inter) / max(float(np.mean(intra)), 1e-8))

        raw_ratio = _comm_ratio(X0)
        scal_k3_ratio = _comm_ratio(X_scal_k3)
        shf_k3_ratio = _comm_ratio(X_shf_k3)

    return {
        "n_edges": len(edges),
        "k_steps": k_steps,
        "alpha_diff": alpha_diff,
        "max_orth_err": float(max_orth_err),
        "e_lap_minus_e_sheaf_half_b": float(d_e),
        "se": float(se_e),
        "p_one_sided": float(p_e),
        "e_lap_k3": e_lap_k3,
        "e_shf_k3": e_shf_k3,
        "k3_energy_delta_lap_minus_sheaf": float(e_lap_k3 - e_shf_k3),
        "k3_contrast_mode": contrast_mode,
        "raw_ratio": float(raw_ratio),
        "scalar_k3_ratio": float(scal_k3_ratio),
        "sheaf_k3_ratio": float(shf_k3_ratio),
        "k3_contrast_sheaf_minus_scalar": float(shf_k3_ratio - scal_k3_ratio),
    }


def _sample_ll16_matched_panel(
    freqs: np.ndarray,
    panel_cols: list[int],
    donor_cols: list[int],
    rng: np.random.Generator,
) -> list[int]:
    """Sample a frequency-bin-matched random panel with ZERO duplicate genes and ZERO panel overlap."""
    k_panel = len(panel_cols)
    panel_set = set(panel_cols)
    eligible_all = sorted(set(panel_cols) | set(donor_cols))
    qs = np.quantile(freqs[eligible_all], np.linspace(0.0, 1.0, 6))
    qs[0] = -1.0
    qs[-1] = 2.0
    bins = [[j for j in donor_cols if qs[b] < freqs[j] <= qs[b + 1]] for b in range(5)]
    targets = [sum(1 for j in panel_cols if qs[b] < freqs[j] <= qs[b + 1]) for b in range(5)]

    picked_set: set[int] = set()
    pick: list[int] = []
    for b in range(5):
        need = targets[b]
        if need <= 0:
            continue
        avail_bin = [j for j in bins[b] if j not in picked_set]
        if len(avail_bin) >= need:
            chosen = rng.choice(avail_bin, size=need, replace=False).tolist()
        else:
            chosen = list(avail_bin)
            rem_need = need - len(chosen)
            avail_fb = [j for j in donor_cols if j not in picked_set and j not in set(chosen)]
            if rem_need > 0:
                chosen.extend(rng.choice(avail_fb, size=rem_need, replace=False).tolist())
        pick.extend(chosen)
        picked_set.update(chosen)

    if len(pick) < k_panel:
        rem = [j for j in donor_cols if j not in picked_set]
        extra = rng.choice(rem, size=k_panel - len(pick), replace=False).tolist()
        pick.extend(extra)
        picked_set.update(extra)

    if len(pick) != k_panel or len(picked_set) != k_panel or (picked_set & panel_set):
        raise RefusalError("P2c matched random panel violated uniqueness or disjointness invariant")
    return pick


def _eval_p2_descriptive(
    M_full: np.ndarray,
    panel_cols: list[int],
    patient_ids: list[str],
    obs_drop_orc: float,
    tau: float,
    seed: int,
    expr_matrix: np.ndarray | None = None,
    expr_sample_matrix: np.ndarray | None = None,
    expr_sample_groups: np.ndarray | None = None,
    sample_groups: np.ndarray | None = None,
    b_null: int = 200,
) -> dict[str, Any]:
    """Descriptive Test P2: P2a RicciFlow vs ExprDissim, P2b O(d) Sheaf+K=3, P2c LL-16 matched panels."""
    half_a, half_b = split_half_indices(patient_ids)
    n_all_genes = M_full.shape[1]
    k_panel = len(panel_cols)
    rng = np.random.default_rng(seed + 202)
    out: dict[str, Any] = {}

    # P2a: RicciFlow_Cut - ExprDissim_Cut on sample-level expression matrix
    p2a_groups = expr_sample_groups if expr_sample_groups is not None else sample_groups
    if (
        expr_sample_matrix is not None
        and p2a_groups is not None
        and len(expr_sample_matrix) == len(p2a_groups)
    ):
        out["p2a_ricci_flow_vs_expr_dissim"] = _eval_p2a_ricci_flow(
            expr_sample_matrix, p2a_groups, n_steps=15, cut_q=0.20, k_nn=8
        )
    else:
        out["p2a_ricci_flow_vs_expr_dissim"] = {"status": "NO_SAMPLE_EXPRESSION_MODALITY"}

    # P2b: O(d) Procrustes Sheaf vs Scalar Laplacian + K=3 diffusion contrast
    if expr_matrix is not None and expr_matrix.ndim == 3 and expr_matrix.shape[0] == len(patient_ids):
        ZA_s, ZB_s = expr_matrix[half_a], expr_matrix[half_b]
        _, _, _, ed_s = build_corr_graph(ZA_s.mean(axis=2), tau)
        O_map = procrustes_o4(ZA_s, ed_s)
        grp_b = sample_groups[half_b] if (sample_groups is not None and len(sample_groups) == len(patient_ids)) else None
        out["p2b_sheaf_vs_scalar"] = _eval_p2b_sheaf_k3(
            ZA_s, ZB_s, ed_s, O_map, rng, m_boot=200, k_steps=3, alpha_diff=0.25, group_labels_b=grp_b
        )
    else:
        out["p2b_sheaf_vs_scalar"] = {"status": "NO_MULTIOMIC_STALK_MATRIX"}

    # P2c: LL-16 alteration-frequency-matched random 30-gene panels (zero duplicate columns)
    freqs = M_full[half_a].mean(axis=0)
    panel_set = set(panel_cols)
    donor_cols = [j for j in range(n_all_genes) if j not in panel_set and freqs[j] > 0.0]
    if len(donor_cols) >= k_panel:
        null_drops: list[float] = []
        for _ in range(b_null):
            pick = _sample_ll16_matched_panel(freqs, panel_cols, donor_cols, rng)
            ZA_r = M_full[half_a][:, pick].astype(np.float64)
            ZB_r = M_full[half_b][:, pick].astype(np.float64)
            _, aaA, alA, edA = build_corr_graph(ZA_r, tau)
            orcA = weighted_orc(len(pick), aaA, alA, edA)
            R_orc_r = sorted(edA, key=lambda e: (orcA[e], e))[:3]
            _, aaB, _, _ = build_corr_graph(ZB_r, tau)
            l0_r = lam2_edges(len(pick), aaB, [], unweighted=False)
            null_drops.append(l0_r - lam2_edges(len(pick), aaB, R_orc_r, unweighted=False))
        mu_null = float(np.mean(null_drops))
        sd_null = float(np.std(null_drops, ddof=0))
        rk = 1 + sum(1 for x in null_drops if x >= obs_drop_orc - 1e-12)
        share_pct = (100.0 * mu_null / obs_drop_orc) if abs(obs_drop_orc) > 1e-12 else 0.0
        out["p2c_ll16_random_30gene_panel"] = {
            "b_draws": b_null,
            "obs_drop_orc": float(obs_drop_orc),
            "null_mean": mu_null,
            "null_sd": sd_null,
            "p_emp": float(rk / float(b_null + 1)),
            "matched_null_share_pct": float(share_pct),
            "flag_335_ge50": "FLAG_GE50" if share_pct >= 50.0 else "OK_LT50",
        }
    else:
        out["p2c_ll16_random_30gene_panel"] = {"status": "SKIPPED_INSUFFICIENT_DONOR_GENES"}
    return out


def evaluate_cohort_phase2(
    cohort_id: str,
    M_full: np.ndarray,
    all_gene_names: list[str],
    patient_ids: list[str],
    y_tmb: np.ndarray | None = None,
    seed: int = SEED,
    tau: float = 0.08,
    m_boot: int = BOOT_REGISTERED,
    b_null: int = 200,
    expr_stalks: np.ndarray | None = None,
    expr_sample_matrix: np.ndarray | None = None,
    expr_sample_groups: np.ndarray | None = None,
    sample_groups: np.ndarray | None = None,
    nonsyn_total: np.ndarray | None = None,
    C_full: np.ndarray | None = None,
    mrna_full: np.ndarray | None = None,
    cna_full: np.ndarray | None = None,
) -> dict[str, Any]:
    """Run complete Phase-2 evaluation (P1, P2 descriptive, inductive non-circular P3) on one cohort."""
    half_a, _ = split_half_indices(patient_ids)
    panel_cols = _select_top30_panel_on_half_a(M_full, all_gene_names, half_a, k_genes=30)
    panel_names = [all_gene_names[j] for j in panel_cols]
    M_panel = M_full[:, panel_cols].astype(np.float64)

    # Non-circular target: exclude all 30 predictor panel genes from y_tmb whenever count matrix supplied
    if nonsyn_total is not None and C_full is not None:
        y_target = compute_outside_panel_tmb(nonsyn_total, C_full, panel_cols)
        target_def = "log1p(nonsyn_mutations_outside_30gene_panel)"
    elif y_tmb is not None:
        y_target = np.asarray(y_tmb, dtype=np.float64)
        target_def = "caller_supplied_y_tmb"
    else:
        raise RefusalError("evaluate_cohort_phase2 requires (nonsyn_total, C_full) or y_tmb")

    # Assemble 4-D multi-omic stalks for Half-A selected panel if mRNA/CNA arrays provided
    stalks_use = expr_stalks
    if stalks_use is None and mrna_full is not None:
        mrna_p = np.nan_to_num(mrna_full[:, panel_cols], nan=0.0)
        cna_p = (
            np.nan_to_num(cna_full[:, panel_cols], nan=0.0) / 2.0
            if cna_full is not None
            else np.zeros_like(mrna_p)
        )
        stalks_use = np.stack([M_panel, cna_p, mrna_p, np.abs(mrna_p)], axis=2)

    print(f"[stage] {cohort_id}: P1 start", flush=True)
    p1 = _eval_p1_registered_cohort(
        M_panel, patient_ids, panel_names, seed=seed, tau=tau, m_boot=m_boot, b_null=b_null
    )
    print(f"[stage] {cohort_id}: P1 done, P3 start", flush=True)
    p3 = eval_conformal_registered(
        M_panel, y_target, tau=tau, seed=seed + 303, n_boot=m_boot, alpha_grid=ALPHA_GRID_REG
    )
    p3["target_definition"] = target_def
    print(f"[stage] {cohort_id}: P3 done, P2 start", flush=True)
    p2 = _eval_p2_descriptive(
        M_full,
        panel_cols,
        patient_ids,
        obs_drop_orc=p1["secondary_deg_matched_rnd_null"]["obs_drop_orc"],
        tau=tau,
        seed=seed,
        expr_matrix=stalks_use,
        expr_sample_matrix=expr_sample_matrix,
        expr_sample_groups=expr_sample_groups,
        sample_groups=sample_groups,
        b_null=b_null,
    )
    return {
        "cohort_id": cohort_id,
        "n_patients": len(patient_ids),
        "test_p1": p1,
        "test_p2_descriptive": p2,
        "test_p3": p3,
    }


def _resolve_sequenced_sample_list_id(study_id: str, sample_lists: list[dict[str, Any]]) -> str:
    """Resolve cBioPortal sequenced sample list ID; fail closed if absent."""
    preferred = f"{study_id}_sequenced"
    for sl in sample_lists:
        if sl.get("sampleListId") == preferred:
            return preferred
    for sl in sample_lists:
        if sl.get("category") == "all_cases_with_mutation_data" and sl.get("sampleListId"):
            return str(sl["sampleListId"])
    raise RefusalError(
        f"Study {study_id} lacks a sequenced sample list ({preferred} or all_cases_with_mutation_data)"
    )


def _dedup_sequenced_patients(
    samples: list[dict[str, Any]], sequenced_sids: set[str]
) -> tuple[list[str], list[str]]:
    """Filter strictly to sequenced sampleIds BEFORE deterministic 1-sample-per-patient dedup."""
    if not sequenced_sids:
        raise RefusalError("Empty sequenced sample ID list; refusing to build cohort")
    filtered = [s for s in samples if s.get("sampleId") in sequenced_sids]
    if not filtered:
        raise RefusalError("Zero study samples matched the sequenced sample list")
    by_pat: dict[str, str] = {}
    for s in sorted(filtered, key=lambda x: (x["patientId"], x["sampleId"])):
        by_pat.setdefault(s["patientId"], s["sampleId"])
    patient_ids = sorted(by_pat)
    sample_ids = [by_pat[p] for p in patient_ids]
    return patient_ids, sample_ids


def _fetch_cbioportal_cohort(study_id: str) -> dict[str, Any]:
    """Fetch sequenced patient mutations (+ multi-omic mRNA/CNA for bll_target_gdc) strictly in --run-registered."""
    sample_lists = _http_get_json(f"{CBIO_API}/studies/{study_id}/sample-lists")
    sl_id = _resolve_sequenced_sample_list_id(study_id, sample_lists)
    seq_ids_raw = _http_get_json(f"{CBIO_API}/sample-lists/{sl_id}/sample-ids")
    sequenced_sids = set(str(x) for x in seq_ids_raw)

    samples = _http_get_json(f"{CBIO_API}/studies/{study_id}/samples?pageSize=20000")
    patient_ids, sample_ids = _dedup_sequenced_patients(samples, sequenced_sids)
    sid_to_row = {sid: i for i, sid in enumerate(sample_ids)}

    profiles = _http_get_json(f"{CBIO_API}/studies/{study_id}/molecular-profiles")
    mut_prof = next(
        (p["molecularProfileId"] for p in profiles if p.get("molecularAlterationType") == "MUTATION_EXTENDED"),
        f"{study_id}_mutations",
    )

    muts: list[dict[str, Any]] = []
    batch_sz = 400
    for start in range(0, len(sample_ids), batch_sz):
        chunk = sample_ids[start : start + batch_sz]
        resp = _http_post_json(
            f"{CBIO_API}/molecular-profiles/{mut_prof}/mutations/fetch?projection=DETAILED",
            {"sampleIds": chunk},
        )
        muts.extend(resp)

    gene_pat_counts: dict[str, int] = {}
    nonsyn_total = np.zeros(len(patient_ids), dtype=np.float64)
    per_row_gene_counts: list[dict[str, int]] = [{} for _ in range(len(patient_ids))]
    for m in muts:
        sid = m.get("sampleId")
        if sid not in sid_to_row:
            continue
        if m.get("mutationType") in SILENT_CLASSES:
            continue
        ri = sid_to_row[sid]
        nonsyn_total[ri] += 1.0
        gene_obj = m.get("gene") or {}
        sym = gene_obj.get("hugoGeneSymbol")
        if sym:
            per_row_gene_counts[ri][sym] = per_row_gene_counts[ri].get(sym, 0) + 1
    for gmap in per_row_gene_counts:
        for sym in gmap:
            gene_pat_counts[sym] = gene_pat_counts.get(sym, 0) + 1

    all_genes = [
        g for g, _ in sorted(gene_pat_counts.items(), key=lambda kv: (-kv[1], kv[0]))[:500]
    ]
    g2c = {g: j for j, g in enumerate(all_genes)}
    M_full = np.zeros((len(patient_ids), len(all_genes)), dtype=np.float64)
    C_full = np.zeros((len(patient_ids), len(all_genes)), dtype=np.float64)
    for ri, gmap in enumerate(per_row_gene_counts):
        for sym, cnt in gmap.items():
            if sym in g2c:
                M_full[ri, g2c[sym]] = 1.0
                C_full[ri, g2c[sym]] = float(cnt)

    mrna_full: np.ndarray | None = None
    cna_full: np.ndarray | None = None
    expr_sample_matrix: np.ndarray | None = None
    expr_sample_groups: np.ndarray | None = None
    sample_groups: np.ndarray | None = None

    # Multi-omic mRNA + CNA stalk fetch for bll_target_gdc (or any study with mRNA profile)
    prof_ids = {p["molecularProfileId"] for p in profiles}
    mrna_prof = next(
        (
            cand
            for cand in (
                f"{study_id}_mrna_seq_tpm_Zscores",
                f"{study_id}_mrna_seq_fpkm_Zscores",
                f"{study_id}_rna_seq_mrna",
            )
            if cand in prof_ids
        ),
        None,
    )
    cna_prof = f"{study_id}_cna" if f"{study_id}_cna" in prof_ids else None
    if mrna_prof is not None and all_genes:
        ginfo = _http_post_json(
            f"{CBIO_API}/genes/fetch?geneIdType=HUGO_GENE_SYMBOL", all_genes[:120]
        )
        eid_to_col = {
            int(g["entrezGeneId"]): g2c[g["hugoGeneSymbol"]]
            for g in ginfo
            if g.get("hugoGeneSymbol") in g2c
        }
        eids = sorted(eid_to_col)
        mrna_full = np.full((len(patient_ids), len(all_genes)), np.nan, dtype=np.float64)
        for start in range(0, len(sample_ids), batch_sz):
            chunk = sample_ids[start : start + batch_sz]
            rows_m = _http_post_json(
                f"{CBIO_API}/molecular-profiles/{mrna_prof}/molecular-data/fetch?projection=SUMMARY",
                {"sampleIds": chunk, "entrezGeneIds": eids},
            )
            for r in rows_m:
                sid = r.get("sampleId")
                val = r.get("value")
                col = eid_to_col.get(int(r.get("entrezGeneId", -1)))
                if sid in sid_to_row and col is not None and val is not None:
                    fv = float(val)
                    if math.isfinite(fv):
                        mrna_full[sid_to_row[sid], col] = fv
        if cna_prof is not None:
            cna_full = np.zeros((len(patient_ids), len(all_genes)), dtype=np.float64)
            for start in range(0, len(sample_ids), batch_sz):
                chunk = sample_ids[start : start + batch_sz]
                rows_c = _http_post_json(
                    f"{CBIO_API}/molecular-profiles/{cna_prof}/discrete-copy-number/fetch?projection=SUMMARY",
                    {"sampleIds": chunk, "entrezGeneIds": eids},
                )
                for r in rows_c:
                    sid = r.get("sampleId")
                    alt = r.get("alteration")
                    col = eid_to_col.get(int(r.get("entrezGeneId", -1)))
                    if sid in sid_to_row and col is not None and alt is not None:
                        cna_full[sid_to_row[sid], col] = float(alt)

        # Build sample-level expression matrix & deterministic binary group labels for P2a/P2b
        sub_cols = sorted(set(eid_to_col.values()))
        M_expr = mrna_full[:, sub_cols]
        valid_rows = np.sum(np.isfinite(M_expr), axis=1) >= max(5, len(sub_cols) // 4)
        if int(valid_rows.sum()) >= 20:
            X_ex = np.nan_to_num(M_expr[valid_rows], nan=0.0)
            Xc = X_ex - X_ex.mean(axis=0, keepdims=True)
            U, _, _ = np.linalg.svd(Xc, full_matrices=False)
            pc1 = U[:, 0]
            grp_valid = (pc1 >= float(np.median(pc1))).astype(int)
            expr_sample_matrix = X_ex
            expr_sample_groups = grp_valid
            sample_groups = np.full(len(patient_ids), -1, dtype=int)
            sample_groups[valid_rows] = grp_valid

    return {
        "sequenced_sample_list_id": sl_id,
        "n_sequenced_sids": len(sequenced_sids),
        "M_full": M_full,
        "C_full": C_full,
        "nonsyn_total": nonsyn_total,
        "all_genes": all_genes,
        "patient_ids": patient_ids,
        "mrna_full": mrna_full,
        "cna_full": cna_full,
        "expr_sample_matrix": expr_sample_matrix,
        "expr_sample_groups": expr_sample_groups,
        "sample_groups": sample_groups,
    }


def enforce_registered_guard(confirm_owner: bool, repro_passed_flag: bool) -> None:
    """Refuse --run-registered unless BOTH explicit owner authorization and --repro-passed are set."""
    missing = []
    if not confirm_owner:
        missing.append("--confirm-owner-authorized-holdout")
    if not repro_passed_flag:
        missing.append("--repro-passed")
    if missing:
        raise RefusalError(
            "REFUSED --run-registered: missing required safety flag(s): "
            + ", ".join(missing)
            + ". Run --reproduce-only first and re-run with "
            "--run-registered --confirm-owner-authorized-holdout --repro-passed "
            "(inline reproduction gate will also execute before any cohort query)."
        )


def run_registered_phase2(
    confirm_owner: bool,
    repro_passed_flag: bool,
    repro_runner: Any = None,
    cohort_fetcher: Any = None,
    m_boot: int = BOOT_REGISTERED,
) -> dict[str, Any]:
    """Execute registered Phase-2 on the 3 cohorts ONLY after authorization & reproduction gate."""
    enforce_registered_guard(confirm_owner, repro_passed_flag)
    spec_sha = verify_protocol_spec_on_disk()

    repro_fn = repro_runner if repro_runner is not None else run_reproduce_only
    repro_res = repro_fn()
    if not repro_res.get("repro_gate_pass", False):
        raise RefusalError(
            "ABORTED --run-registered: inline --reproduce-only gate FAILED registered tolerances. "
            "Zero human cohort outcomes were queried or evaluated."
        )

    fetch_fn = cohort_fetcher if cohort_fetcher is not None else _fetch_cbioportal_cohort
    cohort_results: dict[str, Any] = {}
    primary_tests: list[dict[str, Any]] = []

    for ci, sid in enumerate(TARGET_COHORTS):
        _t_cohort = time.time()
        print(f"[run] {sid}: fetching", flush=True)
        cdata = fetch_fn(sid)
        print(f"[run] {sid}: fetched {len(cdata['patient_ids'])} patients in {time.time() - _t_cohort:.0f}s; evaluating", flush=True)
        FLOW_FALLBACKS.clear()
        cres = evaluate_cohort_phase2(
            sid,
            M_full=cdata["M_full"],
            all_gene_names=cdata["all_genes"],
            patient_ids=cdata["patient_ids"],
            nonsyn_total=cdata["nonsyn_total"],
            C_full=cdata["C_full"],
            mrna_full=cdata.get("mrna_full"),
            cna_full=cdata.get("cna_full"),
            expr_sample_matrix=cdata.get("expr_sample_matrix"),
            expr_sample_groups=cdata.get("expr_sample_groups"),
            sample_groups=cdata.get("sample_groups"),
            seed=SEED + 1000 * (ci + 1),
            m_boot=m_boot,
        )
        cres["sequenced_sample_list_id"] = cdata.get("sequenced_sample_list_id")
        cres["flow_fallbacks"] = [dict(x) for x in FLOW_FALLBACKS]
        print(
            f"[run] {sid}: done in {time.time() - _t_cohort:.0f}s; "
            f"integer-cost fallbacks in weighted_orc: {len(FLOW_FALLBACKS)}",
            flush=True,
        )
        cohort_results[sid] = cres
        if PARTIAL_OUT:
            Path(PARTIAL_OUT).write_text(
                json.dumps({"cohorts_done": list(cohort_results), "cohorts": cohort_results}, indent=2) + "\n",
                encoding="utf-8",
            )
        primary_tests.append(
            {
                "test_id": f"{sid}__P1",
                "cohort_id": sid,
                "arm": "P1",
                "p_one_sided": cres["test_p1"]["p_one_sided"],
                "ci_excludes_zero": cres["test_p1"]["ci_lo_gt_0"],
                "extra_condition": True,
            }
        )
        p3 = cres["test_p3"]
        primary_tests.append(
            {
                "test_id": f"{sid}__P3",
                "cohort_id": sid,
                "arm": "P3",
                "p_one_sided": p3["p_one_boot"],
                "ci_excludes_zero": p3["ci_hi_lt_0"],
                "extra_condition": bool(
                    p3["bracket_ok"] and p3["grid_monotone_ok"] and p3["winkler_improved"]
                ),
            }
        )

    qvals = bh_fdr([t["p_one_sided"] for t in primary_tests])
    for t, qv in zip(primary_tests, qvals):
        t["bh_q"] = float(qv)
        t["pass_primary"] = bool(
            t["p_one_sided"] <= 0.05
            and qv <= 0.05
            and t["ci_excludes_zero"]
            and t["extra_condition"]
        )

    return {
        "mode": "run_registered",
        "protocol_file": PROTOCOL_REL,
        "protocol_specification_sha256": spec_sha,
        "inline_repro_gate_pass": True,
        "inline_repro_checks": repro_res["repro_checks"],
        "cohorts": cohort_results,
        "primary_family_bh_fdr": primary_tests,
        "n_primary_pass": int(sum(1 for t in primary_tests if t["pass_primary"])),
        "n_primary_total": len(primary_tests),
    }


# ---------------------------------------------------------------------------
# Fast Deterministic Offline Self-Test (>= 8 assertions, ZERO network calls)
# ---------------------------------------------------------------------------
def selftest() -> int:
    results: list[bool] = []

    def ck(name: str, cond: bool, detail: Any = "") -> None:
        results.append(bool(cond))
        print(f"{'PASS' if cond else 'FAIL'}  {name:72s} {'' if cond else detail}")

    # 1. Protocol spec SHA-256 parity
    sha = verify_protocol_spec_on_disk()
    ck("protocol spec SHA-256 matches registered 22cc2dcc...", sha == PROTOCOL_SPEC_SHA256, sha)

    # 2. Exact F5 curvature checks (C4, K4, Z4x4, Z5x5)
    f5 = run_f5_unit_checks()
    ck(
        "F5 exact curvature checks: C4 BF=1, C4 ORC=0.5, T4=0.5, T5=0, K4=2/3",
        f5["max_abs_error"] < 1e-12,
        f5,
    )

    # 3. Brandes edge betweenness & Laplacian lam2 bridge disconnection
    c4 = [{1, 3}, {0, 2}, {1, 3}, {0, 2}]
    eb_c4 = brandes_eb(c4)
    p4 = [{1}, {0, 2}, {1, 3}, {2}]
    eb_p4 = brandes_eb(p4)
    k4_aff = [{v: 1.0 for v in range(4) if v != u} for u in range(4)]
    p4_aff = [{v: 1.0 for v in s} for s in p4]
    ck(
        "Brandes EB exact on C4/P4 and lam2 drops to 0 when bridge edge cut",
        all(abs(v - 2.0) < 1e-12 for v in eb_c4.values())
        and abs(eb_p4[(1, 2)] - 4.0) < 1e-12
        and abs(lam2_edges(4, k4_aff, []) - 4.0) < 1e-12
        and lam2_edges(4, p4_aff, [(1, 2)]) < 1e-12,
        (eb_c4, eb_p4),
    )

    # 4. Hodge chain-complex invariants: B1 @ B2 == 0, L1 PSD, exact Betti numbers
    c4_e = [(0, 1), (0, 3), (1, 2), (2, 3)]
    k4_adj = [{1, 2, 3}, {0, 2, 3}, {0, 1, 3}, {0, 1, 2}]
    k4_e = [(u, v) for u in range(4) for v in range(u + 1, 4)]
    k5_adj = [set(range(5)) - {u} for u in range(5)]
    k5_e = [(u, v) for u in range(5) for v in range(u + 1, 5)]
    h_c4 = build_hodge_chain_complex(4, c4, c4_e)
    h_k4 = build_hodge_chain_complex(4, k4_adj, k4_e)
    h_k5 = build_hodge_chain_complex(5, k5_adj, k5_e)
    ck(
        "Hodge invariants: B1@B2=0, L1 PSD, beta(C4)=(1,1), beta(K4)=(1,0), K5 non-planar",
        h_c4["hodge_b1_b2_max_abs"] == 0.0
        and h_k4["hodge_b1_b2_max_abs"] < 1e-14
        and h_k4["l1_min_eig"] >= -1e-12
        and (h_c4["beta_0"], h_c4["beta_1"]) == (1, 1)
        and (h_k4["beta_0"], h_k4["beta_1"]) == (1, 0)
        and h_k5["non_planar"] == 1,
        (h_c4["beta_0"], h_c4["beta_1"], h_k4["beta_0"], h_k4["beta_1"], h_k5["non_planar"]),
    )

    # 5. Deterministic 50/50 split-half isolation (Half B mutation cannot affect Half A selection)
    rng = np.random.default_rng(42)
    pids = [f"PT-{i:04d}" for i in range(120)]
    perm = rng.permutation(120)
    pids_shuf = [pids[i] for i in perm]
    ha1, hb1 = split_half_indices(pids)
    ha2, hb2 = split_half_indices(pids_shuf)
    set_ha1 = {pids[i] for i in ha1}
    set_hb1 = {pids[i] for i in hb1}
    set_ha2 = {pids_shuf[i] for i in ha2}
    Z_base = rng.standard_normal((120, 12))
    Z_mut_b = Z_base.copy()
    Z_mut_b[hb1] += 50.0  # drastically alter Half B only
    _, aa1, al1, ed1 = build_corr_graph(Z_base[ha1], 0.20)
    _, aa2, al2, ed2 = build_corr_graph(Z_mut_b[ha1], 0.20)
    orc1 = weighted_orc(12, aa1, al1, ed1)
    orc2 = weighted_orc(12, aa2, al2, ed2)
    ck(
        "50/50 split-half is deterministic, disjoint, order-invariant, and Half-B isolated",
        len(set_ha1) == 60
        and len(set_hb1) == 60
        and len(set_ha1 & set_hb1) == 0
        and set_ha1 == set_ha2
        and ed1 == ed2
        and orc1 == orc2,
    )

    # 6. O(4) Procrustes sheaf orthogonality & planted heterophilic positive control
    R_so4 = np.array([[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]], dtype=np.float64)
    mu_b = np.array([1.0, 0.5, -0.5, 0.3], dtype=np.float64)
    f_lat = rng.standard_normal((400, 4)) * 0.8
    Z_sh = np.zeros((400, 8, 4), dtype=np.float64)
    for u in range(4):
        Z_sh[:, u, :] = mu_b + f_lat + rng.standard_normal((400, 4)) * 0.5
    for v in range(4, 8):
        Z_sh[:, v, :] = (R_so4 @ (mu_b + f_lat).T).T + rng.standard_normal((400, 4)) * 0.5
    ed_s = [(0, 1), (1, 2), (2, 3), (4, 5), (5, 6), (6, 7), (0, 4), (2, 6)]
    O_map = procrustes_o4(Z_sh[:200], ed_s)
    max_orth = max(float(np.max(np.abs(O.T @ O - np.eye(4)))) for O in O_map.values())
    d_e, p_e, _ = eval_sheaf_halfB(Z_sh[200:], ed_s, O_map, rng, M_boot=30)
    ck(
        "O(4) Procrustes maps are orthogonal (<1e-12) and reduce energy on planted SO(4) stalk",
        max_orth < 1e-12 and d_e > 0.05 and p_e < 0.05,
        (max_orth, d_e, p_e),
    )

    # 7. Exact cov=0.900 conformal monotonicity & planted topology improvement
    M_c = (rng.random((500, 16)) < 0.30).astype(float)
    X_bin_c = np.hstack([M_c, M_c.sum(1, keepdims=True)])
    tfeat_c = np.column_stack([M_c[:, 0] * M_c[:, 8], M_c[:, 1] * M_c[:, 9], M_c[:, 2] * M_c[:, 10]])
    X_top_c = np.hstack([X_bin_c, tfeat_c])
    y_c = (
        0.7 * M_c[:, 0]
        + 0.5 * M_c[:, 8]
        + 2.0 * (M_c[:, 0] * M_c[:, 8] + M_c[:, 1] * M_c[:, 9] + M_c[:, 2] * M_c[:, 10])
        + rng.normal(0.0, 0.4, size=500)
    )
    cf_res = eval_conformal_full(X_bin_c, X_top_c, y_c, seed=7, n_boot=200, alpha_grid=ALPHA_GRID_REG)
    cf_sim = eval_conformal_full(X_bin_c, X_top_c, y_c, seed=7, n_boot=200, alpha_grid=ALPHA_GRID_SIM)
    dwm_fast, p_fast = eval_conformal_delta(X_bin_c, X_top_c, y_c)
    cal_abs = np.abs(rng.normal(0, 1, size=200))
    qs_alpha = [
        float(np.quantile(cal_abs, min(1.0, math.ceil((1.0 - al) * 201) / 200.0), method="higher"))
        for al in ALPHA_GRID_REG
    ]
    monotone_w = all(qs_alpha[i] >= qs_alpha[i + 1] - 1e-12 for i in range(len(qs_alpha) - 1))
    ck(
        "Conformal cov=0.900 is monotone, bracketed, C0 W/Marg=1, planted topo shrinks width & Winkler",
        monotone_w
        and cf_res["bracket_ok"]
        and cf_res["grid_monotone_ok"]
        and abs(cf_res["arms"]["C0_NoModel_Marginal"]["matched_w_over_marg"] - 1.0) < 1e-12
        and abs(cf_sim["delta_matched_w_over_marg"] - dwm_fast) < 1e-12
        and cf_res["delta_matched_w_over_marg"] < -0.05
        and cf_res["ci_hi_lt_0"]
        and cf_res["winkler_improved"]
        and p_fast < 0.05,
        (cf_res["delta_matched_w_over_marg"], cf_res["ci95_delta_wm_boot"], p_fast),
    )

    # 8. BH-FDR exact step-up values
    q_chk = bh_fdr([0.01, 0.04, 0.03, 0.50])
    q_exp = [0.04, 0.04 * 4.0 / 3.0, 0.04 * 4.0 / 3.0, 0.50]
    ck(
        "BH-FDR step-up q-values match exact analytical values",
        all(abs(a - b) < 1e-12 for a, b in zip(q_chk, q_exp)),
        (q_chk, q_exp),
    )

    # 9. Reproduction tolerance verifier catches any breach
    good_cells = {
        "R0_Null_Baseline_Only__n600": {"split_type1_rate": 0.030},
        "R0_Null_Baseline_Only__n1000": {"split_type1_rate": 0.020},
        "R1_Planted_Weighted_Bridge__n600": {"split_power": 0.740},
        "R1_Planted_Weighted_Bridge__n1000": {"split_power": 0.915},
    }
    bad_t1 = {**good_cells, "R0_Null_Baseline_Only__n600": {"split_type1_rate": 0.055}}
    bad_p6 = {**good_cells, "R1_Planted_Weighted_Bridge__n600": {"split_power": 0.63}}
    bad_p1 = {**good_cells, "R1_Planted_Weighted_Bridge__n1000": {"split_power": 0.81}}
    ck(
        "Reproduction gate passes reference D234 values and rejects any single tolerance breach",
        check_repro_tolerances(good_cells)["repro_gate_pass"] is True
        and check_repro_tolerances(bad_t1)["repro_gate_pass"] is False
        and check_repro_tolerances(bad_p6)["repro_gate_pass"] is False
        and check_repro_tolerances(bad_p1)["repro_gate_pass"] is False,
    )

    # 10. CLI guard refuses --run-registered without BOTH flags AND on failing inline repro
    with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
        rc_none = main(["--run-registered"])
        rc_no_repro = main(["--run-registered", "--confirm-owner-authorized-holdout"])
        rc_no_owner = main(["--run-registered", "--repro-passed"])
    fetched_called = []

    def _forbidden_fetcher(sid: str) -> Any:
        fetched_called.append(sid)
        raise AssertionError("Cohort fetcher must never be called when repro gate fails")

    repro_aborted = False
    try:
        run_registered_phase2(
            confirm_owner=True,
            repro_passed_flag=True,
            repro_runner=lambda: {"repro_gate_pass": False, "repro_checks": {}},
            cohort_fetcher=_forbidden_fetcher,
        )
    except RefusalError:
        repro_aborted = True
    ck(
        "CLI guard refuses --run-registered without owner+--repro-passed and aborts on repro fail",
        rc_none != 0 and rc_no_repro != 0 and rc_no_owner != 0 and repro_aborted and not fetched_called,
        (rc_none, rc_no_repro, rc_no_owner, repro_aborted, fetched_called),
    )

    # 11. End-to-end offline synthetic Phase-2 cohort pipeline check (0 network calls)
    M_syn = (rng.random((120, 70)) < 0.25).astype(np.float64)
    C_syn = M_syn * rng.integers(1, 3, size=(120, 70))
    nonsyn_tot = C_syn.sum(axis=1) + rng.integers(5, 40, size=120)
    gnames = [f"G{i:03d}" for i in range(70)]
    cres = evaluate_cohort_phase2(
        "synthetic_cohort",
        M_syn,
        gnames,
        pids,
        nonsyn_total=nonsyn_tot,
        C_full=C_syn,
        seed=99,
        tau=0.22,
        m_boot=60,
        b_null=5,
    )
    ck(
        "Synthetic end-to-end Phase-2 cohort evaluator runs offline cleanly (P1+P2c+P3+Hodge)",
        cres["test_p1"]["n_half_a"] == 60
        and cres["test_p1"]["n_half_b"] == 60
        and cres["test_p1"]["hodge_half_b"]["hodge_b1_b2_max_abs"] < 1e-14
        and "p2c_ll16_random_30gene_panel" in cres["test_p2_descriptive"]
        and cres["test_p3"]["inductive_fold_only_graph"] is True
        and cres["test_p3"]["target_definition"] == "log1p(nonsyn_mutations_outside_30gene_panel)"
        and cres["test_p3"]["bracket_ok"] is True
        and math.isfinite(cres["test_p3"]["delta_matched_w_over_marg"]),
    )

    # 12. Fix 1: Sequenced sample-list filtering BEFORE dedup + fail-closed when missing/empty
    sl_ok = _resolve_sequenced_sample_list_id(
        "demo",
        [{"sampleListId": "demo_all", "category": "all_cases_in_study"},
         {"sampleListId": "demo_seq", "category": "all_cases_with_mutation_data"}],
    )
    p_dedup, s_dedup = _dedup_sequenced_patients(
        [
            {"patientId": "P1", "sampleId": "S1_UNSEQ_A"},
            {"patientId": "P1", "sampleId": "S1_SEQ_B"},
            {"patientId": "P2", "sampleId": "S2_UNSEQ_ONLY"},
            {"patientId": "P3", "sampleId": "S3_SEQ_A"},
        ],
        {"S1_SEQ_B", "S3_SEQ_A"},
    )
    sl_fail = empty_fail = False
    try:
        _resolve_sequenced_sample_list_id("demo", [{"sampleListId": "demo_all", "category": "other"}])
    except RefusalError:
        sl_fail = True
    try:
        _dedup_sequenced_patients([{"patientId": "P1", "sampleId": "S1"}], set())
    except RefusalError:
        empty_fail = True
    ck(
        "Sequenced sample list filters BEFORE dedup and fails closed when missing or empty",
        sl_ok == "demo_seq"
        and p_dedup == ["P1", "P3"]
        and s_dedup == ["S1_SEQ_B", "S3_SEQ_A"]
        and sl_fail
        and empty_fail,
        (sl_ok, p_dedup, s_dedup, sl_fail, empty_fail),
    )

    # 13. Fix 2: Strict conformal bracketing refuses extrapolation (no flat clamping)
    itp_unbracketed = _strict_bracket_interp(
        (0.01, 0.02, 0.04),
        np.array([0.99, 0.96, 0.94]),
        np.array([5.0, 4.0, 3.0]),
        np.array([6.0, 5.0, 4.0]),
        target_cov=0.90,
    )
    itp_exact = _strict_bracket_interp(
        (0.05, 0.10, 0.15),
        np.array([0.94, 0.86, 0.80]),
        np.array([4.0, 2.0, 1.0]),
        np.array([5.0, 3.0, 2.5]),
        target_cov=0.90,
    )
    cf_unbr = eval_conformal_full(X_bin_c, X_top_c, y_c, seed=7, n_boot=50, alpha_grid=(0.01, 0.02))
    ck(
        "Strict conformal bracketing fails closed when unbracketed & linearly interpolates consecutive pair",
        itp_unbracketed["bracket_ok"] is False
        and itp_unbracketed["matched_width"] is None
        and itp_exact["bracket_ok"] is True
        and itp_exact["bracket_alphas"] == [0.05, 0.10]
        and abs(itp_exact["matched_width"] - 3.0) < 1e-12
        and abs(itp_exact["matched_winkler"] - 4.0) < 1e-12
        and cf_unbr["bracket_ok"] is False
        and cf_unbr["ci_hi_lt_0"] is False
        and cf_unbr["p_one_boot"] == 1.0,
        (itp_unbracketed, itp_exact, cf_unbr["bracket_ok"]),
    )

    # 14. Fix 3: Strict inductive fold-only graph in P3 + non-circular outside-panel y_tmb
    M_ind = (rng.random((150, 15)) < 0.25).astype(np.float64)
    y_ind = rng.normal(2.0, 0.5, size=150)
    M_ind_mut = M_ind.copy()
    M_ind_mut[0::5, :] = 1.0 - M_ind_mut[0::5, :]  # invert fold-0 test rows only
    r_ind1 = eval_conformal_registered(M_ind, y_ind, tau=0.20, seed=5, n_boot=50)
    r_ind2 = eval_conformal_registered(M_ind_mut, y_ind, tau=0.20, seed=5, n_boot=50)
    # Non-circular y_tmb check: adding +50 mutations inside the 30 predictor panel genes changes y by 0.0
    pcols_chk = list(range(30))
    y_out1 = compute_outside_panel_tmb(nonsyn_tot, C_syn, pcols_chk)
    C_syn_mut = C_syn.copy()
    C_syn_mut[:, pcols_chk] += 50.0
    nonsyn_tot_mut = nonsyn_tot + 50.0 * len(pcols_chk)
    y_out2 = compute_outside_panel_tmb(nonsyn_tot_mut, C_syn_mut, pcols_chk)
    ck(
        "P3 graph is strictly inductive (fold-0 prop invariant to te) and y_tmb excludes predictor panel",
        r_ind1["fold_selected_top_neg_edges"][0] == r_ind2["fold_selected_top_neg_edges"][0]
        and float(np.max(np.abs(y_out1 - y_out2))) == 0.0,
    )

    # 14b. Regression: the half-B graph of bll_target_gdc made the 2026-12-10 registered run loop forever
    # (float rounding of costs up to 1e4 faked a negative cycle). Fixture = indices, affinities, lengths only.
    _fx = [(0,1,0.11602192346707045,8.619060692299433),(0,3,0.4428635033428747,2.2580320853980553),(0,8,0.11444188960127953,8.738059144986535),(0,12,0.2971833293582569,3.3649262970416887),(0,15,0.04796331199675899,20.84926912610982),(0,20,0.052870886286730735,18.914001073800325),(0,22,0.1438703276621812,6.950703569314713),(0,23,0.13214140188175685,7.56765090849288),(0,25,0.0001,10000.0),(0,29,0.05287088628673072,18.91400107380033),(1,3,0.10823859690245864,9.238848512616713),(1,25,0.0001,10000.0),(1,28,0.07389953168744899,13.531885482433156),(2,6,0.17669508148381105,5.6594670977959325),(2,10,0.12592064868219205,7.941509279577131),(2,20,0.04522187276982068,22.113192991586168),(3,4,0.22253555036118178,4.49366403874334),(3,5,0.23216956220909443,4.3071968197941),(3,11,0.15135862498223357,6.606825346869924),(3,15,0.052860668992057644,18.917656909530425),(4,12,0.2259745017451117,4.425278039236266),(5,13,0.13817876349716657,7.237002088388969),(5,18,0.08905866039745956,11.228554253310163),(5,19,0.1934161112364945,5.170200112116183),(5,21,0.1637219685019008,6.107915810872932),(6,19,0.15312721906268387,6.530517605695183),(6,23,0.0857865716514746,11.65683603796062),(7,9,0.13376242072084527,7.475941259219168),(7,26,0.1432537077385076,6.9806221129395105),(8,9,0.07948157383334342,12.58153244545453),(8,26,0.21876534693773952,4.571107874249386),(10,17,0.2530458056987033,3.951853686089864),(10,24,0.10436133797269621,9.582092558660252),(11,13,0.08546711225534367,11.700407017524766),(12,27,0.22157304393617,4.513184375839854),(14,27,0.2501767585903528,3.9971738607319276),(14,28,0.20833033813275134,4.800069010413569),(16,27,0.1430460103197345,6.990757713303668),(16,29,0.16372196850190252,6.107915810872868),(17,19,0.2083303381327514,4.800069010413568),(17,24,0.0857865716514746,11.65683603796062),(18,21,0.14325370773850737,6.980622112939521),(19,22,0.18097526518990373,5.525616989430377)]
    _n = 30
    _aa = [{} for _ in range(_n)]
    _al = [{} for _ in range(_n)]
    _ed = []
    for _u, _v, _a, _l in _fx:
        _aa[_u][_v] = _a
        _aa[_v][_u] = _a
        _al[_u][_v] = _l
        _al[_v][_u] = _l
        _ed.append((_u, _v))
    FLOW_FALLBACKS.clear()
    _orc = weighted_orc(_n, _aa, _al, _ed)
    _fb = [tuple(x["edge"]) for x in FLOW_FALLBACKS]
    ck(
        "weighted_orc terminates on the graph that hung the registered run; only the cyclic edge uses the integer fallback",
        len(_orc) == len(_ed) and all(math.isfinite(x) for x in _orc.values()) and _fb == [(0, 25)],
        _fb,
    )
    _ok_edge = next(e for e in _ed if e != (0, 25))
    _ref = weighted_orc(_n, _aa, _al, [_ok_edge])[_ok_edge]
    ck(
        "an edge that terminates is bit-identical with or without the fallback code path",
        _ref == _orc[_ok_edge],
        (_ref, _orc[_ok_edge]),
    )
    FLOW_FALLBACKS.clear()

    # 14c. Each finished cohort is saved before the next one starts (a late failure must not lose earlier cohorts).
    # The cohort evaluator is replaced by a stub: only the saving is under test here.
    import tempfile as _tf

    def _stub_eval(sid: str, *_a: Any, **_k: Any) -> dict[str, Any]:
        return {
            "cohort_id": sid,
            "test_p1": {"p_one_sided": 0.5, "ci_lo_gt_0": False},
            "test_p3": {"p_one_boot": 0.5, "ci_hi_lt_0": False, "bracket_ok": False,
                        "grid_monotone_ok": False, "winkler_improved": False},
        }

    def _stub_fetch(_sid: str) -> dict[str, Any]:
        _m = np.zeros((4, 3))
        return {"M_full": _m, "all_genes": ["A", "B", "C"], "patient_ids": ["p1", "p2", "p3", "p4"],
                "nonsyn_total": np.ones(4), "C_full": _m}

    with _tf.TemporaryDirectory() as _td:
        _pp = str(Path(_td) / "partial.json")
        _seen_counts: list[int] = []
        _orig_eval, _orig_partial = evaluate_cohort_phase2, PARTIAL_OUT

        def _peek_eval(sid: str, *a: Any, **k: Any) -> dict[str, Any]:
            if Path(_pp).exists():
                _seen_counts.append(len(json.loads(Path(_pp).read_text())["cohorts_done"]))
            return _stub_eval(sid, *a, **k)

        globals()["evaluate_cohort_phase2"] = _peek_eval
        globals()["PARTIAL_OUT"] = _pp
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                _res = run_registered_phase2(
                    True, True, repro_runner=lambda: {"repro_gate_pass": True, "repro_checks": {}},
                    cohort_fetcher=_stub_fetch,
                )
        finally:
            globals()["evaluate_cohort_phase2"] = _orig_eval
            globals()["PARTIAL_OUT"] = _orig_partial
        _final = json.loads(Path(_pp).read_text())
        ck(
            "partial results are on disk before the next cohort is evaluated (1 then 2 cohorts done), then all 3",
            _seen_counts == [1, 2] and len(_final["cohorts_done"]) == 3
            and all("flow_fallbacks" in c for c in _res["cohorts"].values()),
            _seen_counts,
        )

    # 15. Fix 4: Registered bootstrap default is B=10,000 across P1, P3, and registered runner
    import inspect

    ck(
        "Registered paired bootstrap defaults to B=10,000 across P1, P3, and run_registered_phase2",
        BOOT_REGISTERED == 10000
        and inspect.signature(_eval_p1_registered_cohort).parameters["m_boot"].default == 10000
        and inspect.signature(eval_conformal_full).parameters["n_boot"].default == 10000
        and inspect.signature(eval_conformal_registered).parameters["n_boot"].default == 10000
        and inspect.signature(evaluate_cohort_phase2).parameters["m_boot"].default == 10000
        and inspect.signature(run_registered_phase2).parameters["m_boot"].default == 10000,
    )

    # 16. Fix 5: P2a RicciFlow vs ExprDissim, P2b K=3 Sheaf contrast, & P2c zero-duplicate sampling
    X_p2a = np.vstack(
        [
            rng.normal(-0.55, 1.0, size=(24, 6)),
            rng.normal(+0.55, 1.0, size=(24, 6)),
        ]
    )
    g_p2a = np.array([0] * 24 + [1] * 24, dtype=int)
    p2a_res = _eval_p2a_ricci_flow(X_p2a, g_p2a, n_steps=5, cut_q=0.20, k_nn=8)
    p2b_res = _eval_p2b_sheaf_k3(
        Z_sh[:200], Z_sh[200:], ed_s, O_map, rng, m_boot=25, k_steps=3, alpha_diff=0.25,
        group_labels_b=np.array([0] * 100 + [1] * 100, dtype=int),
    )
    # Extreme skewed frequencies forcing P2c fallback: verify ZERO duplicates across 50 draws
    skew_freqs = np.array([0.8] * 30 + [0.05] * 45, dtype=np.float64)
    p2c_pcols = list(range(30))
    p2c_donors = list(range(30, 75))
    p2c_unique_ok = True
    for _ in range(50):
        pk = _sample_ll16_matched_panel(skew_freqs, p2c_pcols, p2c_donors, rng)
        if len(pk) != 30 or len(set(pk)) != 30 or (set(pk) & set(p2c_pcols)):
            p2c_unique_ok = False
            break
    ck(
        "P2a RicciFlow-ExprDissim, P2b K=3 Sheaf contrast, & P2c zero-duplicate sampling verified",
        p2a_res["max_weight_drift"] < 1e-10
        and math.isfinite(p2a_res["delta_bnd_recall_rf_minus_ed"])
        and math.isfinite(p2a_res["delta_bnd_auroc_rf_minus_ed"])
        and math.isfinite(p2a_res["delta_fiedler_ari_rf_minus_ed"])
        and p2b_res["k_steps"] == 3
        and p2b_res["max_orth_err"] < 1e-12
        and math.isfinite(p2b_res["k3_contrast_sheaf_minus_scalar"])
        and p2c_unique_ok,
        (p2a_res.get("max_weight_drift"), p2b_res.get("k3_contrast_sheaf_minus_scalar"), p2c_unique_ok),
    )

    print(f"\nD234 PHASE2 SELF-TEST: {sum(results)}/{len(results)} pass")
    return 0 if all(results) else 1


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--selftest", action="store_true", help="Fast deterministic offline self-test")
    mode.add_argument(
        "--reproduce-only",
        action="store_true",
        help="Run exact D234 simulated worlds (ZERO human outcomes) and check reproduction gate",
    )
    mode.add_argument(
        "--run-registered",
        action="store_true",
        help="Run registered Phase-2 on 3 cohorts (requires owner flag + --repro-passed + inline repro)",
    )
    ap.add_argument(
        "--confirm-owner-authorized-holdout",
        action="store_true",
        help="Explicit owner authorization required to execute --run-registered",
    )
    ap.add_argument(
        "--repro-passed",
        action="store_true",
        help="Explicit operator confirmation that --reproduce-only passed prior to --run-registered",
    )
    ap.add_argument("--out-json", default=None, help="Optional path to write structured JSON summary")
    args = ap.parse_args(argv)

    try:
        if args.selftest:
            return selftest()
        if args.reproduce_only:
            res = run_reproduce_only()
            if args.out_json:
                Path(args.out_json).write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
            print(json.dumps(res, indent=2))
            gate_str = "PASS" if res["repro_gate_pass"] else "FAIL"
            print(f"REPRO_GATE: {gate_str}")
            return 0 if res["repro_gate_pass"] else 3
        if args.run_registered:
            import faulthandler

            global PARTIAL_OUT
            if args.out_json:
                PARTIAL_OUT = args.out_json + ".partial.json"
            try:
                faulthandler.dump_traceback_later(1800, repeat=True, file=sys.__stderr__)
            except (AttributeError, ValueError, OSError):
                pass  # no real stderr (e.g. under a test harness): the watchdog is only a diagnostic aid
            res = run_registered_phase2(
                confirm_owner=args.confirm_owner_authorized_holdout,
                repro_passed_flag=args.repro_passed,
            )
            if args.out_json:
                Path(args.out_json).write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
            print(json.dumps(res, indent=2))
            return 0
    except RefusalError as exc:
        print(f"REFUSED: {exc}", file=sys.stderr)
        return 2
    return 1


if __name__ == "__main__":
    sys.exit(main())
