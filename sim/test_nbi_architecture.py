"""Pytest suite for the Neuro-Bio-Informatics (NBI) architecture and JEPA-LeanLM bridge.

Written 2026-12-17 by a language model (Antigravity / Gemini). Not human-checked.
Research only; no clinical, diagnostic, prognostic, or therapeutic claim.
"""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
NBI_SCRIPT = ROOT / "sim" / "nbi_architecture.py"
LEAN_BRIDGE = ROOT / "sim" / "jepa_leanlm_bridge.py"


def _run_isolated(script: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-I", "-B", str(script), *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


def test_jepa_leanlm_bridge_selftest_isolated() -> None:
    proc = _run_isolated(LEAN_BRIDGE, "--selftest")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "JEPA_LEANLM_BRIDGE_SELFTEST: PASS" in proc.stdout


def test_nbi_architecture_selftest_isolated() -> None:
    proc = _run_isolated(NBI_SCRIPT, "--selftest")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "NBI_ARCHITECTURE_SELFTEST: PASS" in proc.stdout


def test_nbi_live_audit_and_orgacell_selftest() -> None:
    proc = _run_isolated(NBI_SCRIPT, "--audit", "--with-all")
    assert proc.returncode == 0, proc.stdout + proc.stderr
    report = json.loads(proc.stdout)
    assert report["status"] == "PASS"
    assert report["registry"]["ok"] is True
    assert report["registry"]["registry_path"] == "protocol/NBI-BENCH-REGISTRY.psv"
    assert report["registry"]["row_count"] == 49
    assert report["registry"]["verified_sha256_digests"] == 46
    assert report["firewall"]["ok"] is True
    assert report["firewall"]["total"] == 26
    assert report["lean"]["total_files"] >= 23
    assert report["lean"]["total_theorems"] >= 376
    assert report["lean"]["total_forbidden_files"] == 0
    assert report["lean"]["heldout_list_sha_ok"] is True
    assert report["lean_gates"]["ok"] is True
    assert report["lean_gates"]["gate_log_count"] == 21
    assert report["lean_gates"]["established_logs"] == 16
    assert len(report["lean_gates"]["covered_sha_matched_files"]) == 10
    assert "lean/VerdictArithmetic.lean" in report["lean_gates"]["stale_gate_log_files"]
    assert "lean/TopoStability.lean" in report["lean_gates"]["failed_only_files"]
    assert len(report["lean_gates"]["uncovered_files"]) == 11
    assert "lean/BioAlgorithms.lean" in report["lean_gates"]["uncovered_files"]
    assert "lean/AlcoholCancerModel.lean" in report["lean_gates"]["uncovered_files"]
    assert "lean/ExposomeCancerModel.lean" in report["lean_gates"]["uncovered_files"]
    assert "lean/JepaGeneInvariants.lean" in report["lean_gates"]["uncovered_files"]
    assert report["solver"]["ok"] is True
    assert report["solver"]["switch_dynamics_checks_passed"] is True
    assert report["solver"]["enclosure_controls_passed"] == 6
    assert report["solver"]["witness_accepted"] is True
    assert report["solver"]["solver_error_max_ratio"] == 7.824
    assert report["solver"]["solver_error_exceeds_10"] is False
    assert report["domain_layers"]["ok"] is True
    assert report["domain_layers"]["layer_count"] == 7
    assert report["domain_layers"]["total_slots"] == 261
    assert report["domain_layers"]["status_counts"]["FITTED"] == 3
    assert report["domain_layers"]["status_counts"]["VALIDATED_INTERNAL"] == 0
    assert report["domain_layers"]["status_counts"]["VALIDATED_EXTERNAL"] == 0
    assert report["domain_layers"]["l1_gate_counts"]["TESTED-PASS"] == 0
    assert report["domain_layers"]["l1_gate_counts"]["TESTED-FAIL"] == 6
    assert report["domain_layers"]["l1_gate_counts"]["TESTED-INCONCLUSIVE"] == 1
    assert report["domain_layers"]["l1_gate_counts"]["UNTESTED"] == 12
    assert report["aureliadb"]["experiments"] >= 352
    assert report["oncograph"]["ok"] is True
    assert report["oncograph"]["nbi_nodes_ok"] is True
    assert report["orgacell"]["ok"] is True
    assert report["jepagene_scaffold"]["ok"] is True
    assert report["biolm_bridge"]["ok"] is True
    assert report["leanlm_bridge"]["ok"] is True
    assert report["controls"]["ok"] is True
    assert report["controls"]["skipped"] is False
    assert report["controls"]["passed"] == 16
    assert report["controls"]["total"] == 16


def test_jepa_leanlm_export_dedup_and_no_proof_leak(tmp_path: Path) -> None:
    out_jsonl = tmp_path / "tasks.jsonl"
    proc = _run_isolated(LEAN_BRIDGE, "--export-tasks", "--out-jsonl", str(out_jsonl))
    assert proc.returncode == 0, proc.stdout + proc.stderr
    summary = json.loads(proc.stdout)
    assert summary["proof_stripped"] is True
    rows = [json.loads(ln) for ln in out_jsonl.read_text(encoding="utf-8").splitlines()]
    assert len(rows) == summary["total_tasks"]
    # Every statement_sha256 must appear strictly once (zero cross-split duplicate leakage).
    hashes = [r["statement_sha256"] for r in rows]
    assert len(hashes) == len(set(hashes))
    splits = {r["split"] for r in rows}
    assert splits == {"train", "validation", "test_ext"}
    for r in rows:
        assert r["ollama_payload"]["raw"] is True
        assert r["ollama_payload"]["options"]["num_gpu"] == 0
        assert "reference_proof" not in r


def test_nbi_cli_check_edge_firewall() -> None:
    deny = _run_isolated(
        NBI_SCRIPT,
        "--check-edge",
        "--src",
        "jepa_biolm",
        "--dst",
        "cellgemma",
        "--artifact",
        "bio_prediction",
        "--oracle-verified",
    )
    assert deny.returncode == 1
    assert json.loads(deny.stdout)["rule_id"] == "F1"

    deny_f1_jg = _run_isolated(
        NBI_SCRIPT,
        "--check-edge",
        "--src",
        "jepa_biolm",
        "--dst",
        "jepa_gene",
        "--artifact",
        "bio_prediction",
        "--oracle-verified",
    )
    assert deny_f1_jg.returncode == 1
    assert json.loads(deny_f1_jg.stdout)["rule_id"] == "F1"

    deny_f3b = _run_isolated(
        NBI_SCRIPT,
        "--check-edge",
        "--src",
        "jepa_gene",
        "--dst",
        "cellgemma",
        "--artifact",
        "dna_embedding",
    )
    assert deny_f3b.returncode == 1
    assert json.loads(deny_f3b.stdout)["rule_id"] == "F3b"

    allow_f3b = _run_isolated(
        NBI_SCRIPT,
        "--check-edge",
        "--src",
        "jepa_gene",
        "--dst",
        "cellgemma",
        "--artifact",
        "dna_embedding",
        "--guard-verified",
    )
    assert allow_f3b.returncode == 0
    assert json.loads(allow_f3b.stdout)["rule_id"] == "F3b_OK"

    allow = _run_isolated(
        NBI_SCRIPT,
        "--check-edge",
        "--src",
        "cellgemma",
        "--dst",
        "orgacell",
        "--artifact",
        "signature",
        "--guard-verified",
    )
    assert allow.returncode == 0
    assert json.loads(allow.stdout)["decision"] == "ALLOW"
