#!/usr/bin/env python3
"""S3c plan item 7: control-arm events needed for 80 % power (Wald, alpha 0.05, equal arms) for the design ratios of results/s3c_colon_round3{a,b}_log.txt.
Reads only the printed design ratios (no outcome). Formula: Ec = (z_a + z_b)^2 (1 + 1/h) / ln(h)^2, variance 1/Ec + 1/(Ec h).
    python3 -P sim/s3c_events_needed.py"""
import re, sys
from pathlib import Path
import numpy as np
from scipy.stats import norm
ROOT = Path(__file__).resolve().parent.parent
Z = norm.ppf(0.975) + norm.ppf(0.80)
need = lambda h: Z**2 * (1 + 1/h) / np.log(h)**2
assert abs(need(0.80) - 355) < 2, need(0.80)      # same figure as the PHS preflight (C-083)
assert need(0.9) > need(0.8) > need(0.6)
for v in "ab":
    print(f"variant {v}")
    for line in (ROOT / f"results/s3c_colon_round3{v}_log.txt").read_text().splitlines():
        m = re.match(r"\s+(\d+) y (\w+): ([\d.]+(?:, [\d.]+){3})$", line)
        if m:
            r = [float(x) for x in m.group(3).split(", ")]
            print(f"  {m.group(1)} y {m.group(2)}: ratios {r}; control events per period: " + ", ".join(f"{need(h):.0f}" for h in r))
