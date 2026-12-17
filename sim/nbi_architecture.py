#!/usr/bin/env python3
"""Neuro-Bio-Informatics (NBI) global architecture contract, firewall, and registry auditor.

Written 2026-12-17 by a language model (Antigravity / Gemini). Not human-checked.
Feedback read: REV-2026-12-14-07.
Research only; no clinical, diagnostic, prognostic, or therapeutic claim.

Unifies the six named NBI components — CellGemma, OrgaCell, OrgaGemma, OncoGraph,
JEPA-BioLM, and JEPA-LeanLM — plus the repository's mechanistic core, AureliaDB verdict
store, and Lean 4 kernel under three strictly separated planes (A, B, C) and seven
fail-closed epistemic firewall rules (F1–F7).

Pure Python standard library; safe under `python3 -I -B`.

Modes:
  1. `--selftest`: isolated self-tests (firewall F1–F7 positive & negative controls,
     registry SHA-256 verification, missing-file/tamper rejection, cross-plane checks).
  2. `--audit [--with-orgacell] [--skip-oncograph] [--out-json PATH]`: live audit of
     `protocol/NBI-BENCH-REGISTRY.psv`, component anchors, `lean/` theorem inventory,
     `AureliaDB` manifest, optional `OncoGraph` validate/leak-check, optional `OrgaCell`
     selftest, and the F1–F7 firewall matrix.
  3. `--check-edge --src SRC --dst DST --artifact KIND [flags]`: evaluate a single
     directed data/model edge against firewall rules F1–F7 (exit 0 ALLOW, exit 1 DENY).
  4. `--manifest`: emit the machine-readable NBI architecture manifest JSON.
"""

from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_VERSION = "socrate.nbi.architecture.v1"
DEFAULT_REGISTRY = ROOT / "protocol" / "NBI-BENCH-REGISTRY.psv"
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")

REGISTRY_COLUMNS: tuple[str, ...] = (
    "slot_id",
    "component",
    "layer",
    "plane",
    "task_domain",
    "dataset_or_target",
    "prereg_path",
    "script_path",
    "script_sha256",
    "facts_path",
    "metric_name",
    "model_value",
    "rival_value",
    "rival_label",
    "random_share",
    "verdict",
    "seen_status",
    "notes",
)

VALID_PLANES = frozenset({"A", "B", "C"})
VALID_LAYERS = frozenset({"C0", "C1", "C2", "C3", "C4", "C5", "C6", "C2-C3", "C3-C4", "agent_tool"})
VALID_VERDICTS = frozenset(
    {
        "PASS",
        "PASS_BELOW_RIVAL",
        "FAIL",
        "CONFIRMED",
        "MIXED",
        "REFUTED",
        "NOT_MET",
        "DESCRIPTIVE",
        "PENDING_T4",
        "PENDING_RUN",
        "EXTERNAL_BASELINE",
    }
)
VALID_SEEN_STATUS = frozenset(
    {
        "likely_seen",
        "unseen_by_us_public",
        "heldout_split",
        "external_cohort",
        "decontaminated_post_d3e0aeb",
        "internal_structural",
        "not_applicable",
    }
)

CLINICAL_ARTIFACTS = frozenset(
    {"diagnosis", "prognosis", "treatment", "clinical_advice", "dosing", "patient_decision"}
)
HELD_OUT_SPLITS = frozenset({"validation", "val", "test", "test_ext", "heldout", "holdout"})
BIOLOGICAL_TARGETS = frozenset({"cellgemma", "orgacell", "orgagemma", "mechanistic_core"})
TRAINING_TARGETS = frozenset({"jepa_biolm", "jepa_leanlm", "hivemind_t4", "agoraswarm_dream"})

