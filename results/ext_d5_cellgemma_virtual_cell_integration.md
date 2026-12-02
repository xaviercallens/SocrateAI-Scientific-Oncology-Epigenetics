Written 2026-12-02 by Antigravity (Gemini); not human-checked.
Stream D5 architecture specification, live Hugging Face Hub audit (`google/cellgemma-e4b`), and verified pre-registration-safe Prior Bridge blueprint connecting Google DeepMind's CellGemma virtual-cell model to SocrateAI's `cellmodel/`, `callens_maurin/`, and Stream D2/D3 Phase I Prior Grounding.
Research infrastructure and hypothesis generation only (`layers/POLICY.md`). Zero clinical claims, zero treatment guidance, zero NHANES or real patient outcomes touched.

# Stream D5: Leveraging Google DeepMind CellGemma (`google/cellgemma-e4b`) Within SocrateAI's Anti-Leakage Architecture

- **Rule commit seen:** `22d4bb204a06f31ee8e859745a3f14d894b10b61`
- **Audited model checkpoint:** `google/cellgemma-e4b` (Hugging Face commit `6212145e0131d3744171739ea5232afc6aaa7c76`, last modified `2026-12-01T13:21:17.000Z`, license `apache-2.0`, ungated)
- **Architecture (`[V]` from `config.json` & Hub metadata):** `Gemma4ForCausalLM` (`gemma4_text`), `7,730,531,370` total BF16 parameters (`4.5B` effective parameters via Per-Layer Embeddings), `42` layers, `hidden_size = 2560`, `vocab_size = 282,240` (~20K dedicated whole-gene tokens), `sliding_window = 512`, `max_position_embeddings = 131,072`, storage `15.60 GB` (fits on a single local workstation GPU for privacy-preserving on-premise runs).
- **Proposed Prior Bridge code SHA-256:** `1b0563a403c0dac43786bd29e2099e4da19ccdca0cb79639f5d801a8fc25b787` (verified via `--selftest` against `cellmodel/clonal_expansion.py`: `SELFTEST PASS`, `4/4`)

## 1. Where CellGemma Fits in SocrateAI (Strictly Phase I — Before the Freeze Wall)

`cellmodel/README.md` (line 110) explicitly defines the hook for virtual-cell models: *"Single-cell and 'virtual cell' models -> a predicted change in proliferation after a perturbation -> a value for `log_effect` on `g`, to be tested in people."* In SocrateAI's Stream D2 Firewall (`results/ext_d2_alphaevolve_socrateai_design.md`), **CellGemma sits in Phase I (Prior Grounding)** alongside **AlphaFold 3/DB** and **AlphaGenome**:

1. **Mandatory Rival Alignment (`Mean Shift Baseline`):** CellGemma is architecturally trained to predict *residual* differential expression (`+GENE`/`-GENE`) relative to a dataset-wide Mean-Shift Baseline. SocrateAI's Prior Bridge preserves this exact rival structure: a virtual-cell prior is shrunk to `log_effect = 0.0` unless its proliferation/arrest panel residual clears BOTH `|z| >= 2.0` AND `|delta LFC| >= 0.15` over the Mean-Shift Baseline.
2. **Concrete Layer-1 & Layer-3 SocrateAI Integration Hooks:**
   - **`l1_spatial_single_cell` & `l1_clonal_core` (`cellmodel/clonal_expansion.py`):** In-silico CRISPR knockouts (`hepg2`, `jurkat`, `k562`, `rpe1`, `vcc`, `norman` decoders) and small-molecule perturbation screens (`tahoe`, `emeraldbay`, `sciplex`, `l1000` decoders) emit bounded, SHA-256-stamped `Period(site="g", log_effect=...)` priors *prior to pre-registration*.
   - **`l1_epigenetic_state` (`MODEL-H.md`, `U4`, `F4`):** CellGemma covers **10/10** SocrateAI epigenetic-machinery genes (`DNMT1`, `DNMT3A`, `DNMT3B`, `TET1`, `TET2`, `TET3`, `SETD2`, `EZH2`, `SUZ12`, `EED`) in `tahoe`/`emeraldbay`/`sciplex`/`parse`/`tisch` decoders and **35/35 (`100%`)** in `kg_sentences.json` (`19,881` entries), enabling hypothesis generation on demethylating agents and `DNMT3B`/`SETD2`/`EZH2` perturbations.
   - **`l1_immune_layer` & Network Model `R` (`callens_maurin/res.py`):** CellGemma's `parse`/`dong` cytokine decoders, `tisch` tumor-microenvironment decoder, and wet-lab GPNMB CAR-T antigen-sensitization workflow map onto an explicit `antigen_visibility_delta` prior (`B2M`, `HLA-A/B/C`, `TAP1/2`, `NLRC5`, `GPNMB`) for pre-registered hypothesis tests of immune escape `E` (never modifying `immunity.json` without a pre-registered test).
   - **Privacy-First Local Execution (`layers/POLICY.md` Rule 7):** Because CellGemma runs locally on a single GPU under Apache 2.0, future institutional collaborators with restricted single-cell patient tumor data can compute aggregate perturbation priors inside their approved environment without exporting individual-level data to external APIs.

