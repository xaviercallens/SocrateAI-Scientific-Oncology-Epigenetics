"""Checkpointing for long simulation runs (LL-7).

Each finished unit of work (a simulated world, a fit, a bootstrap draw) is appended to a JSON-lines file with an
fsync, keyed by a string that identifies it (kind, index, seed). A rerun after a crash skips the keys already
present, so the same seeds give the same numbers and nothing is recomputed. Use it for the cheap, deterministic
raw results only; the verdict and the log are produced at the end from the full set.

    ck = Checkpoint("results/checkpoints/e48.jsonl", meta={"script": "sim/e48.py", "seed": 4750})
    todo = [j for j in jobs if ck.key(j) not in ck]            # skip finished work
    for r in pool.imap_unordered(work, todo): ck.add(ck.key(r), r)   # parent process only: one writer
    results = [ck[ck.key(j)] for j in jobs]                    # complete set, in job order

A torn last line (killed during a write) is ignored on load. A meta mismatch (other script, seed or design)
refuses to resume: stale checkpoints cannot leak into a new run. Selftest: python3 sim/checkpoint.py --selftest
"""
import json, os, sys, tempfile
from pathlib import Path


class Checkpoint:
    def __init__(self, path, meta=None):
        self.path, self.meta, self.data = Path(path), meta or {}, {}
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if self.path.exists():
            if self.path.stat().st_size and not self.path.read_bytes().endswith(b"\n"):
                with open(self.path, "a") as f: f.write("\n")      # close a torn last line so the next record is intact
            for n, line in enumerate(self.path.read_text().splitlines()):
                try:
                    rec = json.loads(line)
                except json.JSONDecodeError:
                    continue                      # torn write from a crash: that unit is simply redone
                if n == 0 and "meta" in rec:
                    if rec["meta"] != self.meta:
                        raise SystemExit(f"{self.path}: meta differs ({rec['meta']} != {self.meta}); refusing to resume")
                    continue
                self.data[rec["k"]] = rec["v"]
        else:
            self._write({"meta": self.meta})

    def _write(self, rec):
        with open(self.path, "a") as f:
            f.write(json.dumps(rec) + "\n")
            f.flush(); os.fsync(f.fileno())

    @staticmethod
    def key(job):
        return "|".join(str(x) for x in (job if isinstance(job, (tuple, list)) else (job,)))

    def add(self, k, v):
        if k not in self.data:
            self.data[k] = v
            self._write({"k": k, "v": v})

    def __contains__(self, k): return k in self.data
    def __getitem__(self, k): return self.data[k]
    def __len__(self): return len(self.data)


def selftest():
    d = Path(tempfile.mkdtemp()) / "c.jsonl"
    m = {"seed": 1}
    a = Checkpoint(d, m); a.add("w|0", [1.5]); a.add("w|1", [2.5])
    with open(d, "a") as f: f.write('{"k": "w|2", "v": [3')       # simulated crash mid-write
    b = Checkpoint(d, m)
    ok = [len(b) == 2, "w|1" in b, "w|2" not in b, b["w|0"] == [1.5]]
    b.add("w|2", [3.5]); ok.append(len(Checkpoint(d, m)) == 3)
    try: Checkpoint(d, {"seed": 2}); ok.append(False)
    except SystemExit: ok.append(True)
    ok.append(Checkpoint.key(("null", 7, 4749)) == "null|7|4749")
    print("PASS" if all(ok) else f"FAIL {ok}"); return all(ok)


if __name__ == "__main__":
    sys.exit(0 if "--selftest" in sys.argv and selftest() else 1)