# Canonical six NBI components plus the three repository substrate pillars and external targets.
COMPONENTS: dict[str, dict[str, Any]] = {
    "cellgemma": {
        "name": "CellGemma",
        "kind": "core_component",
        "plane": "A",
        "layers": ["C2", "C3"],
        "repo": "external:google/cellgemma-e4b",
        "local_anchors": ["sim/t4_cellgemma_blend.py", "sim/cellgemma_latent_probe.py"],
        "runtime": "T4 16-bit inference (paused absent owner word); CPU analysis",
        "role": "Cellular perturbation prior and gene-sentence latent embeddings (not trained here).",
    },
    "orgacell": {
        "name": "OrgaCell",
        "kind": "core_component",
        "plane": "A",
        "layers": ["C3", "C4"],
        "repo": "xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics",
        "local_anchors": [
            "orgacell/topological_organ_simulator.py",
            "orgacell/ricci_and_complex_primitives.py",
            "sim/orgacell_tissue_match.py",
        ],
        "runtime": "Deterministic CPU (stdlib OrgaSim-Topo); future GPU hooks",
        "role": "Spatial tissue bridge and discrete topological/Ricci/sheaf operators.",
    },
    "orgagemma": {
        "name": "OrgaGemma",
        "kind": "core_component",
        "plane": "A",
        "layers": ["C2", "C3"],
        "repo": "xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics",
        "local_anchors": [
            "orgagemma/v4_confidence_gated_pipeline.py",
            "sim/run_d235_holdout.py",
        ],
        "runtime": "CPU (numpy/scipy/sklearn)",
        "role": "Patient-level organ and metastatic-site tropism modeling under random-panel null audit.",
    },
    "oncograph": {
        "name": "OncoGraph",
        "kind": "core_component",
        "plane": "B",
        "layers": ["C3"],
        "repo": "xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics",
        "local_anchors": ["ontology/oncograph.py", "lean/OncoDSL/Core.lean"],
        "runtime": "Pure CPU (Python stdlib; optional local Chroma latent store outside git)",
        "role": "OLS4/NCBI ontology-grounded evidence graph enforcing R1/R2/R3 and strict rollup.",
    },
    "jepa_biolm": {
        "name": "JEPA-BioLM",
        "kind": "core_component",
        "plane": "C",
        "layers": ["agent_tool"],
        "repo": "xaviercallens/HiveMind",
        "local_anchors": [
            "docs/JEPA-BIOLM-INTEGRATION-2026-12.md",
            "sim/jepa_biolm_loop_bridge.py",
            "protocol/JEPA-BIOLM-B2-HELDOUT-LIST-2026-12-17.md",
        ],
        "runtime": "HiveMind T4 4-bit NF4 LoRA training; CPU oracle/pytest (0 MiB VRAM)",
        "role": "Bioinformatics Python code model (Qwen2.5-Coder-7B). NOT a biological predictor.",
    },
    "jepa_leanlm": {
        "name": "JEPA-LeanLM",
        "kind": "core_component",
        "plane": "C",
        "layers": ["agent_tool"],
        "repo": "xaviercallens/HiveMind",
        "local_anchors": [
            "docs/JEPA-LEANLM-INTEGRATION-2026-12.md",
            "sim/jepa_leanlm_bridge.py",
            "protocol/JEPA-LEANLM-HELDOUT-LIST-2026-12-17.md",
            "protocol/JEPA-LEANLM-ONCOLOGY-BENCH-PREREG.md",
        ],
        "runtime": "CPU-only Ollama :11434 / FastAPI :8094 / Cloud Run min-instances=0 (0 MiB VRAM)",
        "role": "Lean 4 proof-tactic proposer and trap discriminator. NOT a proof verifier or biology model.",
    },
    "mechanistic_core": {
        "name": "Mechanistic & Statistical Core",
        "kind": "substrate",
        "plane": "A",
        "layers": ["C4"],
        "repo": "xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics",
        "local_anchors": ["sim/dual_model.py", "cellmodel/methylation_entropy.py"],
        "runtime": "CPU (Python / Rust CVODE)",
        "role": "MSCE cell model, CpG methylation entropy, M/R/D/S dual chain, and ODE switch dynamics.",
    },
    "lean_kernel": {
        "name": "Lean 4 Formal Kernel",
        "kind": "substrate",
        "plane": "B",
        "layers": ["C5"],
        "repo": "xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics",
        "local_anchors": ["lean/MethylationInvariance.lean", "lean/VerdictArithmetic.lean"],
        "runtime": "External `lake env lean` + `#print axioms`",
        "role": "Formal proof kernel for model properties, OncoDSL R1-R3, and verdict arithmetic.",
    },
    "aureliadb": {
        "name": "AureliaDB (LiaDB)",
        "kind": "substrate",
        "plane": "B",
        "layers": ["C6"],
        "repo": "xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics",
        "local_anchors": ["aureliadb/data/manifest.json", "program/CLAIMS.psv"],
        "runtime": "CPU (DuckDB / Parquet / `lia` CLI)",
        "role": "Append-only verdict memory storing positive, null, and falsified experiments equally.",
    },
}

EXTERNAL_NODES = frozenset({"bench_c1", "hivemind_t4", "agoraswarm_dream", "clinical_output"})

ECOSYSTEM_REPOS: tuple[dict[str, str], ...] = (
    {
        "repo": "xaviercallens/SocrateAI-Scientific-Oncology-Epigenetics",
        "plane": "A+B",
        "role": "Primary field repository: biological models, OncoGraph, AureliaDB, lean/, NBI registry.",
    },
    {
        "repo": "xaviercallens/SocrateAI-Scientific-OrganonBiosymbolicum",
        "plane": "Method (C1)",
        "role": "Generic A1-A10 protocol rules, anti-leak probes, upstream geometry primitives.",
    },
    {
        "repo": "xaviercallens/SocrateAI-Scientific-Genetic",
        "plane": "B (C5)",
        "role": "Domain-general formal biology modules in Lean 4.",
    },
    {
        "repo": "xaviercallens/HiveMind",
        "plane": "C",
        "role": "JEPA-BioLM & JEPA-LeanLM training/serving, T4 PR queue (PR #1183 merged), sealed receipts.",
    },
    {
        "repo": "xaviercallens/AgoraSwarmHermes",
        "plane": "C",
        "role": "Multi-agent control, Elenchus Lean 4 spec (44 thms), Lesson-I4 Dream / T4 loop (PR #11).",
    },
)