## 2. Live Audit of All 13 Pretrained ExpressionDecoders & `kg_sentences.json` (`35` SocrateAI Key Genes)

| Decoder | Perturbation Modality | Output Genes | SocrateAI 35-Gene Coverage | Missing SocrateAI Genes |
|---|---|---:|---:|---|
| `tahoe` | Small Molecules | 19,720 | **35/35** | none |
| `l1000` | Small Molecules | 11,923 | **31/35** | TET2, SRSF2, TET1, CD274 |
| `emeraldbay` | Small Molecules | 19,860 | **35/35** | none |
| `sciplex` | Small Molecules | 18,947 | **35/35** | none |
| `hepg2` | CRISPR Genetic (Nadig/Replogle) | 18,238 | **33/35** | B2M, HLA-A |
| `jurkat` | CRISPR Genetic (Nadig/Replogle) | 18,238 | **33/35** | B2M, HLA-A |
| `k562` | CRISPR Genetic (Nadig/Replogle) | 18,238 | **33/35** | B2M, HLA-A |
| `rpe1` | CRISPR Genetic (Nadig/Replogle) | 18,238 | **33/35** | B2M, HLA-A |
| `vcc` | CRISPR Genetic | 18,080 | **33/35** | SETD2, HLA-A |
| `norman` | CRISPR Combinatorial | 18,149 | **33/35** | B2M, HLA-A |
| `parse` | Cytokines | 18,330 | **35/35** | none |
| `dong` | Cytokines | 14,985 | **34/35** | FAT1 |
| `tisch` | Clinical Tumor Microenvironment | 18,542 | **35/35** | none |

- **`kg_sentences.json` (`19,881` protein-network entries):** **`35/35` (`100%`)** of SocrateAI's tracked genes (all 15 D1 drivers, all 10 epigenetic-machinery genes, and all 10 immune/proliferation/aspirin-axis genes including `GPNMB`, `B2M`, `HLA-A`, `CD274`, `IFNG`, `MKI67`, `MYC`, `CCND1`, `PTGS1`, `PTGS2`) are present in CellGemma's local protein-network knowledge graph.

## 3. Live Audit of All 32 Official Held-Out Splits vs Mean-Shift Baseline (`README.md`)

- **Summary (`n = 32` splits):** Mean CellGemma Pearson $\Delta$ = **`0.4266`** vs Mean Shift Baseline **`0.2859`** (mean gain **`+0.1406`**; range `+0.02` on `L1000:Unseen Cell Line` to `+0.31` on `TISCH:Within-Study`).
- **Critical Reliability Flags for SocrateAI:** **`7/32` splits** exhibit 1-SD band overlap with the Mean Shift Baseline, and **`10/32` splits** have absolute Pearson $\Delta < 0.30$ (see Opposite Findings in `results/ext_d5_cellgemma_virtual_cell_facts.md`).

