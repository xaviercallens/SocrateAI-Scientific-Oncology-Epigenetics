#!/usr/bin/env python3
"""Fetch and check the raw data files listed in manifest.psv (standard library only).

    python3 fetch.py DATA_ROOT [--only SOURCE] [--check-only] [--manifest FILE] [--pause SECONDS]
    python3 fetch.py --selftest

The manifest is pipe-separated with the header
    path|bytes|sha256|url|source|used_by|redistribution
and comment lines starting with '#'. `path` is relative to DATA_ROOT.

For each row:
  * the file is already in DATA_ROOT/path with the registered size and sha256: nothing is downloaded;
  * otherwise, when the `url` field holds a URL and --check-only is not given, the file is downloaded
    anonymously (User-Agent "elenchus-repro", one request at a time, a pause between requests) into
    DATA_ROOT/path.part, checked, and renamed only when size and sha256 match. A download that does
    not match is kept beside the target as path.mismatch; an existing file is never overwritten by a
    file that fails the check, and nothing is ever deleted;
  * a row whose `url` field is not a URL (for instance "origin not recorded") is never downloaded; when
    its file is absent it is reported as "to obtain by hand" with that text as the note.
When two rows have the same sha256 and one is already verified on disk, the other is copied from it.

URL forms understood: http(s)://, ftp://, file://, and
    gitlfs+https://raw.githubusercontent.com/OWNER/REPO/REF/PATH
for a file kept as a Git-LFS pointer in a GitHub repository: the pointer is read, the LFS address is
taken from the .lfsconfig of the same repository and reference (GitHub's own LFS address when there is
none), and the object is asked for through the anonymous LFS batch interface.

Last line: `MANIFEST OK` or `MANIFEST INCOMPLETE (n missing, m mismatched)`. Exit status 0 or 1.
`--check-only` downloads nothing. `--only SOURCE` keeps the rows whose source field equals SOURCE.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

UA = "elenchus-repro"
HEADER = ["path", "bytes", "sha256", "url", "source", "used_by", "redistribution"]
URL_RE = re.compile(r"^(https?|ftp|file|gitlfs\+https)://", re.I)
CHUNK = 1 << 20
TIMEOUT = 120


def read_manifest(path: Path) -> list[dict]:
    rows, header_seen = [], False
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.startswith("#"):
            continue
        f = line.split("|")
        if not header_seen:
            if f != HEADER:
                raise SystemExit(f"{path}:{n}: header must be {'|'.join(HEADER)}")
            header_seen = True
            continue
        if len(f) != len(HEADER):
            raise SystemExit(f"{path}:{n}: {len(f)} fields, {len(HEADER)} expected")
        r = dict(zip(HEADER, f))
        p = Path(r["path"])
        if p.is_absolute() or ".." in p.parts or not r["path"]:
            raise SystemExit(f"{path}:{n}: path must be relative and stay inside the data root: {r['path']!r}")
        if not re.fullmatch(r"[0-9a-f]{64}", r["sha256"]) or not r["bytes"].isdigit():
            raise SystemExit(f"{path}:{n}: bad size or sha256")
        r["bytes"] = int(r["bytes"])
        rows.append(r)
    if not header_seen:
        raise SystemExit(f"{path}: no header line")
    return rows


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(CHUNK), b""):
            h.update(chunk)
    return h.hexdigest()


def state_of(p: Path, row: dict) -> str:
    """'absent', 'ok', or a description of the mismatch."""
    if not p.is_file():
        return "absent"
    size = p.stat().st_size
    if size != row["bytes"]:
        return f"size {size} != {row['bytes']}"
    got = sha256_file(p)
    return "ok" if got == row["sha256"] else f"sha256 {got[:12]}... != {row['sha256'][:12]}..."


class Net:
    """One anonymous request at a time, with a pause between requests."""

    def __init__(self, pause: float):
        self.pause, self.last, self.requests = pause, 0.0, 0

    def open(self, url: str, data: bytes | None = None, headers: dict | None = None):
        wait = self.pause - (time.monotonic() - self.last)
        if self.requests and wait > 0 and not url.lower().startswith("file:"):
            time.sleep(wait)
        h = {"User-Agent": UA}
        h.update(headers or {})
        req = urllib.request.Request(url, data=data, headers=h)
        self.requests += 1
        try:
            return urllib.request.urlopen(req, timeout=TIMEOUT)
        finally:
            self.last = time.monotonic()

    def lfs_href(self, url: str, row: dict) -> tuple[str, dict]:
        """Resolve gitlfs+https://raw.githubusercontent.com/OWNER/REPO/REF/PATH to a download address."""
        plain = url[len("gitlfs+"):]
        m = re.match(r"^https://raw\.githubusercontent\.com/([^/]+)/([^/]+)/([^/]+)/(.+)$", plain)
        if not m:
            raise ValueError("gitlfs+ address must be a raw.githubusercontent.com address")
        owner, repo, ref, _ = m.groups()
        with self.open(plain) as r:
            pointer = r.read(4096).decode("utf-8", "replace")
        oid = re.search(r"^oid sha256:([0-9a-f]{64})$", pointer, re.M)
        size = re.search(r"^size (\d+)$", pointer, re.M)
        if not oid or not size:
            raise ValueError("not a Git-LFS pointer")
        if oid.group(1) != row["sha256"] or int(size.group(1)) != row["bytes"]:
            raise ValueError(f"the pointer now names another object ({oid.group(1)[:12]}..., {size.group(1)} bytes)")
        endpoint = f"https://github.com/{owner}/{repo}.git/info/lfs"
        try:
            with self.open(f"https://raw.githubusercontent.com/{owner}/{repo}/{ref}/.lfsconfig") as r:
                cfg = r.read(65536).decode("utf-8", "replace")
            u = re.search(r"^\s*url\s*=\s*(\S+)\s*$", cfg, re.M)
            if u:
                endpoint = u.group(1)
        except urllib.error.HTTPError:
            pass
        body = json.dumps({"operation": "download", "transfers": ["basic"],
                           "objects": [{"oid": row["sha256"], "size": row["bytes"]}]}).encode()
        with self.open(endpoint.rstrip("/") + "/objects/batch", data=body,
                       headers={"Accept": "application/vnd.git-lfs+json", "Content-Type": "application/vnd.git-lfs+json"}) as r:
            ans = json.load(r)
        obj = ans["objects"][0]
        if "actions" not in obj:
            raise ValueError("the LFS server gives no download address: " + json.dumps(obj.get("error", obj))[:200])
        act = obj["actions"]["download"]
        return act["href"], act.get("header", {}) or {}

    def download(self, row: dict, part: Path) -> None:
        url, headers = row["url"], {}
        if url.lower().startswith("gitlfs+"):
            url, headers = self.lfs_href(url, row)
        part.parent.mkdir(parents=True, exist_ok=True)
        with self.open(url, headers=headers) as r, open(part, "wb") as out:
            for chunk in iter(lambda: r.read(CHUNK), b""):
                out.write(chunk)