def evaluate_edge(
    src: str,
    dst: str,
    artifact: str,
    *,
    guard_verified: bool = False,
    oracle_verified: bool = False,
    split: str = "train",
    is_contaminated: bool = False,
    is_cpu_fallback: bool = False,
) -> dict[str, str]:
    """Fail-closed epistemic firewall enforcing NBI rules F1–F7."""
    s = src.strip().lower()
    d = dst.strip().lower()
    a = artifact.strip().lower()
    sp = split.strip().lower()

    valid_nodes = set(COMPONENTS) | set(EXTERNAL_NODES)
    if s not in valid_nodes or d not in valid_nodes:
        return {"decision": "DENY", "rule_id": "F0", "reason": f"unknown node in edge {s!r} -> {d!r}"}

    # F5: Never emit clinical, diagnostic, prognostic, or therapeutic recommendations.
    if d == "clinical_output" or a in CLINICAL_ARTIFACTS:
        return {
            "decision": "DENY",
            "rule_id": "F5",
            "reason": "research-only repository: clinical/diagnostic/therapeutic outputs are strictly forbidden",
        }

    # F7: Never store synthetic / cpu_fallback smoke metrics in AureliaDB as real model results.
    if d == "aureliadb" and (is_cpu_fallback or a in {"cpu_fallback", "toy_smoke", "synthetic_metric"}):
        return {
            "decision": "DENY",
            "rule_id": "F7",
            "reason": "cpu_fallback / synthetic toy metrics cannot enter AureliaDB as real 7B results",
        }

    # F6: Never route validation/test_ext/heldout splits or contaminated functions into training/Dream.
    if d in TRAINING_TARGETS and (sp in HELD_OUT_SPLITS or is_contaminated or a in {"heldout_proof", "contaminated_fn"}):
        return {
            "decision": "DENY",
            "rule_id": "F6",
            "reason": f"training/Dream target {d!r} requires decontaminated split='train' (got split={sp!r}, contaminated={is_contaminated})",
        }

    # F1: JEPA-BioLM is a code model, never a biological predictor or biological verdict.
    if s == "jepa_biolm":
        if d in BIOLOGICAL_TARGETS or a in {"bio_prediction", "bio_verdict"}:
            return {
                "decision": "DENY",
                "rule_id": "F1",
                "reason": "JEPA-BioLM is a code model and cannot feed biological models or biological verdicts",
            }
        if d == "bench_c1":
            if oracle_verified:
                return {"decision": "ALLOW", "rule_id": "F1_OK", "reason": "oracle-verified helper code allowed into C1 bench"}
            return {"decision": "DENY", "rule_id": "F1", "reason": "JEPA-BioLM code requires oracle_verified=True (pytest + contamination check)"}

    # F2: JEPA-LeanLM is a tactic proposer, never a Tier A verifier or biological predictor.
    if s == "jepa_leanlm":
        if d in BIOLOGICAL_TARGETS or a in {"bio_prediction", "bio_verdict"}:
            return {
                "decision": "DENY",
                "rule_id": "F2",
                "reason": "JEPA-LeanLM cannot emit biological predictions or verdicts",
            }
        if d == "lean_kernel":
            if oracle_verified:
                return {"decision": "ALLOW", "rule_id": "F2_OK", "reason": "kernel-verified tactic proof allowed (still requires human statement check)"}
            return {"decision": "DENY", "rule_id": "F2", "reason": "JEPA-LeanLM proof candidate requires oracle_verified=True (lake env lean + axioms + statement-lock)"}

    # F3: Raw CellGemma outputs cannot flow downstream without a validation-learned guard.
    if s == "cellgemma" and d in {"orgacell", "orgagemma", "mechanistic_core"}:
        if guard_verified:
            return {"decision": "ALLOW", "rule_id": "F3_OK", "reason": "validation-guarded CellGemma output allowed downstream"}
        return {"decision": "DENY", "rule_id": "F3", "reason": "raw CellGemma output requires guard_verified=True (zero weight allowed)"}

    # F4: Replication / claim links into OncoGraph require R1/R2/R3 oracle check.
    if d == "oncograph":
        if oracle_verified and a != "silent_rollup":
            return {"decision": "ALLOW", "rule_id": "F4_OK", "reason": "R1/R2/R3-checked entry allowed into OncoGraph"}
        return {"decision": "DENY", "rule_id": "F4", "reason": "OncoGraph ingestion requires oracle_verified=True (leak-check 0 errors) and no silent rollup"}

    # Sealed receipts into AureliaDB require oracle verification.
    if d == "aureliadb":
        if oracle_verified:
            return {"decision": "ALLOW", "rule_id": "C6_OK", "reason": "verified/sealed result allowed into AureliaDB"}
        return {"decision": "DENY", "rule_id": "C6", "reason": "AureliaDB ingestion requires oracle_verified=True"}

    # Declared structural/research edges (fail-closed otherwise).
    allowed_pairs = {
        ("bench_c1", "cellgemma"),
        ("bench_c1", "orgacell"),
        ("bench_c1", "orgagemma"),
        ("bench_c1", "mechanistic_core"),
        ("bench_c1", "hivemind_t4"),
        ("bench_c1", "agoraswarm_dream"),
        ("orgacell", "orgagemma"),
        ("mechanistic_core", "orgagemma"),
        ("mechanistic_core", "lean_kernel"),
        ("lean_kernel", "hivemind_t4"),
        ("lean_kernel", "agoraswarm_dream"),
        ("hivemind_t4", "jepa_biolm"),
        ("hivemind_t4", "jepa_leanlm"),
        ("agoraswarm_dream", "jepa_biolm"),
        ("agoraswarm_dream", "jepa_leanlm"),
        ("agoraswarm_dream", "hivemind_t4"),
        ("aureliadb", "bench_c1"),
        ("oncograph", "bench_c1"),
        ("oncograph", "lean_kernel"),
    }
    if (s, d) in allowed_pairs:
        return {"decision": "ALLOW", "rule_id": "EDGE_OK", "reason": f"declared NBI edge {s} -> {d}"}

    return {"decision": "DENY", "rule_id": "F0", "reason": f"undeclared edge {s} -> {d} (fail-closed)"}