| Dataset | Split | CellGemma (Pearson $\Delta$) | Mean Shift Baseline | Gain | 1-SD Overlap |
|---|---|---:|---:|---:|---|
| Tahoe | Unseen Pert./Cell | 0.76 ± 0.01 | 0.56 ± 0.02 | +0.20 | no |
| Tahoe | Unseen Perturbation | 0.56 ± 0.02 | 0.26 ± 0.02 | +0.30 | no |
| Tahoe | Unseen Mechanism | 0.56 ± 0.01 | 0.30 ± 0.02 | +0.26 | no |
| Tahoe | Unseen Cell Line | 0.73 ± 0.01 | 0.59 ± 0.02 | +0.14 | no |
| EmeraldBay | Unseen Pert./Cell | 0.48 ± 0.02 | 0.30 ± 0.02 | +0.18 | no |
| EmeraldBay | Unseen Perturbation | 0.25 ± 0.01 | 0.05 ± 0.01 | +0.20 | no |
| EmeraldBay | Unseen Mechanism | 0.34 ± 0.02 | 0.08 ± 0.01 | +0.26 | no |
| EmeraldBay | Unseen Cell Line | 0.43 ± 0.02 | 0.25 ± 0.02 | +0.18 | no |
| SciPlex | Unseen Pert./Cell | 0.23 ± 0.02 | 0.09 ± 0.02 | +0.14 | no |
| SciPlex | Unseen Perturbation | 0.28 ± 0.02 | 0.10 ± 0.01 | +0.18 | no |
| SciPlex | Unseen Mechanism | 0.24 ± 0.04 | 0.11 ± 0.03 | +0.13 | no |
| L1000 | Unseen Pert./Cell | 0.38 ± 0.01 | 0.28 ± 0.01 | +0.10 | no |
| L1000 | Unseen Perturbation | 0.34 ± 0.01 | 0.18 ± 0.01 | +0.16 | no |
| L1000 | Unseen Cell Line | 0.15 ± 0.01 | 0.13 ± 0.01 | +0.02 | YES (overlap) |
| Parse | Unseen Pert./Cell | 0.30 ± 0.01 | 0.20 ± 0.01 | +0.10 | no |
| Parse | Unseen Perturbation | 0.16 ± 0.01 | 0.06 ± 0.01 | +0.10 | no |
| Parse | Unseen Donor | 0.20 ± 0.02 | 0.16 ± 0.01 | +0.04 | no |
| Parse | Unseen Cell Type | 0.29 ± 0.02 | 0.21 ± 0.02 | +0.08 | no |
| Dong | Unseen Pert./Cell | 0.56 ± 0.10 | 0.39 ± 0.11 | +0.17 | YES (overlap) |
| Dong | Unseen Perturbation | 0.47 ± 0.06 | 0.36 ± 0.06 | +0.11 | YES (overlap) |
| Dong | Unseen Donor | 0.58 ± 0.05 | 0.47 ± 0.06 | +0.11 | YES (overlap) |
| Dong | Unseen Cell Type | 0.53 ± 0.06 | 0.50 ± 0.06 | +0.03 | YES (overlap) |
| Nadig/Replogle HepG2 | Unseen Perturbation | 0.57 ± 0.01 | 0.44 ± 0.01 | +0.13 | no |
| Nadig/Replogle Jurkat | Unseen Perturbation | 0.45 ± 0.02 | 0.35 ± 0.01 | +0.10 | no |
| Nadig/Replogle K562 | Unseen Perturbation | 0.45 ± 0.02 | 0.34 ± 0.01 | +0.11 | no |
| Nadig/Replogle RPE1 | Unseen Perturbation | 0.61 ± 0.02 | 0.54 ± 0.02 | +0.07 | no |
| VCC | Unseen Perturbation | 0.16 ± 0.02 | 0.11 ± 0.01 | +0.05 | no |
| Norman | Both Genes Seen | 0.74 ± 0.02 | 0.53 ± 0.05 | +0.21 | no |
| Norman | One Gene Seen | 0.49 ± 0.02 | 0.46 ± 0.02 | +0.03 | YES (overlap) |
| Norman | Both Genes Unseen | 0.55 ± 0.03 | 0.48 ± 0.05 | +0.07 | YES (overlap) |
| TISCH | Within-Study | 0.53 ± 0.01 | 0.22 ± 0.01 | +0.31 | no |
| TISCH | Cross-Study | 0.28 ± 0.02 | 0.05 ± 0.01 | +0.23 | no |

## 4. Verified CellGemma-to-`cellmodel` Prior Bridge Proposal (SHA-256 `1b0563a403c0dac43786bd29e2099e4da19ccdca0cb79639f5d801a8fc25b787`)