def unused(p: Path) -> Path:
    """p, or p with a number appended, whichever does not exist yet (nothing is overwritten or deleted)."""
    q, i = p, 1
    while q.exists():
        q = p.with_name(p.name + f".{i}")
        i += 1
    return q


def process(rows: list[dict], root: Path, check_only: bool, pause: float, out=sys.stdout) -> tuple[int, int, int]:
    """Returns (missing, mismatched, downloads). Prints one line per row and the final line."""
    net = Net(pause)
    verified: dict[str, Path] = {}          # sha256 -> a verified local file
    table, missing, mismatched, downloads = [], 0, 0, 0
    for row in rows:
        target = root / row["path"]
        has_url = bool(URL_RE.match(row["url"]))
        st = state_of(target, row)
        note = ""
        if st == "ok":
            status = "OK"
        elif check_only or not has_url:
            if st == "absent":
                status = "MISSING" if has_url else "TO OBTAIN BY HAND"
                note = "" if has_url else row["url"] or "no address in the manifest"
                missing += 1
            else:
                status, note = "MISMATCH", st + ("" if has_url else " ; to obtain by hand: " + (row["url"] or "no address in the manifest"))
                mismatched += 1
        else:
            part = unused(target.with_name(target.name + ".part"))
            try:
                if row["sha256"] in verified:
                    part.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(verified[row["sha256"]], part)
                    how = "copied from " + str(verified[row["sha256"]].relative_to(root))
                else:
                    net.download(row, part)
                    downloads += 1
                    how = "downloaded"
                got = state_of(part, row)
                if got == "ok":
                    if st != "absent":      # a local file that failed the check: kept under another name
                        os.replace(target, unused(target.with_name(target.name + ".previous")))
                    os.replace(part, target)
                    status, note = "OK", how
                else:
                    bad = unused(target.with_name(target.name + ".mismatch"))
                    os.replace(part, bad)
                    status, note = "MISMATCH", f"{how} file differs from the manifest ({got}); kept as {bad.name}"
                    mismatched += 1
            except Exception as e:  # noqa: BLE001 — every failure of one row is reported, the run goes on
                status, note = "MISSING", f"download failed: {type(e).__name__}: {e}"[:300]
                missing += 1
        if status == "OK":
            verified.setdefault(row["sha256"], target)
        table.append((status, row["bytes"], row["source"], row["path"], note))
    w = max([len(t[0]) for t in table] + [6])
    ws = max([len(t[2]) for t in table] + [6])
    print(f"{'status'.ljust(w)}  {'bytes':>12}  {'source'.ljust(ws)}  path", file=out)
    for status, size, source, path, note in table:
        print(f"{status.ljust(w)}  {size:>12}  {source.ljust(ws)}  {path}" + (f"    [{note}]" if note else ""), file=out)
    n_ok = sum(1 for t in table if t[0] == "OK")
    print(f"\n{len(table)} rows, {sum(t[1] for t in table)} bytes registered ; {n_ok} verified (size and sha256), "
          f"{missing} missing, {mismatched} mismatched ; {downloads} downloaded in this run"
          + (" (check only)" if check_only else ""), file=out)
    print("MANIFEST OK" if missing == 0 and mismatched == 0 else f"MANIFEST INCOMPLETE ({missing} missing, {mismatched} mismatched)", file=out)
    return missing, mismatched, downloads


