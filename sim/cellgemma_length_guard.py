#!/usr/bin/env python3
"""Length guard for CellGemma decodes: a decode with fewer than KEEP_MIN distinct in-vocabulary genes is not blended.

Written 2026-12-13 by a language model (Claude). Not human-checked. Research infrastructure; no clinical use.
Why: in the primary CD4+ run 190 of 450 decodes (42 %) ended after a handful of genes (end of sequence), against 0.7-4 %
in the other runs (results/decode_length_diagnostic_20261213_facts.md). A decode with 21 tokens is not a prediction.
Rule (for any future run and for the replays in sim/cellgemma_guard_replay.py):
  * a decode is VALID if v3.truncate finds at least KEEP_MIN = 250 distinct in-vocabulary genes (the number the analysis keeps);
  * a knockdown whose decodes are all invalid is not predicted: its model signature is the reference (gain 0 by
    construction), and it stays in n (the guard abstains, it does not drop knockdowns);
  * in a live run an invalid decode is decoded again, at most MAX_REDECODES times, with a seed derived from the row seed and the attempt
    number (redecode_seed); every attempt is kept in the row files, none is overwritten.
Pure functions, no GPU. Self-test: python3 -I -B sim/cellgemma_length_guard.py selftest
"""
import hashlib
import sys

KEEP_MIN = 250
MAX_REDECODES = 2


def n_genes(text, vocab):
    """Distinct in-vocabulary signed genes in the order written, up to KEEP_MIN (same rule as v3.truncate)."""
    seen = set()
    for t in text.split():
        g = t[1:].upper()
        if t[:1] in ("+", "-") and g in vocab and g not in seen:
            seen.add(g)
            if len(seen) == KEEP_MIN:
                break
    return len(seen)


def is_valid(text, vocab):
    return n_genes(text, vocab) >= KEEP_MIN


def valid_mask(texts, vocab):
    return [is_valid(t, vocab) for t in texts]


def redecode_seed(row_seed, attempt):
    """Deterministic 32-bit seed for attempt 1..MAX_REDECODES of a row (attempt 0 is the original seed)."""
    if not 0 <= attempt <= MAX_REDECODES:
        raise ValueError("attempt out of range")
    if attempt == 0:
        return int(row_seed)
    h = hashlib.sha256(f"{int(row_seed)}:redecode:{attempt}".encode()).digest()
    return int.from_bytes(h[:4], "big")


def selftest():
    vocab = {f"G{i}" for i in range(400)}
    long_t = " ".join(("+" if i % 2 else "-") + f"G{i}" for i in range(300))
    dup_t = " ".join("+G1" for _ in range(500))
    short_t = "+G1 +G2"
    off_t = " ".join(("+" if i % 2 else "-") + f"X{i}" for i in range(500))
    c = [("a long decode is valid", is_valid(long_t, vocab)),
         ("a short decode is not", not is_valid(short_t, vocab)),
         ("repeats of one gene do not count", n_genes(dup_t, vocab) == 1),
         ("genes outside the vocabulary do not count", n_genes(off_t, vocab) == 0),
         ("count stops at KEEP_MIN", n_genes(long_t, vocab) == KEEP_MIN),
         ("mask follows the texts", valid_mask([long_t, short_t], vocab) == [True, False]),
         ("attempt 0 keeps the original seed", redecode_seed(123, 0) == 123),
         ("redecode seeds are deterministic", redecode_seed(123, 1) == redecode_seed(123, 1)),
         ("redecode seeds differ by attempt and from the original",
          len({123, redecode_seed(123, 1), redecode_seed(123, 2)}) == 3)]
    try:
        redecode_seed(1, MAX_REDECODES + 1)
        c.append(("attempt beyond the cap is refused", False))
    except ValueError:
        c.append(("attempt beyond the cap is refused", True))
    for name, ok in c:
        print("PASS" if ok else "FAIL", name)
    print(f"\nLENGTH GUARD SELF-TEST: {sum(ok for _, ok in c)}/{len(c)} pass")
    return 0 if all(ok for _, ok in c) else 1


if __name__ == "__main__":
    sys.exit(selftest() if sys.argv[1:] == ["selftest"] else print(__doc__) or 2)