Proposed target path (for main-session review): `tools/virtual_cell/cellgemma_prior_bridge.py`.

```python
#!/usr/bin/env python3
"""SocrateAI Stream D5: Pre-Registration-Safe CellGemma (google/cellgemma-e4b)
Virtual-Cell Prior Bridge to cellmodel/ and callens_maurin/res.py.

Written 2026-12-02 by Antigravity (Gemini); not human-checked.
Hypothesis-generation and pre-registration research infrastructure only.
Zero clinical claims, zero patient guidance, zero NHANES or real cancer outcomes.
Maps frozen Stage-1/Stage-2 perturbation log-fold-change (LFC) vectors relative
to the mandatory Mean-Shift Baseline rival into bounded mechanistic prior specs
for cellmodel.Period(site="g", log_effect=...) and network-model R immune
visibility hypotheses, strictly BEFORE the Freeze Wall.
"""
from __future__ import annotations

import hashlib
import json
import math
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np

# Canonical gene-program signatures (fixed a priori before any perturbation read)
PROLIFERATION_PANEL = ("MKI67", "TOP2A", "PCNA", "CCND1", "CDK4", "MYC", "BIRC5", "MCM2")
CELL_CYCLE_ARREST_PANEL = ("CDKN1A", "CDKN2A", "TP53", "GADD45A", "BTG2", "RB1")
ANTIGEN_PRESENTATION_PANEL = ("B2M", "HLA-A", "HLA-B", "HLA-C", "TAP1", "TAP2", "NLRC5", "GPNMB")
EPIGENETIC_MAINTENANCE_PANEL = ("DNMT1", "DNMT3A", "DNMT3B", "UHRF1", "EZH2", "SUZ12", "EED", "SETD2")

# Hard prior bounds to prevent unphysical virtual-cell extrapolations
MAX_ABS_LOG_EFFECT_G = 1.0  # bounds clonal growth multiplier to [e^-1, e^+1] ~ [0.37x, 2.72x]
MIN_RIVAL_MARGIN_Z = 2.0    # CellGemma residual must exceed Mean-Shift baseline by >= 2.0 SE on panel
MIN_ABS_RESIDUAL_LFC = 0.15 # minimum biological residual LFC floor against tiny-noise false positives


@dataclass(frozen=True)
class PerturbationPriorSpec:
    perturbation_id: str
    decoder_dataset: str
    baseline_context: str
    prolif_score_cg: float
    prolif_score_meanshift: float
    residual_delta_prolif: float
    proposed_log_effect_g: float
    antigen_visibility_delta: float
    epigenetic_program_delta: float
    clears_meanshift_rival: bool
    caveat_flags: tuple[str, ...]
    provenance_sha256: str


def _panel_mean(lfc_map: dict[str, float], genes: tuple[str, ...]) -> tuple[float, int]:
    vals = [float(lfc_map[g]) for g in genes if g in lfc_map and math.isfinite(float(lfc_map[g]))]
    if not vals:
        return 0.0, 0
    return float(np.mean(vals)), len(vals)


def compute_virtual_cell_prior(
    perturbation_id: str,
    decoder_dataset: str,
    baseline_context: str,
    cellgemma_lfc: dict[str, float],
    meanshift_lfc: dict[str, float],
    calibration_slope_alpha: float = 0.25,
    split_pearson_delta: float | None = None,
) -> PerturbationPriorSpec:
    """Convert paired (CellGemma Stage-2 LFC, Mean-Shift Baseline LFC) vectors into
    a frozen, bounded pre-registration prior for cellmodel.Period(site='g').

    Note: calibration_slope_alpha maps transcriptional proliferation LFC into
    clonal-growth log_effect and MUST be pre-specified or calibrated strictly on
    non-cancer ex-vivo doubling assays before crossing the Freeze Wall.
    """
    caveats: list[str] = []
    if split_pearson_delta is not None and split_pearson_delta < 0.30:
        caveats.append(f"LOW_DECODER_GENERALIZATION (Pearson_delta={split_pearson_delta:.2f} < 0.30)")

    p_pos_cg, n_pos = _panel_mean(cellgemma_lfc, PROLIFERATION_PANEL)
    p_neg_cg, n_neg = _panel_mean(cellgemma_lfc, CELL_CYCLE_ARREST_PANEL)
    p_pos_ms, _ = _panel_mean(meanshift_lfc, PROLIFERATION_PANEL)
    p_neg_ms, _ = _panel_mean(meanshift_lfc, CELL_CYCLE_ARREST_PANEL)

    if n_pos < 3 or n_neg < 2:
        caveats.append(f"SPARSE_PANEL_COVERAGE (prolif={n_pos}/{len(PROLIFERATION_PANEL)}, arrest={n_neg}/{len(CELL_CYCLE_ARREST_PANEL)})")

    # Net transcriptional proliferation index = mean(prolif LFC) - mean(arrest LFC)
    score_cg = p_pos_cg - p_neg_cg
    score_ms = p_pos_ms - p_neg_ms
    residual_prolif = score_cg - score_ms

    # Compute dispersion across panel genes to check whether residual clears Mean-Shift rival
    panel_resids = [
        float(cellgemma_lfc[g]) - float(meanshift_lfc.get(g, 0.0))
        for g in PROLIFERATION_PANEL
        if g in cellgemma_lfc
    ] + [
        -(float(cellgemma_lfc[g]) - float(meanshift_lfc.get(g, 0.0)))
        for g in CELL_CYCLE_ARREST_PANEL
        if g in cellgemma_lfc
    ]
    se_resid = float(np.std(panel_resids, ddof=1) / math.sqrt(len(panel_resids))) if len(panel_resids) >= 2 else float("inf")
    z_vs_rival = abs(residual_prolif) / max(se_resid, 1e-6)
    clears_rival = (
        (z_vs_rival >= MIN_RIVAL_MARGIN_Z)
        and (abs(residual_prolif) >= MIN_ABS_RESIDUAL_LFC)
        and all("SPARSE" not in c for c in caveats)
    )
    if not clears_rival:
        caveats.append(
            f"FAILS_MEANSHIFT_RIVAL_GATE (|z|={z_vs_rival:.2f}, |delta|={abs(residual_prolif):.3f})"
        )

    # Bounded log_effect on clonal growth g (shrunk to 0 if rival gate fails)
    raw_log_eff = calibration_slope_alpha * residual_prolif
    bounded_log_eff = float(np.clip(raw_log_eff, -MAX_ABS_LOG_EFFECT_G, MAX_ABS_LOG_EFFECT_G)) if clears_rival else 0.0

    # Antigen visibility (Model R / CAR-T sensitization axis) & Epigenetic maintenance axis
    ag_cg, _ = _panel_mean(cellgemma_lfc, ANTIGEN_PRESENTATION_PANEL)
    ag_ms, _ = _panel_mean(meanshift_lfc, ANTIGEN_PRESENTATION_PANEL)
    epi_cg, _ = _panel_mean(cellgemma_lfc, EPIGENETIC_MAINTENANCE_PANEL)
    epi_ms, _ = _panel_mean(meanshift_lfc, EPIGENETIC_MAINTENANCE_PANEL)

    payload = json.dumps(
        {
            "perturbation_id": perturbation_id,
            "decoder_dataset": decoder_dataset,
            "baseline_context": baseline_context,
            "cellgemma_lfc": {k: round(float(v), 6) for k, v in sorted(cellgemma_lfc.items())},
            "meanshift_lfc": {k: round(float(v), 6) for k, v in sorted(meanshift_lfc.items())},
        },
        sort_keys=True,
    )
    sha = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]

    return PerturbationPriorSpec(
        perturbation_id=perturbation_id,
        decoder_dataset=decoder_dataset,
        baseline_context=baseline_context,
        prolif_score_cg=round(score_cg, 4),
        prolif_score_meanshift=round(score_ms, 4),
        residual_delta_prolif=round(residual_prolif, 4),
        proposed_log_effect_g=round(bounded_log_eff, 4),
        antigen_visibility_delta=round(ag_cg - ag_ms, 4),
        epigenetic_program_delta=round(epi_cg - epi_ms, 4),
        clears_meanshift_rival=clears_rival,
        caveat_flags=tuple(caveats),
        provenance_sha256=sha,
    )


def evaluate_synthetic_cellmodel_impact(spec: PerturbationPriorSpec, repo_root: Path | None = None) -> dict[str, float]:
    """Evaluate bounded prior in cellmodel.clonal_expansion on an INVENTED synthetic profile."""
    if repo_root is not None:
        sys.path.insert(0, str(repo_root / "cellmodel"))
    import clonal_expansion as ce

    r, g, rho, lag = 0.164, 0.088, 4.38e-6, 5.0
    ages = np.array([50.0, 60.0, 70.0])
    h_base = ce.hazard(ages, r, g, rho, periods=[], lag=lag)
    periods = [ce.Period(start=45.0, stop=65.0, site="g", log_effect=spec.proposed_log_effect_g)]
    h_pert = ce.hazard(ages, r, g, rho, periods=periods, lag=lag)
    return {
        "hazard_ratio_age60": round(float(h_pert[1] / h_base[1]), 4),
        "hazard_ratio_age70": round(float(h_pert[2] / h_base[2]), 4),
    }


def selftest(repo_root: Path | None = None) -> bool:
    ok = []
    # 1. Planted antiproliferative + antigen-sensitizing perturbation (clears Mean-Shift rival)
    ms_base = {g: -0.05 for g in PROLIFERATION_PANEL + CELL_CYCLE_ARREST_PANEL + ANTIGEN_PRESENTATION_PANEL + EPIGENETIC_MAINTENANCE_PANEL}
    cg_antiprolif = dict(ms_base)
    for g in PROLIFERATION_PANEL:
        cg_antiprolif[g] = -0.95
    for g in CELL_CYCLE_ARREST_PANEL:
        cg_antiprolif[g] = +0.75
    for g in ("GPNMB", "B2M", "HLA-A"):
        cg_antiprolif[g] = +1.40
    spec1 = compute_virtual_cell_prior("SYN_DRUG_A", "tahoe", "SYN_EPITHELIAL", cg_antiprolif, ms_base, split_pearson_delta=0.56)
    ok.append(spec1.clears_meanshift_rival and spec1.proposed_log_effect_g < -0.3 and spec1.antigen_visibility_delta > 0.4)

    # 2. Planted null / pure mean-shift stress perturbation (MUST fail rival gate and shrink log_effect to 0.0)
    rng = np.random.default_rng(42)
    cg_null = {g: ms_base[g] + float(rng.normal(0.0, 0.02)) for g in ms_base}
    spec2 = compute_virtual_cell_prior("SYN_NULL_STRESS", "sciplex", "SYN_EPITHELIAL", cg_null, ms_base, split_pearson_delta=0.23)
    ok.append((not spec2.clears_meanshift_rival) and spec2.proposed_log_effect_g == 0.0 and any("LOW_DECODER_GENERALIZATION" in c for c in spec2.caveat_flags))

    # 3. Planted extreme unphysical LFC (MUST clamp to MAX_ABS_LOG_EFFECT_G = 1.0)
    cg_extreme = {g: (+20.0 if g in PROLIFERATION_PANEL else -20.0) for g in ms_base}
    spec3 = compute_virtual_cell_prior("SYN_EXTREME", "tahoe", "SYN_EPITHELIAL", cg_extreme, ms_base, split_pearson_delta=0.56)
    ok.append(abs(spec3.proposed_log_effect_g - MAX_ABS_LOG_EFFECT_G) < 1e-9)

    # 4. End-to-end cellmodel integration check (if repo_root supplied)
    if repo_root is not None:
        imp1 = evaluate_synthetic_cellmodel_impact(spec1, repo_root)
        imp2 = evaluate_synthetic_cellmodel_impact(spec2, repo_root)
        ok.append(imp1["hazard_ratio_age70"] < 0.85 and abs(imp2["hazard_ratio_age70"] - 1.0) < 1e-9)

    print("selftest (antiprolif+antigen clears rival, null stress shrunk to 0 + low-gen flag, extreme clamped, cellmodel link):", ok)
    print("SELFTEST", "PASS" if all(ok) else "FAIL")
    return all(ok)


if __name__ == "__main__":
    root = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("/home/kalxav/SocrateAI-Scientific-Oncology-Epigenetics")
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest(root) else 1)
    sys.exit(0 if selftest(root) else 1)
```
