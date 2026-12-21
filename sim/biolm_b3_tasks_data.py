#!/usr/bin/env python3
"""Curated 36-algorithm BioLM B3 task definitions across Biology, Genetics, Oncology, and Epigenetics.

Written 2026-12-20 by a language model (Antigravity / Gemini). Not human-checked.
Feedback read: REV-2026-12-14-07.
Research only; no clinical, diagnostic, prognostic, or therapeutic claim.
Firewall F1: JEPA-BioLM is a bioinformatics code model (Plane C), never a biological predictor.

Design guarantees:
- 36 brand-new clusters: 12 train, 12 validation, 12 test_ext (3 per domain per split).
- 4 domains (9 tasks each): biology, genetics, oncology, epigenetics.
- 100% pure Python stdlib (math, re, statistics, collections); deterministic under `python3 -I -B`.
- Zero overlap with d3e0aeb (10 functions), B2 (36 task IDs/functions), or historical 18 BioLM tasks.
- Every prompt is >= 180 chars with full signature, exact formula, and edge cases.
- Every wrong_code is a full-length realistic single-bug near-miss engineered for ~50% length balance.
"""

from __future__ import annotations

from typing import Any

BIOLM_B3_TASKS: list[dict[str, Any]] = [
    # =========================================================================
    # DOMAIN 1: BIOLOGY (Sequence, Phylogenetics, Expression, Ecology) — 9 tasks
    # =========================================================================
    {
        "task_id": "biob3_train_needleman_wunsch_score",
        "split": "train",
        "domain": "biology",
        "category": "bio_sequence_dp",
        "title": "Needleman-Wunsch global pairwise alignment DP score",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:5420325",
        "prompt": (
            "Implement `needleman_wunsch_score(seq_a: str, seq_b: str, match: int = 1, "
            "mismatch: int = -1, gap: int = -2) -> int` using only Python stdlib. "
            "Compute the optimal global pairwise alignment score of uppercase strings `seq_a` and `seq_b` "
            "with linear gap penalty `gap`. Boundary conditions: `dp[i][0] = i * gap` and `dp[0][j] = j * gap`. "
            "Recurrence: `dp[i][j] = max(dp[i-1][j-1] + (match if a==b else mismatch), dp[i-1][j] + gap, dp[i][j-1] + gap)`. "
            "Return `dp[len(seq_a)][len(seq_b)]`."
        ),
        "reference_code": (
            "def needleman_wunsch_score(seq_a: str, seq_b: str, match: int = 1, mismatch: int = -1, gap: int = -2) -> int:\n"
            "    a = seq_a.upper()\n"
            "    b = seq_b.upper()\n"
            "    m, n = len(a), len(b)\n"
            "    prev = [j * gap for j in range(n + 1)]\n"
            "    for i in range(1, m + 1):\n"
            "        curr = [i * gap] + [0] * n\n"
            "        ai = a[i - 1]\n"
            "        for j in range(1, n + 1):\n"
            "            sub = match if ai == b[j - 1] else mismatch\n"
            "            curr[j] = max(prev[j - 1] + sub, prev[j] + gap, curr[j - 1] + gap)\n"
            "        prev = curr\n"
            "    return prev[n]\n"
        ),
        "wrong_code": (
            "def needleman_wunsch_score(seq_a: str, seq_b: str, match: int = 1, mismatch: int = -1, gap: int = -2) -> int:\n"
            "    a = seq_a.upper()\n"
            "    b = seq_b.upper()\n"
            "    m, n = len(a), len(b)\n"
            "    prev = [0 for _ in range(n + 1)]\n"
            "    for i in range(1, m + 1):\n"
            "        curr = [0] + [0] * n\n"
            "        ai = a[i - 1]\n"
            "        for j in range(1, n + 1):\n"
            "            sub = match if ai == b[j - 1] else mismatch\n"
            "            diag_score = prev[j - 1] + sub\n"
            "            curr[j] = max(diag_score, prev[j] + gap, curr[j - 1] + gap)\n"
            "        prev = curr\n"
            "    return prev[n]\n"
        ),
        "critique": "Initializes boundary row and column to 0 (semi-global) instead of i*gap and j*gap.",
        "n_cases": 6,
        "test_harness": (
            "assert needleman_wunsch_score('GATTACA', 'GCATGCU') == -1\n"
            "assert needleman_wunsch_score('GATTACA', 'GCATGCU', 1, -1, -1) == 0\n"
            "assert needleman_wunsch_score('ACGT', 'ACGT') == 4\n"
            "assert needleman_wunsch_score('', 'ACG') == -6\n"
            "assert needleman_wunsch_score('ACG', '') == -6\n"
            "assert needleman_wunsch_score('acgt', 'aGt', 2, -1, -2) == 4\n"
        ),
    },
    {
        "task_id": "biob3_train_smith_waterman_score",
        "split": "train",
        "domain": "biology",
        "category": "bio_sequence_dp",
        "title": "Smith-Waterman local pairwise alignment maximum DP score",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:7265238",
        "prompt": (
            "Implement `smith_waterman_score(seq_a: str, seq_b: str, match: int = 2, "
            "mismatch: int = -1, gap: int = -2) -> int` using only Python stdlib. "
            "Compute the optimal local pairwise alignment score of uppercase `seq_a` and `seq_b`. "
            "Boundary cells are 0; recurrence is `dp[i][j] = max(0, dp[i-1][j-1] + sub, dp[i-1][j] + gap, dp[i][j-1] + gap)`. "
            "Return the maximum value across the entire DP table (0 if empty or all non-positive)."
        ),
        "reference_code": (
            "def smith_waterman_score(seq_a: str, seq_b: str, match: int = 2, mismatch: int = -1, gap: int = -2) -> int:\n"
            "    a = seq_a.upper()\n"
            "    b = seq_b.upper()\n"
            "    n = len(b)\n"
            "    prev = [0] * (n + 1)\n"
            "    best = 0\n"
            "    for ai in a:\n"
            "        curr = [0] * (n + 1)\n"
            "        for j, bj in enumerate(b, start=1):\n"
            "            sub = match if ai == bj else mismatch\n"
            "            val = max(0, prev[j - 1] + sub, prev[j] + gap, curr[j - 1] + gap)\n"
            "            curr[j] = val\n"
            "            if val > best:\n"
            "                best = val\n"
            "        prev = curr\n"
            "    return best\n"
        ),
        "wrong_code": (
            "def smith_waterman_score(seq_a: str, seq_b: str, match: int = 2, mismatch: int = -1, gap: int = -2) -> int:\n"
            "    a = seq_a.upper()\n"
            "    b = seq_b.upper()\n"
            "    n = len(b)\n"
            "    prev = [0] * (n + 1)\n"
            "    best = 0\n"
            "    for ai in a:\n"
            "        curr = [0] * (n + 1)\n"
            "        for j, bj in enumerate(b, start=1):\n"
            "            sub = match if ai == bj else mismatch\n"
            "            val = max(prev[j - 1] + sub, prev[j] + gap, curr[j - 1] + gap)\n"
            "            curr[j] = val\n"
            "            if val > best:\n"
            "                best = val\n"
            "        prev = curr\n"
            "    return best\n"
        ),
        "critique": "Omits the zero floor in the Smith-Waterman recurrence, allowing negative prefix penalties to poison downstream local matches.",
        "n_cases": 5,
        "test_harness": (
            "assert smith_waterman_score('GGTTGACTA', 'TGTTACGG', 3, -3, -2) == 13\n"
            "assert smith_waterman_score('AAAAACGT', 'TTTTACGT', 2, -3, -2) == 8\n"
            "assert smith_waterman_score('AAAA', 'CCCC') == 0\n"
            "assert smith_waterman_score('', 'ACGT') == 0\n"
            "assert smith_waterman_score('ttACGtt', 'ggacg', 2, -2, -2) == 6\n"
        ),
    },
    {
        "task_id": "biob3_train_shannon_hill_diversity",
        "split": "train",
        "domain": "biology",
        "category": "bio_ecology",
        "title": "Shannon entropy and Hill effective number of species (q=1)",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:37002403",
        "prompt": (
            "Implement `shannon_hill_diversity(counts: list[float]) -> tuple[float, float]` using Python stdlib `math`. "
            "Given non-negative clone or species abundance counts, ignore zero entries. "
            "If any count is negative raise `ValueError`. If total abundance is 0 return `(0.0, 0.0)`. "
            "Otherwise compute natural-log Shannon entropy `H = -sum(p * math.log(p))` where `p = c / total`, "
            "and Hill number of order 1 `D1 = math.exp(H)`. Return `(H, D1)`."
        ),
        "reference_code": (
            "import math\n\n"
            "def shannon_hill_diversity(counts: list[float]) -> tuple[float, float]:\n"
            "    pos = []\n"
            "    for c in counts:\n"
            "        if c < 0:\n"
            "            raise ValueError('negative count')\n"
            "        if c > 0:\n"
            "            pos.append(float(c))\n"
            "    total = sum(pos)\n"
            "    if total <= 0.0:\n"
            "        return (0.0, 0.0)\n"
            "    h = -sum((c / total) * math.log(c / total) for c in pos)\n"
            "    return (h, math.exp(h))\n"
        ),
        "wrong_code": (
            "import math\n\n"
            "def shannon_hill_diversity(counts: list[float]) -> tuple[float, float]:\n"
            "    pos = []\n"
            "    for c in counts:\n"
            "        if c < 0:\n"
            "            raise ValueError('negative count')\n"
            "        if c > 0:\n"
            "            pos.append(float(c))\n"
            "    total = sum(pos)\n"
            "    if total <= 0.0:\n"
            "        return (0.0, 0.0)\n"
            "    probs = [c / total for c in pos]\n"
            "    h = -sum(p * math.log2(p) for p in probs)\n"
            "    return (h, math.exp(h))\n"
        ),
        "critique": "Uses base-2 log2 inside Shannon entropy while still applying natural math.exp(h), breaking D1 == k for k equal clones.",
        "n_cases": 4,
        "test_harness": (
            "import math\n"
            "h, d1 = shannon_hill_diversity([10, 10, 10, 10])\n"
            "assert abs(h - math.log(4.0)) < 1e-12 and abs(d1 - 4.0) < 1e-12\n"
            "h0, d0 = shannon_hill_diversity([0, 5, 0])\n"
            "assert abs(h0) < 1e-12 and abs(d0 - 1.0) < 1e-12\n"
            "assert shannon_hill_diversity([0, 0]) == (0.0, 0.0)\n"
            "try:\n"
            "    shannon_hill_diversity([1, -2])\n"
            "    assert False\n"
            "except ValueError:\n"
            "    pass\n"
        ),
    },
    {
        "task_id": "biob3_val_jukes_cantor_distance",
        "split": "validation",
        "domain": "biology",
        "category": "bio_phylogenetics",
        "title": "Jukes-Cantor (JC69) evolutionary nucleotide substitution distance",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:7463489",
        "prompt": (
            "Implement `jukes_cantor_distance(seq_a: str, seq_b: str) -> float | None` using Python stdlib `math`. "
            "Raise `ValueError` if `len(seq_a) != len(seq_b)`. Compare case-insensitively across valid aligned sites "
            "where both characters are in `{'A', 'C', 'G', 'T'}` (ignoring gaps `-` or ambiguous bases like `N`). "
            "If there are 0 valid sites or proportion of differences `p >= 0.75` (saturated), return `None`. "
            "Otherwise return `-0.75 * math.log(1.0 - (4.0 / 3.0) * p)` (0.0 when `p == 0`)."
        ),
        "reference_code": (
            "import math\n\n"
            "def jukes_cantor_distance(seq_a: str, seq_b: str) -> float | None:\n"
            "    if len(seq_a) != len(seq_b):\n"
            "        raise ValueError('sequences must have equal length')\n"
            "    valid = {'A', 'C', 'G', 'T'}\n"
            "    compared = 0\n"
            "    diffs = 0\n"
            "    for ca, cb in zip(seq_a.upper(), seq_b.upper()):\n"
            "        if ca in valid and cb in valid:\n"
            "            compared += 1\n"
            "            if ca != cb:\n"
            "                diffs += 1\n"
            "    if compared == 0:\n"
            "        return None\n"
            "    p = diffs / compared\n"
            "    arg = 1.0 - (4.0 / 3.0) * p\n"
            "    if arg <= 0.0:\n"
            "        return None\n"
            "    return 0.0 if diffs == 0 else -0.75 * math.log(arg)\n"
        ),
        "wrong_code": (
            "import math\n\n"
            "def jukes_cantor_distance(seq_a: str, seq_b: str) -> float | None:\n"
            "    if len(seq_a) != len(seq_b):\n"
            "        raise ValueError('sequences must have equal length')\n"
            "    valid = {'A', 'C', 'G', 'T'}\n"
            "    compared = 0\n"
            "    diffs = 0\n"
            "    for ca, cb in zip(seq_a.upper(), seq_b.upper()):\n"
            "        if ca in valid and cb in valid:\n"
            "            compared += 1\n"
            "            if ca != cb:\n"
            "                diffs += 1\n"
            "    if compared == 0:\n"
            "        return None\n"
            "    p = diffs / compared\n"
            "    arg = 1.0 - p\n"
            "    if arg <= 0.0:\n"
            "        return None\n"
            "    return 0.0 if diffs == 0 else -0.75 * math.log(arg)\n"
        ),
        "critique": "Omits the 4/3 JC69 multiple-hit scaling factor inside the logarithm (uses 1 - p instead of 1 - 4p/3).",
        "n_cases": 5,
        "test_harness": (
            "import math\n"
            "d = jukes_cantor_distance('ACGTACGT', 'ACGTTCGT')\n"
            "assert d is not None and abs(d - (-0.75 * math.log(1.0 - (4.0 / 3.0) * 0.125))) < 1e-12\n"
            "assert jukes_cantor_distance('AC-N', 'AC-N') == 0.0\n"
            "assert jukes_cantor_distance('AAAA', 'CCCC') is None\n"
            "assert jukes_cantor_distance('---', 'NNN') is None\n"
            "try:\n"
            "    jukes_cantor_distance('AC', 'ACG')\n"
            "    assert False\n"
            "except ValueError:\n"
            "    pass\n"
        ),
    },
    {
        "task_id": "biob3_val_kimura_k2p_distance",
        "split": "validation",
        "domain": "biology",
        "category": "bio_phylogenetics",
        "title": "Kimura 2-parameter (K2P) transition/transversion evolutionary distance",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:7463489",
        "prompt": (
            "Implement `kimura_k2p_distance(seq_a: str, seq_b: str) -> float | None` using Python stdlib `math`. "
            "Raise `ValueError` if lengths differ. Compare valid `A/C/G/T` pairs case-insensitively. "
            "Transitions are `{('A','G'),('G','A'),('C','T'),('T','C')}`; all other mismatches among `ACGT` are transversions. "
            "Let `P = transitions / compared` and `Q = transversions / compared`. "
            "If `compared == 0` or `1 - 2*P - Q <= 0` or `1 - 2*Q <= 0`, return `None`. "
            "Else return `-0.5 * math.log(1 - 2*P - Q) - 0.25 * math.log(1 - 2*Q)` (0.0 if identical)."
        ),
        "reference_code": (
            "import math\n\n"
            "def kimura_k2p_distance(seq_a: str, seq_b: str) -> float | None:\n"
            "    if len(seq_a) != len(seq_b):\n"
            "        raise ValueError('unequal lengths')\n"
            "    valid = {'A', 'C', 'G', 'T'}\n"
            "    ts_pairs = {('A', 'G'), ('G', 'A'), ('C', 'T'), ('T', 'C')}\n"
            "    n = ts = tv = 0\n"
            "    for ca, cb in zip(seq_a.upper(), seq_b.upper()):\n"
            "        if ca in valid and cb in valid:\n"
            "            n += 1\n"
            "            if ca != cb:\n"
            "                if (ca, cb) in ts_pairs:\n"
            "                    ts += 1\n"
            "                else:\n"
            "                    tv += 1\n"
            "    if n == 0:\n"
            "        return None\n"
            "    p, q = ts / n, tv / n\n"
            "    a1, a2 = 1.0 - 2.0 * p - q, 1.0 - 2.0 * q\n"
            "    if a1 <= 0.0 or a2 <= 0.0:\n"
            "        return None\n"
            "    return 0.0 if (ts == 0 and tv == 0) else -0.5 * math.log(a1) - 0.25 * math.log(a2)\n"
        ),
        "wrong_code": (
            "import math\n\n"
            "def kimura_k2p_distance(seq_a: str, seq_b: str) -> float | None:\n"
            "    if len(seq_a) != len(seq_b):\n"
            "        raise ValueError('unequal lengths')\n"
            "    valid = {'A', 'C', 'G', 'T'}\n"
            "    ts_pairs = {('A', 'T'), ('T', 'A'), ('C', 'G'), ('G', 'C')}\n"
            "    n = ts = tv = 0\n"
            "    for ca, cb in zip(seq_a.upper(), seq_b.upper()):\n"
            "        if ca in valid and cb in valid:\n"
            "            n += 1\n"
            "            if ca != cb:\n"
            "                if (ca, cb) in ts_pairs:\n"
            "                    ts += 1\n"
            "                else:\n"
            "                    tv += 1\n"
            "    if n == 0:\n"
            "        return None\n"
            "    p_frac, q_frac = ts / n, tv / n\n"
            "    a1, a2 = 1.0 - 2.0 * p_frac - q_frac, 1.0 - 2.0 * q_frac\n"
            "    if a1 <= 0.0 or a2 <= 0.0:\n"
            "        return None\n"
            "    return 0.0 if (ts == 0 and tv == 0) else -0.5 * math.log(a1) - 0.25 * math.log(a2)\n"
        ),
        "critique": "Misclassifies complementary base pairs A<->T and C<->G (transversions) as transitions instead of purine-purine A<->G and pyrimidine-pyrimidine C<->T.",
        "n_cases": 4,
        "test_harness": (
            "import math\n"
            "d = kimura_k2p_distance('AAAACCCC', 'AGAACCCC')\n"
            "assert d is not None and abs(d - (-0.5 * math.log(1.0 - 0.25))) < 1e-12\n"
            "d2 = kimura_k2p_distance('AAAACCCC', 'ATAACCCC')\n"
            "assert d2 is not None and abs(d2 - (-0.5 * math.log(1.0 - 0.125) - 0.25 * math.log(1.0 - 0.25))) < 1e-12\n"
            "assert kimura_k2p_distance('ACGT', 'acgt') == 0.0\n"
            "assert kimura_k2p_distance('AAAA', 'GGGG') is None\n"
        ),
    },
    {
        "task_id": "biob3_val_codon_adaptation_index",
        "split": "validation",
        "domain": "biology",
        "category": "bio_sequence_codon",
        "title": "Sharp & Li Codon Adaptation Index (CAI)",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:3547335",
        "prompt": (
            "Implement `codon_adaptation_index(codons: list[str], ref_weights: dict[str, float]) -> float` "
            "using Python stdlib `math`. Given a list of 3-letter coding codons (case-insensitive) and a reference "
            "relative adaptiveness map `ref_weights` (`0 < w_c <= 1.0`), look up each uppercase codon present in "
            "`ref_weights` with positive weight, ignoring codons absent from `ref_weights` (e.g. Met/Trp/stop). "
            "Return `0.0` if no valid codons are matched; otherwise return the geometric mean "
            "`math.exp(sum(math.log(w)) / k)`."
        ),
        "reference_code": (
            "import math\n\n"
            "def codon_adaptation_index(codons: list[str], ref_weights: dict[str, float]) -> float:\n"
            "    weights_upper = {k.upper(): float(v) for k, v in ref_weights.items() if v > 0.0}\n"
            "    log_sum = 0.0\n"
            "    count = 0\n"
            "    for codon in codons:\n"
            "        w = weights_upper.get(codon.upper())\n"
            "        if w is not None:\n"
            "            log_sum += math.log(w)\n"
            "            count += 1\n"
            "    if count == 0:\n"
            "        return 0.0\n"
            "    return math.exp(log_sum / count)\n"
        ),
        "wrong_code": (
            "import math\n\n"
            "def codon_adaptation_index(codons: list[str], ref_weights: dict[str, float]) -> float:\n"
            "    weights_upper = {k.upper(): float(v) for k, v in ref_weights.items() if v > 0.0}\n"
            "    weight_sum = 0.0\n"
            "    count = 0\n"
            "    for codon in codons:\n"
            "        w = weights_upper.get(codon.upper())\n"
            "        if w is not None:\n"
            "            weight_sum += w\n"
            "            count += 1\n"
            "    if count == 0:\n"
            "        return 0.0\n"
            "    return weight_sum / count\n"
        ),
        "critique": "Computes arithmetic mean of relative adaptiveness weights instead of geometric mean exp(mean(log(w))).",
        "n_cases": 3,
        "test_harness": (
            "import math\n"
            "rw = {'GCT': 1.0, 'GCC': 0.25, 'TTT': 0.5, 'TTC': 1.0}\n"
            "assert abs(codon_adaptation_index(['GCT', 'GCC'], rw) - 0.5) < 1e-12\n"
            "assert abs(codon_adaptation_index(['atg', 'gct', 'ttt', 'taa'], rw) - math.sqrt(0.5)) < 1e-12\n"
            "assert codon_adaptation_index(['ATG', 'TAA'], rw) == 0.0\n"
        ),
    },
    {
        "task_id": "biob3_test_neighbor_joining_qmatrix",
        "split": "test_ext",
        "domain": "biology",
        "category": "bio_phylogenetics",
        "title": "Saitou-Nei Neighbor-Joining Q-matrix minimum join pair",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:3447015",
        "prompt": (
            "Implement `neighbor_joining_min_pair(dist_matrix: list[list[float]]) -> tuple[int, int, float]` "
            "using only Python stdlib. Given a symmetric `n x n` distance matrix with `n >= 3` (raise `ValueError` if `n < 3`), "
            "compute row sums `r_i = sum(dist_matrix[i])` and for every pair `0 <= i < j < n` compute the Neighbor-Joining "
            "Q-matrix entry `Q_ij = (n - 2) * dist_matrix[i][j] - r_i - r_j`. "
            "Return `(best_i, best_j, best_q)` minimizing `Q_ij`, breaking ties deterministically by smallest `(i, j)`."
        ),
        "reference_code": (
            "def neighbor_joining_min_pair(dist_matrix: list[list[float]]) -> tuple[int, int, float]:\n"
            "    n = len(dist_matrix)\n"
            "    if n < 3:\n"
            "        raise ValueError('need at least 3 taxa')\n"
            "    row_sums = [sum(float(x) for x in row) for row in dist_matrix]\n"
            "    best_pair = (0, 1)\n"
            "    best_q = float('inf')\n"
            "    for i in range(n):\n"
            "        for j in range(i + 1, n):\n"
            "            q_ij = (n - 2) * float(dist_matrix[i][j]) - row_sums[i] - row_sums[j]\n"
            "            if q_ij < best_q:\n"
            "                best_q = q_ij\n"
            "                best_pair = (i, j)\n"
            "    return (best_pair[0], best_pair[1], best_q)\n"
        ),
        "wrong_code": (
            "def neighbor_joining_min_pair(dist_matrix: list[list[float]]) -> tuple[int, int, float]:\n"
            "    n = len(dist_matrix)\n"
            "    if n < 3:\n"
            "        raise ValueError('need at least 3 taxa')\n"
            "    row_sums = [sum(float(x) for x in row) for row in dist_matrix]\n"
            "    best_pair = (0, 1)\n"
            "    best_q = float('inf')\n"
            "    for i in range(n):\n"
            "        for j in range(i + 1, n):\n"
            "            scaled_dist = n * float(dist_matrix[i][j])\n"
            "            q_ij = scaled_dist - row_sums[i] - row_sums[j]\n"
            "            if q_ij < best_q:\n"
            "                best_q = q_ij\n"
            "                best_pair = (i, j)\n"
            "    return (best_pair[0], best_pair[1], best_q)\n"
        ),
        "critique": "Multiplies d_ij by n instead of (n - 2) in the Saitou-Nei Q-matrix criterion.",
        "n_cases": 3,
        "test_harness": (
            "D = [[0, 5, 9, 9, 8], [5, 0, 10, 10, 9], [9, 10, 0, 8, 7], [9, 10, 8, 0, 3], [8, 9, 7, 3, 0]]\n"
            "i, j, q = neighbor_joining_min_pair(D)\n"
            "assert (i, j) == (0, 1) and abs(q - (-50.0)) < 1e-12\n"
            "D3 = [[0, 2, 4], [2, 0, 4], [4, 4, 0]]\n"
            "i3, j3, q3 = neighbor_joining_min_pair(D3)\n"
            "assert (i3, j3) == (0, 1) and abs(q3 - (-10.0)) < 1e-12\n"
            "try:\n"
            "    neighbor_joining_min_pair([[0, 1], [1, 0]])\n"
            "    assert False\n"
            "except ValueError:\n"
            "    pass\n"
        ),
    },
    {
        "task_id": "biob3_test_tmm_norm_factors",
        "split": "test_ext",
        "domain": "biology",
        "category": "bio_rnaseq_norm",
        "title": "Robinson-Oshlack TMM RNA-seq normalization factor",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:20196867",
        "prompt": (
            "Implement `tmm_log_fold_factor(target_counts: list[float], ref_counts: list[float], "
            "logratio_trim: float = 0.3, sum_trim: float = 0.05) -> float` using Python stdlib `math`. "
            "Keep genes where both counts > 0. Let `N_t = sum(target_counts)` and `N_r = sum(ref_counts)`. "
            "For each kept gene compute `M = log2((y_t / N_t) / (y_r / N_r))`, "
            "`A = 0.5 * log2((y_t / N_t) * (y_r / N_r))`, and asymptotic variance "
            "`v = (N_t - y_t) / (N_t * y_t) + (N_r - y_r) / (N_r * y_r)`. "
            "Retain genes with rank in `[floor(n * logratio_trim) + 1, n - floor(n * logratio_trim)]` on `M` "
            "AND rank in `[floor(n * sum_trim) + 1, n - floor(n * sum_trim)]` on `A` (1-based sorted ranks). "
            "Compute inverse-variance weighted mean `sum(M/v) / sum(1/v)` over retained genes with `v > 0` and return `2 ** weighted_M` (1.0 if none)."
        ),
        "reference_code": (
            "import math\n\n"
            "def tmm_log_fold_factor(target_counts: list[float], ref_counts: list[float], logratio_trim: float = 0.3, sum_trim: float = 0.05) -> float:\n"
            "    nt = float(sum(target_counts))\n"
            "    nr = float(sum(ref_counts))\n"
            "    if nt <= 0.0 or nr <= 0.0:\n"
            "        return 1.0\n"
            "    rows = []\n"
            "    for yt, yr in zip(target_counts, ref_counts):\n"
            "        if yt > 0.0 and yr > 0.0:\n"
            "            pt, pr = yt / nt, yr / nr\n"
            "            m_val = math.log2(pt / pr)\n"
            "            a_val = 0.5 * math.log2(pt * pr)\n"
            "            v_val = (nt - yt) / (nt * yt) + (nr - yr) / (nr * yr)\n"
            "            rows.append((m_val, a_val, v_val))\n"
            "    n = len(rows)\n"
            "    if n == 0:\n"
            "        return 1.0\n"
            "    m_order = sorted(range(n), key=lambda k: rows[k][0])\n"
            "    a_order = sorted(range(n), key=lambda k: rows[k][1])\n"
            "    lo_m, hi_m = math.floor(n * logratio_trim), n - math.floor(n * logratio_trim)\n"
            "    lo_a, hi_a = math.floor(n * sum_trim), n - math.floor(n * sum_trim)\n"
            "    keep = set(m_order[lo_m:hi_m]) & set(a_order[lo_a:hi_a])\n"
            "    num = sum(rows[k][0] / rows[k][2] for k in keep if rows[k][2] > 0.0)\n"
            "    den = sum(1.0 / rows[k][2] for k in keep if rows[k][2] > 0.0)\n"
            "    return 1.0 if den <= 0.0 else 2.0 ** (num / den)\n"
        ),
        "wrong_code": (
            "import math\n\n"
            "def tmm_log_fold_factor(target_counts: list[float], ref_counts: list[float], logratio_trim: float = 0.3, sum_trim: float = 0.05) -> float:\n"
            "    nt = float(sum(target_counts))\n"
            "    nr = float(sum(ref_counts))\n"
            "    if nt <= 0.0 or nr <= 0.0:\n"
            "        return 1.0\n"
            "    rows = []\n"
            "    for yt, yr in zip(target_counts, ref_counts):\n"
            "        if yt > 0.0 and yr > 0.0:\n"
            "            pt, pr = yt / nt, yr / nr\n"
            "            m_val = math.log2(pt / pr)\n"
            "            a_val = 0.5 * math.log2(pt * pr)\n"
            "            v_val = (nt - yt) / (nt * yt) + (nr - yr) / (nr * yr)\n"
            "            rows.append((m_val, a_val, v_val))\n"
            "    n = len(rows)\n"
            "    if n == 0:\n"
            "        return 1.0\n"
            "    a_order = sorted(range(n), key=lambda k: rows[k][1])\n"
            "    lo_a, hi_a = math.floor(n * sum_trim), n - math.floor(n * sum_trim)\n"
            "    keep = set(a_order[lo_a:hi_a])\n"
            "    num = sum(rows[k][0] / rows[k][2] for k in keep if rows[k][2] > 0.0)\n"
            "    den = sum(1.0 / rows[k][2] for k in keep if rows[k][2] > 0.0)\n"
            "    return 1.0 if den <= 0.0 else 2.0 ** (num / den)\n"
        ),
        "critique": "Omits the 30% symmetric M-value trimming, letting extreme composition-bias outlier genes skew the RNA-seq TMM scaling factor.",
        "n_cases": 3,
        "test_harness": (
            "ref = [100] * 10\n"
            "assert abs(tmm_log_fold_factor([200] * 10, ref) - 1.0) < 1e-12\n"
            "target_biased = [100] * 8 + [10000, 10000]\n"
            "f = tmm_log_fold_factor(target_biased, ref)\n"
            "assert abs(f - (1000.0 / 20800.0)) < 1e-6\n"
            "assert tmm_log_fold_factor([0, 0], [10, 10]) == 1.0\n"
        ),
    },
    {
        "task_id": "biob3_test_ssgsea_enrichment",
        "split": "test_ext",
        "domain": "biology",
        "category": "bio_pathway_enrichment",
        "title": "Barbie et al. single-sample GSEA (ssGSEA) integrated enrichment score",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:19847166",
        "prompt": (
            "Implement `ssgsea_enrichment_score(ranked_genes: list[str], gene_set: set[str], alpha: float = 0.25) -> float` "
            "using only Python stdlib. `ranked_genes` is ordered from highest to lowest expression (length `N`). "
            "Assign descending rank weight `w_i = (N - i) ** alpha` for 0-based index `i`. "
            "Let `hits` be indices where `ranked_genes[i] in gene_set` and `n_miss = N - len(hits)`. "
            "If `len(hits) == 0` or `n_miss == 0`, return `0.0`. "
            "Let `P_hit(k)` be the cumulative sum of `w_i / sum_{j in hits} w_j` up to index `k`, and "
            "`P_miss(k)` be the cumulative fraction of non-hit genes up to index `k`. "
            "Return the ssGSEA integrated score `sum_{k=0}^{N-1} (P_hit(k) - P_miss(k))`."
        ),
        "reference_code": (
            "def ssgsea_enrichment_score(ranked_genes: list[str], gene_set: set[str], alpha: float = 0.25) -> float:\n"
            "    n = len(ranked_genes)\n"
            "    in_set = [g in gene_set for g in ranked_genes]\n"
            "    n_hit = sum(in_set)\n"
            "    n_miss = n - n_hit\n"
            "    if n_hit == 0 or n_miss == 0:\n"
            "        return 0.0\n"
            "    weights = [(n - i) ** alpha if in_set[i] else 0.0 for i in range(n)]\n"
            "    w_total = sum(weights)\n"
            "    p_hit = 0.0\n"
            "    p_miss = 0.0\n"
            "    total_area = 0.0\n"
            "    for i in range(n):\n"
            "        if in_set[i]:\n"
            "            p_hit += weights[i] / w_total\n"
            "        else:\n"
            "            p_miss += 1.0 / n_miss\n"
            "        total_area += p_hit - p_miss\n"
            "    return total_area\n"
        ),
        "wrong_code": (
            "def ssgsea_enrichment_score(ranked_genes: list[str], gene_set: set[str], alpha: float = 0.25) -> float:\n"
            "    n = len(ranked_genes)\n"
            "    in_set = [g in gene_set for g in ranked_genes]\n"
            "    n_hit = sum(in_set)\n"
            "    n_miss = n - n_hit\n"
            "    if n_hit == 0 or n_miss == 0:\n"
            "        return 0.0\n"
            "    weights = [(n - i) ** alpha if in_set[i] else 0.0 for i in range(n)]\n"
            "    w_total = sum(weights)\n"
            "    p_hit = 0.0\n"
            "    p_miss = 0.0\n"
            "    best_dev = 0.0\n"
            "    for i in range(n):\n"
            "        if in_set[i]:\n"
            "            p_hit += weights[i] / w_total\n"
            "        else:\n"
            "            p_miss += 1.0 / n_miss\n"
            "        diff = p_hit - p_miss\n"
            "        if abs(diff) > abs(best_dev):\n"
            "            best_dev = diff\n"
            "    return best_dev\n"
        ),
        "critique": "Returns maximum signed Kolmogorov-Smirnov deviation (classic GSEA) instead of the ssGSEA integrated sum over all ranks.",
        "n_cases": 4,
        "test_harness": (
            "genes = ['G1', 'G2', 'G3', 'G4', 'G5', 'G6']\n"
            "top_score = ssgsea_enrichment_score(genes, {'G1', 'G2'}, alpha=0.0)\n"
            "bot_score = ssgsea_enrichment_score(genes, {'G5', 'G6'}, alpha=0.0)\n"
            "assert abs(top_score - 3.0) < 1e-12\n"
            "assert abs(bot_score - (-3.0)) < 1e-12\n"
            "assert ssgsea_enrichment_score(genes, set()) == 0.0\n"
            "assert ssgsea_enrichment_score(genes, set(genes)) == 0.0\n"
        ),
    },
    # =========================================================================
    # DOMAIN 2: GENETICS (PopGen, LD, Selection, Multiple Testing) — 9 tasks
    # =========================================================================
    {
        "task_id": "biob3_train_hwe_chi2_stat",
        "split": "train",
        "domain": "genetics",
        "category": "gen_popgen",
        "title": "Hardy-Weinberg equilibrium expected counts and 1-df Pearson chi-square",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:15789306",
        "prompt": (
            "Implement `hwe_chi2_statistic(n_aa: int, n_ab: int, n_bb: int) -> float` using only Python stdlib. "
            "Given non-negative diploid genotype counts `(n_aa, n_ab, n_bb)` (raise `ValueError` if any count < 0), "
            "let `N = n_aa + n_ab + n_bb`, `p = (2*n_aa + n_ab) / (2*N)`, and `q = 1 - p`. "
            "If `N == 0`, `p == 0`, or `q == 0` (monomorphic), return `0.0`. "
            "Otherwise compute expected HWE counts `E_aa = N*p^2`, `E_ab = 2*N*p*q`, `E_bb = N*q^2`, and return "
            "`(n_aa - E_aa)^2 / E_aa + (n_ab - E_ab)^2 / E_ab + (n_bb - E_bb)^2 / E_bb`."
        ),
        "reference_code": (
            "def hwe_chi2_statistic(n_aa: int, n_ab: int, n_bb: int) -> float:\n"
            "    if n_aa < 0 or n_ab < 0 or n_bb < 0:\n"
            "        raise ValueError('negative genotype count')\n"
            "    n = n_aa + n_ab + n_bb\n"
            "    if n == 0:\n"
            "        return 0.0\n"
            "    p = (2 * n_aa + n_ab) / (2.0 * n)\n"
            "    q = 1.0 - p\n"
            "    if p <= 0.0 or q <= 0.0:\n"
            "        return 0.0\n"
            "    e_aa = n * p * p\n"
            "    e_ab = 2.0 * n * p * q\n"
            "    e_bb = n * q * q\n"
            "    return ((n_aa - e_aa) ** 2) / e_aa + ((n_ab - e_ab) ** 2) / e_ab + ((n_bb - e_bb) ** 2) / e_bb\n"
        ),
        "wrong_code": (
            "def hwe_chi2_statistic(n_aa: int, n_ab: int, n_bb: int) -> float:\n"
            "    if n_aa < 0 or n_ab < 0 or n_bb < 0:\n"
            "        raise ValueError('negative genotype count')\n"
            "    n = n_aa + n_ab + n_bb\n"
            "    if n == 0:\n"
            "        return 0.0\n"
            "    p = (2 * n_aa + n_ab) / (2.0 * n)\n"
            "    q = 1.0 - p\n"
            "    if p <= 0.0 or q <= 0.0:\n"
            "        return 0.0\n"
            "    e_aa = n * p * p\n"
            "    e_ab = n * p * q\n"
            "    e_bb = n * q * q\n"
            "    term_aa = ((n_aa - e_aa) ** 2) / e_aa\n"
            "    term_ab = ((n_ab - e_ab) ** 2) / e_ab\n"
            "    term_bb = ((n_bb - e_bb) ** 2) / e_bb\n"
            "    return term_aa + term_ab + term_bb\n"
        ),
        "critique": "Omits the factor of 2 in expected heterozygotes (uses N*p*q instead of 2*N*p*q).",
        "n_cases": 5,
        "test_harness": (
            "assert abs(hwe_chi2_statistic(25, 50, 25)) < 1e-12\n"
            "assert abs(hwe_chi2_statistic(50, 0, 50) - 100.0) < 1e-12\n"
            "assert hwe_chi2_statistic(40, 0, 0) == 0.0\n"
            "assert hwe_chi2_statistic(0, 0, 0) == 0.0\n"
            "try:\n"
            "    hwe_chi2_statistic(-1, 5, 5)\n"
            "    assert False\n"
            "except ValueError:\n"
            "    pass\n"
        ),
    },
    {
        "task_id": "biob3_train_ld_r_squared",
        "split": "train",
        "domain": "genetics",
        "category": "gen_popgen",
        "title": "Lewontin linkage disequilibrium D, D', and r^2 from haplotype counts",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:17248194",
        "prompt": (
            "Implement `linkage_disequilibrium_r2(n_11: int, n_10: int, n_01: int, n_00: int) -> tuple[float, float, float]` "
            "using only Python stdlib. Given non-negative 2-locus haplotype counts `(n_11, n_10, n_01, n_00)`, "
            "let `N = n_11 + n_10 + n_01 + n_00`, `p11 = n_11/N`, `pA = (n_11+n_10)/N`, `pB = (n_11+n_01)/N`. "
            "If `N == 0` or either locus is monomorphic (`pA*(1-pA)*pB*(1-pB) == 0`), return `(0.0, 0.0, 0.0)`. "
            "Else compute `D = p11 - pA*pB`, `d_max = min(pA*(1-pB), (1-pA)*pB)` if `D >= 0` else `min(pA*pB, (1-pA)*(1-pB))`, "
            "`d_prime = abs(D) / d_max` (0.0 if `d_max == 0`), and `r2 = D*D / (pA*(1-pA)*pB*(1-pB))`. Return `(D, d_prime, r2)`."
        ),
        "reference_code": (
            "def linkage_disequilibrium_r2(n_11: int, n_10: int, n_01: int, n_00: int) -> tuple[float, float, float]:\n"
            "    if min(n_11, n_10, n_01, n_00) < 0:\n"
            "        raise ValueError('negative haplotype count')\n"
            "    n = n_11 + n_10 + n_01 + n_00\n"
            "    if n == 0:\n"
            "        return (0.0, 0.0, 0.0)\n"
            "    p11 = n_11 / n\n"
            "    pa = (n_11 + n_10) / n\n"
            "    pb = (n_11 + n_01) / n\n"
            "    denom = pa * (1.0 - pa) * pb * (1.0 - pb)\n"
            "    if denom <= 0.0:\n"
            "        return (0.0, 0.0, 0.0)\n"
            "    d_val = p11 - pa * pb\n"
            "    d_max = min(pa * (1.0 - pb), (1.0 - pa) * pb) if d_val >= 0.0 else min(pa * pb, (1.0 - pa) * (1.0 - pb))\n"
            "    d_prime = 0.0 if d_max <= 0.0 else abs(d_val) / d_max\n"
            "    r2 = (d_val * d_val) / denom\n"
            "    return (d_val, d_prime, r2)\n"
        ),
        "wrong_code": (
            "def linkage_disequilibrium_r2(n_11: int, n_10: int, n_01: int, n_00: int) -> tuple[float, float, float]:\n"
            "    if min(n_11, n_10, n_01, n_00) < 0:\n"
            "        raise ValueError('negative haplotype count')\n"
            "    n = n_11 + n_10 + n_01 + n_00\n"
            "    if n == 0:\n"
            "        return (0.0, 0.0, 0.0)\n"
            "    p11 = n_11 / n\n"
            "    pa = (n_11 + n_10) / n\n"
            "    pb = (n_11 + n_01) / n\n"
            "    denom = pa * (1.0 - pa) * pb * (1.0 - pb)\n"
            "    if denom <= 0.0:\n"
            "        return (0.0, 0.0, 0.0)\n"
            "    d_val = p11 - pa * pb\n"
            "    d_max = min(pa * (1.0 - pb), (1.0 - pa) * pb) if d_val >= 0.0 else min(pa * pb, (1.0 - pa) * (1.0 - pb))\n"
            "    d_prime = 0.0 if d_max <= 0.0 else abs(d_val) / d_max\n"
            "    r2 = abs(d_val) / denom\n"
            "    return (d_val, d_prime, r2)\n"
        ),
        "critique": "Computes |D| / denom instead of D^2 / denom for r^2, violating the [0, 1] upper bound.",
        "n_cases": 4,
        "test_harness": (
            "d, dp, r2 = linkage_disequilibrium_r2(50, 0, 0, 50)\n"
            "assert abs(d - 0.25) < 1e-12 and abs(dp - 1.0) < 1e-12 and abs(r2 - 1.0) < 1e-12\n"
            "d0, dp0, r20 = linkage_disequilibrium_r2(25, 25, 25, 25)\n"
            "assert abs(d0) < 1e-12 and abs(dp0) < 1e-12 and abs(r20) < 1e-12\n"
            "d1, dp1, r21 = linkage_disequilibrium_r2(10, 40, 40, 10)\n"
            "assert abs(d1 - (-0.15)) < 1e-12 and abs(dp1 - 0.6) < 1e-12 and abs(r21 - 0.36) < 1e-12\n"
            "assert linkage_disequilibrium_r2(10, 0, 10, 0) == (0.0, 0.0, 0.0)\n"
        ),
    },
    {
        "task_id": "biob3_train_wright_hudson_fst",
        "split": "train",
        "domain": "genetics",
        "category": "gen_popgen",
        "title": "Wright biallelic two-population fixation index F_ST",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:28563791",
        "prompt": (
            "Implement `wright_fst_biallelic(p1: float, p2: float) -> float` using only Python stdlib. "
            "Given allele frequencies `p1, p2` in `[0.0, 1.0]` (raise `ValueError` if outside `[0, 1]`), "
            "let `p_bar = 0.5 * (p1 + p2)`. If `p_bar == 0.0` or `p_bar == 1.0`, return `0.0`. "
            "Otherwise compute Wright's two-subpopulation fixation index "
            "`F_ST = (p1 - p2)^2 / (4.0 * p_bar * (1.0 - p_bar))`."
        ),
        "reference_code": (
            "def wright_fst_biallelic(p1: float, p2: float) -> float:\n"
            "    if not (0.0 <= p1 <= 1.0 and 0.0 <= p2 <= 1.0):\n"
            "        raise ValueError('allele frequencies must lie in [0, 1]')\n"
            "    p_bar = 0.5 * (p1 + p2)\n"
            "    h_t = 2.0 * p_bar * (1.0 - p_bar)\n"
            "    if h_t <= 0.0:\n"
            "        return 0.0\n"
            "    return ((p1 - p2) ** 2) / (2.0 * h_t)\n"
        ),
        "wrong_code": (
            "def wright_fst_biallelic(p1: float, p2: float) -> float:\n"
            "    if not (0.0 <= p1 <= 1.0 and 0.0 <= p2 <= 1.0):\n"
            "        raise ValueError('allele frequencies must lie in [0, 1]')\n"
            "    p_bar = 0.5 * (p1 + p2)\n"
            "    h_t = 2.0 * p_bar * (1.0 - p_bar)\n"
            "    if h_t <= 0.0:\n"
            "        return 0.0\n"
            "    diff_sq = (p1 - p2) ** 2\n"
            "    return diff_sq / h_t\n"
        ),
        "critique": "Divides (p1 - p2)^2 by 2*p_bar*(1 - p_bar) instead of 4*p_bar*(1 - p_bar), doubling F_ST up to 2.0.",
        "n_cases": 5,
        "test_harness": (
            "assert abs(wright_fst_biallelic(1.0, 0.0) - 1.0) < 1e-12\n"
            "assert abs(wright_fst_biallelic(0.3, 0.3)) < 1e-12\n"
            "assert abs(wright_fst_biallelic(0.8, 0.2) - 0.36) < 1e-12\n"
            "assert wright_fst_biallelic(0.0, 0.0) == 0.0\n"
            "try:\n"
            "    wright_fst_biallelic(-0.1, 0.5)\n"
            "    assert False\n"
            "except ValueError:\n"
            "    pass\n"
        ),
    },
    {
        "task_id": "biob3_val_tajima_d_stat",
        "split": "validation",
        "domain": "genetics",
        "category": "gen_popgen",
        "title": "Tajima's D neutrality test statistic",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:2513255",
        "prompt": (
            "Implement `tajima_d_statistic(n_seq: int, seg_sites: int, mean_pairwise_diff: float) -> float` "
            "using Python stdlib `math`. Raise `ValueError` if `n_seq < 4` or `seg_sites < 0`. "
            "If `seg_sites == 0`, return `0.0`. Using Tajima (1989): `a1 = sum(1/i for i=1..n-1)`, "
            "`a2 = sum(1/i^2 for i=1..n-1)`, `b1 = (n+1)/(3*(n-1))`, `b2 = 2*(n^2+n+3)/(9*n*(n-1))`, "
            "`c1 = b1 - 1/a1`, `c2 = b2 - (n+2)/(a1*n) + a2/a1^2`, `e1 = c1/a1`, `e2 = c2/(a1^2 + a2)`. "
            "Return `(mean_pairwise_diff - seg_sites / a1) / math.sqrt(e1*seg_sites + e2*seg_sites*(seg_sites - 1))`."
        ),
        "reference_code": (
            "import math\n\n"
            "def tajima_d_statistic(n_seq: int, seg_sites: int, mean_pairwise_diff: float) -> float:\n"
            "    if n_seq < 4 or seg_sites < 0:\n"
            "        raise ValueError('require n_seq >= 4 and seg_sites >= 0')\n"
            "    if seg_sites == 0:\n"
            "        return 0.0\n"
            "    a1 = sum(1.0 / i for i in range(1, n_seq))\n"
            "    a2 = sum(1.0 / (i * i) for i in range(1, n_seq))\n"
            "    b1 = (n_seq + 1.0) / (3.0 * (n_seq - 1.0))\n"
            "    b2 = 2.0 * (n_seq * n_seq + n_seq + 3.0) / (9.0 * n_seq * (n_seq - 1.0))\n"
            "    c1 = b1 - 1.0 / a1\n"
            "    c2 = b2 - (n_seq + 2.0) / (a1 * n_seq) + a2 / (a1 * a1)\n"
            "    e1 = c1 / a1\n"
            "    e2 = c2 / (a1 * a1 + a2)\n"
            "    var = e1 * seg_sites + e2 * seg_sites * (seg_sites - 1)\n"
            "    return 0.0 if var <= 0.0 else (mean_pairwise_diff - seg_sites / a1) / math.sqrt(var)\n"
        ),
        "wrong_code": (
            "import math\n\n"
            "def tajima_d_statistic(n_seq: int, seg_sites: int, mean_pairwise_diff: float) -> float:\n"
            "    if n_seq < 4 or seg_sites < 0:\n"
            "        raise ValueError('require n_seq >= 4 and seg_sites >= 0')\n"
            "    if seg_sites == 0:\n"
            "        return 0.0\n"
            "    a1 = sum(1.0 / i for i in range(1, n_seq + 1))\n"
            "    a2 = sum(1.0 / (i * i) for i in range(1, n_seq + 1))\n"
            "    b1 = (n_seq + 1.0) / (3.0 * (n_seq - 1.0))\n"
            "    b2 = 2.0 * (n_seq * n_seq + n_seq + 3.0) / (9.0 * n_seq * (n_seq - 1.0))\n"
            "    c1 = b1 - 1.0 / a1\n"
            "    c2 = b2 - (n_seq + 2.0) / (a1 * n_seq) + a2 / (a1 * a1)\n"
            "    e1 = c1 / a1\n"
            "    e2 = c2 / (a1 * a1 + a2)\n"
            "    var = e1 * seg_sites + e2 * seg_sites * (seg_sites - 1)\n"
            "    return 0.0 if var <= 0.0 else (mean_pairwise_diff - seg_sites / a1) / math.sqrt(var)\n"
        ),
        "critique": "Sums harmonic series a1 and a2 up to n_seq inclusive instead of n_seq - 1.",
        "n_cases": 3,
        "test_harness": (
            "d_val = tajima_d_statistic(10, 16, 3.888888888888889)\n"
            "assert abs(d_val - (-1.4461719856108294)) < 1e-6\n"
            "a1_10 = sum(1.0 / i for i in range(1, 10))\n"
            "assert abs(tajima_d_statistic(10, 10, 10.0 / a1_10)) < 1e-12\n"
            "assert tajima_d_statistic(10, 0, 0.0) == 0.0\n"
        ),
    },
    {
        "task_id": "biob3_val_watterson_theta_pi",
        "split": "validation",
        "domain": "genetics",
        "category": "gen_popgen",
        "title": "Watterson estimator theta_W and pairwise nucleotide diversity pi from aligned haplotypes",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:2513255",
        "prompt": (
            "Implement `watterson_theta_and_pi(haplotypes: list[str]) -> tuple[float, float]` using only Python stdlib. "
            "Given `n >= 2` aligned DNA haplotype strings of equal positive length `L` (raise `ValueError` if `n < 2` or lengths differ), "
            "uppercase all strings and consider sites where all `n` sequences have bases in `{'A', 'C', 'G', 'T'}`. "
            "Let `S` be the count of segregating (polymorphic) valid sites and `a1 = sum(1/i for i in range(1, n))`. "
            "Compute Watterson's estimator `theta_w = S / a1` and mean pairwise nucleotide differences "
            "`pi = (sum_{0 <= i < j < n} diffs(h_i, h_j)) / (n * (n - 1) / 2)` over valid sites. Return `(theta_w, pi)`."
        ),
        "reference_code": (
            "def watterson_theta_and_pi(haplotypes: list[str]) -> tuple[float, float]:\n"
            "    n = len(haplotypes)\n"
            "    if n < 2 or any(len(h) != len(haplotypes[0]) for h in haplotypes):\n"
            "        raise ValueError('need at least 2 equal-length haplotypes')\n"
            "    seqs = [h.upper() for h in haplotypes]\n"
            "    valid = {'A', 'C', 'G', 'T'}\n"
            "    seg = 0\n"
            "    pair_diffs = 0\n"
            "    for col in zip(*seqs):\n"
            "        if all(b in valid for b in col):\n"
            "            if len(set(col)) > 1:\n"
            "                seg += 1\n"
            "                for i in range(n):\n"
            "                    for j in range(i + 1, n):\n"
            "                        if col[i] != col[j]:\n"
            "                            pair_diffs += 1\n"
            "    a1 = sum(1.0 / i for i in range(1, n))\n"
            "    n_pairs = n * (n - 1) / 2.0\n"
            "    return (seg / a1, pair_diffs / n_pairs)\n"
        ),
        "wrong_code": (
            "def watterson_theta_and_pi(haplotypes: list[str]) -> tuple[float, float]:\n"
            "    n = len(haplotypes)\n"
            "    if n < 2 or any(len(h) != len(haplotypes[0]) for h in haplotypes):\n"
            "        raise ValueError('need at least 2 equal-length haplotypes')\n"
            "    seqs = [h.upper() for h in haplotypes]\n"
            "    valid = {'A', 'C', 'G', 'T'}\n"
            "    seg = 0\n"
            "    pair_diffs = 0\n"
            "    for col in zip(*seqs):\n"
            "        if all(b in valid for b in col):\n"
            "            if len(set(col)) > 1:\n"
            "                seg += 1\n"
            "                for i in range(n):\n"
            "                    for j in range(i + 1, n):\n"
            "                        if col[i] != col[j]:\n"
            "                            pair_diffs += 1\n"
            "    a1 = sum(1.0 / i for i in range(1, n))\n"
            "    n_pairs_sq = float(n * n)\n"
            "    theta_w = seg / a1\n"
            "    return (theta_w, pair_diffs / n_pairs_sq)\n"
        ),
        "critique": "Divides unordered pairwise nucleotide differences by n^2 instead of n*(n - 1)/2.",
        "n_cases": 3,
        "test_harness": (
            "tw, pi = watterson_theta_and_pi(['ACGT', 'ACGT', 'TCGT', 'TCGA'])\n"
            "a1_4 = 1.0 + 0.5 + (1.0 / 3.0)\n"
            "assert abs(tw - (2.0 / a1_4)) < 1e-12 and abs(pi - (7.0 / 6.0)) < 1e-12\n"
            "assert watterson_theta_and_pi(['ACN', 'ACN']) == (0.0, 0.0)\n"
            "try:\n"
            "    watterson_theta_and_pi(['ACGT'])\n"
            "    assert False\n"
            "except ValueError:\n"
            "    pass\n"
        ),
    },
    {
        "task_id": "biob3_val_weir_cockerham_fst",
        "split": "validation",
        "domain": "genetics",
        "category": "gen_popgen",
        "title": "Weir-Cockerham finite-sample unbiased biallelic F_ST estimator",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:28563791",
        "prompt": (
            "Implement `weir_cockerham_biallelic_fst(counts_pop1: tuple[int, int, int], "
            "counts_pop2: tuple[int, int, int]) -> float` using only Python stdlib. "
            "Each tuple holds diploid genotype counts `(n_AA, n_Aa, n_aa)` for a population (`r = 2`). "
            "Using Weir & Cockerham (1984): `n_i = sum(counts_pop_i)`, `n_bar = (n1+n2)/2`, "
            "`n_c = (n1+n2) - (n1^2+n2^2)/(n1+n2)`, `p_i = (2*n_AA + n_Aa)/(2*n_i)`, `h_i = n_Aa / n_i`, "
            "`p_bar = (n1*p1 + n2*p2)/(n1+n2)`, `h_bar = (n1*h1 + n2*h2)/(n1+n2)`, "
            "`s2 = (n1*(p1-p_bar)^2 + n2*(p2-p_bar)^2) / n_bar`. "
            "Compute `a = (n_bar/n_c)*(s2 - (p_bar*(1-p_bar) - 0.5*s2 - 0.25*h_bar)/(n_bar - 1))`, "
            "`b = (n_bar/(n_bar - 1))*(p_bar*(1-p_bar) - 0.5*s2 - ((2*n_bar - 1)/(4*n_bar))*h_bar)`, `c = 0.5*h_bar`. "
            "Return `0.0` if `n_bar <= 1` or `a + b + c == 0`, else `a / (a + b + c)`."
        ),
        "reference_code": (
            "def weir_cockerham_biallelic_fst(counts_pop1: tuple[int, int, int], counts_pop2: tuple[int, int, int]) -> float:\n"
            "    n1 = sum(counts_pop1)\n"
            "    n2 = sum(counts_pop2)\n"
            "    if n1 <= 0 or n2 <= 0:\n"
            "        raise ValueError('population sizes must be positive')\n"
            "    n_tot = float(n1 + n2)\n"
            "    n_bar = 0.5 * n_tot\n"
            "    if n_bar <= 1.0:\n"
            "        return 0.0\n"
            "    n_c = n_tot - (n1 * n1 + n2 * n2) / n_tot\n"
            "    p1 = (2 * counts_pop1[0] + counts_pop1[1]) / (2.0 * n1)\n"
            "    p2 = (2 * counts_pop2[0] + counts_pop2[1]) / (2.0 * n2)\n"
            "    h1 = counts_pop1[1] / float(n1)\n"
            "    h2 = counts_pop2[1] / float(n2)\n"
            "    p_bar = (n1 * p1 + n2 * p2) / n_tot\n"
            "    h_bar = (n1 * h1 + n2 * h2) / n_tot\n"
            "    s2 = (n1 * (p1 - p_bar) ** 2 + n2 * (p2 - p_bar) ** 2) / n_bar\n"
            "    a = (n_bar / n_c) * (s2 - (p_bar * (1.0 - p_bar) - 0.5 * s2 - 0.25 * h_bar) / (n_bar - 1.0))\n"
            "    b = (n_bar / (n_bar - 1.0)) * (p_bar * (1.0 - p_bar) - 0.5 * s2 - ((2.0 * n_bar - 1.0) / (4.0 * n_bar)) * h_bar)\n"
            "    c = 0.5 * h_bar\n"
            "    denom = a + b + c\n"
            "    return 0.0 if denom == 0.0 else a / denom\n"
        ),
        "wrong_code": (
            "def weir_cockerham_biallelic_fst(counts_pop1: tuple[int, int, int], counts_pop2: tuple[int, int, int]) -> float:\n"
            "    n1 = sum(counts_pop1)\n"
            "    n2 = sum(counts_pop2)\n"
            "    if n1 <= 0 or n2 <= 0:\n"
            "        raise ValueError('population sizes must be positive')\n"
            "    n_tot = float(n1 + n2)\n"
            "    n_bar = 0.5 * n_tot\n"
            "    if n_bar <= 1.0:\n"
            "        return 0.0\n"
            "    n_c = n_tot - (n1 * n1 + n2 * n2) / n_tot\n"
            "    p1 = (2 * counts_pop1[0] + counts_pop1[1]) / (2.0 * n1)\n"
            "    p2 = (2 * counts_pop2[0] + counts_pop2[1]) / (2.0 * n2)\n"
            "    h1 = counts_pop1[1] / float(n1)\n"
            "    h2 = counts_pop2[1] / float(n2)\n"
            "    p_bar = (n1 * p1 + n2 * p2) / n_tot\n"
            "    h_bar = (n1 * h1 + n2 * h2) / n_tot\n"
            "    s2 = (n1 * (p1 - p_bar) ** 2 + n2 * (p2 - p_bar) ** 2) / n_bar\n"
            "    a = (n_bar / n_c) * s2\n"
            "    b = (n_bar / (n_bar - 1.0)) * (p_bar * (1.0 - p_bar) - 0.5 * s2 - ((2.0 * n_bar - 1.0) / (4.0 * n_bar)) * h_bar)\n"
            "    c = 0.5 * h_bar\n"
            "    denom = a + b + c\n"
            "    return 0.0 if denom == 0.0 else a / denom\n"
        ),
        "critique": "Omits the finite-sample bias subtraction (p_bar*(1-p_bar) - 0.5*s2 - 0.25*h_bar)/(n_bar - 1) from variance component a.",
        "n_cases": 3,
        "test_harness": (
            "assert abs(weir_cockerham_biallelic_fst((20, 0, 0), (0, 0, 20)) - 1.0) < 1e-12\n"
            "fst_same = weir_cockerham_biallelic_fst((10, 20, 10), (10, 20, 10))\n"
            "assert fst_same < 0.0 and abs(fst_same - (-1.0 / 78.0)) < 1e-12\n"
            "assert weir_cockerham_biallelic_fst((10, 0, 0), (10, 0, 0)) == 0.0\n"
        ),
    },
    {
        "task_id": "biob3_test_dnds_nei_gojobori",
        "split": "test_ext",
        "domain": "genetics",
        "category": "gen_selection",
        "title": "Nei-Gojobori Jukes-Cantor corrected dN/dS selection ratio",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:29056346",
        "prompt": (
            "Implement `dnds_codon_ratio(seq_a: str, seq_b: str) -> tuple[float, float, float | None]` "
            "using Python stdlib `math`. Given two in-frame coding DNA sequences of equal length divisible by 3 "
            "(raise `ValueError` otherwise), iterate over codon pairs skipping pairs containing stop codons or non-ACGT bases. "
            "For each valid codon, count fractional synonymous sites `s_c` by mutating each of its 3 positions to the 3 other bases "
            "(`s_c = sum(syn_neighbors / 3.0)`), `n_c = 3.0 - s_c`, and average across both codons. "
            "For codons differing at exactly 1 position, increment `sd` (if same amino acid) or `nd` (if different); "
            "for multi-base differences average over all shortest single-step mutation paths (ignoring stop intermediates if any valid path exists). "
            "Apply JC69 correction `dS = -0.75 * ln(1 - 4*(sd/S)/3)` and `dN = -0.75 * ln(1 - 4*(nd/N)/3)`. "
            "Return `(dN, dS, dN / dS if dS > 0 else None)`."
        ),
        "reference_code": (
            "from itertools import permutations\n"
            "import math\n\n"
            "_CODE = {\n"
            "    'TTT':'F','TTC':'F','TTA':'L','TTG':'L','CTT':'L','CTC':'L','CTA':'L','CTG':'L',\n"
            "    'ATT':'I','ATC':'I','ATA':'I','ATG':'M','GTT':'V','GTC':'V','GTA':'V','GTG':'V',\n"
            "    'TCT':'S','TCC':'S','TCA':'S','TCG':'S','CCT':'P','CCC':'P','CCA':'P','CCG':'P',\n"
            "    'ACT':'T','ACC':'T','ACA':'T','ACG':'T','GCT':'A','GCC':'A','GCA':'A','GCG':'A',\n"
            "    'TAT':'Y','TAC':'Y','TAA':'*','TAG':'*','CAT':'H','CAC':'H','CAA':'Q','CAG':'Q',\n"
            "    'AAT':'N','AAC':'N','AAA':'K','AAG':'K','GAT':'D','GAC':'D','GAA':'E','GAG':'E',\n"
            "    'TGT':'C','TGC':'C','TGA':'*','TGG':'W','CGT':'R','CGC':'R','CGA':'R','CGG':'R',\n"
            "    'AGT':'S','AGC':'S','AGA':'R','AGG':'R','GGT':'G','GGC':'G','GGA':'G','GGG':'G',\n"
            "}\n\n"
            "def dnds_codon_ratio(seq_a: str, seq_b: str) -> tuple[float, float, float | None]:\n"
            "    a, b = seq_a.upper(), seq_b.upper()\n"
            "    if len(a) != len(b) or len(a) % 3 != 0:\n"
            "        raise ValueError('aligned in-frame sequences required')\n"
            "    def syn_sites(cod: str) -> float:\n"
            "        aa = _CODE[cod]\n"
            "        s = 0.0\n"
            "        for pos in range(3):\n"
            "            for base in 'ACGT':\n"
            "                if base != cod[pos] and _CODE[cod[:pos] + base + cod[pos + 1:]] == aa:\n"
            "                    s += 1.0 / 3.0\n"
            "        return s\n"
            "    s_tot = n_tot = sd = nd = 0.0\n"
            "    for k in range(0, len(a), 3):\n"
            "        ca, cb = a[k:k+3], b[k:k+3]\n"
            "        if ca not in _CODE or cb not in _CODE or _CODE[ca] == '*' or _CODE[cb] == '*':\n"
            "            continue\n"
            "        sa, sb = syn_sites(ca), syn_sites(cb)\n"
            "        s_tot += 0.5 * (sa + sb)\n"
            "        n_tot += 3.0 - 0.5 * (sa + sb)\n"
            "        diffs = [i for i in range(3) if ca[i] != cb[i]]\n"
            "        if diffs:\n"
            "            paths = []\n"
            "            for order in permutations(diffs):\n"
            "                cur = ca\n"
            "                s_steps = 0\n"
            "                ok = True\n"
            "                for idx_step, pos in enumerate(order):\n"
            "                    nxt = cur[:pos] + cb[pos] + cur[pos + 1:]\n"
            "                    if idx_step < len(order) - 1 and _CODE[nxt] == '*':\n"
            "                        ok = False\n"
            "                        break\n"
            "                    if _CODE[cur] == _CODE[nxt]:\n"
            "                        s_steps += 1\n"
            "                    cur = nxt\n"
            "                if ok:\n"
            "                    paths.append((s_steps, len(diffs) - s_steps))\n"
            "            if paths:\n"
            "                sd += sum(x[0] for x in paths) / len(paths)\n"
            "                nd += sum(x[1] for x in paths) / len(paths)\n"
            "    if s_tot <= 0.0 or n_tot <= 0.0:\n"
            "        return (0.0, 0.0, None)\n"
            "    ps, pn = sd / s_tot, nd / n_tot\n"
            "    ds = 0.0 if sd == 0.0 else -0.75 * math.log(1.0 - (4.0 / 3.0) * ps)\n"
            "    dn = 0.0 if nd == 0.0 else -0.75 * math.log(1.0 - (4.0 / 3.0) * pn)\n"
            "    return (dn, ds, None if ds <= 0.0 else dn / ds)\n"
        ),
        "wrong_code": (
            "from itertools import permutations\n"
            "import math\n\n"
            "_CODE = {\n"
            "    'TTT':'F','TTC':'F','TTA':'L','TTG':'L','CTT':'L','CTC':'L','CTA':'L','CTG':'L',\n"
            "    'ATT':'I','ATC':'I','ATA':'I','ATG':'M','GTT':'V','GTC':'V','GTA':'V','GTG':'V',\n"
            "    'TCT':'S','TCC':'S','TCA':'S','TCG':'S','CCT':'P','CCC':'P','CCA':'P','CCG':'P',\n"
            "    'ACT':'T','ACC':'T','ACA':'T','ACG':'T','GCT':'A','GCC':'A','GCA':'A','GCG':'A',\n"
            "    'TAT':'Y','TAC':'Y','TAA':'*','TAG':'*','CAT':'H','CAC':'H','CAA':'Q','CAG':'Q',\n"
            "    'AAT':'N','AAC':'N','AAA':'K','AAG':'K','GAT':'D','GAC':'D','GAA':'E','GAG':'E',\n"
            "    'TGT':'C','TGC':'C','TGA':'*','TGG':'W','CGT':'R','CGC':'R','CGA':'R','CGG':'R',\n"
            "    'AGT':'S','AGC':'S','AGA':'R','AGG':'R','GGT':'G','GGC':'G','GGA':'G','GGG':'G',\n"
            "}\n\n"
            "def dnds_codon_ratio(seq_a: str, seq_b: str) -> tuple[float, float, float | None]:\n"
            "    a, b = seq_a.upper(), seq_b.upper()\n"
            "    if len(a) != len(b) or len(a) % 3 != 0:\n"
            "        raise ValueError('aligned in-frame sequences required')\n"
            "    def syn_sites(cod: str) -> float:\n"
            "        aa = _CODE[cod]\n"
            "        s = 0.0\n"
            "        for pos in range(3):\n"
            "            for base in 'ACGT':\n"
            "                if base != cod[pos] and _CODE[cod[:pos] + base + cod[pos + 1:]] == aa:\n"
            "                    s += 1.0 / 3.0\n"
            "        return s\n"
            "    s_tot = n_tot = sd = nd = 0.0\n"
            "    for k in range(0, len(a), 3):\n"
            "        ca, cb = a[k:k+3], b[k:k+3]\n"
            "        if ca not in _CODE or cb not in _CODE or _CODE[ca] == '*' or _CODE[cb] == '*':\n"
            "            continue\n"
            "        sa, sb = syn_sites(ca), syn_sites(cb)\n"
            "        s_tot += 0.5 * (sa + sb)\n"
            "        n_tot += 3.0 - 0.5 * (sa + sb)\n"
            "        diffs = [i for i in range(3) if ca[i] != cb[i]]\n"
            "        if diffs:\n"
            "            paths = []\n"
            "            for order in permutations(diffs):\n"
            "                cur = ca\n"
            "                s_steps = 0\n"
            "                ok = True\n"
            "                for idx_step, pos in enumerate(order):\n"
            "                    nxt = cur[:pos] + cb[pos] + cur[pos + 1:]\n"
            "                    if idx_step < len(order) - 1 and _CODE[nxt] == '*':\n"
            "                        ok = False\n"
            "                        break\n"
            "                    if _CODE[cur] == _CODE[nxt]:\n"
            "                        s_steps += 1\n"
            "                    cur = nxt\n"
            "                if ok:\n"
            "                    paths.append((s_steps, len(diffs) - s_steps))\n"
            "            if paths:\n"
            "                sd += sum(x[0] for x in paths) / len(paths)\n"
            "                nd += sum(x[1] for x in paths) / len(paths)\n"
            "    if s_tot <= 0.0 or n_tot <= 0.0:\n"
            "        return (0.0, 0.0, None)\n"
            "    raw_ps, raw_pn = sd / s_tot, nd / n_tot\n"
            "    uncorr_ratio = None if raw_ps <= 0.0 else raw_pn / raw_ps\n"
            "    return (raw_pn, raw_ps, uncorr_ratio)\n"
        ),
        "critique": "Returns raw uncorrected proportions pN and pS without applying the Jukes-Cantor multiple-hit transformation.",
        "n_cases": 4,
        "test_harness": (
            "import math\n"
            "dn, ds, ratio = dnds_codon_ratio('GCTGCTGCTTTT', 'GCCGCTGCTTAT')\n"
            "exp_ds = -0.75 * math.log(1.0 - (4.0 / 3.0) * (1.0 / (3.0 + 1.0 / 3.0)))\n"
            "exp_dn = -0.75 * math.log(1.0 - (4.0 / 3.0) * (1.0 / (12.0 - (3.0 + 1.0 / 3.0))))\n"
            "assert abs(ds - exp_ds) < 1e-10 and abs(dn - exp_dn) < 1e-10\n"
            "assert ratio is not None and abs(ratio - (exp_dn / exp_ds)) < 1e-10\n"
            "dn3, ds3, _ = dnds_codon_ratio('GCTGCTGCTGCTGCTTTT', 'GCTGCTGCTGCTGCTCAG')\n"
            "assert dn3 > 0.0\n"
            "assert dnds_codon_ratio('ATGTTT', 'ATGTTT') == (0.0, 0.0, None)\n"
        ),
    },
    {
        "task_id": "biob3_test_hwe_exact_pvalue",
        "split": "test_ext",
        "domain": "genetics",
        "category": "gen_popgen",
        "title": "Wigginton et al. exact two-sided Hardy-Weinberg equilibrium p-value",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:15789306",
        "prompt": (
            "Implement `hwe_exact_two_sided_p(n_hom1: int, n_het: int, n_hom2: int) -> float` using Python stdlib `math`. "
            "Given non-negative diploid genotype counts, let `N = n_hom1 + n_het + n_hom2`, `n_a = 2*n_hom1 + n_het`, "
            "`n_b = 2*n_hom2 + n_het`, and `n_rare = min(n_a, n_b)`. If `N == 0` or `n_rare == 0`, return `1.0`. "
            "For every valid heterozygote count `h` with `0 <= h <= n_rare` and `h % 2 == n_rare % 2`, compute exact "
            "Levene-Haldane probability `P(h) = (N! * n_a! * n_b! * 2^h) / ((2*N)! * n_aa! * h! * n_bb!)` via `math.lgamma`, "
            "where `n_aa = (n_a - h)//2` and `n_bb = (n_b - h)//2`. Return the sum of `P(h)` over all `h` with `P(h) <= P(n_het) * (1 + 1e-12)`, clamped to `1.0`."
        ),
        "reference_code": (
            "import math\n\n"
            "def hwe_exact_two_sided_p(n_hom1: int, n_het: int, n_hom2: int) -> float:\n"
            "    if min(n_hom1, n_het, n_hom2) < 0:\n"
            "        raise ValueError('negative genotype count')\n"
            "    n = n_hom1 + n_het + n_hom2\n"
            "    na = 2 * n_hom1 + n_het\n"
            "    nb = 2 * n_hom2 + n_het\n"
            "    n_rare = min(na, nb)\n"
            "    if n == 0 or n_rare == 0:\n"
            "        return 1.0\n"
            "    const = math.lgamma(n + 1) + math.lgamma(na + 1) + math.lgamma(nb + 1) - math.lgamma(2 * n + 1)\n"
            "    ln2 = math.log(2.0)\n"
            "    probs = {}\n"
            "    for h in range(n_rare % 2, n_rare + 1, 2):\n"
            "        aa = (na - h) // 2\n"
            "        bb = (nb - h) // 2\n"
            "        lp = const + h * ln2 - math.lgamma(aa + 1) - math.lgamma(h + 1) - math.lgamma(bb + 1)\n"
            "        probs[h] = math.exp(lp)\n"
            "    p_obs = probs[n_het]\n"
            "    pval = sum(p for p in probs.values() if p <= p_obs * (1.0 + 1e-12))\n"
            "    return min(1.0, pval)\n"
        ),
        "wrong_code": (
            "import math\n\n"
            "def hwe_exact_two_sided_p(n_hom1: int, n_het: int, n_hom2: int) -> float:\n"
            "    if min(n_hom1, n_het, n_hom2) < 0:\n"
            "        raise ValueError('negative genotype count')\n"
            "    n = n_hom1 + n_het + n_hom2\n"
            "    na = 2 * n_hom1 + n_het\n"
            "    nb = 2 * n_hom2 + n_het\n"
            "    n_rare = min(na, nb)\n"
            "    if n == 0 or n_rare == 0:\n"
            "        return 1.0\n"
            "    const = math.lgamma(n + 1) + math.lgamma(na + 1) + math.lgamma(nb + 1) - math.lgamma(2 * n + 1)\n"
            "    probs = {}\n"
            "    for h in range(n_rare % 2, n_rare + 1, 2):\n"
            "        aa = (na - h) // 2\n"
            "        bb = (nb - h) // 2\n"
            "        lp = const - math.lgamma(aa + 1) - math.lgamma(h + 1) - math.lgamma(bb + 1)\n"
            "        probs[h] = math.exp(lp)\n"
            "    total_p = sum(probs.values())\n"
            "    p_obs = probs[n_het]\n"
            "    pval = sum(p for p in probs.values() if p <= p_obs * (1.0 + 1e-12)) / total_p\n"
            "    return min(1.0, pval)\n"
        ),
        "critique": "Omits the 2^h diploid heterozygote orientation factor from the exact Levene-Haldane probability mass function.",
        "n_cases": 4,
        "test_harness": (
            "assert abs(hwe_exact_two_sided_p(1, 0, 1) - (1.0 / 3.0)) < 1e-12\n"
            "assert abs(hwe_exact_two_sided_p(0, 2, 0) - 1.0) < 1e-12\n"
            "assert abs(hwe_exact_two_sided_p(5, 10, 5) - 1.0) < 1e-12\n"
            "assert hwe_exact_two_sided_p(10, 0, 0) == 1.0\n"
        ),
    },
    {
        "task_id": "biob3_test_effective_codon_enc",
        "split": "test_ext",
        "domain": "genetics",
        "category": "gen_codon_bias",
        "title": "Wright's Effective Number of Codons (ENC / Nc)",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:2110097",
        "prompt": (
            "Implement `effective_number_codons_f2(codon_counts_by_aa: dict[str, list[int]]) -> float` using only Python stdlib. "
            "Each key maps an amino acid (degeneracy `k = len(counts)` in `{2, 3, 4, 6}`) to its synonymous codon counts. "
            "For each amino acid with total count `n >= 2`, compute Wright's unbiased codon homozygosity "
            "`F_aa = (n * sum((c / n)^2) - 1.0) / (n - 1.0)`. Average `F_aa` within each degeneracy class `k in (2, 3, 4, 6)` "
            "(if class 3 has no valid AA, impute `F_3 = 0.5 * (F_2 + F_4)`). "
            "Return `Nc = 2.0 + 9.0/F_2 + 1.0/F_3 + 5.0/F_4 + 3.0/F_6`, clamped to `[20.0, 61.0]`."
        ),
        "reference_code": (
            "def effective_number_codons_f2(codon_counts_by_aa: dict[str, list[int]]) -> float:\n"
            "    by_deg = {2: [], 3: [], 4: [], 6: []}\n"
            "    for counts in codon_counts_by_aa.values():\n"
            "        k = len(counts)\n"
            "        n = sum(counts)\n"
            "        if k in by_deg and n >= 2:\n"
            "            sum_p2 = sum((c / float(n)) ** 2 for c in counts)\n"
            "            f_aa = (n * sum_p2 - 1.0) / (n - 1.0)\n"
            "            if f_aa > 0.0:\n"
            "                by_deg[k].append(f_aa)\n"
            "    means = {k: (sum(v) / len(v) if v else None) for k, v in by_deg.items()}\n"
            "    if means[3] is None and means[2] is not None and means[4] is not None:\n"
            "        means[3] = 0.5 * (means[2] + means[4])\n"
            "    if any(means[k] is None or means[k] <= 0.0 for k in (2, 3, 4, 6)):\n"
            "        raise ValueError('insufficient degeneracy classes for ENC')\n"
            "    nc = 2.0 + 9.0 / means[2] + 1.0 / means[3] + 5.0 / means[4] + 3.0 / means[6]\n"
            "    return max(20.0, min(61.0, nc))\n"
        ),
        "wrong_code": (
            "def effective_number_codons_f2(codon_counts_by_aa: dict[str, list[int]]) -> float:\n"
            "    by_deg = {2: [], 3: [], 4: [], 6: []}\n"
            "    for counts in codon_counts_by_aa.values():\n"
            "        k = len(counts)\n"
            "        n = sum(counts)\n"
            "        if k in by_deg and n >= 2:\n"
            "            sum_p2 = sum((c / float(n)) ** 2 for c in counts)\n"
            "            f_aa = sum_p2\n"
            "            if f_aa > 0.0:\n"
            "                by_deg[k].append(f_aa)\n"
            "    means = {k: (sum(v) / len(v) if v else None) for k, v in by_deg.items()}\n"
            "    if means[3] is None and means[2] is not None and means[4] is not None:\n"
            "        means[3] = 0.5 * (means[2] + means[4])\n"
            "    if any(means[k] is None or means[k] <= 0.0 for k in (2, 3, 4, 6)):\n"
            "        raise ValueError('insufficient degeneracy classes for ENC')\n"
            "    nc = 2.0 + 9.0 / means[2] + 1.0 / means[3] + 5.0 / means[4] + 3.0 / means[6]\n"
            "    return max(20.0, min(61.0, nc))\n"
        ),
        "critique": "Uses raw biased sum(p^2) instead of Wright's finite-sample unbiased homozygosity (n*sum(p^2) - 1)/(n - 1).",
        "n_cases": 3,
        "test_harness": (
            "extreme = {'F': [10, 0], 'I': [10, 0, 0], 'A': [10, 0, 0, 0], 'L': [10, 0, 0, 0, 0, 0]}\n"
            "assert abs(effective_number_codons_f2(extreme) - 20.0) < 1e-12\n"
            "small_unif = {'F': [3, 1], 'I': [2, 1, 1], 'A': [2, 1, 1, 0], 'L': [2, 1, 1, 0, 0, 0]}\n"
            "nc_small = effective_number_codons_f2(small_unif)\n"
            "assert abs(nc_small - 61.0) < 1e-12\n"
            "mixed = {'F': [6, 2], 'A': [4, 2, 1, 1], 'L': [6, 2, 1, 1, 0, 0]}\n"
            "nc_mix = effective_number_codons_f2(mixed)\n"
            "assert 25.0 < nc_mix < 55.0\n"
        ),
    },
    # =========================================================================
    # DOMAIN 3: ONCOLOGY (Survival, Clonal Architecture, Synergy, TME) — 9 tasks
    # =========================================================================
    {
        "task_id": "biob3_train_kaplan_meier_curve",
        "split": "train",
        "domain": "oncology",
        "category": "onco_survival",
        "title": "Right-censored Kaplan-Meier step survival estimator",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:24314264",
        "prompt": (
            "Implement `kaplan_meier_survival(times: list[float], events: list[int]) -> list[tuple[float, float]]` "
            "using only Python stdlib. Raise `ValueError` if lengths differ. At each distinct sorted time `t` with "
            "at least one event (`event == 1`), let `n_at_risk` be the count of subjects with `time >= t` "
            "(censorings tied at `t` remain at risk during the event step at `t`) and `d` be events at `t`. "
            "Update `S = S * (1.0 - d / n_at_risk)` and append `(t, S)`. Return the list of `(event_time, S(t))` pairs."
        ),
        "reference_code": (
            "def kaplan_meier_survival(times: list[float], events: list[int]) -> list[tuple[float, float]]:\n"
            "    if len(times) != len(events):\n"
            "        raise ValueError('times and events length mismatch')\n"
            "    by_time: dict[float, list[int]] = {}\n"
            "    for t, e in zip(times, events):\n"
            "        by_time.setdefault(float(t), [0, 0])\n"
            "        if e:\n"
            "            by_time[float(t)][0] += 1\n"
            "        else:\n"
            "            by_time[float(t)][1] += 1\n"
            "    at_risk = len(times)\n"
            "    surv = 1.0\n"
            "    curve = []\n"
            "    for t in sorted(by_time):\n"
            "        d, c = by_time[t]\n"
            "        if d > 0 and at_risk > 0:\n"
            "            surv *= 1.0 - (d / float(at_risk))\n"
            "            curve.append((t, surv))\n"
            "        at_risk -= d + c\n"
            "    return curve\n"
        ),
        "wrong_code": (
            "def kaplan_meier_survival(times: list[float], events: list[int]) -> list[tuple[float, float]]:\n"
            "    if len(times) != len(events):\n"
            "        raise ValueError('times and events length mismatch')\n"
            "    by_time: dict[float, list[int]] = {}\n"
            "    for t, e in zip(times, events):\n"
            "        by_time.setdefault(float(t), [0, 0])\n"
            "        if e:\n"
            "            by_time[float(t)][0] += 1\n"
            "        else:\n"
            "            by_time[float(t)][1] += 1\n"
            "    at_risk = len(times)\n"
            "    surv = 1.0\n"
            "    curve = []\n"
            "    for t in sorted(by_time):\n"
            "        d, c = by_time[t]\n"
            "        at_risk -= c\n"
            "        if d > 0 and at_risk > 0:\n"
            "            surv *= 1.0 - (d / float(at_risk))\n"
            "            curve.append((t, surv))\n"
            "        at_risk -= d\n"
            "    return curve\n"
        ),
        "critique": "Subtracts tied censorings at time t before evaluating the event hazard, violating standard right-censoring convention.",
        "n_cases": 3,
        "test_harness": (
            "c = kaplan_meier_survival([2.0, 2.0, 5.0, 8.0], [1, 0, 1, 0])\n"
            "assert len(c) == 2 and abs(c[0][1] - 0.75) < 1e-12 and abs(c[1][1] - 0.375) < 1e-12\n"
            "assert kaplan_meier_survival([1.0, 2.0], [0, 0]) == []\n"
            "c2 = kaplan_meier_survival([1.0, 3.0], [1, 1])\n"
            "assert abs(c2[0][1] - 0.5) < 1e-12 and abs(c2[1][1] - 0.0) < 1e-12\n"
        ),
    },
    {
        "task_id": "biob3_train_cancer_cell_fraction",
        "split": "train",
        "domain": "oncology",
        "category": "onco_clonal",
        "title": "Tumor Cancer Cell Fraction (CCF) from VAF, purity, and copy number",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:28270531",
        "prompt": (
            "Implement `cancer_cell_fraction(vaf: float, purity: float, total_cn: float, "
            "mut_multiplicity: float = 1.0) -> float` using only Python stdlib. "
            "Raise `ValueError` if `vaf < 0`, `not (0 < purity <= 1)`, `total_cn <= 0`, or `mut_multiplicity <= 0`. "
            "Under diploid normal contamination (`CN_normal = 2`), compute "
            "`ccf = vaf * (purity * total_cn + 2.0 * (1.0 - purity)) / (purity * mut_multiplicity)`, "
            "clamped to `[0.0, 1.0]`."
        ),
        "reference_code": (
            "def cancer_cell_fraction(vaf: float, purity: float, total_cn: float, mut_multiplicity: float = 1.0) -> float:\n"
            "    if vaf < 0.0 or not (0.0 < purity <= 1.0) or total_cn <= 0.0 or mut_multiplicity <= 0.0:\n"
            "        raise ValueError('invalid clonal CCF parameter')\n"
            "    effective_cn = purity * total_cn + 2.0 * (1.0 - purity)\n"
            "    ccf = (vaf * effective_cn) / (purity * mut_multiplicity)\n"
            "    return max(0.0, min(1.0, ccf))\n"
        ),
        "wrong_code": (
            "def cancer_cell_fraction(vaf: float, purity: float, total_cn: float, mut_multiplicity: float = 1.0) -> float:\n"
            "    if vaf < 0.0 or not (0.0 < purity <= 1.0) or total_cn <= 0.0 or mut_multiplicity <= 0.0:\n"
            "        raise ValueError('invalid clonal CCF parameter')\n"
            "    tumor_cn = purity * total_cn\n"
            "    ccf = (vaf * tumor_cn) / (purity * mut_multiplicity)\n"
            "    return max(0.0, min(1.0, ccf))\n"
        ),
        "critique": "Omits the diploid normal contamination term 2*(1 - purity) from effective local copy number.",
        "n_cases": 5,
        "test_harness": (
            "assert abs(cancer_cell_fraction(0.25, 0.5, 2.0, 1.0) - 1.0) < 1e-12\n"
            "assert abs(cancer_cell_fraction(0.15, 0.6, 3.0, 1.0) - 0.65) < 1e-12\n"
            "assert abs(cancer_cell_fraction(0.5, 0.8, 2.0, 1.0) - 1.0) < 1e-12\n"
            "assert cancer_cell_fraction(0.0, 0.5, 2.0, 1.0) == 0.0\n"
            "try:\n"
            "    cancer_cell_fraction(0.2, 0.0, 2.0)\n"
            "    assert False\n"
            "except ValueError:\n"
            "    pass\n"
        ),
    },
    {
        "task_id": "biob3_train_bliss_drug_synergy",
        "split": "train",
        "domain": "oncology",
        "category": "onco_pharmacology",
        "title": "Bliss independence expected combination effect and excess synergy",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:26949479",
        "prompt": (
            "Implement `bliss_excess_synergy(eff_a: float, eff_b: float, eff_ab: float) -> tuple[float, float]` "
            "using only Python stdlib. Inputs are fractional growth-inhibition effects in `[0.0, 1.0]` "
            "(raise `ValueError` if any input lies outside `[0.0, 1.0]`). "
            "Under Bliss probabilistic independence, the expected combination effect is "
            "`e_bliss = eff_a + eff_b - eff_a * eff_b` and excess over Bliss is `excess = eff_ab - e_bliss`. "
            "Return `(e_bliss, excess)`."
        ),
        "reference_code": (
            "def bliss_excess_synergy(eff_a: float, eff_b: float, eff_ab: float) -> tuple[float, float]:\n"
            "    if not (0.0 <= eff_a <= 1.0 and 0.0 <= eff_b <= 1.0 and 0.0 <= eff_ab <= 1.0):\n"
            "        raise ValueError('effects must lie in [0, 1]')\n"
            "    e_bliss = eff_a + eff_b - eff_a * eff_b\n"
            "    return (e_bliss, eff_ab - e_bliss)\n"
        ),
        "wrong_code": (
            "def bliss_excess_synergy(eff_a: float, eff_b: float, eff_ab: float) -> tuple[float, float]:\n"
            "    if not (0.0 <= eff_a <= 1.0 and 0.0 <= eff_b <= 1.0 and 0.0 <= eff_ab <= 1.0):\n"
            "        raise ValueError('effects must lie in [0, 1]')\n"
            "    e_add = min(1.0, eff_a + eff_b)\n"
            "    return (e_add, eff_ab - e_add)\n"
        ),
        "critique": "Uses clamped linear additivity min(1, eff_a + eff_b) instead of Bliss independence eff_a + eff_b - eff_a*eff_b.",
        "n_cases": 3,
        "test_harness": (
            "eb, ex = bliss_excess_synergy(0.5, 0.5, 0.9)\n"
            "assert abs(eb - 0.75) < 1e-12 and abs(ex - 0.15) < 1e-12\n"
            "eb2, ex2 = bliss_excess_synergy(0.0, 0.4, 0.4)\n"
            "assert abs(eb2 - 0.4) < 1e-12 and abs(ex2) < 1e-12\n"
            "try:\n"
            "    bliss_excess_synergy(1.2, 0.3, 0.5)\n"
            "    assert False\n"
            "except ValueError:\n"
            "    pass\n"
        ),
    },
    {
        "task_id": "biob3_val_rmst_difference",
        "split": "validation",
        "domain": "oncology",
        "category": "onco_survival",
        "title": "Royston-Parmar Restricted Mean Survival Time (RMST) up to horizon tau",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:24314264",
        "prompt": (
            "Implement `restricted_mean_survival_time(times: list[float], events: list[int], tau: float) -> float` "
            "using only Python stdlib. Raise `ValueError` if `len(times) != len(events)` or `tau < 0`. "
            "Compute the exact area under the right-censored Kaplan-Meier curve `S(t)` from `0` to `tau`: "
            "integrate `S(prev_t) * (t - prev_t)` across all event times `0 < t <= tau`, plus the final rectangle "
            "`S(last_t) * (tau - last_t)` up to `tau`. Return `0.0` if `tau == 0`."
        ),
        "reference_code": (
            "def restricted_mean_survival_time(times: list[float], events: list[int], tau: float) -> float:\n"
            "    if len(times) != len(events) or tau < 0.0:\n"
            "        raise ValueError('invalid RMST inputs')\n"
            "    if tau == 0.0 or not times:\n"
            "        return 0.0\n"
            "    by_time: dict[float, list[int]] = {}\n"
            "    for t, e in zip(times, events):\n"
            "        by_time.setdefault(float(t), [0, 0])\n"
            "        by_time[float(t)][0 if e else 1] += 1\n"
            "    at_risk = len(times)\n"
            "    surv = 1.0\n"
            "    prev_t = 0.0\n"
            "    area = 0.0\n"
            "    for t in sorted(by_time):\n"
            "        if t > tau:\n"
            "            break\n"
            "        d, c = by_time[t]\n"
            "        if d > 0 and at_risk > 0:\n"
            "            area += surv * (t - prev_t)\n"
            "            surv *= 1.0 - (d / float(at_risk))\n"
            "            prev_t = t\n"
            "        at_risk -= d + c\n"
            "    area += surv * (tau - prev_t)\n"
            "    return area\n"
        ),
        "wrong_code": (
            "def restricted_mean_survival_time(times: list[float], events: list[int], tau: float) -> float:\n"
            "    if len(times) != len(events) or tau < 0.0:\n"
            "        raise ValueError('invalid RMST inputs')\n"
            "    if tau == 0.0 or not times:\n"
            "        return 0.0\n"
            "    by_time: dict[float, list[int]] = {}\n"
            "    for t, e in zip(times, events):\n"
            "        by_time.setdefault(float(t), [0, 0])\n"
            "        by_time[float(t)][0 if e else 1] += 1\n"
            "    at_risk = len(times)\n"
            "    surv = 1.0\n"
            "    prev_t = 0.0\n"
            "    area = 0.0\n"
            "    for t in sorted(by_time):\n"
            "        if t > tau:\n"
            "            break\n"
            "        d, c = by_time[t]\n"
            "        if d > 0 and at_risk > 0:\n"
            "            delta_t = t - prev_t\n"
            "            area += surv * delta_t\n"
            "            surv *= 1.0 - (d / float(at_risk))\n"
            "            prev_t = t\n"
            "        at_risk -= d + c\n"
            "    return area\n"
        ),
        "critique": "Omits the final integration segment surv * (tau - prev_t) between the last event time and horizon tau.",
        "n_cases": 4,
        "test_harness": (
            "assert abs(restricted_mean_survival_time([2.0, 4.0], [1, 1], 10.0) - 3.0) < 1e-12\n"
            "assert abs(restricted_mean_survival_time([2.0, 10.0], [1, 0], 10.0) - 6.0) < 1e-12\n"
            "assert abs(restricted_mean_survival_time([5.0, 8.0], [0, 0], 6.0) - 6.0) < 1e-12\n"
            "assert restricted_mean_survival_time([2.0, 4.0], [1, 1], 0.0) == 0.0\n"
        ),
    },
    {
        "task_id": "biob3_val_logrank_mantel_haenszel",
        "split": "validation",
        "domain": "oncology",
        "category": "onco_survival",
        "title": "Mantel-Haenszel two-arm log-rank score, variance, and Z-statistic",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:5910392",
        "prompt": (
            "Implement `logrank_mantel_haenszel_z(times: list[float], events: list[int], arm: list[int]) -> tuple[float, float, float]` "
            "using Python stdlib `math`. `arm` has values `0` or `1`. At each distinct event time `t` with `d > 0` total events "
            "and `n > 1` total at risk (`n1` in arm 1, `d1` events in arm 1), accumulate observed-minus-expected "
            "`U += d1 - d * (n1 / n)` and exact hypergeometric variance "
            "`V += (n1 * (n - n1) * d * (n - d)) / (n * n * (n - 1))`. "
            "Return `(U, V, 0.0 if V <= 0 else U / math.sqrt(V))`."
        ),
        "reference_code": (
            "import math\n\n"
            "def logrank_mantel_haenszel_z(times: list[float], events: list[int], arm: list[int]) -> tuple[float, float, float]:\n"
            "    if not (len(times) == len(events) == len(arm)):\n"
            "        raise ValueError('input length mismatch')\n"
            "    by_t: dict[float, list[int]] = {}\n"
            "    for t, e, g in zip(times, events, arm):\n"
            "        rec = by_t.setdefault(float(t), [0, 0, 0, 0])\n"
            "        idx = 2 if g == 1 else 0\n"
            "        rec[idx + (0 if e else 1)] += 1\n"
            "    n0 = sum(1 for g in arm if g == 0)\n"
            "    n1 = sum(1 for g in arm if g == 1)\n"
            "    u_stat = 0.0\n"
            "    v_stat = 0.0\n"
            "    for t in sorted(by_t):\n"
            "        d0, c0, d1, c1 = by_t[t]\n"
            "        n = n0 + n1\n"
            "        d = d0 + d1\n"
            "        if d > 0 and n > 1:\n"
            "            u_stat += d1 - d * (n1 / float(n))\n"
            "            v_stat += (n1 * n0 * d * (n - d)) / (float(n) * float(n) * float(n - 1))\n"
            "        n0 -= d0 + c0\n"
            "        n1 -= d1 + c1\n"
            "    z_stat = 0.0 if v_stat <= 0.0 else u_stat / math.sqrt(v_stat)\n"
            "    return (u_stat, v_stat, z_stat)\n"
        ),
        "wrong_code": (
            "import math\n\n"
            "def logrank_mantel_haenszel_z(times: list[float], events: list[int], arm: list[int]) -> tuple[float, float, float]:\n"
            "    if not (len(times) == len(events) == len(arm)):\n"
            "        raise ValueError('input length mismatch')\n"
            "    by_t: dict[float, list[int]] = {}\n"
            "    for t, e, g in zip(times, events, arm):\n"
            "        rec = by_t.setdefault(float(t), [0, 0, 0, 0])\n"
            "        idx = 2 if g == 1 else 0\n"
            "        rec[idx + (0 if e else 1)] += 1\n"
            "    n0 = sum(1 for g in arm if g == 0)\n"
            "    n1 = sum(1 for g in arm if g == 1)\n"
            "    u_stat = 0.0\n"
            "    v_stat = 0.0\n"
            "    for t in sorted(by_t):\n"
            "        d0, c0, d1, c1 = by_t[t]\n"
            "        n = n0 + n1\n"
            "        d = d0 + d1\n"
            "        if d > 0 and n > 1:\n"
            "            expected_d1 = d * (n1 / float(n))\n"
            "            u_stat += d1 - expected_d1\n"
            "            var_step = (n1 * n0 * d) / (float(n) * float(n))\n"
            "            v_stat += var_step\n"
            "        n0 -= d0 + c0\n"
            "        n1 -= d1 + c1\n"
            "    z_stat = 0.0 if v_stat <= 0.0 else u_stat / math.sqrt(v_stat)\n"
            "    return (u_stat, v_stat, z_stat)\n"
        ),
        "critique": "Omits the finite-population hypergeometric factor (n - d)/(n - 1) in the Mantel-Haenszel tie variance.",
        "n_cases": 2,
        "test_harness": (
            "import math\n"
            "u, v, z = logrank_mantel_haenszel_z([1, 1, 2, 2], [1, 1, 1, 1], [1, 1, 0, 0])\n"
            "assert abs(u - 1.0) < 1e-12 and abs(v - (1.0 / 3.0)) < 1e-12 and abs(z - math.sqrt(3.0)) < 1e-12\n"
            "u0, v0, z0 = logrank_mantel_haenszel_z([1, 2, 1, 2], [1, 1, 1, 1], [0, 0, 1, 1])\n"
            "assert abs(u0) < 1e-12 and abs(z0) < 1e-12\n"
        ),
    },
    {
        "task_id": "biob3_val_zip_drug_synergy",
        "split": "validation",
        "domain": "oncology",
        "category": "onco_pharmacology",
        "title": "Yadav et al. Hill-curve Zero Interaction Potency (ZIP) delta synergy",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:26949479",
        "prompt": (
            "Implement `zip_synergy_delta(ic50_a: float, h_a: float, ic50_b: float, h_b: float, "
            "conc_a: float, conc_b: float, obs_eff: float) -> tuple[float, float]` using only Python stdlib. "
            "Raise `ValueError` if `ic50_a <= 0`, `ic50_b <= 0`, `h_a <= 0`, `h_b <= 0`, `conc_a < 0`, or `conc_b < 0`. "
            "Monotherapy Hill inhibition is `y(c, m, h) = 0.0` if `c == 0` else `(c / m)^h / (1 + (c / m)^h)`. "
            "Under the Zero Interaction Potency (ZIP) reference model with unchanged potency/shape, "
            "`y_zip = y_a + y_b - y_a * y_b`, and delta synergy is `obs_eff - y_zip`. Return `(y_zip, obs_eff - y_zip)`."
        ),
        "reference_code": (
            "def zip_synergy_delta(ic50_a: float, h_a: float, ic50_b: float, h_b: float, conc_a: float, conc_b: float, obs_eff: float) -> tuple[float, float]:\n"
            "    if ic50_a <= 0.0 or ic50_b <= 0.0 or h_a <= 0.0 or h_b <= 0.0 or conc_a < 0.0 or conc_b < 0.0:\n"
            "        raise ValueError('invalid ZIP Hill parameters')\n"
            "    ya = 0.0 if conc_a == 0.0 else ((conc_a / ic50_a) ** h_a) / (1.0 + (conc_a / ic50_a) ** h_a)\n"
            "    yb = 0.0 if conc_b == 0.0 else ((conc_b / ic50_b) ** h_b) / (1.0 + (conc_b / ic50_b) ** h_b)\n"
            "    y_zip = ya + yb - ya * yb\n"
            "    return (y_zip, obs_eff - y_zip)\n"
        ),
        "wrong_code": (
            "def zip_synergy_delta(ic50_a: float, h_a: float, ic50_b: float, h_b: float, conc_a: float, conc_b: float, obs_eff: float) -> tuple[float, float]:\n"
            "    if ic50_a <= 0.0 or ic50_b <= 0.0 or h_a <= 0.0 or h_b <= 0.0 or conc_a < 0.0 or conc_b < 0.0:\n"
            "        raise ValueError('invalid ZIP Hill parameters')\n"
            "    ya = 0.0 if conc_a == 0.0 else ((conc_a / ic50_a) ** (-h_a)) / (1.0 + (conc_a / ic50_a) ** (-h_a))\n"
            "    yb = 0.0 if conc_b == 0.0 else ((conc_b / ic50_b) ** (-h_b)) / (1.0 + (conc_b / ic50_b) ** (-h_b))\n"
            "    y_zip = ya + yb - ya * yb\n"
            "    return (y_zip, obs_eff - y_zip)\n"
        ),
        "critique": "Inverts the sign of the Hill slope exponent (-h instead of +h), turning inhibition into decreasing viability.",
        "n_cases": 2,
        "test_harness": (
            "yz, dz = zip_synergy_delta(10.0, 2.0, 5.0, 1.0, 20.0, 5.0, 0.95)\n"
            "exp_yz = 0.8 + 0.5 - 0.4\n"
            "assert abs(yz - exp_yz) < 1e-12 and abs(dz - (0.95 - exp_yz)) < 1e-12\n"
            "yz0, dz0 = zip_synergy_delta(10.0, 1.0, 10.0, 1.0, 0.0, 10.0, 0.5)\n"
            "assert abs(yz0 - 0.5) < 1e-12 and abs(dz0) < 1e-12\n"
        ),
    },
    {
        "task_id": "biob3_test_cosine_mutational_sig",
        "split": "test_ext",
        "domain": "oncology",
        "category": "onco_mutational_signatures",
        "title": "Non-negative mutational signature exposure attribution and cosine reconstruction",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:32025018",
        "prompt": (
            "Implement `mutational_signature_cosine_fit(catalog: list[float], signatures: list[list[float]], "
            "max_iter: int = 400) -> tuple[list[float], float]` using Python stdlib `math`. "
            "`catalog` has length `M` (non-negative mutation counts) and `signatures` has `K` rows of length `M` "
            "(each non-negative). Initialize exposures `w_k = sum(catalog) / K` (all `0.0` if `sum(catalog) == 0`). "
            "Run Lee-Seung multiplicative updates for `max_iter` steps minimizing `||catalog - W^T w||_2^2`: "
            "`w_k *= sum_m(S[k][m] * catalog[m]) / (sum_m(S[k][m] * recon[m]) + 1e-12)`. "
            "Return `(w, cosine_similarity(catalog, recon))` where cosine similarity uses L2 norms (0.0 if either norm is 0)."
        ),
        "reference_code": (
            "import math\n\n"
            "def mutational_signature_cosine_fit(catalog: list[float], signatures: list[list[float]], max_iter: int = 400) -> tuple[list[float], float]:\n"
            "    m = len(catalog)\n"
            "    k = len(signatures)\n"
            "    if m == 0 or k == 0:\n"
            "        return ([], 0.0)\n"
            "    total = sum(catalog)\n"
            "    if total <= 0.0:\n"
            "        return ([0.0] * k, 0.0)\n"
            "    w = [total / float(k)] * k\n"
            "    numer = [sum(signatures[j][i] * catalog[i] for i in range(m)) for j in range(k)]\n"
            "    for _ in range(max_iter):\n"
            "        recon = [sum(w[j] * signatures[j][i] for j in range(k)) for i in range(m)]\n"
            "        for j in range(k):\n"
            "            denom = sum(signatures[j][i] * recon[i] for i in range(m)) + 1e-12\n"
            "            w[j] *= numer[j] / denom\n"
            "    recon = [sum(w[j] * signatures[j][i] for j in range(k)) for i in range(m)]\n"
            "    dot = sum(catalog[i] * recon[i] for i in range(m))\n"
            "    n_cat = math.sqrt(sum(x * x for x in catalog))\n"
            "    n_rec = math.sqrt(sum(x * x for x in recon))\n"
            "    cos = 0.0 if (n_cat <= 0.0 or n_rec <= 0.0) else dot / (n_cat * n_rec)\n"
            "    return (w, cos)\n"
        ),
        "wrong_code": (
            "import math\n\n"
            "def mutational_signature_cosine_fit(catalog: list[float], signatures: list[list[float]], max_iter: int = 400) -> tuple[list[float], float]:\n"
            "    m = len(catalog)\n"
            "    k = len(signatures)\n"
            "    if m == 0 or k == 0:\n"
            "        return ([], 0.0)\n"
            "    total = sum(catalog)\n"
            "    if total <= 0.0:\n"
            "        return ([0.0] * k, 0.0)\n"
            "    w = [total / float(k)] * k\n"
            "    numer = [sum(signatures[j][i] * catalog[i] for i in range(m)) for j in range(k)]\n"
            "    for _ in range(max_iter):\n"
            "        recon = [sum(w[j] * signatures[j][i] for j in range(k)) for i in range(m)]\n"
            "        for j in range(k):\n"
            "            denom = sum(signatures[j][i] * recon[i] for i in range(m)) + 1e-12\n"
            "            w[j] *= numer[j] / denom\n"
            "    recon = [sum(w[j] * signatures[j][i] for j in range(k)) for i in range(m)]\n"
            "    dot = sum(catalog[i] * recon[i] for i in range(m))\n"
            "    n_cat = sum(abs(x) for x in catalog)\n"
            "    n_rec = sum(abs(x) for x in recon)\n"
            "    norm_prod = n_cat * n_rec\n"
            "    cos = 0.0 if norm_prod <= 0.0 else dot / norm_prod\n"
            "    return (w, cos)\n"
        ),
        "critique": "Normalizes cosine similarity using L1 norms sum(|x|) instead of Euclidean L2 norms sqrt(sum(x^2)).",
        "n_cases": 2,
        "test_harness": (
            "sigs = [[0.7, 0.2, 0.1, 0.0], [0.0, 0.1, 0.3, 0.6]]\n"
            "cat = [70.0, 25.0, 25.0, 30.0]\n"
            "w, cos = mutational_signature_cosine_fit(cat, sigs)\n"
            "assert abs(w[0] - 100.0) < 0.2 and abs(w[1] - 50.0) < 0.2 and abs(cos - 1.0) < 1e-4\n"
            "assert mutational_signature_cosine_fit([0.0, 0.0, 0.0, 0.0], sigs) == ([0.0, 0.0], 0.0)\n"
        ),
    },
    {
        "task_id": "biob3_test_nnls_tme_deconv",
        "split": "test_ext",
        "domain": "oncology",
        "category": "onco_tme_deconvolution",
        "title": "Simplex-projected least-squares tumor microenvironment deconvolution",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:25822800",
        "prompt": (
            "Implement `simplex_deconvolve_tme(bulk_profile: list[float], ref_matrix: list[list[float]], "
            "max_iter: int = 300) -> list[float]` using only Python stdlib. `bulk_profile` has length `G` genes and "
            "`ref_matrix` has `K` cell-type reference profiles each of length `G`. Minimize `0.5 * ||sum_k w_k ref[k] - bulk||_2^2` "
            "subject to `w_k >= 0` and `sum(w_k) == 1.0` via projected gradient descent with Duchi et al. Euclidean simplex projection "
            "and Lipschitz step size `1 / L` (`L = sum(x^2 for row in ref_matrix for x in row)`). Return the `K` fractions summing to 1.0."
        ),
        "reference_code": (
            "def simplex_deconvolve_tme(bulk_profile: list[float], ref_matrix: list[list[float]], max_iter: int = 300) -> list[float]:\n"
            "    k = len(ref_matrix)\n"
            "    g = len(bulk_profile)\n"
            "    if k == 0:\n"
            "        return []\n"
            "    def project_simplex(v: list[float]) -> list[float]:\n"
            "        u = sorted(v, reverse=True)\n"
            "        cssv = 0.0\n"
            "        rho = 0\n"
            "        theta = 0.0\n"
            "        for idx, val in enumerate(u, start=1):\n"
            "            cssv += val\n"
            "            t = (cssv - 1.0) / idx\n"
            "            if val - t > 0.0:\n"
            "                rho = idx\n"
            "                theta = t\n"
            "        return [max(x - theta, 0.0) for x in v]\n"
            "    lip = sum(x * x for row in ref_matrix for x in row)\n"
            "    if lip <= 0.0:\n"
            "        return [1.0 / k] * k\n"
            "    step = 1.0 / lip\n"
            "    w = [1.0 / k] * k\n"
            "    for _ in range(max_iter):\n"
            "        pred = [sum(w[j] * ref_matrix[j][i] for j in range(k)) for i in range(g)]\n"
            "        grad = [sum((pred[i] - bulk_profile[i]) * ref_matrix[j][i] for i in range(g)) for j in range(k)]\n"
            "        w = project_simplex([w[j] - step * grad[j] for j in range(k)])\n"
            "    return w\n"
        ),
        "wrong_code": (
            "def simplex_deconvolve_tme(bulk_profile: list[float], ref_matrix: list[list[float]], max_iter: int = 300) -> list[float]:\n"
            "    k = len(ref_matrix)\n"
            "    g = len(bulk_profile)\n"
            "    if k == 0:\n"
            "        return []\n"
            "    def clip_nonneg(v: list[float]) -> list[float]:\n"
            "        clipped = []\n"
            "        for val in v:\n"
            "            if val < 0.0:\n"
            "                clipped.append(0.0)\n"
            "            else:\n"
            "                clipped.append(float(val))\n"
            "        return clipped\n"
            "    lip = sum(x * x for row in ref_matrix for x in row)\n"
            "    if lip <= 0.0:\n"
            "        return [1.0 / k] * k\n"
            "    step = 1.0 / lip\n"
            "    w = [1.0 / k] * k\n"
            "    for _ in range(max_iter):\n"
            "        pred = [sum(w[j] * ref_matrix[j][i] for j in range(k)) for i in range(g)]\n"
            "        grad = [sum((pred[i] - bulk_profile[i]) * ref_matrix[j][i] for i in range(g)) for j in range(k)]\n"
            "        w = clip_nonneg([w[j] - step * grad[j] for j in range(k)])\n"
            "    return w\n"
        ),
        "critique": "Clips weights at 0 without projecting onto the unit probability simplex, failing sum(w) == 1 under scaled bulk expression.",
        "n_cases": 3,
        "test_harness": (
            "ref = [[10.0, 0.0, 2.0, 0.0], [0.0, 10.0, 2.0, 0.0], [0.0, 0.0, 2.0, 10.0]]\n"
            "bulk = [5.0, 3.0, 2.0, 2.0]\n"
            "w = simplex_deconvolve_tme(bulk, ref)\n"
            "assert abs(sum(w) - 1.0) < 1e-9 and all(x >= 0.0 for x in w)\n"
            "assert abs(w[0] - 0.5) < 1e-2 and abs(w[1] - 0.3) < 1e-2 and abs(w[2] - 0.2) < 1e-2\n"
            "w_scaled = simplex_deconvolve_tme([10.0, 6.0, 4.0, 4.0], ref)\n"
            "assert abs(sum(w_scaled) - 1.0) < 1e-9\n"
        ),
    },
    {
        "task_id": "biob3_test_eb_moderated_t",
        "split": "test_ext",
        "domain": "oncology",
        "category": "onco_differential_expr",
        "title": "Smyth limma-style empirical Bayes variance-shrunk moderated t-statistics",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:16646809",
        "prompt": (
            "Implement `empirical_bayes_moderated_t(group1_matrix: list[list[float]], "
            "group2_matrix: list[list[float]], prior_df: float = 4.0) -> list[float]` using Python stdlib `math`. "
            "Each matrix has `G` rows (genes) and `n1 >= 2`, `n2 >= 2` columns (samples). "
            "For each gene `g`, compute pooled sample variance `s2_g = (ss1 + ss2) / df` with `df = n1 + n2 - 2`. "
            "Estimate prior variance `s0_sq = exp(mean(log(max(s2_g, 1e-12))))` (geometric mean across genes). "
            "Compute moderated variance `s_tilde_sq = (prior_df * s0_sq + df * s2_g) / (prior_df + df)` and "
            "return moderated t-statistics `(mean1_g - mean2_g) / sqrt(s_tilde_sq * (1/n1 + 1/n2))`."
        ),
        "reference_code": (
            "import math\n\n"
            "def empirical_bayes_moderated_t(group1_matrix: list[list[float]], group2_matrix: list[list[float]], prior_df: float = 4.0) -> list[float]:\n"
            "    if len(group1_matrix) != len(group2_matrix) or not group1_matrix:\n"
            "        raise ValueError('matching non-empty gene matrices required')\n"
            "    n1 = len(group1_matrix[0])\n"
            "    n2 = len(group2_matrix[0])\n"
            "    df = n1 + n2 - 2\n"
            "    if n1 < 2 or n2 < 2 or df <= 0 or prior_df < 0.0:\n"
            "        raise ValueError('need at least 2 samples per group')\n"
            "    diffs, s2_list = [], []\n"
            "    for r1, r2 in zip(group1_matrix, group2_matrix):\n"
            "        m1 = sum(r1) / float(n1)\n"
            "        m2 = sum(r2) / float(n2)\n"
            "        ss1 = sum((x - m1) ** 2 for x in r1)\n"
            "        ss2 = sum((x - m2) ** 2 for x in r2)\n"
            "        diffs.append(m1 - m2)\n"
            "        s2_list.append((ss1 + ss2) / float(df))\n"
            "    s0_sq = math.exp(sum(math.log(max(v, 1e-12)) for v in s2_list) / len(s2_list))\n"
            "    scale = (1.0 / n1) + (1.0 / n2)\n"
            "    out = []\n"
            "    for diff, s2 in zip(diffs, s2_list):\n"
            "        s_mod = max((prior_df * s0_sq + df * s2) / (prior_df + df), 1e-12)\n"
            "        out.append(diff / math.sqrt(s_mod * scale))\n"
            "    return out\n"
        ),
        "wrong_code": (
            "import math\n\n"
            "def empirical_bayes_moderated_t(group1_matrix: list[list[float]], group2_matrix: list[list[float]], prior_df: float = 4.0) -> list[float]:\n"
            "    if len(group1_matrix) != len(group2_matrix) or not group1_matrix:\n"
            "        raise ValueError('matching non-empty gene matrices required')\n"
            "    n1 = len(group1_matrix[0])\n"
            "    n2 = len(group2_matrix[0])\n"
            "    df = n1 + n2 - 2\n"
            "    if n1 < 2 or n2 < 2 or df <= 0 or prior_df < 0.0:\n"
            "        raise ValueError('need at least 2 samples per group')\n"
            "    diffs, s2_list = [], []\n"
            "    for r1, r2 in zip(group1_matrix, group2_matrix):\n"
            "        m1 = sum(r1) / float(n1)\n"
            "        m2 = sum(r2) / float(n2)\n"
            "        ss1 = sum((x - m1) ** 2 for x in r1)\n"
            "        ss2 = sum((x - m2) ** 2 for x in r2)\n"
            "        diffs.append(m1 - m2)\n"
            "        s2_list.append((ss1 + ss2) / float(df))\n"
            "    s0_sq = math.exp(sum(math.log(max(v, 1e-12)) for v in s2_list) / len(s2_list))\n"
            "    scale = (1.0 / n1) + (1.0 / n2)\n"
            "    out = []\n"
            "    for diff, s2 in zip(diffs, s2_list):\n"
            "        s_mod = max(0.5 * (s0_sq + s2), 1e-12)\n"
            "        out.append(diff / math.sqrt(s_mod * scale))\n"
            "    return out\n"
        ),
        "critique": "Replaces degrees-of-freedom weighted shrinkage (d0*s0^2 + df*s^2)/(d0 + df) with an unweighted 50/50 average.",
        "n_cases": 2,
        "test_harness": (
            "g1 = [[9.9, 10.0, 10.1], [5.0, 7.0, 9.0], [2.0, 4.0, 6.0]]\n"
            "g2 = [[7.9, 8.0, 8.1], [1.0, 3.0, 5.0], [0.0, 2.0, 4.0]]\n"
            "t_mod = empirical_bayes_moderated_t(g1, g2, prior_df=10.0)\n"
            "t_no_prior = empirical_bayes_moderated_t(g1, g2, prior_df=0.0)\n"
            "assert t_mod[0] > 0.0 and t_mod[0] < t_no_prior[0]\n"
            "assert abs(t_no_prior[1] - (4.0 / (2.0 * ((2.0 / 3.0) ** 0.5)))) < 1e-9\n"
        ),
    },
    # =========================================================================
    # DOMAIN 4: EPIGENETICS (Methylation, CpG, Clocks, Chromatin, Spatial) — 9 tasks
    # =========================================================================
    {
        "task_id": "biob3_train_beta_to_m_value",
        "split": "train",
        "domain": "epigenetics",
        "category": "epi_methylation",
        "title": "Du et al. Illumina array methylation Beta-value and M-value conversion",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:21118553",
        "prompt": (
            "Implement `methylation_beta_to_m(meth_intensities: list[float], unmeth_intensities: list[float], "
            "offset: float = 100.0) -> tuple[list[float], list[float]]` using Python stdlib `math`. "
            "Raise `ValueError` if lengths differ, `offset <= 0`, or any intensity is negative. "
            "For each CpG probe compute Illumina Beta-value `beta = M / (M + U + offset)` and "
            "Du et al. (2010) logit M-value `m_val = math.log2((M + 1.0) / (U + 1.0))`. Return `(betas, m_vals)`."
        ),
        "reference_code": (
            "import math\n\n"
            "def methylation_beta_to_m(meth_intensities: list[float], unmeth_intensities: list[float], offset: float = 100.0) -> tuple[list[float], list[float]]:\n"
            "    if len(meth_intensities) != len(unmeth_intensities) or offset <= 0.0:\n"
            "        raise ValueError('invalid intensity inputs')\n"
            "    betas, m_vals = [], []\n"
            "    for m, u in zip(meth_intensities, unmeth_intensities):\n"
            "        if m < 0.0 or u < 0.0:\n"
            "            raise ValueError('negative probe intensity')\n"
            "        betas.append(m / (m + u + offset))\n"
            "        m_vals.append(math.log2((m + 1.0) / (u + 1.0)))\n"
            "    return (betas, m_vals)\n"
        ),
        "wrong_code": (
            "import math\n\n"
            "def methylation_beta_to_m(meth_intensities: list[float], unmeth_intensities: list[float], offset: float = 100.0) -> tuple[list[float], list[float]]:\n"
            "    if len(meth_intensities) != len(unmeth_intensities) or offset <= 0.0:\n"
            "        raise ValueError('invalid intensity inputs')\n"
            "    betas, m_vals = [], []\n"
            "    for m, u in zip(meth_intensities, unmeth_intensities):\n"
            "        if m < 0.0 or u < 0.0:\n"
            "            raise ValueError('negative probe intensity')\n"
            "        beta_val = m / (m + u + offset)\n"
            "        betas.append(beta_val)\n"
            "        m_vals.append(math.log((m + 1.0) / (u + 1.0)))\n"
            "    return (betas, m_vals)\n"
        ),
        "critique": "Computes natural log instead of base-2 log2 for the Du et al. methylation M-value.",
        "n_cases": 3,
        "test_harness": (
            "betas, ms = methylation_beta_to_m([900.0, 0.0, 3.0], [0.0, 900.0, 1.0], offset=100.0)\n"
            "assert abs(betas[0] - 0.9) < 1e-12 and abs(betas[1] - 0.0) < 1e-12\n"
            "assert abs(ms[2] - 1.0) < 1e-12\n"
            "assert abs(ms[0] + ms[1]) < 1e-12\n"
        ),
    },
    {
        "task_id": "biob3_train_cpg_island_scanner",
        "split": "train",
        "domain": "epigenetics",
        "category": "epi_cpg_islands",
        "title": "Gardiner-Garden & Frommer sliding-window CpG island interval scanner",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:3656447",
        "prompt": (
            "Implement `scan_cpg_islands_ggf(dna_seq: str, window: int = 200, min_gc: float = 0.5, "
            "min_oe: float = 0.6) -> list[tuple[int, int]]` using only Python stdlib. "
            "Uppercase `dna_seq`; if `len(dna_seq) < window` return `[]`. "
            "Evaluate every contiguous window `[i, i + window)` of length `window`: compute `n_c`, `n_g`, "
            "`gc = (n_c + n_g) / window`, and `oe = (n_cg * window) / (n_c * n_g)` (0.0 if `n_c * n_g == 0`, "
            "counting `'CG'` dinucleotides within the window). Keep windows with `gc >= min_gc` and `oe >= min_oe`, "
            "and merge overlapping or directly adjacent qualifying intervals `[s1, e1)` and `[s2, e2)` (where `s2 <= e1`) "
            "into maximal disjoint `(start, end)` half-open coordinates."
        ),
        "reference_code": (
            "def scan_cpg_islands_ggf(dna_seq: str, window: int = 200, min_gc: float = 0.5, min_oe: float = 0.6) -> list[tuple[int, int]]:\n"
            "    s = dna_seq.upper()\n"
            "    n = len(s)\n"
            "    if window <= 1 or n < window:\n"
            "        return []\n"
            "    merged: list[tuple[int, int]] = []\n"
            "    for start in range(0, n - window + 1):\n"
            "        sub = s[start:start + window]\n"
            "        nc = sub.count('C')\n"
            "        ng = sub.count('G')\n"
            "        gc = (nc + ng) / float(window)\n"
            "        ncg = sum(1 for k in range(window - 1) if sub[k] == 'C' and sub[k + 1] == 'G')\n"
            "        oe = 0.0 if (nc == 0 or ng == 0) else (ncg * window) / float(nc * ng)\n"
            "        if gc >= min_gc and oe >= min_oe:\n"
            "            end = start + window\n"
            "            if merged and start <= merged[-1][1]:\n"
            "                merged[-1] = (merged[-1][0], max(merged[-1][1], end))\n"
            "            else:\n"
            "                merged.append((start, end))\n"
            "    return merged\n"
        ),
        "wrong_code": (
            "def scan_cpg_islands_ggf(dna_seq: str, window: int = 200, min_gc: float = 0.5, min_oe: float = 0.6) -> list[tuple[int, int]]:\n"
            "    s = dna_seq.upper()\n"
            "    n = len(s)\n"
            "    if window <= 1 or n < window:\n"
            "        return []\n"
            "    found: list[tuple[int, int]] = []\n"
            "    for start in range(0, n - window + 1):\n"
            "        sub = s[start:start + window]\n"
            "        nc = sub.count('C')\n"
            "        ng = sub.count('G')\n"
            "        gc = (nc + ng) / float(window)\n"
            "        ncg = sum(1 for k in range(window - 1) if sub[k] == 'C' and sub[k + 1] == 'G')\n"
            "        oe = 0.0 if (nc == 0 or ng == 0) else (ncg * window) / float(nc * ng)\n"
            "        if gc >= min_gc and oe >= min_oe:\n"
            "            found.append((start, start + window))\n"
            "    return found\n"
        ),
        "critique": "Emits raw overlapping windows without merging adjacent or overlapping qualifying CpG islands into maximal intervals.",
        "n_cases": 4,
        "test_harness": (
            "seq = 'A' * 10 + 'CG' * 12 + 'T' * 20 + 'CG' * 10 + 'A' * 10\n"
            "islands = scan_cpg_islands_ggf(seq, window=10, min_gc=0.5, min_oe=0.6)\n"
            "assert len(islands) == 2 and islands[0][0] <= 10 and islands[0][1] >= 34\n"
            "assert islands[1][0] <= 54 and islands[1][1] >= 74\n"
            "assert scan_cpg_islands_ggf('ATATATATATAT', window=10) == []\n"
            "assert scan_cpg_islands_ggf('CGCG', window=10) == []\n"
        ),
    },
    {
        "task_id": "biob3_train_methylation_entropy",
        "split": "train",
        "domain": "epigenetics",
        "category": "epi_heterogeneity",
        "title": "Xie et al. normalized epiallele DNA methylation entropy",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:21278160",
        "prompt": (
            "Implement `methylation_pattern_entropy(read_patterns: list[str]) -> float` using Python stdlib `math` and `collections`. "
            "Given non-empty binary methylation strings of identical length `b >= 1` (each character `'0'` or `'1'`, "
            "raise `ValueError` if lengths differ or invalid chars appear), compute normalized Xie et al. (2011) "
            "methylation entropy `ME = -(1 / b) * sum_i (p_i * math.log2(p_i))` over observed epiallele patterns. "
            "Return `0.0` for empty input. Notice `ME == 1.0` when all `2^b` patterns are equally frequent."
        ),
        "reference_code": (
            "from collections import Counter\n"
            "import math\n\n"
            "def methylation_pattern_entropy(read_patterns: list[str]) -> float:\n"
            "    if not read_patterns:\n"
            "        return 0.0\n"
            "    b = len(read_patterns[0])\n"
            "    if b == 0:\n"
            "        raise ValueError('empty read pattern')\n"
            "    for pat in read_patterns:\n"
            "        if len(pat) != b or any(ch not in ('0', '1') for ch in pat):\n"
            "            raise ValueError('invalid binary methylation pattern')\n"
            "    counts = Counter(read_patterns)\n"
            "    total = float(len(read_patterns))\n"
            "    ent = -sum((c / total) * math.log2(c / total) for c in counts.values())\n"
            "    return ent / float(b)\n"
        ),
        "wrong_code": (
            "from collections import Counter\n"
            "import math\n\n"
            "def methylation_pattern_entropy(read_patterns: list[str]) -> float:\n"
            "    if not read_patterns:\n"
            "        return 0.0\n"
            "    b = len(read_patterns[0])\n"
            "    if b == 0:\n"
            "        raise ValueError('empty read pattern')\n"
            "    for pat in read_patterns:\n"
            "        if len(pat) != b or any(ch not in ('0', '1') for ch in pat):\n"
            "            raise ValueError('invalid binary methylation pattern')\n"
            "    counts = Counter(read_patterns)\n"
            "    total = float(len(read_patterns))\n"
            "    probs = [c / total for c in counts.values()]\n"
            "    return -sum(p * math.log2(p) for p in probs)\n"
        ),
        "critique": "Omits dividing Shannon entropy by the number of CpGs b, leaving methylation entropy unnormalized in [0, b] instead of [0, 1].",
        "n_cases": 4,
        "test_harness": (
            "assert abs(methylation_pattern_entropy(['00', '01', '10', '11']) - 1.0) < 1e-12\n"
            "assert abs(methylation_pattern_entropy(['1111', '1111', '1111'])) < 1e-12\n"
            "assert abs(methylation_pattern_entropy(['0000', '1111']) - 0.25) < 1e-12\n"
            "assert methylation_pattern_entropy([]) == 0.0\n"
        ),
    },
    {
        "task_id": "biob3_val_horvath_clock_age",
        "split": "validation",
        "domain": "epigenetics",
        "category": "epi_clock",
        "title": "Horvath multi-tissue epigenetic clock inverse age transformation",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:24138928",
        "prompt": (
            "Implement `horvath_epigenetic_age(beta_map: dict[str, float], weights: dict[str, float], "
            "intercept: float, adult_age: float = 20.0) -> float` using Python stdlib `math`. "
            "Compute linear predictor `x = intercept + sum(w * beta_map[cpg] for cpg, w in weights.items() if cpg in beta_map)`. "
            "Apply Horvath (2013) inverse age transform `F^{-1}(x)`: if `x < 0.0`, return "
            "`(adult_age + 1.0) * math.exp(x) - 1.0`; else return `(adult_age + 1.0) * x + adult_age`."
        ),
        "reference_code": (
            "import math\n\n"
            "def horvath_epigenetic_age(beta_map: dict[str, float], weights: dict[str, float], intercept: float, adult_age: float = 20.0) -> float:\n"
            "    x = float(intercept)\n"
            "    for cpg, w in weights.items():\n"
            "        if cpg in beta_map:\n"
            "            x += float(w) * float(beta_map[cpg])\n"
            "    if x < 0.0:\n"
            "        return (adult_age + 1.0) * math.exp(x) - 1.0\n"
            "    return (adult_age + 1.0) * x + adult_age\n"
        ),
        "wrong_code": (
            "import math\n\n"
            "def horvath_epigenetic_age(beta_map: dict[str, float], weights: dict[str, float], intercept: float, adult_age: float = 20.0) -> float:\n"
            "    x = float(intercept)\n"
            "    for cpg, w in weights.items():\n"
            "        if cpg in beta_map:\n"
            "            x += float(w) * float(beta_map[cpg])\n"
            "    scale = adult_age + 1.0\n"
            "    age_years = scale * x + adult_age\n"
            "    return age_years\n"
        ),
        "critique": "Applies the adult linear branch (adult_age + 1)*x + adult_age to pediatric samples (x < 0) instead of the exponential branch.",
        "n_cases": 3,
        "test_harness": (
            "import math\n"
            "assert abs(horvath_epigenetic_age({'cg1': 0.5}, {'cg1': 2.0}, 0.0, 20.0) - 41.0) < 1e-12\n"
            "assert abs(horvath_epigenetic_age({'cg1': 0.5}, {'cg1': 0.0}, 0.0, 20.0) - 20.0) < 1e-12\n"
            "ped = horvath_epigenetic_age({'cg1': 0.5}, {'cg1': -2.0}, 0.0, 20.0)\n"
            "assert abs(ped - (21.0 * math.exp(-1.0) - 1.0)) < 1e-12\n"
        ),
    },
    {
        "task_id": "biob3_val_pdr_disordered_reads",
        "split": "validation",
        "domain": "epigenetics",
        "category": "epi_heterogeneity",
        "title": "Landau et al. Proportion of Discordant Reads (PDR) epigenetic disorder metric",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:25490447",
        "prompt": (
            "Implement `proportion_discordant_reads(read_patterns: list[str], min_cpgs: int = 4) -> float` "
            "using only Python stdlib. Each string represents per-CpG methylation calls on a bisulfite read "
            "using `'1'`/`'M'` (methylated) and `'0'`/`'U'` (unmethylated), case-insensitive; ignore any other characters. "
            "Retain only qualifying reads containing at least `min_cpgs` valid CpG calls. A qualifying read is discordant "
            "if it contains at least one methylated AND at least one unmethylated call. "
            "Return `discordant / qualifying` (or `0.0` if no qualifying reads exist)."
        ),
        "reference_code": (
            "def proportion_discordant_reads(read_patterns: list[str], min_cpgs: int = 4) -> float:\n"
            "    qualifying = 0\n"
            "    discordant = 0\n"
            "    for raw in read_patterns:\n"
            "        meth = 0\n"
            "        unmeth = 0\n"
            "        for ch in raw.upper():\n"
            "            if ch in ('1', 'M'):\n"
            "                meth += 1\n"
            "            elif ch in ('0', 'U'):\n"
            "                unmeth += 1\n"
            "        if meth + unmeth >= min_cpgs:\n"
            "            qualifying += 1\n"
            "            if meth > 0 and unmeth > 0:\n"
            "                discordant += 1\n"
            "    return 0.0 if qualifying == 0 else discordant / float(qualifying)\n"
        ),
        "wrong_code": (
            "def proportion_discordant_reads(read_patterns: list[str], min_cpgs: int = 4) -> float:\n"
            "    if not read_patterns:\n"
            "        return 0.0\n"
            "    discordant = 0\n"
            "    for raw in read_patterns:\n"
            "        meth = 0\n"
            "        unmeth = 0\n"
            "        for ch in raw.upper():\n"
            "            if ch in ('1', 'M'):\n"
            "                meth += 1\n"
            "            elif ch in ('0', 'U'):\n"
            "                unmeth += 1\n"
            "        if meth + unmeth >= min_cpgs and meth > 0 and unmeth > 0:\n"
            "            discordant += 1\n"
            "    return discordant / float(len(read_patterns))\n"
        ),
        "critique": "Divides discordant reads by total input reads instead of qualifying reads with >= min_cpgs CpGs.",
        "n_cases": 3,
        "test_harness": (
            "reads = ['1111', '0000', '1010', 'MMuM', '10', '111']\n"
            "assert abs(proportion_discordant_reads(reads, min_cpgs=4) - 0.5) < 1e-12\n"
            "assert proportion_discordant_reads(['10', '01'], min_cpgs=4) == 0.0\n"
            "assert proportion_discordant_reads([]) == 0.0\n"
        ),
    },
    {
        "task_id": "biob3_val_dmr_stouffer_z",
        "split": "validation",
        "domain": "epigenetics",
        "category": "epi_dmr_statistics",
        "title": "Signed Stouffer Z-score region combination across CpGs in a DMR",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:22986265",
        "prompt": (
            "Implement `stouffer_region_zscore(cpg_pvalues: list[float], cpg_signs: list[int]) -> float` "
            "using Python stdlib `math` and `statistics`. Raise `ValueError` if lengths differ or any p-value is not in `(0, 1]`. "
            "Return `0.0` for empty input. Using `statistics.NormalDist().inv_cdf`, convert each two-sided CpG p-value `p_i` "
            "to magnitude `z_mag = NormalDist().inv_cdf(1.0 - min(max(p_i, 1e-15), 1.0) / 2.0)` and signed z-score "
            "`z_i = (1.0 if s_i > 0 else (-1.0 if s_i < 0 else 0.0)) * z_mag`. "
            "Return Stouffer's combined region Z-statistic `sum(z_i) / math.sqrt(len(cpg_pvalues))`."
        ),
        "reference_code": (
            "import math\n"
            "from statistics import NormalDist\n\n"
            "def stouffer_region_zscore(cpg_pvalues: list[float], cpg_signs: list[int]) -> float:\n"
            "    if len(cpg_pvalues) != len(cpg_signs):\n"
            "        raise ValueError('pvalues and signs length mismatch')\n"
            "    k = len(cpg_pvalues)\n"
            "    if k == 0:\n"
            "        return 0.0\n"
            "    nd = NormalDist()\n"
            "    z_sum = 0.0\n"
            "    for p, s in zip(cpg_pvalues, cpg_signs):\n"
            "        if not (0.0 < p <= 1.0):\n"
            "            raise ValueError('p-value must be in (0, 1]')\n"
            "        p_clamped = max(p, 1e-15)\n"
            "        z_mag = nd.inv_cdf(1.0 - 0.5 * p_clamped)\n"
            "        sgn = 1.0 if s > 0 else (-1.0 if s < 0 else 0.0)\n"
            "        z_sum += sgn * z_mag\n"
            "    return z_sum / math.sqrt(float(k))\n"
        ),
        "wrong_code": (
            "import math\n"
            "from statistics import NormalDist\n\n"
            "def stouffer_region_zscore(cpg_pvalues: list[float], cpg_signs: list[int]) -> float:\n"
            "    if len(cpg_pvalues) != len(cpg_signs):\n"
            "        raise ValueError('pvalues and signs length mismatch')\n"
            "    k = len(cpg_pvalues)\n"
            "    if k == 0:\n"
            "        return 0.0\n"
            "    nd = NormalDist()\n"
            "    z_sum = 0.0\n"
            "    for p, s in zip(cpg_pvalues, cpg_signs):\n"
            "        if not (0.0 < p <= 1.0):\n"
            "            raise ValueError('p-value must be in (0, 1]')\n"
            "        p_clamped = max(p, 1e-15)\n"
            "        z_mag = nd.inv_cdf(1.0 - 0.5 * p_clamped)\n"
            "        sgn = 1.0 if s > 0 else (-1.0 if s < 0 else 0.0)\n"
            "        z_sum += sgn * z_mag\n"
            "    return z_sum / float(k)\n"
        ),
        "critique": "Divides the sum of signed Z-scores by k instead of sqrt(k), destroying unit variance under the null.",
        "n_cases": 3,
        "test_harness": (
            "from statistics import NormalDist\n"
            "z4 = stouffer_region_zscore([0.05, 0.05, 0.05, 0.05], [1, 1, 1, 1])\n"
            "z1 = NormalDist().inv_cdf(0.975)\n"
            "assert abs(z4 - 2.0 * z1) < 1e-9\n"
            "assert abs(stouffer_region_zscore([0.01, 0.01], [1, -1])) < 1e-12\n"
            "assert stouffer_region_zscore([], []) == 0.0\n"
        ),
    },
    {
        "task_id": "biob3_test_dodd_nucleosome_rhs",
        "split": "test_ext",
        "domain": "epigenetics",
        "category": "epi_chromatin_dynamics",
        "title": "Dodd et al. cooperative three-state nucleosome feedback ODE right-hand side",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:17512413",
        "prompt": (
            "Implement `dodd_chromatin_feedback_rhs(u: float, m: float, k_write: float, k_erase: float, "
            "k_noise: float) -> tuple[float, float]` using only Python stdlib. "
            "On the three-state chromatin simplex `(u, a, m)` with unmodified/intermediate fraction `a = 1.0 - u - m` "
            "(raise `ValueError` if `u < 0`, `m < 0`, `u + m > 1`, or any rate < 0), compute the cooperative "
            "nucleosome modification velocities: "
            "`du_dt = (k_noise + k_erase * u) * a - (k_noise + k_write * m) * u`, "
            "`dm_dt = (k_noise + k_write * m) * a - (k_noise + k_erase * u) * m`. Return `(du_dt, dm_dt)`."
        ),
        "reference_code": (
            "def dodd_chromatin_feedback_rhs(u: float, m: float, k_write: float, k_erase: float, k_noise: float) -> tuple[float, float]:\n"
            "    if u < 0.0 or m < 0.0 or u + m > 1.0 + 1e-12 or min(k_write, k_erase, k_noise) < 0.0:\n"
            "        raise ValueError('state outside simplex or negative rate')\n"
            "    a = max(0.0, 1.0 - u - m)\n"
            "    du_dt = (k_noise + k_erase * u) * a - (k_noise + k_write * m) * u\n"
            "    dm_dt = (k_noise + k_write * m) * a - (k_noise + k_erase * u) * m\n"
            "    return (du_dt, dm_dt)\n"
        ),
        "wrong_code": (
            "def dodd_chromatin_feedback_rhs(u: float, m: float, k_write: float, k_erase: float, k_noise: float) -> tuple[float, float]:\n"
            "    if u < 0.0 or m < 0.0 or u + m > 1.0 + 1e-12 or min(k_write, k_erase, k_noise) < 0.0:\n"
            "        raise ValueError('state outside simplex or negative rate')\n"
            "    a_u = max(0.0, 1.0 - u)\n"
            "    a_m = max(0.0, 1.0 - m)\n"
            "    du_dt = (k_noise + k_erase * u) * a_u - (k_noise + k_write * m) * u\n"
            "    dm_dt = (k_noise + k_write * m) * a_m - (k_noise + k_erase * u) * m\n"
            "    return (du_dt, dm_dt)\n"
        ),
        "critique": "Replaces conserved intermediate pool a = 1 - u - m with (1 - u) and (1 - m), breaking simplex invariance on u + m = 1.",
        "n_cases": 3,
        "test_harness": (
            "du, dm = dodd_chromatin_feedback_rhs(0.5, 0.5, 2.0, 2.0, 0.1)\n"
            "assert du + dm <= 0.0 and abs(du - (-0.55)) < 1e-12 and abs(dm - (-0.55)) < 1e-12\n"
            "du0, dm0 = dodd_chromatin_feedback_rhs(0.0, 0.3, 1.5, 1.0, 0.2)\n"
            "assert abs(du0 - 0.14) < 1e-12\n"
            "du_eq, dm_eq = dodd_chromatin_feedback_rhs(0.25, 0.25, 2.0, 2.0, 0.5)\n"
            "assert abs(du_eq - dm_eq) < 1e-12\n"
        ),
    },
    {
        "task_id": "biob3_test_methylation_deconv_atlas",
        "split": "test_ext",
        "domain": "epigenetics",
        "category": "epi_cfdna_deconv",
        "title": "Loyfer UXM cell-free DNA fragment U-proportion and EM tissue deconvolution",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:36599988",
        "prompt": (
            "Implement `methylation_atlas_fractions(locus_frag_meth_fracs: list[list[float]], "
            "atlas_u_rates: list[list[float]], max_iter: int = 300) -> list[float]` using only Python stdlib. "
            "Following Loyfer et al. (2023) UXM cfDNA deconvolution, for each marker locus `l`, classify each sequencing "
            "fragment's methylation fraction `r` as Unmethylated (`U`) if `r <= 0.25`, Mixed (`X`) if `0.25 < r < 0.75`, "
            "or Methylated (`M`) if `r >= 0.75`, and compute observed U-fragment fraction `u_obs[l] = n_U / len(frags)` "
            "(0.0 if empty). Given `C` cell-type atlas rows `atlas_u_rates[c][l] >= 0`, initialize `f_c = 1/C` and run "
            "`max_iter` multiplicative EM updates: `pred[l] = sum_k f_k * A[k][l] + 1e-12`, "
            "`f_c <- f_c * sum_l (u_obs[l] * A[c][l] / pred[l]) / (sum_l A[c][l] + 1e-12)`, then renormalize `f` to sum to 1.0."
        ),
        "reference_code": (
            "def methylation_atlas_fractions(locus_frag_meth_fracs: list[list[float]], atlas_u_rates: list[list[float]], max_iter: int = 300) -> list[float]:\n"
            "    c = len(atlas_u_rates)\n"
            "    loci = len(locus_frag_meth_fracs)\n"
            "    if c == 0 or loci == 0:\n"
            "        return [1.0 / c] * c if c > 0 else []\n"
            "    u_obs = []\n"
            "    for frags in locus_frag_meth_fracs:\n"
            "        if not frags:\n"
            "            u_obs.append(0.0)\n"
            "        else:\n"
            "            u_obs.append(sum(1 for r in frags if r <= 0.25) / float(len(frags)))\n"
            "    f = [1.0 / c] * c\n"
            "    col_sums = [sum(atlas_u_rates[j][i] for i in range(loci)) + 1e-12 for j in range(c)]\n"
            "    for _ in range(max_iter):\n"
            "        pred = [sum(f[j] * atlas_u_rates[j][i] for j in range(c)) + 1e-12 for i in range(loci)]\n"
            "        new_f = []\n"
            "        for j in range(c):\n"
            "            mult = sum(u_obs[i] * atlas_u_rates[j][i] / pred[i] for i in range(loci)) / col_sums[j]\n"
            "            new_f.append(f[j] * mult)\n"
            "        tot = sum(new_f)\n"
            "        if tot <= 0.0:\n"
            "            return [1.0 / c] * c\n"
            "        f = [x / tot for x in new_f]\n"
            "    return f\n"
        ),
        "wrong_code": (
            "def methylation_atlas_fractions(locus_frag_meth_fracs: list[list[float]], atlas_u_rates: list[list[float]], max_iter: int = 300) -> list[float]:\n"
            "    c = len(atlas_u_rates)\n"
            "    loci = len(locus_frag_meth_fracs)\n"
            "    if c == 0 or loci == 0:\n"
            "        return [1.0 / c] * c if c > 0 else []\n"
            "    u_obs = []\n"
            "    for frags in locus_frag_meth_fracs:\n"
            "        if not frags:\n"
            "            u_obs.append(0.0)\n"
            "        else:\n"
            "            u_obs.append(sum(1 for r in frags if r < 0.75) / float(len(frags)))\n"
            "    f = [1.0 / c] * c\n"
            "    col_sums = [sum(atlas_u_rates[j][i] for i in range(loci)) + 1e-12 for j in range(c)]\n"
            "    for _ in range(max_iter):\n"
            "        pred = [sum(f[j] * atlas_u_rates[j][i] for j in range(c)) + 1e-12 for i in range(loci)]\n"
            "        new_f = []\n"
            "        for j in range(c):\n"
            "            mult = sum(u_obs[i] * atlas_u_rates[j][i] / pred[i] for i in range(loci)) / col_sums[j]\n"
            "            new_f.append(f[j] * mult)\n"
            "        tot = sum(new_f)\n"
            "        if tot <= 0.0:\n"
            "            return [1.0 / c] * c\n"
            "        f = [x / tot for x in new_f]\n"
            "    return f\n"
        ),
        "critique": "Counts mixed (X, 0.25 < r < 0.75) cfDNA fragments as unmethylated U-reads (r < 0.75 instead of r <= 0.25), biasing tissue fractions.",
        "n_cases": 2,
        "test_harness": (
            "atlas = [[0.9, 0.05, 0.05], [0.05, 0.9, 0.05], [0.05, 0.05, 0.9]]\n"
            "frags = [[0.1]*7 + [0.5]*2 + [0.9], [0.1]*2 + [0.5]*3 + [0.9]*5, [0.1]*1 + [0.5]*4 + [0.9]*5]\n"
            "f = methylation_atlas_fractions(frags, atlas)\n"
            "assert abs(sum(f) - 1.0) < 1e-9 and all(x >= 0.0 for x in f)\n"
            "assert f[0] > 0.65 and f[1] > f[2]\n"
        ),
    },
    {
        "task_id": "biob3_test_spatial_moran_i",
        "split": "test_ext",
        "domain": "epigenetics",
        "category": "epi_spatial_omics",
        "title": "Global Moran's I spatial autocorrelation for spatial omics tissue spots",
        "source_loop": "biolm_b3_litreview_20261220",
        "source_ref": "PMID:43173294",
        "prompt": (
            "Implement `spatial_moran_i_stat(values: list[float], adj_weights: list[list[float]]) -> float` "
            "using only Python stdlib. Given `N` tissue spot values and an `N x N` non-negative spatial weight matrix "
            "`adj_weights` (raise `ValueError` if dimensions mismatch), let `x_bar = sum(values) / N`, "
            "`z_i = values[i] - x_bar`, `S0 = sum_{i,j} adj_weights[i][j]`, and `denom = sum_i z_i^2`. "
            "If `N < 2`, `S0 <= 0`, or `denom <= 0`, return `0.0`. "
            "Otherwise return `(N / S0) * (sum_{i,j} adj_weights[i][j] * z_i * z_j) / denom`."
        ),
        "reference_code": (
            "def spatial_moran_i_stat(values: list[float], adj_weights: list[list[float]]) -> float:\n"
            "    n = len(values)\n"
            "    if len(adj_weights) != n or any(len(row) != n for row in adj_weights):\n"
            "        raise ValueError('weight matrix shape mismatch')\n"
            "    if n < 2:\n"
            "        return 0.0\n"
            "    mean_x = sum(values) / float(n)\n"
            "    z = [x - mean_x for x in values]\n"
            "    denom = sum(v * v for v in z)\n"
            "    s0 = sum(float(w) for row in adj_weights for w in row)\n"
            "    if s0 <= 0.0 or denom <= 0.0:\n"
            "        return 0.0\n"
            "    num = 0.0\n"
            "    for i in range(n):\n"
            "        zi = z[i]\n"
            "        row = adj_weights[i]\n"
            "        for j in range(n):\n"
            "            if row[j] != 0.0:\n"
            "                num += float(row[j]) * zi * z[j]\n"
            "    return (float(n) / s0) * (num / denom)\n"
        ),
        "wrong_code": (
            "def spatial_moran_i_stat(values: list[float], adj_weights: list[list[float]]) -> float:\n"
            "    n = len(values)\n"
            "    if len(adj_weights) != n or any(len(row) != n for row in adj_weights):\n"
            "        raise ValueError('weight matrix shape mismatch')\n"
            "    if n < 2:\n"
            "        return 0.0\n"
            "    mean_x = sum(values) / float(n)\n"
            "    z = [x - mean_x for x in values]\n"
            "    denom = sum(v * v for v in z)\n"
            "    s0 = sum(float(w) for row in adj_weights for w in row)\n"
            "    if s0 <= 0.0 or denom <= 0.0:\n"
            "        return 0.0\n"
            "    num = 0.0\n"
            "    for i in range(n):\n"
            "        zi = z[i]\n"
            "        row = adj_weights[i]\n"
            "        for j in range(n):\n"
            "            if row[j] != 0.0:\n"
            "                num += float(row[j]) * zi * z[j]\n"
            "    raw_moran = num / denom\n"
            "    return raw_moran\n"
        ),
        "critique": "Omits the (N / S0) spatial weight normalization factor, making Moran's I scale with total graph weight instead of lying near [-1, 1].",
        "n_cases": 4,
        "test_harness": (
            "W = [[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]]\n"
            "assert abs(spatial_moran_i_stat([10.0, 10.0, 0.0, 0.0], W) - 1.0) < 1e-12\n"
            "assert abs(spatial_moran_i_stat([10.0, 0.0, 10.0, 0.0], W) - (-1.0)) < 1e-12\n"
            "W2 = [[0, 5, 0, 0], [5, 0, 0, 0], [0, 0, 0, 5], [0, 0, 5, 0]]\n"
            "assert abs(spatial_moran_i_stat([10.0, 10.0, 0.0, 0.0], W2) - 1.0) < 1e-12\n"
            "assert spatial_moran_i_stat([3.0, 3.0, 3.0, 3.0], W) == 0.0\n"
        ),
    },
]
