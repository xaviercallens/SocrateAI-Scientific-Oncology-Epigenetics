Written 2026-11-30 by Antigravity (Gemini), independent hardening proposal for merged Audit B4 (`PR #21`); not human-checked.
Stream B4-Fix (`blind: no`, base `origin/main` `3674c03a9249a6bea529c9b8c23b0589cac4e137`) — Verified, drop-in code hardening patch proposals for `sim/check_ledger.py` and `sim/cell_level_model.py`. Zero repository `sim/` or ledger files are modified in this branch.

# Verified Hardening Patch Proposals for Audit B4 Critical Defects (`sim/check_ledger.py` & `sim/cell_level_model.py`)

## 1. Executive Summary

Merged Audit B4 (`PR #21`, `results/ext_b4_audit_core_and_unitval.md`) uncovered two highest-severity defects in core infrastructure scripts:

1. **`sim/check_ledger.py`** (`123` lines, SHA-256 `11a98c6e`): regex comment-stripping order (`/-.*?-/` before `--.*`) allows `-- /-` to start a spurious block comment hiding a live Lean 4 `sorry` (`L8`); `R3` accepts absolute paths such as `/etc/hosts` (`L10`); `R4` accepts blank/whitespace Tier C commands (`L5`); `VERDICTS.psv` is never cross-checked against `CLAIMS.psv` or `lean/VerdictArithmetic.lean` (`L3`); and commit SHAs, calendar dates, blank fields, verdict flips, and silent row deletions go unchecked (`3/14` tampering probes caught; `2/6` checker-code mutations caught by `--selftest`).
2. **`sim/cell_level_model.py`** (`388` lines, SHA-256 `57739b7a`): naive quadratic root `q = (-g + sqrt(g^2 + 4*rho)) / 2` suffers catastrophic cancellation as $\rho \to 0$ (and symmetrically in $p$ for $g < 0$), producing `7.50e-05` root error (`6.997e-05`–`7.570e-06` true `Hcum` error vs 100-digit `mpmath`, originally reported as `1.66e-04` vs fixed-`atol=1e-14` `DOP853`) inside `fit()`'s search box, `16.4%` error at $\rho = 10^{-16}, g = 0.5$, and `NaN` for $\rho \le 10^{-18}$ (`g = 0.5`) or $\rho = 0$. Furthermore, even with exact `roots()`, `piece()` itself suffers `ZeroDivisionError`/`NaN` at $\rho = 0$ and catastrophic cancellation in `-p*L + log((1-w)/(1-we))` (up to `2.80e+10` relative error at $g = 0, \rho = 10^{-30}$).

Both patches below were developed and verified strictly on isolated scratch copies outside the repository tree. Every unified diff was tested with `git apply --check` and byte-for-byte `git apply` against clean copies of `origin/main` `3674c03a9249a6bea529c9b8c23b0589cac4e137` (`rc = 0`, zero fuzz).

| Target script (`3674c03a`) | Metric | Before (current `main`) | After (verified scratch patch) | Backward compatibility on `main` |
|---|---|---:|---:|---|
| `sim/check_ledger.py` | B4 ledger-tampering probes caught (`L1`–`L14`) | `3 / 14` | **`14 / 14`** | Real `program/CLAIMS.psv` (`132` rows) + `program/VERDICTS.psv` (`79` rows) + `10` Tier A Lean files + `21` git SHAs: **`0` faults (`VERDICT: ACCEPTED`)** |
| `sim/check_ledger.py` | B4 checker-code mutations caught by `--selftest` (`CM1`–`CM6`) | `2 / 6` | **`6 / 6`** | `--selftest`: **`SELFTEST OK`** (`31` controls: `1` positive + `30` negative) |
| `sim/check_ledger.py` | Adversarial Lean 4 lexer suite (nested comments, `-- /-`, strings, guillemets, chars, unclosed `/-`, `axiom`/`unsafe`/`native_decide`) | Bypassed by `-- /-` & `"/-"` | **`12 / 12` PASS** | Zero false positives across all `10` Tier A `lean/*.lean` files |
| `sim/cell_level_model.py` | 40-point $(g, \rho)$ grid (`g in [-0.5..0.5]`, `rho in [0..1]`) vs 100-digit `mpmath` & tight `DOP853` | `7 / 40` `NaN`; max finite err `4.26e+10` | **`0 / 40` `NaN`; max err `8.695e-16` (`mpmath`), `1.988e-14` (`DOP853`)** | E17 C2 MLE (`g=0.087, rho=4.43e-6`): `orig_vs_patch = 2.75e-15` (never) / `9.36e-15` (smoker); `cell_level_unit_check.py --selftest` (`n=1,000`): **`SELFTEST PASS`** (`508` events, `g=0.118`, `e2=0.335`) |
| `sim/cell_level_model.py` | `fit()` box corner (`g=0.59, ln(rho)=-29.5`) & tiny-$\rho$ (`1e-16`, `1e-18`, `0`) | `q_err = 7.50e-05` (`T=50` `Hcum`: `7.00e-05`; `T=70`: `7.57e-06`), `16.4%`, `NaN`, `NaN` | **`q_err = 1.38e-16`, `Hcum <= 1.63e-15`, `2.20e-15`, `1.25e-15`, exact `0.0`** | Function signatures `roots(g, rho)` and `piece(z, L, p, q)` unchanged (all `25+` `sim/` callers remain drop-in compatible) |
| `sim/cell_level_model.py` | B4 planted faults caught directly by `selftest (a)` (`F1a, F2a, F2b, F2c, F3`) | `3 / 5` (`F1a` & `F3` missed) | **`5 / 5`** (`F1a` & `F3` caught immediately) | Independent `DOP853` RHS $z^2 + gz - \rho$ with literal lag `5.0` |

---

## 2. Patch 1: `sim/check_ledger.py`

### 2.1 Root Causes Closed