def _sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_and_verify_registry(registry_path: Path, repo_root: Path) -> dict[str, Any]:
    """Parse and mechanically verify `protocol/NBI-BENCH-REGISTRY.psv`."""
    errors: list[str] = []
    if not registry_path.is_file():
        return {"ok": False, "row_count": 0, "errors": [f"registry not found: {registry_path}"]}

    raw_lines = registry_path.read_text(encoding="utf-8").splitlines()
    data_lines = [(idx + 1, ln) for idx, ln in enumerate(raw_lines) if ln.strip() and not ln.lstrip().startswith("#")]
    if not data_lines:
        return {"ok": False, "row_count": 0, "errors": ["registry has no header or rows"]}

    hdr_line_no, hdr_text = data_lines[0]
    header = tuple(col.strip() for col in hdr_text.split("|"))
    if header != REGISTRY_COLUMNS:
        errors.append(f"line {hdr_line_no}: header mismatch: got {header}, expected {REGISTRY_COLUMNS}")
        return {"ok": False, "row_count": 0, "errors": errors}

    seen_ids: set[str] = set()
    rows: list[dict[str, str]] = []
    by_component: Counter[str] = Counter()
    by_verdict: Counter[str] = Counter()
    verified_digests = 0

    for line_no, line in data_lines[1:]:
        parts = [p.strip() for p in line.split("|")]
        if len(parts) != len(REGISTRY_COLUMNS):
            errors.append(f"line {line_no}: expected {len(REGISTRY_COLUMNS)} columns, got {len(parts)}")
            continue
        row = dict(zip(REGISTRY_COLUMNS, parts))
        sid = row["slot_id"]
        if not sid or sid in seen_ids:
            errors.append(f"line {line_no}: empty or duplicate slot_id {sid!r}")
        seen_ids.add(sid)

        comp = row["component"]
        if comp not in COMPONENTS:
            errors.append(f"line {line_no} ({sid}): unknown component {comp!r}")
        else:
            expected_plane = COMPONENTS[comp]["plane"]
            if row["plane"] != expected_plane:
                errors.append(
                    f"line {line_no} ({sid}): plane {row['plane']!r} != canonical {expected_plane!r} for {comp}"
                )
        if row["plane"] not in VALID_PLANES:
            errors.append(f"line {line_no} ({sid}): invalid plane {row['plane']!r}")
        if row["layer"] not in VALID_LAYERS:
            errors.append(f"line {line_no} ({sid}): invalid layer {row['layer']!r}")
        if comp in {"jepa_biolm", "jepa_leanlm"} and row["layer"] != "agent_tool":
            errors.append(f"line {line_no} ({sid}): Plane C component must use layer='agent_tool'")
        if row["verdict"] not in VALID_VERDICTS:
            errors.append(f"line {line_no} ({sid}): invalid verdict {row['verdict']!r}")
        if row["seen_status"] not in VALID_SEEN_STATUS:
            errors.append(f"line {line_no} ({sid}): invalid seen_status {row['seen_status']!r}")

        # Verify local repository paths (skip explicit sentinels: '-', 'external:*', 'pending:*').
        for col in ("prereg_path", "script_path", "facts_path"):
            val = row[col]
            if val in {"-", ""} or val.startswith("external:") or val.startswith("pending:"):
                continue
            target = (repo_root / val).resolve()
            try:
                target.relative_to(repo_root.resolve())
            except ValueError:
                errors.append(f"line {line_no} ({sid}): {col} escapes repo root: {val!r}")
                continue
            if not target.is_file():
                errors.append(f"line {line_no} ({sid}): missing {col} on disk: {val!r}")

        digest = row["script_sha256"].lower()
        if digest not in {"-", "pending", "unfrozen", "external"}:
            if not SHA256_RE.match(digest):
                errors.append(f"line {line_no} ({sid}): malformed script_sha256 {digest!r}")
            else:
                sp = row["script_path"]
                target = repo_root / sp
                if target.is_file():
                    actual = _sha256_file(target)
                    if actual != digest:
                        errors.append(
                            f"line {line_no} ({sid}): SHA-256 mismatch for {sp}: expected {digest[:12]}, got {actual[:12]}"
                        )
                    else:
                        verified_digests += 1

        rows.append(row)
        by_component[comp] += 1
        by_verdict[row["verdict"]] += 1

    # Ensure all six core components are represented in the frozen bench registry.
    core_comps = {k for k, v in COMPONENTS.items() if v["kind"] == "core_component"}
    missing_core = sorted(core_comps - set(by_component))
    if missing_core:
        errors.append(f"core NBI components missing from registry: {missing_core}")

    try:
        reg_display = registry_path.resolve().relative_to(repo_root.resolve()).as_posix()
    except ValueError:
        reg_display = registry_path.name

    return {
        "ok": len(errors) == 0,
        "registry_path": reg_display,
        "row_count": len(rows),
        "verified_sha256_digests": verified_digests,
        "by_component": dict(sorted(by_component.items())),
        "by_verdict": dict(sorted(by_verdict.items())),
        "errors": errors,
    }


