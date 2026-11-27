#!/usr/bin/env bash
# Light continuous check (docs/AMELIORATIONS-VUE-GLOBALE.md 4.4): every fast self-test, the workflow syntax, the ledger. About 30 s.
#   tools/check_all.sh
# Slow self-tests (cell_level_model, cell_fast_fit, the preflights) are not run here; run them by hand before a release.
set -u
cd "$(dirname "$0")/.."
fail=0
run() { if out=$("$@" 2>&1); then printf 'ok    %s\n' "$*"; else printf 'FAIL  %s\n%s\n' "$*" "$(printf '%s' "$out" | tail -5)"; fail=1; fi; }
selftest() { out=$(python3 -P "$1" --selftest 2>&1) || return 1; last=$(printf '%s\n' "$out" | grep -v '^[[:space:]]*$' | tail -1); case "$last" in *FAIL*) return 1;; *PASS*) return 0;; *) return 1;; esac; }
for f in ${CHECK_FILES:-sim/targets.py sim/pirie_agestop_check.py sim/checkpoint.py sim/s3_survival_aspirin.py sim/s3_round2.py sim/gt7_*.py}; do
  run selftest "$f"
done
run node -e "const s=require('fs').readFileSync('.claude/workflows/gt7-mechanism-loop.js','utf8'); new Function('args','agent','pipeline','phase','log','return (async()=>{'+s.replace(/^export const meta/m,'const meta')+'})')"
run sh -c "python3 sim/check_ledger.py | grep -q 'VERDICT: ACCEPTED'"
[ $fail -eq 0 ] && echo "ALL CHECKS PASS" || { echo "SOME CHECKS FAILED"; exit 1; }