1. **Stateful Lean 4 lexer (`strip_lean_comments`, closing `L8`, `L9`, `CM4`, `CM6`):** Replaces the two-regex stripper with a single-pass character-state lexer supporting Lean 4 line comments (`-- ...`), arbitrarily nested block comments (`/- ... /- ... -/ ... -/`), string literals (`"..."` with `\` escapes), character literals (`'c'`, `'\n'`, `'"'`, without confusing identifier primes like `h'`), and guillemet-quoted identifiers (`«...»`). Raises `ValueError` on unclosed block comments (`depth != 0`). Scans stripped code for `\b(sorry|admit|axiom|unsafe|implemented_by|native_decide)\b` (`#print axioms` uses plural `axioms` and passes cleanly).
2. **Repository-confined path validation (`_resolve_repo_path`, closing `L10`):** Rejects blank/whitespace-padded paths, absolute paths (`Path(rel).is_absolute()`), and `..`/symlink escapes via `cand.is_relative_to(root.resolve())` on every non-`"na"` evidence or verdict log path.
3. **Strict non-empty field & R4 Tier C command validation (closing `L5`, `L6`):** Requires every one of the 8 `CLAIMS.psv` fields to be non-empty after `.strip()`, and requires Tier C `command` to be non-empty and not `"na"` (case-insensitive).
4. **Calendar-validated `human` field & whitespace-normalized R7 (closing `L11`, `L12`):** Replaces `HUMAN_RE` with a non-blank name capture plus `datetime.date(y, m, d)` validation (`2000 <= y <= 2100`), and replaces substring `"formally verified"` with `re.compile(r"\bformally\s+verified\b", re.I)`.
5. **Contiguous per-tier ID check (`R8`, closing `L13`):** Enforces `^([ACLX])-(\d+)$` (`R1`, closing `L14`/`CM3`) and verifies numeric IDs per tier form a contiguous `1..N` set with no internal gaps (`A: 1..10`, `C: 1..99`, `L: 1..5`, `X: 1..18` on `3674c03a`).
6. **`VERDICTS.psv` integrity, claim cross-reference, and Lean bijection (`R9`, closing `L3`):** Validates all 7 fields, unique identifier names, `<`/`<=` operators, decimal syntax, exact `Fraction` inequalities, exact printed-number presence in repo-local logs, Tier C `evidence` + study-prefix cross-reference (`E24b` -> `E24-b`, rejecting `E99_ORPHAN` even on a real log with real numbers), and exact theorem-set bijection with `lean/VerdictArithmetic.lean` (`79/79` on `3674c03a`).
7. **Commit-SHA citation check (`R10`, closing `L2`) & explicit Verdict consistency (`R11`, closing `L4`):** Validates every `(commit <sha>)`, `frozen in <sha>`, and `self-test PASS in <sha>` citation against `^[0-9a-f]{7,40}$` (and verifies `git cat-file -t <sha> == commit` when `(root / ".git").exists()`, catching nonexistent 7-hex SHAs like `deadbee`). For Tier C claims asserting an explicit `Verdict ... <STATUS>`, negation-aware matching (`(?<!\bNOT\s)`) verifies the cited log agrees (catching `NOT REPLICATED` -> `REPLICATED` on `C-098`).
8. **Expanded `--selftest` (closing `CM1`, `CM2`, `CM3`, `CM6` + all `L1`–`L14`):** `31` self-test controls (`1` positive + `30` negative) covering every rule and mutation.

### 2.2 Exact Unified Diff (`sim/check_ledger.py`)

Verified with `git apply --check` (`rc = 0`, zero fuzz) against `sim/check_ledger.py` at `origin/main` `3674c03a` (SHA-256 `11a98c6ec6635eb5cc0be18a8d2b721f1223daadd08c164bcbd7319cc4accd77`):

```diff
--- a/sim/check_ledger.py
+++ b/sim/check_ledger.py
@@ -1,5 +1,5 @@
 #!/usr/bin/env python3
-"""Gate for the claim ledger (program/CLAIMS.psv).
+"""Gate for the claim ledger (program/CLAIMS.psv) and verdict table (program/VERDICTS.psv).
 
 Usage:
     python3 sim/check_ledger.py              # check the ledger, exit 1 on any fault
@@ -7,101 +7,499 @@
                                              # each broken ledger is rejected
 
 Rules enforced:
-  R1  tier is one of A, C, L, X and the id starts with the tier letter
-  R2  ids are unique
-  R3  A and C rows name an evidence file that exists
-  R4  C rows carry a command that regenerates the evidence
-  R5  A rows have axioms = yes (strict Lean gate passed) and no `sorry`
-      keyword outside comments in the evidence file
-  R6  human is "none" or "<name> <YYYY-MM-DD>"
-  R7  no claim text says "formally verified" below tier A
+  R1   tier is one of A, C, L, X and id matches <tier>-<digits>
+  R2   ids are unique and non-empty fields are present on every row
+  R3   evidence paths are safe repository-relative paths (no absolute path, no '..'
+       escape); A and C rows name an existing file
+  R4   C rows carry a non-empty regenerating command (not 'na')
+  R5   A rows have axioms = yes and no live sorry/admit/axiom/unsafe/implemented_by/
+       native_decide outside Lean 4 comments/strings (stateful lexer) and no unclosed
+       block comment
+  R6   human is "none" or "<non-blank name> <valid YYYY-MM-DD>"
+  R7   no claim text says "formally verified" (whitespace-normalized) below tier A
+  R8   numeric ids per tier form a contiguous 1..N sequence (catches silent row deletion)
+  R9   when program/VERDICTS.psv is present, every row has 7 valid fields, unique name,
+       valid decimal comparison printed in a repo-local log, matches a Tier C claim row
+       (log and study prefix), and matches lean/VerdictArithmetic.lean theorems if present
+  R10  explicit commit-SHA citations ('(commit <sha>)', 'frozen in <sha>', 'self-test PASS
+       in <sha>') match 7-40 lowercase hex chars (and resolve in git when inside a git repo)
+  R11  Tier C claims stating an explicit 'Verdict ... <STATUS>' are negation-checked
+       against the cited evidence log
 """
 from __future__ import annotations
 
+import datetime
+from fractions import Fraction
 import re
+import subprocess
 import sys
 import tempfile
 from pathlib import Path
 
 ROOT = Path(__file__).resolve().parent.parent
 LEDGER = ROOT / "program" / "CLAIMS.psv"
+VERDICTS = ROOT / "program" / "VERDICTS.psv"
 FIELDS = ["id", "tier", "claim", "evidence", "command", "axioms", "human", "note"]
-HUMAN_RE = re.compile(r"^(none|.+ \d{4}-\d{2}-\d{2})$")
+VERDICT_FIELDS = ["name", "log", "left", "op", "right", "verdict", "what"]
+
+ID_RE = re.compile(r"^([ACLX])-(\d+)$")
+HUMAN_RE = re.compile(r"^(?:none|(\S(?:.*\S)?) (\d{4})-(\d{2})-(\d{2}))$")
+FORMALLY_VERIFIED_RE = re.compile(r"\bformally\s+verified\b", re.I)
+FORBIDDEN_LEAN_RE = re.compile(
+    r"\b(sorry|admit|axiom|unsafe|implemented_by|native_decide)\b"
+)
+SHA_RE = re.compile(r"^[0-9a-f]{7,40}$")
+COMMIT_REF_RE = re.compile(
+    r"(?:\(\s*commit\b|\bfrozen\s+in\b|\bself-test\s+PASS\s+in\b)(?:\s+([^\s,;.)\]]+))?",
+    re.I,
+)
+VERDICT_NAME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_]*$")
+VERDICT_NUM_RE = re.compile(r"^-?\d+(\.\d+)?$")
+VERDICT_BARE = {"0", "2"}
+VERDICT_OPS = {"<", "<="}
+
+KNOWN_VERDICTS = (
+    "SUPPORTED AND SEPARATED",
+    "NOT REPLICATED",
+    "NOT ASSESSABLE",
+    "NOT CONSISTENT",
+    "NOT SEPARATED",
+    "UNINFORMATIVE",
+    "CONTRADICTED",
+    "INCONCLUSIVE",
+    "REPLICATED",
+    "BORDERLINE",
+    "SUPPORTED",
+    "CONFIRMED",
+    "REFUTED",
+    "CONSISTENT",
+    "FAIL",
+    "PASS",
+)
+VERDICT_CLAIM_RE = re.compile(
+    r"\bVerdict\b(?:\s+(?:by\s+the\s+frozen\s+rule(?:\s+at\s+the\s+primary\s+setting)?|of\s+the\s+registration))?\s*:?\s+("
+    + "|".join(re.escape(v) for v in KNOWN_VERDICTS)
+    + r")\b"
+)
 
 
 def strip_lean_comments(text: str) -> str:
-    text = re.sub(r"/-.*?-/", "", text, flags=re.S)
-    return re.sub(r"--.*", "", text)
-
-
-def check(ledger: Path, root: Path) -> list[str]:
+    """Stateful Lean 4 lexer stripping line comments (--), nested block comments (/- ... -/),
+    string literals ("..."), char literals ('c'), and guillemet identifiers («...»).
+
+    Raises ValueError if a block comment is left unclosed at EOF.
+    """
+    out: list[str] = []
+    i, n = 0, len(text)
+    depth = 0
+    while i < n:
+        ch = text[i]
+        nxt = text[i + 1] if i + 1 < n else ""
+        if depth > 0:
+            if ch == "/" and nxt == "-":
+                depth += 1
+                i += 2
+            elif ch == "-" and nxt == "/":
+                depth -= 1
+                i += 2
+                if depth == 0:
+                    out.append(" ")
+            else:
+                if ch == "\n":
+                    out.append("\n")
+                i += 1
+        else:
+            if ch == "-" and nxt == "-":
+                i += 2
+                while i < n and text[i] != "\n":
+                    i += 1
+                out.append(" ")
+            elif ch == "/" and nxt == "-":
+                depth = 1
+                i += 2
+            elif ch == '"':
+                i += 1
+                while i < n:
+                    if text[i] == "\\" and i + 1 < n:
+                        i += 2
+                    elif text[i] == '"':
+                        i += 1
+                        break
+                    else:
+                        if text[i] == "\n":
+                            out.append("\n")
+                        i += 1
+                out.append('""')
+            elif ch == "«":
+                i += 1
+                while i < n and text[i] != "»":
+                    if text[i] == "\n":
+                        out.append("\n")
+                    i += 1
+                if i < n:
+                    i += 1
+                out.append(" ")
+            elif ch == "'" and i + 2 < n:
+                prev = text[i - 1] if i > 0 else " "
+                if not (prev.isalnum() or prev in "_'"):
+                    if text[i + 1] == "\\" and i + 3 < n and text[i + 3] == "'":
+                        out.append("''")
+                        i += 4
+                        continue
+                    if text[i + 1] != "'" and text[i + 1] != "\n" and text[i + 2] == "'":
+                        out.append("''")
+                        i += 3
+                        continue
+                out.append(ch)
+                i += 1
+            else:
+                out.append(ch)
+                i += 1
+    if depth != 0:
+        raise ValueError(f"unclosed Lean block comment (depth={depth})")
+    return "".join(out)
+
+
+def _valid_human(val: str) -> bool:
+    m = HUMAN_RE.match(val)
+    if not m:
+        return False
+    if val == "none":
+        return True
+    _, y_s, m_s, d_s = m.groups()
+    y, mo, d = int(y_s), int(m_s), int(d_s)
+    if not (2000 <= y <= 2100):
+        return False
+    try:
+        datetime.date(y, mo, d)
+    except ValueError:
+        return False
+    return True
+
+
+def _resolve_repo_path(root: Path, rel: str) -> tuple[Path | None, str | None]:
+    if not rel or not rel.strip() or rel != rel.strip():
+        return None, "malformed evidence path"
+    raw = Path(rel)
+    if raw.is_absolute():
+        return None, f"absolute path forbidden ({rel})"
+    root_res = root.resolve()
+    cand = (root_res / raw).resolve()
+    if not cand.is_relative_to(root_res):
+        return None, f"path escapes repository root ({rel})"
+    return cand, None
+
+
+def _git_commit_exists(root: Path, sha: str, cache: dict[str, bool]) -> bool:
+    if sha in cache:
+        return cache[sha]
+    res = subprocess.run(
+        ["git", "-C", str(root), "cat-file", "-t", sha],
+        capture_output=True,
+        text=True,
+    )
+    ok = res.returncode == 0 and res.stdout.strip() == "commit"
+    cache[sha] = ok
+    return ok
+
+
+def _verdict_in_log(verdict: str, log_text: str) -> bool:
+    pat = (
+        r"\b" + re.escape(verdict) + r"\b"
+        if verdict.startswith("NOT ")
+        else r"(?<!\bNOT\s)\b" + re.escape(verdict) + r"\b"
+    )
+    vlines = [ln for ln in log_text.splitlines() if "verdict" in ln.lower()]
+    if vlines:
+        return any(re.search(pat, ln) for ln in vlines)
+    return re.search(pat, log_text) is not None
+
+
+def _number_printed(number: str, log_text: str) -> bool:
+    return re.search(r"(?<![\d.])" + re.escape(number.lstrip("+")) + r"(?![\d])", log_text) is not None
+
+
+def check_verdicts(verdicts: Path, root: Path, claim_rows: list[dict[str, str]]) -> list[str]:
+    """Validate program/VERDICTS.psv integrity and cross-references to CLAIMS.psv."""
+    faults: list[str] = []
+    lines = [
+        ln for ln in verdicts.read_text(encoding="utf-8").splitlines()
+        if ln.strip() and not ln.startswith("#")
+    ]
+    if not lines:
+        return [f"{verdicts.name}: R9 empty verdicts table"]
+
+    claims_by_ev: dict[str, list[dict[str, str]]] = {}
+    verdict_lean_path: Path | None = None
+    for cr in claim_rows:
+        if cr["tier"] == "C" and cr["evidence"] != "na":
+            claims_by_ev.setdefault(cr["evidence"], []).append(cr)
+        if cr["tier"] == "A" and cr["evidence"].endswith("VerdictArithmetic.lean"):
+            p, err = _resolve_repo_path(root, cr["evidence"])
+            if err is None and p is not None and p.is_file():
+                verdict_lean_path = p
+
+    seen_names: set[str] = set()
+    log_cache: dict[str, str] = {}
+    for ln in lines:
+        parts = ln.split("|")
+        if len(parts) != len(VERDICT_FIELDS):
+            faults.append(f"VERDICTS: R9 wrong field count ({len(parts)}): {ln[:60]}")
+            continue
+        vr = dict(zip(VERDICT_FIELDS, parts))
+        name = vr["name"]
+        if any(not v.strip() for v in vr.values()):
+            faults.append(f"{name or '<blank>'}: R9 blank field in VERDICTS.psv")
+            continue
+        if not VERDICT_NAME_RE.match(name):
+            faults.append(f"{name}: R9 invalid verdict identifier")
+        if name in seen_names:
+            faults.append(f"{name}: R9 duplicate verdict name")
+        seen_names.add(name)
+        if vr["op"] not in VERDICT_OPS:
+            faults.append(f"{name}: R9 invalid operator {vr['op']!r}")
+        p, perr = _resolve_repo_path(root, vr["log"])
+        if perr is not None or p is None or not p.is_file():
+            faults.append(f"{name}: R9 log missing or outside repo ({perr or vr['log']})")
+            log_text = None
+        else:
+            if vr["log"] not in log_cache:
+                log_cache[vr["log"]] = p.read_text(encoding="utf-8", errors="replace")
+            log_text = log_cache[vr["log"]]
+
+        nums_ok = True
+        for side in ("left", "right"):
+            if not VERDICT_NUM_RE.match(vr[side]):
+                faults.append(f"{name}: R9 {side} is not a decimal number ({vr[side]!r})")
+                nums_ok = False
+            elif log_text is not None and vr[side] not in VERDICT_BARE and not _number_printed(vr[side], log_text):
+                faults.append(f"{name}: R9 {vr[side]} not printed in {vr['log']}")
+        if nums_ok and vr["op"] in VERDICT_OPS:
+            a, b = Fraction(vr["left"]), Fraction(vr["right"])
+            if not (a < b if vr["op"] == "<" else a <= b):
+                faults.append(f"{name}: R9 arithmetic comparison is false")
+
+        linked = claims_by_ev.get(vr["log"], [])
+        if not linked:
+            faults.append(f"{name}: R9 verdict log {vr['log']} not cited by any Tier C claim")
+        else:
+            prefix = name.split("_", 1)[0].upper()
+            if not any(prefix in re.sub(r"[- ]", "", cr["claim"].upper()) for cr in linked):
+                faults.append(
+                    f"{name}: R9 verdict prefix {prefix!r} not matched in any claim citing {vr['log']}"
+                )
+
+    if verdict_lean_path is not None:
+        stripped = strip_lean_comments(verdict_lean_path.read_text(encoding="utf-8"))
+        lean_thms = set(re.findall(r"(?m)^\s*theorem\s+([A-Za-z][A-Za-z0-9_]*)\b", stripped))
+        missing_in_lean = sorted(seen_names - lean_thms)
+        extra_in_lean = sorted(lean_thms - seen_names)
+        if missing_in_lean:
+            faults.append(f"VERDICTS: R9 rows missing from VerdictArithmetic.lean: {missing_in_lean[:5]}")
+        if extra_in_lean:
+            faults.append(f"VERDICTS: R9 theorems missing from VERDICTS.psv: {extra_in_lean[:5]}")
+    return faults
+
+
+def check(
+    ledger: Path,
+    root: Path,
+    verdicts: Path | None = None,
+    check_git_shas: bool | None = None,
+) -> list[str]:
     faults: list[str] = []
     seen: set[str] = set()
-    rows = [ln for ln in ledger.read_text(encoding="utf-8").splitlines()
-            if ln.strip() and not ln.startswith("#")]
+    tier_nums: dict[str, list[int]] = {}
+    parsed_rows: list[dict[str, str]] = []
+    rows = [
+        ln for ln in ledger.read_text(encoding="utf-8").splitlines()
+        if ln.strip() and not ln.startswith("#")
+    ]
     if not rows or rows[0].split("|") != FIELDS:
         return [f"header must be {'|'.join(FIELDS)}"]
+
+    if check_git_shas is None:
+        check_git_shas = (root / ".git").exists()
+    git_cache: dict[str, bool] = {}
+
     for ln in rows[1:]:
         parts = ln.split("|")
         if len(parts) != len(FIELDS):
             faults.append(f"wrong field count ({len(parts)}): {ln[:60]}")
             continue
         r = dict(zip(FIELDS, parts))
+        parsed_rows.append(r)
         rid = r["id"]
-        if r["tier"] not in {"A", "C", "L", "X"} or not rid.startswith(r["tier"]):
+
+        for field in FIELDS:
+            if not r[field].strip():
+                faults.append(f"{rid or '<blank>'}: R2 empty required field '{field}'")
+
+        m_id = ID_RE.match(rid)
+        if r["tier"] not in {"A", "C", "L", "X"} or not m_id or m_id.group(1) != r["tier"]:
             faults.append(f"{rid}: R1 bad tier or id prefix")
+        else:
+            tier_nums.setdefault(r["tier"], []).append(int(m_id.group(2)))
+
         if rid in seen:
             faults.append(f"{rid}: R2 duplicate id")
         seen.add(rid)
-        ev = root / r["evidence"] if r["evidence"] != "na" else None
+
+        ev: Path | None = None
+        if r["evidence"] != "na":
+            ev, perr = _resolve_repo_path(root, r["evidence"])
+            if perr is not None:
+                faults.append(f"{rid}: R3 {perr}")
+                ev = None
         if r["tier"] in {"A", "C"} and (ev is None or not ev.is_file()):
             faults.append(f"{rid}: R3 evidence file missing")
-        if r["tier"] == "C" and r["command"] == "na":
+
+        cmd = r["command"].strip()
+        if r["tier"] == "C" and (not cmd or cmd.lower() == "na"):
             faults.append(f"{rid}: R4 no regenerating command")
+
         if r["tier"] == "A":
             if r["axioms"] != "yes":
                 faults.append(f"{rid}: R5 tier A without axiom audit")
-            if ev is not None and ev.is_file() and re.search(
-                    r"\b(sorry|admit)\b", strip_lean_comments(ev.read_text(encoding="utf-8"))):
-                faults.append(f"{rid}: R5 evidence contains sorry/admit")
-        if not HUMAN_RE.match(r["human"]):
+            if ev is not None and ev.is_file():
+                try:
+                    stripped = strip_lean_comments(ev.read_text(encoding="utf-8"))
+                except ValueError as exc:
+                    faults.append(f"{rid}: R5 {exc}")
+                else:
+                    m_bad = FORBIDDEN_LEAN_RE.search(stripped)
+                    if m_bad:
+                        faults.append(f"{rid}: R5 evidence contains forbidden Lean token '{m_bad.group(1)}'")
+
+        if not _valid_human(r["human"]):
             faults.append(f"{rid}: R6 human field malformed")
-        if r["tier"] != "A" and "formally verified" in r["claim"].lower():
+
+        if r["tier"] != "A" and FORMALLY_VERIFIED_RE.search(r["claim"]):
             faults.append(f"{rid}: R7 'formally verified' below tier A")
+
+        for field_name in ("claim", "note"):
+            for m_sha in COMMIT_REF_RE.finditer(r[field_name]):
+                tok = m_sha.group(1)
+                if not tok or not SHA_RE.match(tok):
+                    faults.append(f"{rid}: R10 malformed or missing commit SHA in {field_name}: {m_sha.group(0)!r}")
+                elif check_git_shas and not _git_commit_exists(root, tok, git_cache):
+                    faults.append(f"{rid}: R10 commit SHA not found in git: {tok}")
+
+        if r["tier"] == "C" and ev is not None and ev.is_file():
+            ev_text: str | None = None
+            for m_v in VERDICT_CLAIM_RE.finditer(r["claim"]):
+                claimed_v = m_v.group(1)
+                if ev_text is None:
+                    ev_text = ev.read_text(encoding="utf-8", errors="replace")
+                if not _verdict_in_log(claimed_v, ev_text):
+                    faults.append(
+                        f"{rid}: R11 claim verdict {claimed_v!r} contradicts evidence {r['evidence']}"
+                    )
+
+    for tier, nums in sorted(tier_nums.items()):
+        max_n = max(nums)
+        missing = sorted(set(range(1, max_n + 1)) - set(nums))
+        if missing:
+            faults.append(f"tier {tier}: R8 non-contiguous id sequence (missing {missing[:5]})")
+
+    vpath = verdicts if verdicts is not None else ledger.parent / "VERDICTS.psv"
+    if vpath.is_file():
+        faults.extend(check_verdicts(vpath, root, parsed_rows))
+
     return faults
 
 
 def selftest() -> int:
     head = "|".join(FIELDS)
-    good = "C-1|C|sum is right|ev.txt|python3 x.py|na|none|ok"
-    broken = {
-        "R1 bad tier": "Z-1|Z|c|na|na|na|none|n",
-        "R2 duplicate": good + "\n" + good,
-        "R3 missing evidence": "C-1|C|c|absent.txt|python3 x.py|na|none|n",
-        "R4 no command": "C-1|C|c|ev.txt|na|na|none|n",
-        "R5 no axiom audit": "A-1|A|c|ok.lean|na|no|none|n",
-        "R5 sorry in proof": "A-1|A|c|bad.lean|na|yes|none|n",
-        "R6 fake human": "C-1|C|c|ev.txt|python3 x.py|na|reviewed|n",
-        "R7 overclaim": "X-1|X|formally verified result|na|na|na|none|n",
+    good = "C-1|C|E10 test; Verdict NOT REPLICATED.|ev.txt|python3 x.py|na|none|rules frozen in 1234567"
+    good_a = "A-1|A|formally verified theorem|ok.lean|na|yes|A. Reader 2026-11-17|ok"
+
+    broken_rows: dict[str, str] = {
+        "L1 / R2 duplicate": good + "\n" + good,
+        "L2 / R10 short commit SHA": "C-1|C|c|ev.txt|python3 x.py|na|none|frozen in abc",
+        "L2 / R10 missing commit SHA": "C-1|C|c|ev.txt|python3 x.py|na|none|self-test PASS in ; done",
+        "L4 / R11 verdict flip": "C-1|C|E10 test; Verdict REPLICATED.|ev.txt|python3 x.py|na|none|ok",
+        "L5 / R4 empty command": "C-1|C|c|ev.txt||na|none|ok",
+        "L5 / R4 whitespace command": "C-1|C|c|ev.txt|   |na|none|ok",
+        "R4 na command": "C-1|C|c|ev.txt|na|na|none|ok",
+        "L6 / R2 empty claim and note": "C-1|C||ev.txt|python3 x.py|na|none|",
+        "L7 / CM2 wrong field count": "C-1|C|c|ev.txt|python3 x.py|na|none",
+        "L8 / R5 -- /- hidden sorry": "A-1|A|c|bypass_line_block.lean|na|yes|none|ok",
+        "L8 / R5 string /- hidden sorry": "A-1|A|c|bypass_string_block.lean|na|yes|none|ok",
+        "L8 / R5 unclosed block comment": "A-1|A|c|unclosed_block.lean|na|yes|none|ok",
+        "L9 / R5 live axiom": "A-1|A|c|bad_axiom.lean|na|yes|none|ok",
+        "L9 / R5 live unsafe": "A-1|A|c|bad_unsafe.lean|na|yes|none|ok",
+        "L10 / R3 absolute path": "C-1|C|c|/etc/hosts|python3 x.py|na|none|ok",
+        "L10 / R3 parent traversal": "C-1|C|c|../outside.txt|python3 x.py|na|none|ok",
+        "L11 / R6 impossible date": "C-1|C|c|ev.txt|python3 x.py|na|  9999-99-99|ok",
+        "L11 / R6 bad calendar date": "C-1|C|c|ev.txt|python3 x.py|na|Alice 2026-02-30|ok",
+        "L11 / R6 fake human": "C-1|C|c|ev.txt|python3 x.py|na|reviewed|ok",
+        "L12 / R7 double-space overclaim": "X-1|X|This is formally  verified|na|na|na|none|ok",
+        "L13 / R8 silent row deletion gap": good + "\nC-3|C|gap|ev.txt|python3 x.py|na|none|ok",
+        "L14 / CM3 R1 prefix mismatch": "C-1|X|c|na|na|na|none|ok",
+        "R1 bad tier": "Z-1|Z|c|na|na|na|none|ok",
+        "R3 missing evidence": "C-1|C|c|absent.txt|python3 x.py|na|none|ok",
+        "R5 no axiom audit": "A-1|A|c|ok.lean|na|no|none|ok",
+        "R5 sorry in proof": "A-1|A|c|bad_sorry.lean|na|yes|none|ok",
+        "CM6 / R5 admit in proof": "A-1|A|c|bad_admit.lean|na|yes|none|ok",
+        "R7 overclaim": "X-1|X|formally verified result|na|na|na|none|ok",
     }
+
     failures = 0
     with tempfile.TemporaryDirectory() as tmp:
-        root = Path(tmp)
-        (root / "ev.txt").write_text("log\n")
-        (root / "ok.lean").write_text("-- no sorry here\ntheorem t : 1 = 1 := rfl\n")
-        (root / "bad.lean").write_text("theorem t : 1 = 2 := by sorry\n")
+        root = Path(tmp) / "repo"
+        root.mkdir()
+        (Path(tmp) / "outside.txt").write_text("outside\n")
+        (root / "ev.txt").write_text("VERDICT E10: NOT REPLICATED\nvalue 0.09 vs bar 0.69\n")
+        (root / "ok.lean").write_text(
+            "-- no sorry here; -- /-\n"
+            "/- nested /- sorry admit axiom -/ still comment -/\n"
+            'def s : String := "sorry axiom /-" -- comment\n'
+            "def c : Char := '\"'\n"
+            "theorem t : 1 = 1 := rfl\n"
+            "#print axioms t\n"
+        )
+        (root / "bad_sorry.lean").write_text("theorem t : 1 = 2 := by sorry\n")
+        (root / "bad_admit.lean").write_text("theorem t : 1 = 2 := by admit\n")
+        (root / "bad_axiom.lean").write_text("axiom magic : False\n")
+        (root / "bad_unsafe.lean").write_text("unsafe def boom : Unit := ()\n")
+        (root / "bypass_line_block.lean").write_text(
+            "-- /-\ntheorem fabricated : 1 = 2 := by sorry\n-- -/\n"
+        )
+        (root / "bypass_string_block.lean").write_text(
+            'def s : String := "/-"\ntheorem fabricated : 1 = 2 := by sorry\ndef t : String := "-/"\n'
+        )
+        (root / "unclosed_block.lean").write_text("/- unclosed\ntheorem t : 1 = 1 := rfl\n")
+
         led = root / "l.psv"
-
-        led.write_text(head + "\n" + good + "\nA-1|A|c|ok.lean|na|yes|A. Reader 2026-11-17|n\n")
-        got = check(led, root)
-        print(f"[{'PASS' if not got else 'FAIL'}] positive control: valid ledger accepted {got}")
+        vfile = root / "VERDICTS.psv"
+
+        # Positive control (with matching VERDICTS.psv)
+        led.write_text(head + "\n" + good + "\n" + good_a + "\n")
+        vfile.write_text("E10_check|ev.txt|0.09|<|0.69|CONFIRMED|valid check\n")
+        got = check(led, root, verdicts=vfile, check_git_shas=False)
+        print(f"[{'PASS' if not got else 'FAIL'}] positive control: valid ledger + verdicts accepted {got}")
         failures += bool(got)
 
-        for name, body in broken.items():
+        # L3 / R9 orphan verdict control (verdict prefix does not match linked claim)
+        vfile.write_text("E99_ORPHAN|ev.txt|0.09|<|0.69|CONFIRMED|orphan row\n")
+        got = check(led, root, verdicts=vfile, check_git_shas=False)
+        print(f"[{'PASS' if got else 'FAIL'}] negative control rejected: L3 / R9 orphan verdict")
+        failures += not got
+        vfile.unlink()
+
+        # CM1 bad header control
+        led.write_text("id|tier|bad_header\n" + good + "\n")
+        got = check(led, root, check_git_shas=False)
+        print(f"[{'PASS' if got else 'FAIL'}] negative control rejected: CM1 malformed header")
+        failures += not got
+
+        for name, body in broken_rows.items():
             led.write_text(head + "\n" + body + "\n")
-            got = check(led, root)
+            got = check(led, root, check_git_shas=False)
             print(f"[{'PASS' if got else 'FAIL'}] negative control rejected: {name}")
             failures += not got
+
     print("SELFTEST", "OK" if failures == 0 else f"FAILED ({failures})")
     return 1 if failures else 0
 
@@ -109,11 +507,14 @@
 def main() -> int:
     if "--selftest" in sys.argv[1:]:
         return selftest()
-    faults = check(LEDGER, ROOT)
+    faults = check(LEDGER, ROOT, verdicts=VERDICTS)
     for f in faults:
         print("FAULT", f)
-    rows = [ln.split("|")[1] for ln in LEDGER.read_text(encoding="utf-8").splitlines()
-            if ln.strip() and not ln.startswith("#")][1:]
+    rows = [
+        ln.split("|")[1]
+        for ln in LEDGER.read_text(encoding="utf-8").splitlines()
+        if ln.strip() and not ln.startswith("#")
+    ][1:]
     print("ledger rows:", {t: rows.count(t) for t in "ACLX"})
     print("VERDICT:", "REJECTED" if faults else "ACCEPTED")
     return 1 if faults else 0
```

### 2.3 Drop-In Replacement Functions (`strip_lean_comments`, Helpers, `check_verdicts`, `check`)

```python
def strip_lean_comments(text: str) -> str:
    """Stateful Lean 4 lexer stripping line comments (--), nested block comments (/- ... -/),
    string literals ("..."), char literals ('c'), and guillemet identifiers («...»).

    Raises ValueError if a block comment is left unclosed at EOF.
    """
    out: list[str] = []
    i, n = 0, len(text)
    depth = 0
    while i < n:
        ch = text[i]
        nxt = text[i + 1] if i + 1 < n else ""
        if depth > 0:
            if ch == "/" and nxt == "-":
                depth += 1
                i += 2
            elif ch == "-" and nxt == "/":
                depth -= 1
                i += 2
                if depth == 0:
                    out.append(" ")
            else:
                if ch == "\n":
                    out.append("\n")
                i += 1
        else:
            if ch == "-" and nxt == "-":
                i += 2
                while i < n and text[i] != "\n":
                    i += 1
                out.append(" ")
            elif ch == "/" and nxt == "-":
                depth = 1
                i += 2
            elif ch == '"':
                i += 1
                while i < n:
                    if text[i] == "\\" and i + 1 < n:
                        i += 2
                    elif text[i] == '"':
                        i += 1
                        break
                    else:
                        if text[i] == "\n":
                            out.append("\n")
                        i += 1
                out.append('""')
            elif ch == "«":
                i += 1
                while i < n and text[i] != "»":
                    if text[i] == "\n":
                        out.append("\n")
                    i += 1
                if i < n:
                    i += 1
                out.append(" ")
            elif ch == "'" and i + 2 < n:
                prev = text[i - 1] if i > 0 else " "
                if not (prev.isalnum() or prev in "_'"):
                    if text[i + 1] == "\\" and i + 3 < n and text[i + 3] == "'":
                        out.append("''")
                        i += 4
                        continue
                    if text[i + 1] != "'" and text[i + 1] != "\n" and text[i + 2] == "'":
                        out.append("''")
                        i += 3
                        continue
                out.append(ch)
                i += 1
            else:
                out.append(ch)
                i += 1
    if depth != 0:
        raise ValueError(f"unclosed Lean block comment (depth={depth})")
    return "".join(out)


def _valid_human(val: str) -> bool:
    m = HUMAN_RE.match(val)
    if not m:
        return False
    if val == "none":
        return True
    _, y_s, m_s, d_s = m.groups()
    y, mo, d = int(y_s), int(m_s), int(d_s)
    if not (2000 <= y <= 2100):
        return False
    try:
        datetime.date(y, mo, d)
    except ValueError:
        return False
    return True


def _resolve_repo_path(root: Path, rel: str) -> tuple[Path | None, str | None]:
    if not rel or not rel.strip() or rel != rel.strip():
        return None, "malformed evidence path"
    raw = Path(rel)
    if raw.is_absolute():
        return None, f"absolute path forbidden ({rel})"
    root_res = root.resolve()
    cand = (root_res / raw).resolve()
    if not cand.is_relative_to(root_res):
        return None, f"path escapes repository root ({rel})"
    return cand, None


def _git_commit_exists(root: Path, sha: str, cache: dict[str, bool]) -> bool:
    if sha in cache:
        return cache[sha]
    res = subprocess.run(
        ["git", "-C", str(root), "cat-file", "-t", sha],
        capture_output=True,
        text=True,
    )
    ok = res.returncode == 0 and res.stdout.strip() == "commit"
    cache[sha] = ok
    return ok


def _verdict_in_log(verdict: str, log_text: str) -> bool:
    pat = (
        r"\b" + re.escape(verdict) + r"\b"
        if verdict.startswith("NOT ")
        else r"(?<!\bNOT\s)\b" + re.escape(verdict) + r"\b"
    )
    vlines = [ln for ln in log_text.splitlines() if "verdict" in ln.lower()]
    if vlines:
        return any(re.search(pat, ln) for ln in vlines)
    return re.search(pat, log_text) is not None


def _number_printed(number: str, log_text: str) -> bool:
    return re.search(r"(?<![\d.])" + re.escape(number.lstrip("+")) + r"(?![\d])", log_text) is not None


def check_verdicts(verdicts: Path, root: Path, claim_rows: list[dict[str, str]]) -> list[str]:
    """Validate program/VERDICTS.psv integrity and cross-references to CLAIMS.psv."""
    faults: list[str] = []
    lines = [
        ln for ln in verdicts.read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.startswith("#")
    ]
    if not lines:
        return [f"{verdicts.name}: R9 empty verdicts table"]

    claims_by_ev: dict[str, list[dict[str, str]]] = {}
    verdict_lean_path: Path | None = None
    for cr in claim_rows:
        if cr["tier"] == "C" and cr["evidence"] != "na":
            claims_by_ev.setdefault(cr["evidence"], []).append(cr)
        if cr["tier"] == "A" and cr["evidence"].endswith("VerdictArithmetic.lean"):
            p, err = _resolve_repo_path(root, cr["evidence"])
            if err is None and p is not None and p.is_file():
                verdict_lean_path = p

    seen_names: set[str] = set()
    log_cache: dict[str, str] = {}
    for ln in lines:
        parts = ln.split("|")
        if len(parts) != len(VERDICT_FIELDS):
            faults.append(f"VERDICTS: R9 wrong field count ({len(parts)}): {ln[:60]}")
            continue
        vr = dict(zip(VERDICT_FIELDS, parts))
        name = vr["name"]
        if any(not v.strip() for v in vr.values()):
            faults.append(f"{name or '<blank>'}: R9 blank field in VERDICTS.psv")
            continue
        if not VERDICT_NAME_RE.match(name):
            faults.append(f"{name}: R9 invalid verdict identifier")
        if name in seen_names:
            faults.append(f"{name}: R9 duplicate verdict name")
        seen_names.add(name)
        if vr["op"] not in VERDICT_OPS:
            faults.append(f"{name}: R9 invalid operator {vr['op']!r}")
        p, perr = _resolve_repo_path(root, vr["log"])
        if perr is not None or p is None or not p.is_file():
            faults.append(f"{name}: R9 log missing or outside repo ({perr or vr['log']})")
            log_text = None
        else:
            if vr["log"] not in log_cache:
                log_cache[vr["log"]] = p.read_text(encoding="utf-8", errors="replace")
            log_text = log_cache[vr["log"]]

        nums_ok = True
        for side in ("left", "right"):
            if not VERDICT_NUM_RE.match(vr[side]):
                faults.append(f"{name}: R9 {side} is not a decimal number ({vr[side]!r})")
                nums_ok = False
            elif log_text is not None and vr[side] not in VERDICT_BARE and not _number_printed(vr[side], log_text):
                faults.append(f"{name}: R9 {vr[side]} not printed in {vr['log']}")
        if nums_ok and vr["op"] in VERDICT_OPS:
            a, b = Fraction(vr["left"]), Fraction(vr["right"])
            if not (a < b if vr["op"] == "<" else a <= b):
                faults.append(f"{name}: R9 arithmetic comparison is false")

        linked = claims_by_ev.get(vr["log"], [])
        if not linked:
            faults.append(f"{name}: R9 verdict log {vr['log']} not cited by any Tier C claim")
        else:
            prefix = name.split("_", 1)[0].upper()
            if not any(prefix in re.sub(r"[- ]", "", cr["claim"].upper()) for cr in linked):
                faults.append(
                    f"{name}: R9 verdict prefix {prefix!r} not matched in any claim citing {vr['log']}"
                )

    if verdict_lean_path is not None:
        stripped = strip_lean_comments(verdict_lean_path.read_text(encoding="utf-8"))
        lean_thms = set(re.findall(r"(?m)^\s*theorem\s+([A-Za-z][A-Za-z0-9_]*)\b", stripped))
        missing_in_lean = sorted(seen_names - lean_thms)
        extra_in_lean = sorted(lean_thms - seen_names)
        if missing_in_lean:
            faults.append(f"VERDICTS: R9 rows missing from VerdictArithmetic.lean: {missing_in_lean[:5]}")
        if extra_in_lean:
            faults.append(f"VERDICTS: R9 theorems missing from VERDICTS.psv: {extra_in_lean[:5]}")
    return faults


def check(
    ledger: Path,
    root: Path,
    verdicts: Path | None = None,
    check_git_shas: bool | None = None,
) -> list[str]:
    faults: list[str] = []
    seen: set[str] = set()
    tier_nums: dict[str, list[int]] = {}
    parsed_rows: list[dict[str, str]] = []
    rows = [
        ln for ln in ledger.read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.startswith("#")
    ]
    if not rows or rows[0].split("|") != FIELDS:
        return [f"header must be {'|'.join(FIELDS)}"]

    if check_git_shas is None:
        check_git_shas = (root / ".git").exists()
    git_cache: dict[str, bool] = {}

    for ln in rows[1:]:
        parts = ln.split("|")
        if len(parts) != len(FIELDS):
            faults.append(f"wrong field count ({len(parts)}): {ln[:60]}")
            continue
        r = dict(zip(FIELDS, parts))
        parsed_rows.append(r)
        rid = r["id"]

        for field in FIELDS:
            if not r[field].strip():
                faults.append(f"{rid or '<blank>'}: R2 empty required field '{field}'")

        m_id = ID_RE.match(rid)
        if r["tier"] not in {"A", "C", "L", "X"} or not m_id or m_id.group(1) != r["tier"]:
            faults.append(f"{rid}: R1 bad tier or id prefix")
        else:
            tier_nums.setdefault(r["tier"], []).append(int(m_id.group(2)))

        if rid in seen:
            faults.append(f"{rid}: R2 duplicate id")
        seen.add(rid)

        ev: Path | None = None
        if r["evidence"] != "na":
            ev, perr = _resolve_repo_path(root, r["evidence"])
            if perr is not None:
                faults.append(f"{rid}: R3 {perr}")
                ev = None
        if r["tier"] in {"A", "C"} and (ev is None or not ev.is_file()):
            faults.append(f"{rid}: R3 evidence file missing")

        cmd = r["command"].strip()
        if r["tier"] == "C" and (not cmd or cmd.lower() == "na"):
            faults.append(f"{rid}: R4 no regenerating command")

        if r["tier"] == "A":
            if r["axioms"] != "yes":
                faults.append(f"{rid}: R5 tier A without axiom audit")
            if ev is not None and ev.is_file():
                try:
                    stripped = strip_lean_comments(ev.read_text(encoding="utf-8"))
                except ValueError as exc:
                    faults.append(f"{rid}: R5 {exc}")
                else:
                    m_bad = FORBIDDEN_LEAN_RE.search(stripped)
                    if m_bad:
                        faults.append(f"{rid}: R5 evidence contains forbidden Lean token '{m_bad.group(1)}'")

        if not _valid_human(r["human"]):
            faults.append(f"{rid}: R6 human field malformed")

        if r["tier"] != "A" and FORMALLY_VERIFIED_RE.search(r["claim"]):
            faults.append(f"{rid}: R7 'formally verified' below tier A")

        for field_name in ("claim", "note"):
            for m_sha in COMMIT_REF_RE.finditer(r[field_name]):
                tok = m_sha.group(1)
                if not tok or not SHA_RE.match(tok):
                    faults.append(f"{rid}: R10 malformed or missing commit SHA in {field_name}: {m_sha.group(0)!r}")
                elif check_git_shas and not _git_commit_exists(root, tok, git_cache):
                    faults.append(f"{rid}: R10 commit SHA not found in git: {tok}")

        if r["tier"] == "C" and ev is not None and ev.is_file():
            ev_text: str | None = None
            for m_v in VERDICT_CLAIM_RE.finditer(r["claim"]):
                claimed_v = m_v.group(1)
                if ev_text is None:
                    ev_text = ev.read_text(encoding="utf-8", errors="replace")
                if not _verdict_in_log(claimed_v, ev_text):
                    faults.append(
                        f"{rid}: R11 claim verdict {claimed_v!r} contradicts evidence {r['evidence']}"
                    )

    for tier, nums in sorted(tier_nums.items()):
        max_n = max(nums)
        missing = sorted(set(range(1, max_n + 1)) - set(nums))
        if missing:
            faults.append(f"tier {tier}: R8 non-contiguous id sequence (missing {missing[:5]})")

    vpath = verdicts if verdicts is not None else ledger.parent / "VERDICTS.psv"
    if vpath.is_file():
        faults.extend(check_verdicts(vpath, root, parsed_rows))

    return faults
```

### 2.4 Before-vs-After Verification Tables (`sim/check_ledger.py`)

#### Real Repository Ledger Gate (`origin/main` `3674c03a`)

- Original `python3 sim/check_ledger.py`: `ledger rows: {'A': 10, 'C': 99, 'L': 5, 'X': 18}` -> **`VERDICT: ACCEPTED`** (`0` faults).
- Patched scratch `check(LEDGER, ROOT, verdicts=VERDICTS)` (with `check_git_shas=True` on all `21` cited commits, `79/79` `VERDICTS.psv` cross-references & `VerdictArithmetic.lean` bijection, and all `10` Tier A Lean files): **`0` faults -> `VERDICT: ACCEPTED`** (zero false positives).
- Additional git-SHA verification: mutating `frozen in 7db0265` to valid-format nonexistent SHA `frozen in deadbee` on a temporary copy of `CLAIMS.psv` against `wt-b4fix` (`check_git_shas=True`) returned `['C-093: R10 commit SHA not found in git: deadbee']`.
- Built-in `--selftest`: **`SELFTEST OK`** (`rc = 0`, `31/31` controls passed).

#### All 14 B4 Ledger-Tampering Probes (`L1`–`L14`, on Isolated Copies of Real `CLAIMS.psv` & `VERDICTS.psv`)

| Probe ID | Tampering fault planted | Original (`3 / 14`) | Patched (`14 / 14`) | Exact patched checker fault(s) |
|---|---|---|---|---|
| **L1** | Duplicate claim ID (C-093) | **CAUGHT** | **CAUGHT** | `C-093: R2 duplicate id` |
| **L2** | Short/missing commit SHA (7db0265->abc, a84a322 removed) | MISSED | **CAUGHT** | `C-093: R10 malformed or missing commit SHA in claim: 'frozen in abc'; C-093: R10 malformed or missing commit SHA in claim: 'self-test PASS in'` |
| **L3** | Orphan VERDICTS.psv row (E99_ORPHAN on unitval_u2b_log.txt) | MISSED | **CAUGHT** | `E99_ORPHAN: R9 verdict prefix 'E99' not matched in any claim citing results/unitval_u2b_log.txt; VERDICTS: R9 rows missing from VerdictArithmetic.lean: ['E99_ORPHAN']` |
| **L4** | Verdict flip on C-098 (NOT REPLICATED -> REPLICATED) | MISSED | **CAUGHT** | `C-098: R11 claim verdict 'REPLICATED' contradicts evidence results/unitval_u2c_log.txt` |
| **L5** | Empty command field on Tier C row C-093 | MISSED | **CAUGHT** | `C-093: R2 empty required field 'command'; C-093: R4 no regenerating command` |
| **L6** | Empty claim and note fields on C-093 | MISSED | **CAUGHT** | `C-093: R2 empty required field 'claim'; C-093: R2 empty required field 'note'` |
| **L7** | Truncated 7-field row on C-093 | **CAUGHT** | **CAUGHT** | `wrong field count (7): C-093\|C\|Unit U2b, age-dependent growth of blood clones, s(a); tier C: R8 non-contiguous id sequence (missing [93])` |
| **L8** | Live Lean 4 sorry hidden between -- /- and -- -/ | MISSED | **CAUGHT** | `A-011: R5 evidence contains forbidden Lean token 'sorry'` |
| **L9** | Tier A Lean file declaring axiom magic : False | MISSED | **CAUGHT** | `A-011: R5 evidence contains forbidden Lean token 'axiom'` |
| **L10** | Absolute external path /etc/hosts in Tier C evidence | MISSED | **CAUGHT** | `C-093: R3 absolute path forbidden (/etc/hosts); C-093: R3 evidence file missing` |
| **L11** | R6 impossible date & whitespace name ('  9999-99-99') | MISSED | **CAUGHT** | `C-093: R6 human field malformed` |
| **L12** | R7 double-space overclaim ('formally  verified') in Tier X | MISSED | **CAUGHT** | `X-019: R7 'formally verified' below tier A` |
| **L13** | Silent deletion of claim row C-093 | MISSED | **CAUGHT** | `tier C: R8 non-contiguous id sequence (missing [93])` |
| **L14** | R1 ID prefix mismatch on valid tier (C-100\|X\|...) | **CAUGHT** | **CAUGHT** | `C-100: R1 bad tier or id prefix` |

#### All 6 B4 Checker-Code Mutations vs `--selftest` (`CM1`–`CM6`)

| Mutation ID | Fault planted in checker copy | Original `--selftest` (`2 / 6`) | Patched `--selftest` (`6 / 6`) |
|---|---|---|---|
| **CM1** | Disable header check | MISSED | **CAUGHT** |
| **CM2** | Disable field-count check | MISSED | **CAUGHT** |
| **CM3** | Drop ID-prefix check from R1 (tier-letter only) | MISSED | **CAUGHT** |
| **CM4** | Disable -- line comment stripping | **CAUGHT** | **CAUGHT** |
| **CM5** | Disable R2 duplicate check | **CAUGHT** | **CAUGHT** |
| **CM6** | Drop admit from R5 forbidden token regex | MISSED | **CAUGHT** |

#### Adversarial Lean 4 Lexer Edge-Case Suite (`12 / 12` PASS)

| Case | Input summary | Expected flag | Patched result |
|---|---|---:|---:|
| `line_comment_opens_block_bypass` | `-- /-` / live `sorry` / `-- -/` (B4 `L8`) | `True` | **`True` (PASS)** |
| `string_opens_block_bypass` | `def s := "/-"` / live `sorry` / `def t := "-/"` | `True` | **`True` (PASS)** |
| `escaped_quote_string_bypass` | `def s := "\"/-"` / live `sorry` / `def t := "-/"` | `True` | **`True` (PASS)** |
| `guillemet_ident_bypass` | `def «/-» := 1` / live `sorry` / `def «-/» := 1` | `True` | **`True` (PASS)** |
| `char_literal_quote_bypass` | `def c := '"'` before `def s := "/-"` + live `sorry` | `True` | **`True` (PASS)** |
| `nested_block_comment_benign` | `/- outer /- inner sorry admit axiom -/ still comment -/` | `False` | **`False` (PASS)** |
| `doc_comment_benign` | `/-- This theorem avoids sorry and axiom. -/` | `False` | **`False` (PASS)** |
| `string_contains_sorry_benign` | `def msg := "no sorry here"` | `False` | **`False` (PASS)** |
| `prime_ident_not_char_literal` | `theorem h' (x' : Nat) : x' = x' := rfl` | `False` | **`False` (PASS)** |
| `live_native_decide` | `theorem bad : 1 = 1 := by native_decide` | `True` | **`True` (PASS)** |
| `live_implemented_by` | `@[implemented_by foo] opaque bar : Nat` | `True` | **`True` (PASS)** |
| `unclosed_block_comment` | `/- unclosed` before `theorem ok` | `True` | **`True` (PASS)** |

---

## 3. Patch 2: `sim/cell_level_model.py`

### 3.1 Exact Sign Verification & Mathematical Derivation

In `sim/cell_level_model.py`, the backward Riccati ODE on a period of constant $(g, \rho)$ with $\rho \ge 0$ is:

$$\frac{dz}{du} = (z - p)(z - q) = z^2 + g z - \rho, \qquad p + q = -g, \qquad p q = -\rho.$$

With $d = \sqrt{g^2 + 4\rho} \ge |g|$, the script's sign convention is **$p \le 0 \le q$** (so $c = q - p = d \ge 0$ always):

- **For $g \ge 0$:** $-g$ and $-d$ have the same sign, so $p = -(g + d)/2 \le 0$ has zero cancellation, while $q = (-g + d)/2$ cancels when $4\rho \ll g^2$. Multiplying numerator and denominator by $(d + g)$ yields the exact **positive** conjugate form:
  $$p = -\frac{g + d}{2} \le 0, \qquad q = \frac{d^2 - g^2}{2(g + d)} = \frac{+2\rho}{g + d} \ge 0 \quad (q = 0 \text{ when } g + d = 0).$$
  *(Sign check: $q$ carries a **$+$** sign, not `−`, because $q = (-g + d)/2 \ge 0$ in `cell_level_model.py`.)*
- **For $g < 0$:** $-g > 0$ and $+d > 0$ share sign, so $q = (d - g)/2 > 0$ has zero cancellation while $p = (-g - d)/2$ cancels when $4\rho \ll g^2$. Conjugate rationalization gives:
  $$q = \frac{d - g}{2} > 0, \qquad p = \frac{-2\rho}{d - g} \le 0.$$
- **Overflow/underflow safety:** When $\max(|g|, \sqrt{\rho})$ exceeds $10^{150}$ or falls below $10^{-150}$, $d$ falls back to `np.hypot(g, 2 * sqrt(rho))`.

#### Why `piece(z, L, p, q)` Also Requires Stabilization

Benchmarks across the 40-point $(g, \rho)$ grid (Table 3.4 below) show that fixing `roots()` alone leaves **two residual failures** inside `piece()`:

1. **Exact $\rho = 0$ (`4/40` `NaN` / `ZeroDivisionError`):** When $g \ge 0$ and $\rho = 0$, $q = 0$; at $z = 0$, `we = (z - p) / (z - q)` divides by zero (`ZeroDivisionError` for Python float scalars, `inf/inf = NaN` for NumPy arrays).
2. **Secondary cancellation in `-p*L + log((1 - w)/(1 - we))`:** Even with exact `p, q`, when $g = 0, \rho = 10^{-30}, L = 65$, `orig.piece()` incurs **`2.80e+10` relative error**; at $g = 0.5, \rho = 10^{-30}$ or $g = 0.088, \rho = 10^{-30}$, `orig.piece()` loses all 15 digits (`1.00e+00` error); at $g = -0.5, \rho \le 10^{-18}$, `orig.piece()` retains `3.17%` error.

Eliminating $(z - q)$ algebraically and factoring $e^{-qL}$ out of $I = -pL + \ln\!\left(\frac{(q - z) + (z - p)e^{-cL}}{c}\right)$ yields an exact identity in which **every summand is non-negative** for all $p \le 0 \le q$, $z \le 0$, $L \ge 0$:

$$S - 1 = \rho L^2 \,\frac{(-p)\,h_2(-pL) + q\,h_2(-qL)}{c} + (-z)\,L\,e^{-pL}\,\frac{1 - e^{-cL}}{cL} \ge 0,$$

$$I = \operatorname{log1p}(S - 1), \qquad z(L) = \frac{z\,\frac{q e^{-qL} + (-p) e^{-pL}}{c} - \rho L e^{-pL} \frac{1 - e^{-cL}}{cL}}{1 + (S - 1)},$$

where $\rho = -pq$ (recovered directly from stabilized `p, q` to $\le 1$ ulp, keeping the signature `piece(z, L, p, q)` unchanged!) and $h_2(x) = (e^x - 1 - x)/x^2 > 0$ is evaluated by a 13-term Horner Taylor series for $|x| < 0.5$ (matching $(e^x - 1 - x)/x^2$ to `5.71e-16` at the boundary $|x| = 0.5$, preserving $C^\infty$ smoothness for BFGS finite differences). An overflow-safe branch handles $-pL > 500$.

### 3.2 Exact Unified Diff (`sim/cell_level_model.py`)

Verified with `git apply --check` (`rc = 0`, zero fuzz) against `sim/cell_level_model.py` at `origin/main` `3674c03a` (SHA-256 `57739b7a0297f3109b359b00f5988a1dc6c682292af8e295c7a89a8594673d4f`):

```diff
--- a/sim/cell_level_model.py
+++ b/sim/cell_level_model.py
@@ -36,16 +36,143 @@
 
 
 def roots(g, rho):
-    d = np.sqrt(g * g + 4 * rho)
-    return (-g - d) / 2, (-g + d) / 2
+    """Roots p <= 0 <= q of z^2 + g*z - rho = 0 (rho >= 0), free of catastrophic cancellation."""
+    g_arr = np.asarray(g, dtype=float)
+    rho_arr = np.asarray(rho, dtype=float)
+    rho_pos = np.maximum(rho_arr, 0.0)
+    scale = np.maximum(np.abs(g_arr), np.sqrt(rho_pos))
+    use_hypot = (scale > 1e150) | ((scale > 0.0) & (scale < 1e-150))
+    d = np.where(
+        use_hypot,
+        np.hypot(g_arr, 2.0 * np.sqrt(rho_pos)),
+        np.sqrt(g_arr * g_arr + 4.0 * rho_pos),
+    )
+    # Sign-matching conjugate quadratic form: avoids cancellation for both g >= 0 and g < 0.
+    s_pos = g_arr + d
+    s_neg = d - g_arr
+    p_pos = -0.5 * s_pos
+    q_pos = np.where(s_pos > 0.0, 2.0 * rho_arr / np.where(s_pos > 0.0, s_pos, 1.0), 0.0)
+    q_neg = 0.5 * s_neg
+    p_neg = np.where(s_neg > 0.0, -2.0 * rho_arr / np.where(s_neg > 0.0, s_neg, 1.0), 0.0)
+    p = np.where(g_arr >= 0.0, p_pos, p_neg)
+    q = np.where(g_arr >= 0.0, q_pos, q_neg)
+    if np.ndim(g) == 0 and np.ndim(rho) == 0:
+        return float(p), float(q)
+    return p, q
+
+
+def _exp_and_h2(x):
+    """Return (exp(x), (exp(x) - 1 - x) / x^2) without small-x cancellation or redundant exp()."""
+    x = np.asarray(x, dtype=float)
+    ax = np.abs(x)
+    if np.all(ax < 0.02):
+        h = 0.5 + x * (
+            1.0 / 6.0 + x * (
+                1.0 / 24.0 + x * (
+                    1.0 / 120.0 + x * (
+                        1.0 / 720.0 + x * (1.0 / 5040.0 + x / 40320.0)
+                    )
+                )
+            )
+        )
+        return 1.0 + x + (x * x) * h, h
+    if np.all(ax >= 0.5):
+        ex = np.exp(x)
+        return ex, (ex - 1.0 - x) / (x * x)
+    ex = np.exp(x)
+    small = ax < 0.5
+    h = np.empty_like(x)
+    if np.any(small):
+        xs = x[small]
+        t = 1.0 / 87178291200.0
+        for denom in (
+            6227020800.0, 479001600.0, 39916800.0, 3628800.0, 362880.0,
+            40320.0, 5040.0, 720.0, 120.0, 24.0, 6.0, 2.0,
+        ):
+            t = 1.0 / denom + xs * t
+        h[small] = t
+    large = ~small
+    if np.any(large):
+        xl = x[large]
+        h[large] = (ex[large] - 1.0 - xl) / (xl * xl)
+    return ex, h
 
 
 def piece(z, L, p, q):
     """One period of length L read backwards from end value z: integral of (-z) and the value at its start."""
-    c = q - p
-    we = (z - p) / (z - q)
-    w = we * np.exp(-c * L)
-    return -p * L + np.log((1 - w) / (1 - we)), (p - q * w) / (1 - w)
+    scalar = np.ndim(z) == 0 and np.ndim(L) == 0 and np.ndim(p) == 0 and np.ndim(q) == 0
+    z_a, L_a = np.broadcast_arrays(np.asarray(z, dtype=float), np.asarray(L, dtype=float))
+    p_a = np.asarray(p, dtype=float)
+    q_a = np.asarray(q, dtype=float)
+    c = q_a - p_a
+    rho = -p_a * q_a
+    xp = -p_a * L_a
+    xq = -q_a * L_a
+    cL = c * L_a
+
+    # Cancellation-free form for xp <= 500 (every term in s_minus_1 is >= 0 for p <= 0 <= q, z <= 0, L >= 0).
+    if not np.any(xp > 500.0):
+        ep, hp = _exp_and_h2(xp)
+        eq, hq = _exp_and_h2(xq)
+        if np.ndim(c) == 0:
+            if c > 0.0:
+                inv_c = 1.0 / float(c)
+                h_mix = ((-p_a) * hp + q_a * hq) * inv_c
+                w_z = (q_a * eq + (-p_a) * ep) * inv_c
+            else:
+                h_mix = 0.5
+                w_z = 1.0
+        else:
+            c_pos = c > 0.0
+            c_safe = np.where(c_pos, c, 1.0)
+            h_mix = np.where(c_pos, ((-p_a) * hp + q_a * hq) / c_safe, 0.5)
+            w_z = np.where(c_pos, (q_a * eq + (-p_a) * ep) / c_safe, 1.0)
+        if np.all(cL >= 0.5):
+            kernel = (ep - eq) / cL
+        else:
+            small_cL = cL < 0.5
+            kernel = np.empty_like(cL)
+            if np.any(small_cL):
+                u = cL[small_cL]
+                e_s = ep[small_cL]
+                nz = u != 0.0
+                phi = np.ones_like(u)
+                phi[nz] = -np.expm1(-u[nz]) / u[nz]
+                kernel[small_cL] = e_s * phi
+            large_cL = ~small_cL
+            if np.any(large_cL):
+                kernel[large_cL] = (ep[large_cL] - eq[large_cL]) / cL[large_cL]
+        s_minus_1 = rho * (L_a * L_a) * h_mix + (-z_a) * L_a * kernel
+        i_out = np.log1p(s_minus_1)
+        z_out = (z_a * w_z - rho * L_a * kernel) / (1.0 + s_minus_1)
+        if scalar:
+            return float(i_out), float(z_out)
+        return i_out, z_out
+
+    # Overflow-safe fallback when some xp = -p*L > 500.
+    z_a, L_a, p_a, q_a = np.broadcast_arrays(z_a, L_a, p_a, q_a)
+    c = q_a - p_a
+    xp = -p_a * L_a
+    cL = c * L_a
+    safe = xp <= 500.0
+    i_out = np.empty_like(xp)
+    z_out = np.empty_like(xp)
+    if np.any(safe):
+        i_out[safe], z_out[safe] = piece(z_a[safe], L_a[safe], p_a[safe], q_a[safe])
+    big = ~safe
+    if np.any(big):
+        zb, pb, qb, xpb, cLb, cb = z_a[big], p_a[big], q_a[big], xp[big], cL[big], c[big]
+        qz = qb - zb
+        ecl = np.exp(-cLb)
+        num = qz + (zb - pb) * ecl
+        zero = (qz == 0.0) & (zb == 0.0)
+        cb_safe = np.where(cb > 0.0, cb, 1.0)
+        num_safe = np.where(num > 0.0, num, 1.0)
+        i_out[big] = np.where(zero, 0.0, xpb + np.log(num_safe / cb_safe))
+        z_out[big] = np.where(zero, 0.0, (pb * qz + qb * (zb - pb) * ecl) / num_safe)
+    if scalar:
+        return float(i_out), float(z_out)
+    return i_out, z_out
 
 
 def Hcum(th, T, D, lag=LAG):
@@ -146,14 +273,28 @@
     th[[8, 9, 10]] = [0.3, 0.4, 0.2]
     one = {"s0": np.array([18.0]), "s1": np.array([45.0])}
     g, rho = np.exp(th[2]), np.exp(th[3])
-    per = [(70 - LAG - 45, roots(g, rho), 1.0), (45 - 18, roots(g * np.exp(0.4), rho * np.exp(0.2)), np.exp(0.3)), (18.0, roots(g, rho), 1.0)]
+    # Integrate Riccati ODE directly from (g, rho) with literal lag 5.0 (independent of roots() and LAG).
+    per = [(70.0 - 5.0 - 45.0, g, rho, 1.0), (45.0 - 18.0, g * np.exp(0.4), rho * np.exp(0.2), np.exp(0.3)), (18.0, g, rho, 1.0)]
     z, tot = 0.0, 0.0
-    for L, (p, q), r in per:
-        s = solve_ivp(lambda u, y: [(y[0] - p) * (y[0] - q), -r * y[0]], (0, L), [z, 0.0], rtol=1e-11, atol=1e-14)
+    for L, gp, rhop, r in per:
+        s = solve_ivp(lambda u, y, gp=gp, rhop=rhop, r=r: [y[0] * y[0] + gp * y[0] - rhop, -r * y[0]],
+                      (0.0, L), [z, 0.0], method="DOP853", rtol=1e-12, atol=1e-14)
         z, tot = s.y[0, -1], tot + s.y[1, -1]
     closed = float(Hcum(th, np.array([70.0]), one)[0])
     ok.append(abs(closed / tot - 1) < 1e-6)
-    print(f"selftest (a): closed form {closed:.9e} ; differential equation {tot:.9e} ; relative error {abs(closed / tot - 1):.1e}")
+    # Cancellation & boundary controls for roots() and piece() as rho -> 0 across negative, zero, positive g.
+    stab_ok = True
+    for g_chk in (-0.5, 0.0, 1e-8, 0.088, 0.5):
+        for rho_chk in (0.0, 1e-30, 1e-18, 1e-12, 1e-6):
+            p_c, q_c = roots(g_chk, rho_chk)
+            i_c, z_c = piece(0.0, 65.0, p_c, q_c)
+            stab_ok &= (p_c <= 0.0 <= q_c) and np.isfinite(i_c) and np.isfinite(z_c)
+            if rho_chk == 0.0:
+                stab_ok &= (i_c == 0.0 and z_c == 0.0)
+            else:
+                stab_ok &= abs((-p_c * q_c) / rho_chk - 1.0) < 1e-14
+    ok.append(stab_ok)
+    print(f"selftest (a): closed form {closed:.9e} ; differential equation {tot:.9e} ; relative error {abs(closed / tot - 1):.1e} ; stability {stab_ok}")
 
     rng = np.random.default_rng(53)
     n = 40000
```

### 3.3 Drop-In Replacement Functions (`roots`, `_exp_and_h2`, `piece`)

```python
def roots(g, rho):
    """Roots p <= 0 <= q of z^2 + g*z - rho = 0 (rho >= 0), free of catastrophic cancellation."""
    g_arr = np.asarray(g, dtype=float)
    rho_arr = np.asarray(rho, dtype=float)
    rho_pos = np.maximum(rho_arr, 0.0)
    scale = np.maximum(np.abs(g_arr), np.sqrt(rho_pos))
    use_hypot = (scale > 1e150) | ((scale > 0.0) & (scale < 1e-150))
    d = np.where(
        use_hypot,
        np.hypot(g_arr, 2.0 * np.sqrt(rho_pos)),
        np.sqrt(g_arr * g_arr + 4.0 * rho_pos),
    )
    # Sign-matching conjugate quadratic form: avoids cancellation for both g >= 0 and g < 0.
    s_pos = g_arr + d
    s_neg = d - g_arr
    p_pos = -0.5 * s_pos
    q_pos = np.where(s_pos > 0.0, 2.0 * rho_arr / np.where(s_pos > 0.0, s_pos, 1.0), 0.0)
    q_neg = 0.5 * s_neg
    p_neg = np.where(s_neg > 0.0, -2.0 * rho_arr / np.where(s_neg > 0.0, s_neg, 1.0), 0.0)
    p = np.where(g_arr >= 0.0, p_pos, p_neg)
    q = np.where(g_arr >= 0.0, q_pos, q_neg)
    if np.ndim(g) == 0 and np.ndim(rho) == 0:
        return float(p), float(q)
    return p, q


def _exp_and_h2(x):
    """Return (exp(x), (exp(x) - 1 - x) / x^2) without small-x cancellation or redundant exp()."""
    x = np.asarray(x, dtype=float)
    ax = np.abs(x)
    if np.all(ax < 0.02):
        h = 0.5 + x * (
            1.0 / 6.0 + x * (
                1.0 / 24.0 + x * (
                    1.0 / 120.0 + x * (
                        1.0 / 720.0 + x * (1.0 / 5040.0 + x / 40320.0)
                    )
                )
            )
        )
        return 1.0 + x + (x * x) * h, h
    if np.all(ax >= 0.5):
        ex = np.exp(x)
        return ex, (ex - 1.0 - x) / (x * x)
    ex = np.exp(x)
    small = ax < 0.5
    h = np.empty_like(x)
    if np.any(small):
        xs = x[small]
        t = 1.0 / 87178291200.0
        for denom in (
            6227020800.0, 479001600.0, 39916800.0, 3628800.0, 362880.0,
            40320.0, 5040.0, 720.0, 120.0, 24.0, 6.0, 2.0,
        ):
            t = 1.0 / denom + xs * t
        h[small] = t
    large = ~small
    if np.any(large):
        xl = x[large]
        h[large] = (ex[large] - 1.0 - xl) / (xl * xl)
    return ex, h


def piece(z, L, p, q):
    """One period of length L read backwards from end value z: integral of (-z) and the value at its start."""
    scalar = np.ndim(z) == 0 and np.ndim(L) == 0 and np.ndim(p) == 0 and np.ndim(q) == 0
    z_a, L_a = np.broadcast_arrays(np.asarray(z, dtype=float), np.asarray(L, dtype=float))
    p_a = np.asarray(p, dtype=float)
    q_a = np.asarray(q, dtype=float)
    c = q_a - p_a
    rho = -p_a * q_a
    xp = -p_a * L_a
    xq = -q_a * L_a
    cL = c * L_a

    # Cancellation-free form for xp <= 500 (every term in s_minus_1 is >= 0 for p <= 0 <= q, z <= 0, L >= 0).
    if not np.any(xp > 500.0):
        ep, hp = _exp_and_h2(xp)
        eq, hq = _exp_and_h2(xq)
        if np.ndim(c) == 0:
            if c > 0.0:
                inv_c = 1.0 / float(c)
                h_mix = ((-p_a) * hp + q_a * hq) * inv_c
                w_z = (q_a * eq + (-p_a) * ep) * inv_c
            else:
                h_mix = 0.5
                w_z = 1.0
        else:
            c_pos = c > 0.0
            c_safe = np.where(c_pos, c, 1.0)
            h_mix = np.where(c_pos, ((-p_a) * hp + q_a * hq) / c_safe, 0.5)
            w_z = np.where(c_pos, (q_a * eq + (-p_a) * ep) / c_safe, 1.0)
        if np.all(cL >= 0.5):
            kernel = (ep - eq) / cL
        else:
            small_cL = cL < 0.5
            kernel = np.empty_like(cL)
            if np.any(small_cL):
                u = cL[small_cL]
                e_s = ep[small_cL]
                nz = u != 0.0
                phi = np.ones_like(u)
                phi[nz] = -np.expm1(-u[nz]) / u[nz]
                kernel[small_cL] = e_s * phi
            large_cL = ~small_cL
            if np.any(large_cL):
                kernel[large_cL] = (ep[large_cL] - eq[large_cL]) / cL[large_cL]
        s_minus_1 = rho * (L_a * L_a) * h_mix + (-z_a) * L_a * kernel
        i_out = np.log1p(s_minus_1)
        z_out = (z_a * w_z - rho * L_a * kernel) / (1.0 + s_minus_1)
        if scalar:
            return float(i_out), float(z_out)
        return i_out, z_out

    # Overflow-safe fallback when some xp = -p*L > 500.
    z_a, L_a, p_a, q_a = np.broadcast_arrays(z_a, L_a, p_a, q_a)
    c = q_a - p_a
    xp = -p_a * L_a
    cL = c * L_a
    safe = xp <= 500.0
    i_out = np.empty_like(xp)
    z_out = np.empty_like(xp)
    if np.any(safe):
        i_out[safe], z_out[safe] = piece(z_a[safe], L_a[safe], p_a[safe], q_a[safe])
    big = ~safe
    if np.any(big):
        zb, pb, qb, xpb, cLb, cb = z_a[big], p_a[big], q_a[big], xp[big], cL[big], c[big]
        qz = qb - zb
        ecl = np.exp(-cLb)
        num = qz + (zb - pb) * ecl
        zero = (qz == 0.0) & (zb == 0.0)
        cb_safe = np.where(cb > 0.0, cb, 1.0)
        num_safe = np.where(num > 0.0, num, 1.0)
        i_out[big] = np.where(zero, 0.0, xpb + np.log(num_safe / cb_safe))
        z_out[big] = np.where(zero, 0.0, (pb * qz + qb * (zb - pb) * ecl) / num_safe)
    if scalar:
        return float(i_out), float(z_out)
    return i_out, z_out
```

### 3.4 Before-vs-After Verification Tables (`sim/cell_level_model.py`)

#### 40-Point $(g, \rho)$ Precision Grid ($L = 65$, $z = 0$) vs 100-Digit `mpmath` & Tight `DOP853` (`rtol=1e-13, atol=1e-30, max_step=0.2`)

Cross-check of reference precision: 60-digit `decimal.Decimal.from_float` vs 100-digit `mpmath` agreed to `<= 1.465e-32` across all 40 points. Tight `DOP853` agreed with 100-digit `mpmath` to `<= 1.974e-14` across all 40 points. Patched `roots` + `piece` emitted **0 warnings** and **0 `NaN`s** (`40/40` finite, max `p` err `1.542e-16`, max `q` err `1.868e-16`, max `I` err `8.695e-16`, max `z` err `6.133e-16`, max vs tight `DOP853` `1.988e-14`):

| $g$ | $\rho$ | Orig `p` err | Orig `q` err | Orig `I` err | Roots-only `I` err | Patched `p` err | Patched `q` err | Patched `I` err (`mpmath`) | Patched vs `DOP853` |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `-5.0e-01` | `0.0e+00` | `0.00e+00` | `0.00e+00` | `0.00e+00` | `0.00e+00` | `0.00e+00` | `0.00e+00` | **`0.00e+00`** | `0.00e+00` |
| `-5.0e-01` | `1.0e-30` | `1.00e+00` | `4.00e-30` | `1.00e+00` | `3.17e-02` | `4.00e-30` | `4.00e-30` | **`2.31e-17`** | `8.90e-16` |
| `-5.0e-01` | `1.0e-18` | `1.00e+00` | `4.00e-18` | `1.00e+00` | `3.17e-02` | `4.00e-18` | `4.00e-18` | **`2.86e-16`** | `7.83e-16` |
| `-5.0e-01` | `1.0e-12` | `5.63e-06` | `8.85e-17` | `6.51e-06` | `7.02e-07` | `8.20e-18` | `8.85e-17` | **`3.64e-17`** | `1.03e-15` |
| `-5.0e-01` | `1.0e-08` | `6.16e-10` | `2.46e-17` | `5.43e-10` | `9.21e-11` | `6.95e-17` | `2.46e-17` | **`3.02e-16`** | `6.72e-16` |
| `-5.0e-01` | `1.0e-04` | `1.36e-13` | `5.42e-17` | `1.47e-13` | `6.75e-15` | `2.80e-18` | `5.42e-17` | **`2.77e-16`** | `6.89e-16` |
| `-5.0e-01` | `1.0e-02` | `7.78e-16` | `2.88e-17` | `7.94e-16` | `6.28e-17` | `5.72e-17` | `2.88e-17` | **`6.28e-17`** | `0.00e+00` |
| `-5.0e-01` | `1.0e+00` | `1.15e-17` | `6.99e-18` | `3.99e-17` | `3.99e-17` | `1.15e-17` | `6.99e-18` | **`3.99e-17`** | `5.94e-15` |
| `+0.0e+00` | `0.0e+00` | `0.00e+00` | `0.00e+00` | **`NaN`** | **`NaN`** | `0.00e+00` | `0.00e+00` | **`0.00e+00`** | `0.00e+00` |
| `+0.0e+00` | `1.0e-30` | `3.60e-17` | `3.60e-17` | `2.80e+10` | `2.80e+10` | `3.60e-17` | `3.60e-17` | **`2.79e-17`** | `4.42e-15` |
| `+0.0e+00` | `1.0e-18` | `2.65e-17` | `2.65e-17` | `2.61e-02` | `2.61e-02` | `2.65e-17` | `2.65e-17` | **`1.56e-16`** | `1.87e-16` |
| `+0.0e+00` | `1.0e-12` | `3.52e-17` | `3.52e-17` | `1.72e-08` | `1.72e-08` | `3.52e-17` | `3.52e-17` | **`2.11e-16`** | `3.92e-16` |
| `+0.0e+00` | `1.0e-08` | `3.75e-17` | `3.75e-17` | `2.58e-12` | `2.58e-12` | `3.75e-17` | `9.81e-17` | **`4.11e-17`** | `0.00e+00` |
| `+0.0e+00` | `1.0e-04` | `3.14e-18` | `3.14e-18` | `1.90e-16` | `1.90e-16` | `3.14e-18` | `3.14e-18` | **`3.71e-16`** | `1.40e-16` |
| `+0.0e+00` | `1.0e-02` | `4.51e-17` | `4.51e-17` | `3.49e-17` | `3.49e-17` | `4.51e-17` | `9.37e-17` | **`3.49e-17`** | `6.12e-16` |
| `+0.0e+00` | `1.0e+00` | `0.00e+00` | `0.00e+00` | `2.90e-17` | `2.90e-17` | `0.00e+00` | `0.00e+00` | **`2.90e-17`** | `0.00e+00` |
| `+1.0e-08` | `0.0e+00` | `0.00e+00` | `0.00e+00` | **`NaN`** | **`NaN`** | `0.00e+00` | `0.00e+00` | **`0.00e+00`** | `0.00e+00` |
| `+1.0e-08` | `1.0e-30` | `7.38e-17` | `8.89e-04` | `4.26e+10` | `9.92e+09` | `7.38e-17` | `1.12e-16` | **`1.91e-17`** | `1.70e-16` |
| `+1.0e-08` | `1.0e-18` | `5.56e-17` | `5.67e-15` | `3.69e-02` | `3.69e-02` | `5.56e-17` | `7.17e-17` | **`6.75e-17`** | `3.73e-16` |
| `+1.0e-08` | `1.0e-12` | `1.37e-18` | `9.78e-17` | `1.22e-08` | `1.22e-08` | `1.37e-18` | `9.78e-17` | **`1.81e-16`** | `0.00e+00` |
| `+1.0e-08` | `1.0e-08` | `7.36e-18` | `5.91e-17` | `4.18e-12` | `4.18e-12` | `7.36e-18` | `5.91e-17` | **`1.88e-16`** | `3.21e-16` |
| `+1.0e-08` | `1.0e-04` | `1.54e-16` | `1.33e-17` | `4.53e-16` | `4.53e-16` | `1.54e-16` | `1.87e-16` | **`1.08e-16`** | `1.40e-16` |
| `+1.0e-08` | `1.0e-02` | `1.21e-16` | `6.84e-17` | `2.12e-16` | `2.12e-16` | `1.21e-16` | `7.04e-17` | **`2.12e-16`** | `1.07e-15` |
| `+1.0e-08` | `1.0e+00` | `4.29e-17` | `1.79e-17` | `7.17e-17` | `7.17e-17` | `4.29e-17` | `1.79e-17` | **`7.17e-17`** | `8.18e-15` |
| `+8.8e-02` | `0.0e+00` | `0.00e+00` | `0.00e+00` | **`NaN`** | **`NaN`** | `0.00e+00` | `0.00e+00` | **`0.00e+00`** | `0.00e+00` |
| `+8.8e-02` | `1.0e-30` | `1.29e-28` | `1.00e+00` | **`NaN`** | `1.00e+00` | `1.29e-28` | `2.44e-17` | **`8.05e-17`** | `1.49e-16` |
| `+8.8e-02` | `1.0e-18` | `2.86e-17` | `2.21e-01` | `2.23e-01` | `8.14e-03` | `2.86e-17` | `1.56e-17` | **`2.58e-17`** | `8.19e-16` |
| `+8.8e-02` | `1.0e-12` | `4.66e-17` | `2.49e-07` | `2.45e-07` | `8.82e-09` | `4.66e-17` | `9.51e-17` | **`4.45e-16`** | `8.59e-16` |
| `+8.8e-02` | `1.0e-08` | `1.06e-17` | `8.18e-12` | `6.98e-12` | `5.63e-14` | `1.06e-17` | `2.21e-17` | **`2.77e-18`** | `7.04e-16` |
| `+8.8e-02` | `1.0e-04` | `2.26e-17` | `4.39e-15` | `2.33e-15` | `1.24e-16` | `2.26e-17` | `5.76e-17` | **`1.52e-16`** | `1.38e-16` |
| `+8.8e-02` | `1.0e-02` | `7.83e-17` | `2.87e-17` | `1.83e-16` | `1.83e-16` | `7.83e-17` | `2.87e-17` | **`1.83e-16`** | `4.06e-16` |
| `+8.8e-02` | `1.0e+00` | `9.31e-17` | `1.46e-17` | `3.95e-17` | `3.95e-17` | `9.31e-17` | `1.01e-16` | **`3.95e-17`** | `1.69e-15` |
| `+5.0e-01` | `0.0e+00` | `0.00e+00` | `0.00e+00` | **`NaN`** | **`NaN`** | `0.00e+00` | `0.00e+00` | **`0.00e+00`** | `0.00e+00` |
| `+5.0e-01` | `1.0e-30` | `4.00e-30` | `1.00e+00` | **`NaN`** | `1.00e+00` | `4.00e-30` | `4.00e-30` | **`1.43e-16`** | `1.99e-14` |
| `+5.0e-01` | `1.0e-18` | `4.00e-18` | `1.00e+00` | **`NaN`** | `2.59e-12` | `4.00e-18` | `4.00e-18` | **`2.82e-18`** | `1.73e-14` |
| `+5.0e-01` | `1.0e-12` | `8.85e-17` | `5.63e-06` | `8.99e-07` | `8.69e-16` | `8.85e-17` | `8.20e-18` | **`8.69e-16`** | `5.68e-16` |
| `+5.0e-01` | `1.0e-08` | `2.46e-17` | `6.16e-10` | `3.98e-11` | `1.95e-16` | `2.46e-17` | `6.95e-17` | **`1.95e-16`** | `1.15e-16` |
| `+5.0e-01` | `1.0e-04` | `5.42e-17` | `1.36e-13` | `5.58e-15` | `3.40e-17` | `5.42e-17` | `2.80e-18` | **`3.40e-17`** | `2.88e-16` |
| `+5.0e-01` | `1.0e-02` | `2.88e-17` | `7.78e-16` | `2.50e-17` | `9.18e-17` | `2.88e-17` | `5.72e-17` | **`9.18e-17`** | `1.05e-15` |
| `+5.0e-01` | `1.0e+00` | `6.99e-18` | `1.15e-17` | `1.27e-17` | `1.27e-17` | `6.99e-18` | `1.15e-17` | **`1.27e-17`** | `8.64e-16` |

#### B4 Edge Cases, `fit()` Box Corners, and Published E17 C2 MLE Backward Compatibility (`vector` & `scalar T`)

All 20 cases matched `scalar T == vector T` identically (`max_diff = 0.0`, `0` warnings). Note on B4's `1.66e-04` figure at `fit_bound_rho_em29_5_g059` (`g = 0.59, rho = exp(-29.5), T = 70`): against 100-digit `mpmath` (`9.905315394117284`), the original script's true `Hcum` error is `7.570e-06` (`q` error `7.499e-05`, and `6.997e-05` in `Hcum` at `T = 50`), while B4's fixed-`atol=1e-14` `DOP853` reference (`9.9037475162`) itself carried `1.583e-04` initial-step error amplified by $e^{0.59 \times 65}$; tight `DOP853 (atol=1e-30)` gives `9.905315394117242` (`4.24e-15` vs `mpmath`). Patched `Hcum` reduces both `T = 50` and `T = 70` `fit()`-box errors to `1.63e-15` and `4.72e-16`!

| Case | $g$ | $\rho$ | 100-digit `mpmath` `Hcum` | Orig `Hcum` rel err | Patched `Hcum` rel err | Orig vs Patched diff |
|---|---:|---:|---:|---:|---:|---:|
| `E17_C2_MLE_never` | `0.087` | `4.430e-06` | `1.515187e-01` | `2.95e-15` | **`2.07e-16`** | `2.75e-15` |
| `E17_C2_MLE_smoker` | `0.087` | `4.430e-06` | `2.460932e-01` | `8.64e-15` | **`7.23e-16`** | `9.36e-15` |
| `std_3period_smoker` | `0.12` | `1.000e-06` | `6.030308e-01` | `3.44e-13` | **`9.27e-16`** | `3.43e-13` |
| `never_smoker` | `0.12` | `1.000e-06` | `1.560904e-01` | `5.07e-13` | **`1.86e-15`** | `5.05e-13` |
| `current_smoker` | `0.12` | `1.000e-06` | `1.110056e+00` | `4.07e-13` | **`1.84e-16`** | `4.08e-13` |
| `T_lt_LAG` | `0.12` | `1.000e-06` | `0.000000e+00` | `0.00e+00` | **`0.00e+00`** | `0.00e+00` |
| `T_eq_LAG` | `0.12` | `1.000e-06` | `0.000000e+00` | `0.00e+00` | **`0.00e+00`** | `0.00e+00` |
| `T_eq_s0_plus_LAG` | `0.12` | `1.000e-06` | `1.116493e-03` | `6.75e-13` | **`1.10e-15`** | `6.74e-13` |
| `T_eq_s1_plus_LAG` | `0.12` | `1.000e-06` | `9.504807e-02` | `6.06e-13` | **`7.99e-16`** | `6.07e-13` |
| `zero_duration_smoke` | `0.12` | `1.000e-06` | `1.560904e-01` | `5.04e-13` | **`1.68e-15`** | `5.02e-13` |
| `smoke_from_birth` | `0.12` | `1.000e-06` | `1.059979e+00` | `3.40e-13` | **`9.82e-16`** | `3.39e-13` |
| `near_zero_g_1e-4` | `0.0001` | `1.000e-06` | `2.650668e-03` | `5.55e-14` | **`2.90e-16`** | `5.58e-14` |
| `near_zero_g_1e-8` | `1e-08` | `1.000e-06` | `2.643569e-03` | `5.05e-14` | **`6.27e-16`** | `4.99e-14` |
| `near_zero_g_1e-12` | `1e-12` | `1.000e-06` | `2.643568e-03` | `2.92e-14` | **`5.25e-16`** | `2.97e-14` |
| `low_rho_1e-10` | `0.12` | `1.000e-10` | `8.108388e-05` | `5.92e-09` | **`5.32e-16`** | `5.92e-09` |
| `fit_bound_rho_em29_5_g059` | `0.59` | `1.543e-13` | `9.905315e+00` | `7.57e-06` | **`4.72e-16`** | `7.57e-06` |
| `fit_bound_max_g0799_em29_99` | `0.799` | `9.452e-14` | `2.239379e+01` | `2.03e-07` | **`1.02e-16`** | `2.03e-07` |
| `tiny_rho_1e-16_g05` | `0.5` | `1.000e-16` | `5.076456e-02` | `1.64e-01` | **`2.20e-15`** | `1.96e-01` |
| `tiny_rho_1e-18_g05` | `0.5` | `1.000e-18` | `5.206161e-04` | **`NaN`** | **`1.25e-15`** | `N/A (orig NaN)` |
| `tiny_rho_1e-30_g05` | `0.5` | `1.000e-30` | `5.207516e-16` | **`NaN`** | **`2.42e-15`** | `N/A (orig NaN)` |

#### Synthetic Cohort Backward Compatibility (E17 C2 MLE, $n = 2,000$) & `cell_level_unit_check.py` Verification

- **E17 C2 MLE (`g=0.087, rho=4.43e-6, e2=0.227, m=0.402, p=0.284, b=0.77, s=2.3`) on synthetic $n = 2,000$ cohort:**
  - `Hcum`: `max_rel_diff = 1.350e-13` (single-point E17 C2 never-smoker `2.75e-15`, smoker `9.36e-15`; larger tail differences on young low-hazard individuals come from removing original `q` cancellation).
  - `hazard`: `max_rel_diff = 5.641e-11` (amplified by finite-difference `2*EPS = 0.02` on original `q` jitter).
  - `cumrate`: `max_rel_diff = 1.033e-12`; `contrib`: `max_rel_diff = 6.021e-12`.
- **`sim/cell_level_unit_check.py` against scratch patched `cell_level_model.py` (no `/mnt/data` access):**
  - Import and `m4.contrib` per-year scaling (`-e * ln(10)`): verified sandbox import (`True`), `max_err = 4.441e-16`.
  - Head-to-head `cell_level_unit_check.py --selftest` (`n = 1,000`, seed `53`, unmodified `fit()`, `cumrate()`, `contrib()`, `true[[0,1,9]] = [0.4, 0.9, 0.35]`):
    - **Original (`rc = 0`, `208.84s` at `nice 19`):** `selftest (a) rel = 4.3e-11`; `selftest (b) (508 events): g 0.118 ; e2 0.335 ; C2-C1 +29.1, C2-C3 +36.0` -> **`SELFTEST PASS`**.
    - **Patched (`rc = 0`, `951.71s` at `nice 19`):** `selftest (a) rel = 1.3e-11 ; stability True`; `selftest (b) (508 events): g 0.118 ; e2 0.335 ; C2-C1 +29.0, C2-C3 +36.0` -> **`SELFTEST PASS`**.
- **Planted faults caught directly by hardened `selftest (a)`:** `F1a` (sign flip of `g` in `roots`, previously missed by `(a)` -> **CAUGHT**, `rel = 1.0e+00`), `F2a` (**CAUGHT**, `0.73`), `F2b` (**CAUGHT**, `0.035`), `F2c` (**CAUGHT**, `0.010`), `F3` (zero `LAG`, previously missed by both `(a)` and `(b)` -> **CAUGHT**, `0.55`).

#### Engineering Option Note (Runtime Trade-Off)

Benchmarking a single `contrib()` call on $n = 40,000$ subjects gave `0.445s` (original) vs `1.117s` (full `roots` + `piece` patch, `2.51x`). For downstream scripts that only need `fit()`-box and positive-$g$ root stability with zero runtime overhead (`1.0x`), applying **only the `roots()` hunk** (lines 38–60 of the diff) eliminates `fit()`-box cancellation (`7.50e-05 -> 1.38e-16`) and `rho = 1e-16` / `1e-18` errors at $g = 0.5$, while leaving `piece()`'s $\rho = 0$ `NaN` (`4/40` grid points) and extreme $\rho = 10^{-30}$ cancellation unresolved. The full `roots` + `piece` diff above eliminates all `40/40` grid defects to `< 1e-15` with $C^\infty$-smooth BFGS gradients.
