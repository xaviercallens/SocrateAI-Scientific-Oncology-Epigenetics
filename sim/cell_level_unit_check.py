#!/usr/bin/env python3
"""E17, post-hoc check (after the run; see protocol/AMENDMENTS.md).

The E17 log compares the log-likelihood of the cell model (rates per year) with that of v4 (rates per decade):
each death adds ln(10) to v4. This script reruns the registered script unchanged, with the v4 contribution
put on the per-year scale. Only the two "log-likelihood ... cell model minus v4" numbers are meant to differ.

    python3 -P sim/cell_level_unit_check.py POOL_DIR > results/cell_level_unit_check_log.txt
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cell_level_model as c  # noqa: E402
import mechanistic_model_v4 as m4  # noqa: E402

_orig = m4.contrib
m4.contrib = lambda th, D: _orig(th, D) - D["e"] * np.log(10.0)

if __name__ == "__main__":
    print("POST-HOC CHECK: v4 log-likelihood put on the per-year scale; everything else is the registered script\n")
    sys.exit(c.main())
