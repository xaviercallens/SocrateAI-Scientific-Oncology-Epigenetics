#!/bin/bash
# Compile OncoDSL (Core, Examples, Data) with Lean 4.34.1 and fail on any error or on sorryAx. Usage: lean/OncoDSL/check.sh
set -e
D=$(cd "$(dirname "$0")" && pwd); B=$(mktemp -d); mkdir -p $B/OncoDSL
export PATH=$HOME/.elan/bin:$PATH LEAN_PATH=$B
lean +leanprover/lean4:v4.34.1 -o $B/OncoDSL/Core.olean $D/Core.lean
out=$( (lean +leanprover/lean4:v4.34.1 $D/Examples.lean; lean +leanprover/lean4:v4.34.1 $D/Data.lean) 2>&1 )
echo "$out"
if echo "$out" | grep -qE "error[:(]|sorryAx"; then echo "ONCODSL: FAIL"; exit 1; fi
echo "ONCODSL: PASS (Core, Examples, Data compile; no sorryAx)"