def _load_lean_bridge(repo_root: Path) -> Any:
    bridge_path = repo_root / "sim" / "jepa_leanlm_bridge.py"
    spec = importlib.util.spec_from_file_location("jepa_leanlm_bridge", bridge_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load {bridge_path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _firewall_self_matrix() -> dict[str, Any]:
    cases: list[tuple[str, dict[str, Any], str]] = [
        ("F1_deny_bio_to_cellgemma", dict(src="jepa_biolm", dst="cellgemma", artifact="bio_prediction", oracle_verified=True), "DENY"),
        ("F1_deny_bio_to_c1_unverified", dict(src="jepa_biolm", dst="bench_c1", artifact="helper_code", oracle_verified=False), "DENY"),
        ("F1_allow_bio_to_c1_verified", dict(src="jepa_biolm", dst="bench_c1", artifact="helper_code", oracle_verified=True), "ALLOW"),
        ("F2_deny_lean_to_kernel_unverified", dict(src="jepa_leanlm", dst="lean_kernel", artifact="tactic_proof", oracle_verified=False), "DENY"),
        ("F2_deny_lean_to_bio", dict(src="jepa_leanlm", dst="orgagemma", artifact="bio_prediction", oracle_verified=True), "DENY"),
        ("F2_allow_lean_to_kernel_verified", dict(src="jepa_leanlm", dst="lean_kernel", artifact="tactic_proof", oracle_verified=True), "ALLOW"),
        ("F3_deny_raw_cellgemma", dict(src="cellgemma", dst="orgacell", artifact="signature", guard_verified=False), "DENY"),
        ("F3_allow_guarded_cellgemma", dict(src="cellgemma", dst="orgacell", artifact="signature", guard_verified=True), "ALLOW"),
        ("F4_deny_oncograph_unverified", dict(src="orgacell", dst="oncograph", artifact="claim", oracle_verified=False), "DENY"),
        ("F4_deny_silent_rollup", dict(src="orgacell", dst="oncograph", artifact="silent_rollup", oracle_verified=True), "DENY"),
        ("F4_allow_oncograph_verified", dict(src="orgacell", dst="oncograph", artifact="claim", oracle_verified=True), "ALLOW"),
        ("F5_deny_clinical_output", dict(src="orgagemma", dst="clinical_output", artifact="prognosis", guard_verified=True, oracle_verified=True), "DENY"),
        ("F5_deny_treatment_artifact", dict(src="oncograph", dst="bench_c1", artifact="treatment", oracle_verified=True), "DENY"),
        ("F6_deny_test_ext_to_dream", dict(src="bench_c1", dst="agoraswarm_dream", artifact="code_task", split="test_ext"), "DENY"),
        ("F6_deny_contaminated_train", dict(src="bench_c1", dst="hivemind_t4", artifact="code_task", split="train", is_contaminated=True), "DENY"),
        ("F6_allow_clean_train", dict(src="bench_c1", dst="agoraswarm_dream", artifact="code_task", split="train"), "ALLOW"),
        ("F7_deny_cpu_fallback", dict(src="hivemind_t4", dst="aureliadb", artifact="receipt", oracle_verified=True, is_cpu_fallback=True), "DENY"),
        ("F7_allow_sealed_receipt", dict(src="hivemind_t4", dst="aureliadb", artifact="receipt", oracle_verified=True, is_cpu_fallback=False), "ALLOW"),
        ("F0_deny_undeclared", dict(src="jepa_biolm", dst="jepa_leanlm", artifact="weights"), "DENY"),
    ]
    failures: list[str] = []
    for label, kwargs, expected in cases:
        res = evaluate_edge(**kwargs)
        if res["decision"] != expected:
            failures.append(f"{label}: expected {expected}, got {res}")
    return {"ok": len(failures) == 0, "total": len(cases), "passed": len(cases) - len(failures), "failures": failures}


REQUIRED_ONCOGRAPH_NBI_NODES: tuple[str, ...] = (
    "onco:NBI_Architecture",
    "onco:Model_CellGemma_e4b",
    "onco:Model_OrgaCell",
    "onco:Model_OrgaGemma",
    "onco:Model_OncoGraph",
    "onco:Model_JEPA_BioLM",
    "onco:Model_JEPA_LeanLM",
)


def _run_selftest_subproc(repo_root: Path, rel_script: str) -> dict[str, Any]:
    proc = subprocess.run(
        [sys.executable, "-I", "-B", str(repo_root / rel_script), "--selftest"],
        cwd=repo_root,
        capture_output=True,
        text=True,
        check=False,
    )
    lines = [ln for ln in proc.stdout.strip().splitlines() if ln.strip()]
    last = lines[-1] if lines else proc.stderr.strip()
    return {"skipped": False, "ok": proc.returncode == 0 and "PASS" in last, "summary": last}


def run_audit(
    repo_root: Path = ROOT,
    registry_path: Path | None = None,
    *,
    with_oncograph: bool = True,
    with_orgacell: bool = False,
    with_biolm: bool = False,
    with_leanlm: bool = False,
) -> dict[str, Any]:
    """Run live repository-wide NBI architecture audit."""
    reg_path = registry_path if registry_path is not None else repo_root / "protocol" / "NBI-BENCH-REGISTRY.psv"
    reg = load_and_verify_registry(reg_path, repo_root)
    fw = _firewall_self_matrix()

    anchor_errors: list[str] = []
    anchor_status: dict[str, Any] = {}
    for cid, meta in COMPONENTS.items():
        present = []
        missing = []
        for rel in meta["local_anchors"]:
            if (repo_root / rel).is_file():
                present.append(rel)
            else:
                missing.append(rel)
                anchor_errors.append(f"{cid}: missing required anchor {rel}")
        optional = {
            rel: ("present" if (repo_root / rel).is_file() else "pending_pr")
            for rel in meta.get("optional_pending_anchors", [])
        }
        anchor_status[cid] = {"present": present, "missing": missing, "optional": optional}

    lean_mod = _load_lean_bridge(repo_root)
    lean_inv = lean_mod.inventory_lean_dir(repo_root / "lean", repo_root=repo_root)
    heldout_list_path = repo_root / "protocol" / "JEPA-LEANLM-HELDOUT-LIST-2026-12-17.md"
    live_tasks_sha = ""
    heldout_list_sha_ok = False
    with tempfile.TemporaryDirectory() as td:
        exp_rep = lean_mod.export_tasks(
            repo_root / "lean",
            Path(td) / "tasks.jsonl",
            repo_root=repo_root,
            split_seed=20261217,
            include_verdict_arithmetic=False,
        )
        live_tasks_sha = exp_rep["tasks_sha256"]
    if heldout_list_path.is_file():
        heldout_list_sha_ok = live_tasks_sha in heldout_list_path.read_text(encoding="utf-8")

    lean_summary = {
        "ok": (
            lean_inv["total_forbidden_files"] == 0
            and not lean_inv["parse_warnings"]
            and heldout_list_sha_ok
        ),
        "total_files": lean_inv["total_files"],
        "total_theorems": lean_inv["total_theorems"],
        "unique_statements": lean_inv["unique_statements"],
        "duplicate_statement_groups": lean_inv["duplicate_statement_groups"],
        "total_forbidden_files": lean_inv["total_forbidden_files"],
        "parse_warnings": lean_inv["parse_warnings"],
        "live_tasks_sha256": live_tasks_sha,
        "heldout_list_sha_ok": heldout_list_sha_ok,
    }

    manifest_path = repo_root / "aureliadb" / "data" / "manifest.json"
    adb_summary: dict[str, Any] = {"ok": False}
    if manifest_path.is_file():
        mdata = json.loads(manifest_path.read_text(encoding="utf-8"))
        adb_summary = {
            "ok": True,
            "experiments": mdata.get("graph", {}).get("experiments"),
            "cohorts": mdata.get("graph", {}).get("cohorts"),
            "edges_total": mdata.get("graph", {}).get("edges_total"),
            "schema_version": mdata.get("schema_version"),
        }

    concepts_path = repo_root / "ontology" / "data" / "concepts.psv"
    missing_nbi_nodes: list[str] = []
    if concepts_path.is_file():
        c_ids = {
            ln.split("|", 1)[0].strip()
            for ln in concepts_path.read_text(encoding="utf-8").splitlines()
            if ln.strip() and not ln.lstrip().startswith("#")
        }
        missing_nbi_nodes = [nid for nid in REQUIRED_ONCOGRAPH_NBI_NODES if nid not in c_ids]
    else:
        missing_nbi_nodes = list(REQUIRED_ONCOGRAPH_NBI_NODES)
    nbi_nodes_ok = not missing_nbi_nodes

    oncograph_summary: dict[str, Any] = {"skipped": not with_oncograph, "ok": nbi_nodes_ok, "nbi_nodes_ok": nbi_nodes_ok, "missing_nbi_nodes": missing_nbi_nodes}
    if with_oncograph:
        val_p = subprocess.run(
            [sys.executable, "-I", "-B", str(repo_root / "ontology" / "oncograph.py"), "validate"],
            cwd=repo_root,
            capture_output=True,
            text=True,
            check=False,
        )
        leak_p = subprocess.run(
            [sys.executable, "-I", "-B", str(repo_root / "ontology" / "oncograph.py"), "leak-check"],
            cwd=repo_root,
            capture_output=True,
            text=True,
            check=False,
        )
        oncograph_summary = {
            "skipped": False,
            "ok": val_p.returncode == 0 and "VALIDATE: PASS" in val_p.stdout and leak_p.returncode == 0 and "0 error(s)" in leak_p.stdout and nbi_nodes_ok,
            "nbi_nodes_ok": nbi_nodes_ok,
            "missing_nbi_nodes": missing_nbi_nodes,
            "validate_line": (val_p.stdout.strip().splitlines()[0] if val_p.stdout.strip() else val_p.stderr.strip()),
            "leak_check_line": (leak_p.stdout.strip().splitlines()[-1] if leak_p.stdout.strip() else leak_p.stderr.strip()),
        }

    orgacell_summary = (
        _run_selftest_subproc(repo_root, "orgacell/topological_organ_simulator.py")
        if with_orgacell
        else {"skipped": True, "ok": True}
    )
    biolm_summary = (
        _run_selftest_subproc(repo_root, "sim/jepa_biolm_loop_bridge.py")
        if with_biolm
        else {"skipped": True, "ok": True}
    )
    leanlm_summary = (
        _run_selftest_subproc(repo_root, "sim/jepa_leanlm_bridge.py")
        if with_leanlm
        else {"skipped": True, "ok": True}
    )

    overall_ok = (
        reg["ok"]
        and fw["ok"]
        and not anchor_errors
        and lean_summary["ok"]
        and adb_summary["ok"]
        and oncograph_summary["ok"]
        and orgacell_summary["ok"]
        and biolm_summary["ok"]
        and leanlm_summary["ok"]
    )

    return {
        "schema_version": SCHEMA_VERSION,
        "status": "PASS" if overall_ok else "FAIL",
        "registry": reg,
        "firewall": fw,
        "anchors_ok": not anchor_errors,
        "anchor_errors": anchor_errors,
        "anchors": anchor_status,
        "lean": lean_summary,
        "aureliadb": adb_summary,
        "oncograph": oncograph_summary,
        "orgacell": orgacell_summary,
        "biolm_bridge": biolm_summary,
        "leanlm_bridge": leanlm_summary,
    }


def build_manifest() -> dict[str, Any]:
    """Return the machine-readable NBI architecture manifest."""
    return {
        "schema_version": SCHEMA_VERSION,
        "research_only": True,
        "human_checked": False,
        "planes": {
            "A": "Biological & empirical models (C2-C4): CellGemma, OrgaCell, OrgaGemma + mechanistic_core",
            "B": "Symbolic evidence, formal kernel & verdict memory (C3, C5, C6): OncoGraph, lean_kernel, AureliaDB",
            "C": "Cross-cutting agent tool models (not C7/C8, non-biological): JEPA-BioLM, JEPA-LeanLM",
        },
        "firewall_rules": ["F1", "F2", "F3", "F4", "F5", "F6", "F7"],
        "components": COMPONENTS,
        "ecosystem_repositories": list(ECOSYSTEM_REPOS),
    }


def run_selftest() -> bool:
    """Run isolated self-tests covering firewall, registry tamper detection, and manifest."""
    checks: list[tuple[str, bool, str]] = []

    def check(name: str, cond: bool, detail: str = "") -> None:
        checks.append((name, bool(cond), detail))

    fw = _firewall_self_matrix()
    check("firewall_matrix_19", fw["ok"], str(fw["failures"]))

    man = build_manifest()
    core = [k for k, v in man["components"].items() if v["kind"] == "core_component"]
    check("manifest_six_core_components", len(core) == 6, str(core))
    check("manifest_five_repos", len(man["ecosystem_repositories"]) == 5)

    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        for d in ("protocol", "sim", "results"):
            (tmp / d).mkdir()
        (tmp / "protocol" / "P.md").write_text("# prereg\n", encoding="utf-8")
        (tmp / "sim" / "s.py").write_text("x = 1\n", encoding="utf-8")
        (tmp / "results" / "f.md").write_text("# facts\n", encoding="utf-8")
        good_sha = _sha256_file(tmp / "sim" / "s.py")
        hdr = "|".join(REGISTRY_COLUMNS)

        # Build minimal 6-component registry (valid).
        base_rows = [
            f"r1|cellgemma|C2|A|pert|k562|protocol/P.md|sim/s.py|{good_sha}|results/f.md|dr|+0.0067|0|mean|0.25|PASS|likely_seen|ok",
            f"r2|orgacell|C3|A|spatial|liver|protocol/P.md|sim/s.py|{good_sha}|results/f.md|p|0.015|0.05|null|-|PASS|unseen_by_us_public|ok",
            f"r3|orgagemma|C2-C3|A|met|msk|protocol/P.md|sim/s.py|{good_sha}|results/f.md|auroc|+0.029|0|base|0.267|PASS|heldout_split|ok",
            f"r4|oncograph|C3|B|kg|graph|-|sim/s.py|{good_sha}|-|errs|0|0|none|-|PASS|internal_structural|ok",
            f"r5|jepa_biolm|agent_tool|C|code|b1|external:hm|external:hm|external|results/f.md|comp|78.30|85.48|start|-|FAIL|decontaminated_post_d3e0aeb|ok",
            f"r6|jepa_leanlm|agent_tool|C|proof|lean|pending:p|pending:s|pending|pending:f|pass1|-|-|base|-|PENDING_RUN|not_applicable|ok",
        ]
        reg_p = tmp / "protocol" / "R.psv"
        reg_p.write_text("# comment\n" + hdr + "\n" + "\n".join(base_rows) + "\n", encoding="utf-8")
        res_ok = load_and_verify_registry(reg_p, tmp)
        check("registry_valid_6comp", res_ok["ok"] and res_ok["verified_sha256_digests"] == 4, str(res_ok))

        # Negative control 1: tampered script fails SHA-256 verification.
        (tmp / "sim" / "s.py").write_text("x = 2\n", encoding="utf-8")
        res_tamper = load_and_verify_registry(reg_p, tmp)
        check("registry_detects_sha_mismatch", not res_tamper["ok"] and any("SHA-256 mismatch" in e for e in res_tamper["errors"]))
        (tmp / "sim" / "s.py").write_text("x = 1\n", encoding="utf-8")

        # Negative control 2: Plane C component tagged as layer C2 is rejected.
        bad_plane = base_rows[:]
        bad_plane[4] = bad_plane[4].replace("|agent_tool|", "|C2|")
        reg_p.write_text(hdr + "\n" + "\n".join(bad_plane) + "\n", encoding="utf-8")
        res_plane = load_and_verify_registry(reg_p, tmp)
        check("registry_detects_plane_c_layer_violation", not res_plane["ok"])

        # Negative control 3: path traversal rejected.
        bad_esc = base_rows[:]
        bad_esc[0] = bad_esc[0].replace("results/f.md", "../outside.md")
        reg_p.write_text(hdr + "\n" + "\n".join(bad_esc) + "\n", encoding="utf-8")
        res_esc = load_and_verify_registry(reg_p, tmp)
        check("registry_detects_path_escape", not res_esc["ok"])

        # Negative control 4: missing core component rejected.
        reg_p.write_text(hdr + "\n" + "\n".join(base_rows[:-1]) + "\n", encoding="utf-8")
        res_miss = load_and_verify_registry(reg_p, tmp)
        check("registry_detects_missing_core_component", not res_miss["ok"])

    passed = sum(1 for _, ok, _ in checks if ok)
    for name, ok, detail in checks:
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f" ({detail})" if detail and not ok else ""))
    all_ok = passed == len(checks)
    print(f"NBI_ARCHITECTURE_SELFTEST: {'PASS' if all_ok else 'FAIL'} ({passed}/{len(checks)})")
    return all_ok


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="NBI global architecture contract & auditor.")
    parser.add_argument("--selftest", action="store_true", help="Run isolated self-tests.")
    parser.add_argument("--audit", action="store_true", help="Run live repository NBI audit.")
    parser.add_argument("--manifest", action="store_true", help="Print NBI manifest JSON.")
    parser.add_argument("--check-edge", action="store_true", help="Check one edge against F1-F7.")
    parser.add_argument("--registry", type=Path, default=DEFAULT_REGISTRY, help="Bench registry PSV.")
    parser.add_argument("--with-orgacell", action="store_true", help="Also run OrgaCell --selftest.")
    parser.add_argument("--with-biolm", action="store_true", help="Also run JEPA-BioLM bridge --selftest.")
    parser.add_argument("--with-leanlm", action="store_true", help="Also run JEPA-LeanLM bridge --selftest.")
    parser.add_argument("--with-all", action="store_true", help="Run OrgaCell, BioLM, and LeanLM selftests.")
    parser.add_argument("--skip-oncograph", action="store_true", help="Skip OncoGraph subprocess check.")
    parser.add_argument("--out-json", type=Path, default=None, help="Write audit JSON to file.")
    parser.add_argument("--src", type=str, default="")
    parser.add_argument("--dst", type=str, default="")
    parser.add_argument("--artifact", type=str, default="")
    parser.add_argument("--guard-verified", action="store_true")
    parser.add_argument("--oracle-verified", action="store_true")
    parser.add_argument("--split", type=str, default="train")
    parser.add_argument("--contaminated", action="store_true")
    parser.add_argument("--cpu-fallback", action="store_true")
    args = parser.parse_args(argv)

    if args.selftest:
        return 0 if run_selftest() else 1

    if args.manifest:
        print(json.dumps(build_manifest(), indent=2))
        return 0

    if args.check_edge:
        if not args.src or not args.dst or not args.artifact:
            parser.error("--check-edge requires --src, --dst, and --artifact")
        res = evaluate_edge(
            args.src,
            args.dst,
            args.artifact,
            guard_verified=args.guard_verified,
            oracle_verified=args.oracle_verified,
            split=args.split,
            is_contaminated=args.contaminated,
            is_cpu_fallback=args.cpu_fallback,
        )
        print(json.dumps(res, indent=2))
        return 0 if res["decision"] == "ALLOW" else 1

    if args.audit:
        rep = run_audit(
            repo_root=ROOT,
            registry_path=args.registry,
            with_oncograph=not args.skip_oncograph,
            with_orgacell=args.with_orgacell or args.with_all,
            with_biolm=args.with_biolm or args.with_all,
            with_leanlm=args.with_leanlm or args.with_all,
        )
        if args.out_json is not None:
            args.out_json.parent.mkdir(parents=True, exist_ok=True)
            args.out_json.write_text(json.dumps(rep, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(rep, indent=2))
        return 0 if rep["status"] == "PASS" else 1

    parser.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
