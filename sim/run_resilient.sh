#!/usr/bin/env bash
# Launch a long run so that a lost session, closed terminal or crash does not kill or lose it (LL-7).
#   sim/run_resilient.sh NAME MAX_RESTARTS -- command args...
# - setsid + nohup: survives the session; stdout/stderr go to results/NAME_stdout.txt
# - restarts the command up to MAX_RESTARTS times if it exits non-zero (scripts using sim/checkpoint.py resume
#   where they stopped; scripts without it restart from zero, so use it only for those)
# - writes results/NAME.status (started / restart n / done rc) and a heartbeat every 60 s for a new session to read
set -u
name=$1; max=$2; shift 3
cd "$(dirname "$0")/.."
out=results/${name}_stdout.txt; st=results/${name}.status
if [ -z "${RESILIENT_CHILD:-}" ]; then
  RESILIENT_CHILD=1 setsid nohup "$0" "$name" "$max" -- "$@" >/dev/null 2>&1 &
  echo "launched $name (supervisor pid $!); status: $st ; output: $out"; exit 0
fi
n=0
while :; do
  echo "$(date -Is) start attempt $n" >> "$st"
  ( while sleep 60; do echo "$(date -Is) heartbeat" > "$st.hb"; done ) & hb=$!
  "$@" >> "$out" 2>&1; rc=$?; kill $hb 2>/dev/null
  echo "$(date -Is) exit rc=$rc" >> "$st"
  [ $rc -eq 0 ] && break
  n=$((n+1)); [ $n -gt "$max" ] && { echo "$(date -Is) gave up" >> "$st"; break; }
done
