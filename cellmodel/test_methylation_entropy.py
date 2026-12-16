"""Unit and negative-control tests for CpG methylation Shannon entropy."""

from __future__ import annotations

import math
import pytest

from cellmodel.methylation_entropy import cpg_methylation_entropy_bits, mean_locus_entropy_bits


def test_cpg_entropy_boundaries_symmetry_and_maximum() -> None:
    assert cpg_methylation_entropy_bits(0.0) == 0.0
    assert cpg_methylation_entropy_bits(1.0) == 0.0
    assert cpg_methylation_entropy_bits(0.5) == pytest.approx(1.0, abs=1e-12)
    assert cpg_methylation_entropy_bits(0.25) == pytest.approx(cpg_methylation_entropy_bits(0.75), abs=1e-12)
    assert 0.0 < cpg_methylation_entropy_bits(0.2) < cpg_methylation_entropy_bits(0.5)
    assert mean_locus_entropy_bits([0.0, 0.5, 1.0]) == pytest.approx(1.0 / 3.0, abs=1e-12)


def test_cpg_entropy_rejects_invalid_inputs_negative_control() -> None:
    for bad in (-0.01, 1.01, float("nan"), float("inf")):
        with pytest.raises(ValueError):
            cpg_methylation_entropy_bits(bad)
    with pytest.raises(ValueError):
        mean_locus_entropy_bits([])