def selftest() -> int:
    import io
    ok = {}
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        src, root = tmp / "src", tmp / "root"
        src.mkdir()
        files = {"a.txt": b"alpha\n" * 1000, "sub/b.bin": bytes(range(256)) * 50, "c.txt": b"gamma\n"}
        for name, data in files.items():
            (src / name).parent.mkdir(parents=True, exist_ok=True)
            (src / name).write_bytes(data)

        def line(name, data=None, url=None, sha=None, source="local"):
            data = files[name] if data is None else data
            url = (src / name).as_uri() if url is None else url
            return "|".join([name, str(len(data)), sha or hashlib.sha256(data).hexdigest(), url, source, "selftest.py", "not established"])

        def run(lines, **kw):
            man = tmp / "manifest.psv"
            man.write_text("# self-test manifest\n" + "|".join(HEADER) + "\n" + "\n".join(lines) + "\n", encoding="utf-8")
            buf = io.StringIO()
            res = process(read_manifest(man), root, kw.get("check_only", False), 0.0, out=buf)
            return res, buf.getvalue()

        good = [line("a.txt"), line("sub/b.bin"), line("c.txt", source="other")]
        # 1. check-only on an empty root: nothing is downloaded, everything is missing
        res, txt = run(good, check_only=True)
        ok["check-only downloads nothing"] = res == (3, 0, 0) and not root.exists() and txt.rstrip().endswith("MANIFEST INCOMPLETE (3 missing, 0 mismatched)")
        # 2. a plain run fetches the three files and ends OK
        res, txt = run(good)
        ok["fetch gives MANIFEST OK"] = res == (0, 0, 3) and txt.rstrip().endswith("MANIFEST OK") and \
            all((root / n).read_bytes() == d for n, d in files.items())
        # 3. a second run resumes: no download at all
        res, txt = run(good)
        ok["second run downloads nothing"] = res == (0, 0, 0) and txt.rstrip().endswith("MANIFEST OK")
        # 4. the manifest registers another checksum than the file served: mismatch, the good local copy of a.txt untouched
        wrong = hashlib.sha256(b"something else").hexdigest()
        res, txt = run([line("a.txt"), line("d.txt", data=files["c.txt"], url=(src / "c.txt").as_uri(), sha=wrong)])
        ok["mismatch is reported and kept aside"] = res == (0, 1, 1) and txt.rstrip().endswith("MANIFEST INCOMPLETE (0 missing, 1 mismatched)") \
            and not (root / "d.txt").exists() and (root / "d.txt.mismatch").read_bytes() == files["c.txt"]
        # 5. a local file that was altered is a mismatch under --check-only, and is repaired (old copy kept) by a plain run
        (root / "c.txt").write_bytes(b"altered\n")
        res, txt = run(good, check_only=True)
        ok["altered local file is a mismatch"] = res == (0, 1, 0) and "MISMATCH" in txt
        res, txt = run(good)
        ok["altered local file is replaced, old copy kept"] = res == (0, 0, 1) and (root / "c.txt").read_bytes() == files["c.txt"] \
            and (root / "c.txt.previous").read_bytes() == b"altered\n"
        # 6. the source does not exist: missing ; a row without address: to obtain by hand, with its note
        res, txt = run([line("a.txt"), line("e.txt", data=b"x", url=(src / "nowhere.txt").as_uri()),
                        line("f.txt", data=b"y", url="origin not recorded")])
        ok["missing source and row without address"] = res == (2, 0, 0) and "TO OBTAIN BY HAND" in txt and "[origin not recorded]" in txt \
            and "download failed" in txt and txt.rstrip().endswith("MANIFEST INCOMPLETE (2 missing, 0 mismatched)")
        # 7. two rows with the same content: the second is copied, not downloaded
        res, txt = run([line("a.txt"), "|".join(["copy/a2.txt"] + line("a.txt").split("|")[1:])])
        ok["identical content is copied"] = res == (0, 0, 0) and "copied from a.txt" in txt and (root / "copy/a2.txt").read_bytes() == files["a.txt"]
        # 8. a path leaving the data root is refused
        try:
            run(["|".join(["../out.txt"] + line("a.txt").split("|")[1:])])
            ok["path outside the root refused"] = False
        except SystemExit:
            ok["path outside the root refused"] = True
        ok["nothing written outside the root"] = not (tmp / "out.txt").exists()
    for k, v in ok.items():
        print(f"[{'PASS' if v else 'FAIL'}] {k}")
    print("SELFTEST", "PASS" if all(ok.values()) else "FAIL")
    return 0 if all(ok.values()) else 1


def main(argv: list[str]) -> int:
    if "--selftest" in argv:
        return selftest()
    args, only, manifest, pause, check_only = [], None, Path(__file__).resolve().parent / "manifest.psv", 1.0, False
    it = iter(argv)
    for a in it:
        if a == "--only":
            only = next(it, None)
        elif a == "--manifest":
            manifest = Path(next(it, ""))
        elif a == "--pause":
            pause = float(next(it, "1"))
        elif a == "--check-only":
            check_only = True
        elif a.startswith("--"):
            print(__doc__)
            return 2
        else:
            args.append(a)
    if len(args) != 1 or (only is None and "--only" in argv):
        print(__doc__)
        return 2
    rows = read_manifest(manifest)
    if only is not None:
        sources = sorted({r["source"] for r in rows})
        rows = [r for r in rows if r["source"] == only]
        if not rows:
            print(f"no row with source {only!r}; sources in the manifest: {', '.join(sources)}")
            return 2
    print(f"manifest {manifest} ; data root {args[0]}" + (f" ; only source {only}" if only else "") + (" ; check only" if check_only else ""))
    missing, mismatched, _ = process(rows, Path(args[0]), check_only, pause)
    return 0 if missing == 0 and mismatched == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
