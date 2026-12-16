"""Exact CpG beta-value binary Shannon methylation entropy and locus summary utilities."""

from __future__ import annotations

import math
from typing import Iterable


def cpg_methylation_entropy_bits(beta: float) -> float:
    """Return binary Shannon methylation entropy H(beta) in [0, 1] bits for a CpG beta-value in [0, 1]."""
    if math.isnan(beta) or beta < 0.0 or beta > 1.0:
        raise ValueError(f"CpG beta-value must lie in [0.0, 1.0], got {beta!r}")
    if beta == 0.0 or beta == 1.0:
        return 0.0
    return -(beta * math.log2(beta) + (1.0 - beta) * math.log2(1.0 - beta))


def mean_locus_entropy_bits(betas: Iterable[float]) -> float:
    """Compute arithmetic mean CpG methylation entropy across a non-empty genomic locus."""
    vals = [cpg_methylation_entropy_bits(float(b)) for b in betas]
    if not vals:
        raise ValueError("betas must contain at least one CpG site")
    return sum(vals) / float(len(vals))
