#!/usr/bin/env python3
"""Portable Lessons Learned (LL.md) auditor and cross-agent skill sync/exporter.

Zero external dependencies (Python 3.9+ stdlib only). Works across Antigravity,
Claude Code, OpenAI Codex / OpenSkills, Gemini CLI, and Cursor workspaces.

Usage:
  python3 -P ll_skills_sync.py --selftest
  python3 -P ll_skills_sync.py --audit-ll /path/to/LL.md
  python3 -P ll_skills_sync.py --export-to /path/to/kit --skills-src /path/to/skills \
      --ll-file /path/to/LL.md --agents antigravity,claude,codex,cursor [--only a,b]
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Dict, List, Optional, Tuple

MAX_SKILL_MD_BYTES = 24_000
LL_HEADING_RE = re.compile(r"^##\s+LL-(\d+)\.\s+(.+)$", re.MULTILINE)
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
HOST_PATH_PATTERNS = [
    "/" + "ho" + "me/[A-Za-z0-9._-]+",
    "/" + "mn" + "t/[A-Za-z0-9._-]+",
    "/" + "Us" + "ers/[A-Za-z0-9._-]+",
]
SECRET_PATTERNS = [
    r"ghp_[A-Za-z0-9]{20,}",
    r"github_pat_[A-Za-z0-9_]{20,}",
    r"AIza[0-9A-Za-z_-]{35}",
    r"sk-[A-Za-z0-9]{20,}",
]
SKIP_NAMES = {"__pycache__", ".DS_Store", ".pytest_cache", ".mypy_cache"}
SKIP_SUFFIXES = {".pyc", ".pyo"}


def scan_text_hygiene(text: str, label: str, strict_portable: bool = True) -> List[str]:
    errs: List[str] = []
    for pat in SECRET_PATTERNS:
        if re.search(pat, text):
            errs.append(f"{label}: potential secret matched `{pat}`")
    if strict_portable:
        for pat in HOST_PATH_PATTERNS:
            if re.search(pat, text):
                errs.append(f"{label}: non-portable host path matched `{pat}`")
    return errs


def audit_ll_markdown(ll_path: Path, strict_portable: bool = True) -> Tuple[int, Dict[str, object]]:
    errors: List[str] = []
    warnings: List[str] = []
    if not ll_path.is_file():
        return 2, {"status": "ERROR", "errors": [f"LL file not found: {ll_path}"], "warnings": []}

    text = ll_path.read_text(encoding="utf-8")
    errors.extend(scan_text_hygiene(text, ll_path.name, strict_portable=strict_portable))

    matches = list(LL_HEADING_RE.finditer(text))
    if not matches:
        errors.append(f"{ll_path.name}: no `## LL-<N>. <Title>` headings found")
        return 1, {"status": "FAIL", "count": 0, "errors": errors, "warnings": warnings}

    nums = [int(m.group(1)) for m in matches]
    expected = list(range(1, len(nums) + 1))
    if len(set(nums)) != len(nums):
        errors.append(f"{ll_path.name}: duplicate LL numbers detected: {nums}")
    elif nums != expected:
        errors.append(f"{ll_path.name}: non-sequential LL numbers (got {nums[:5]}..{nums[-3:]}, expected 1..{len(nums)})")

    for idx, m in enumerate(matches):
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        body = text[start:end]
        ll_id = f"LL-{m.group(1)}"
        if "**Rule.**" not in body and "**Rule:**" not in body:
            errors.append(f"{ll_path.name} ({ll_id}): missing `**Rule.**` section")
        if "**What happened" not in body and int(m.group(1)) >= 23:
            warnings.append(f"{ll_path.name} ({ll_id}): missing `**What happened` provenance line")

    if "## Wave Evolution Ledger" not in text:
        warnings.append(f"{ll_path.name}: missing `## Wave Evolution Ledger` section")

    status = "PASS" if not errors else "FAIL"
    return (0 if not errors else 1), {
        "status": status,
        "count": len(nums),
        "first_id": f"LL-{nums[0]}",
        "last_id": f"LL-{nums[-1]}",
        "errors": errors,
        "warnings": warnings,
    }


def parse_skill_frontmatter(md_text: str) -> Tuple[Optional[Dict[str, str]], Optional[str]]:
    lines = md_text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, "missing opening YAML frontmatter `---`"
    end_idx = None
    for i in range(1, min(len(lines), 40)):
        if lines[i].strip() == "---":
            end_idx = i
            break
    if end_idx is None:
        return None, "missing closing YAML frontmatter `---`"
    fm: Dict[str, str] = {}
    cur_key: Optional[str] = None
    for raw in lines[1:end_idx]:
        if re.match(r"^[A-Za-z0-9_-]+\s*:", raw):
            k, v = raw.split(":", 1)
            cur_key = k.strip()
            fm[cur_key] = v.strip()
        elif cur_key and (raw.startswith(" ") or raw.startswith("\t")):
            fm[cur_key] = (fm[cur_key] + " " + raw.strip()).strip()
    return fm, None


def validate_skill_dir(sdir: Path, strict_portable: bool = True) -> Tuple[Optional[Dict[str, str]], List[str]]:
    errs: List[str] = []
    skill_md = sdir / "SKILL.md"
    if not skill_md.is_file():
        return None, [f"{sdir.name}: missing SKILL.md"]
    raw = skill_md.read_bytes()
    if len(raw) > MAX_SKILL_MD_BYTES:
        errs.append(f"{sdir.name}/SKILL.md: exceeds {MAX_SKILL_MD_BYTES} bytes ({len(raw)})")
    text = raw.decode("utf-8")
    fm, fm_err = parse_skill_frontmatter(text)
    if fm_err or fm is None:
        errs.append(f"{sdir.name}/SKILL.md: {fm_err}")
    else:
        name = fm.get("name", "").strip("'\"")
        desc = fm.get("description", "").strip("'\"")
        if not name or not NAME_RE.match(name):
            errs.append(f"{sdir.name}/SKILL.md: invalid frontmatter `name` {name!r}")
        if not desc or len(desc) < 20:
            errs.append(f"{sdir.name}/SKILL.md: missing or short `description`")

    for f in sorted(sdir.rglob("*")):
        if not f.is_file() or any(p in SKIP_NAMES for p in f.parts) or f.suffix in SKIP_SUFFIXES:
            continue
        try:
            content = f.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        errs.extend(scan_text_hygiene(content, str(f.relative_to(sdir.parent)), strict_portable=strict_portable))
    return fm, errs


def copy_clean_tree(src: Path, dst: Path) -> None:
    if dst.exists():
        shutil.rmtree(dst)
    dst.mkdir(parents=True, exist_ok=True)
    for item in sorted(src.rglob("*")):
        rel = item.relative_to(src)
        if any(p in SKIP_NAMES for p in rel.parts) or item.suffix in SKIP_SUFFIXES:
            continue
        target = dst / rel
        if item.is_dir():
            target.mkdir(parents=True, exist_ok=True)
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(item, target)


INSTALLER_SCRIPT = '''#!/usr/bin/env python3
"""Zero-dependency installer to transfer portable skills and LL.md to any project or agent."""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path
from typing import List

SKIP_NAMES = {"__pycache__", ".DS_Store", ".pytest_cache"}


def copy_skill(src: Path, dst: Path) -> None:
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"))


def main() -> int:
    ap = argparse.ArgumentParser(description="Install portable skills and LL.md into a project or global agent dir.")
    ap.add_argument("--dest", help="Target project root directory")
    ap.add_argument("--global-agents", help="Install to global agent dirs (comma list: antigravity,claude,codex)")
    ap.add_argument("--agents", default="antigravity,claude,codex", help="Workspace agent targets (comma list)")
    ap.add_argument("--only", help="Optional comma-separated subset of skill names to install")
    ap.add_argument("--include-ll", action="store_true", help="Copy LL.md into target project root (if absent or --force-ll)")
    ap.add_argument("--force-ll", action="store_true", help="Overwrite existing LL.md in target project root")
    ap.add_argument("--include-agent-rules", action="store_true", help="Copy AGENTS.md and GEMINI.md if absent")
    args = ap.parse_args()

    kit_root = Path(__file__).resolve().parent
    src_skills = kit_root / ".agents" / "skills"
    if not src_skills.is_dir():
        print(f"ERROR: source skills not found at {src_skills}", file=sys.stderr)
        return 2

    all_skills = sorted([p for p in src_skills.iterdir() if p.is_dir() and (p / "SKILL.md").is_file()])
    if args.only:
        want = {s.strip() for s in args.only.split(",") if s.strip()}
        selected = [p for p in all_skills if p.name in want]
        missing = sorted(want - {p.name for p in selected})
        if missing:
            print(f"ERROR: unknown skill(s): {missing}", file=sys.stderr)
            return 2
    else:
        selected = all_skills

    if args.dest:
        dest = Path(args.dest).resolve()
        dest.mkdir(parents=True, exist_ok=True)
        agents = {a.strip().lower() for a in args.agents.split(",") if a.strip()}
        if agents & {"antigravity", "codex", "cursor", "generic"}:
            out_a = dest / ".agents" / "skills"
            out_a.mkdir(parents=True, exist_ok=True)
            for s in selected:
                copy_skill(s, out_a / s.name)
            manifest = {
                "schema_version": "1.0",
                "skills": [
                    {
                        "name": s.name,
                        "antigravity_path": f".agents/skills/{s.name}/SKILL.md",
                        "claude_path": f".claude/skills/{s.name}/SKILL.md" if "claude" in agents else None,
                    }
                    for s in selected
                ],
            }
            (dest / ".agents" / "skills.json").write_text(json.dumps(manifest, indent=2) + "\\n", encoding="utf-8")
            print(f"Installed {len(selected)} skill(s) to {out_a}")
        if "claude" in agents:
            out_c = dest / ".claude" / "skills"
            out_c.mkdir(parents=True, exist_ok=True)
            for s in selected:
                copy_skill(s, out_c / s.name)
            print(f"Installed {len(selected)} skill(s) to {out_c}")
        if args.include_ll or args.force_ll:
            ll_dst = dest / "LL.md"
            if not ll_dst.exists() or args.force_ll:
                shutil.copy2(kit_root / "LL.md", ll_dst)
                print(f"Installed LL.md to {ll_dst}")
            else:
                print(f"Skipped LL.md (already exists at {ll_dst}; use --force-ll to overwrite)")
        if args.include_agent_rules:
            for rf in ("AGENTS.md", "GEMINI.md"):
                r_dst = dest / rf
                if not r_dst.exists() and (kit_root / rf).is_file():
                    shutil.copy2(kit_root / rf, r_dst)
                    print(f"Installed {rf} to {r_dst}")

    if args.global_agents:
        home = Path.home()
        gmap = {
            "antigravity": home / ".gemini" / "config" / "skills",
            "claude": home / ".claude" / "skills",
            "codex": home / ".agents" / "skills",
        }
        for g in [x.strip().lower() for x in args.global_agents.split(",") if x.strip()]:
            if g not in gmap:
                print(f"ERROR: unknown global agent target {g!r}", file=sys.stderr)
                return 2
            gdir = gmap[g]
            gdir.mkdir(parents=True, exist_ok=True)
            for s in selected:
                copy_skill(s, gdir / s.name)
            print(f"Installed {len(selected)} skill(s) globally to {gdir}")

    if not args.dest and not args.global_agents:
        print("Specify --dest <project_dir> and/or --global-agents <antigravity,claude,codex>", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
'''


def export_bundle(
    skills_src: Path,
    dest_dir: Path,
    ll_file: Optional[Path],
    agents: List[str],
    only: Optional[List[str]] = None,
) -> Tuple[int, Dict[str, object]]:
    errors: List[str] = []
    if not skills_src.is_dir():
        return 2, {"status": "ERROR", "errors": [f"skills source dir not found: {skills_src}"]}

    skill_dirs = sorted([p for p in skills_src.iterdir() if p.is_dir() and not p.name.startswith(".")])
    if only:
        want = set(only)
        skill_dirs = [p for p in skill_dirs if p.name in want]
        missing = sorted(want - {p.name for p in skill_dirs})
        if missing:
            errors.append(f"requested skill(s) not found: {missing}")

    manifest_entries: List[Dict[str, object]] = []
    for sdir in skill_dirs:
        fm, s_errs = validate_skill_dir(sdir, strict_portable=True)
        errors.extend(s_errs)
        if fm:
            manifest_entries.append({
                "name": fm.get("name", sdir.name).strip("'\""),
                "description": fm.get("description", "").strip("'\""),
                "antigravity_path": f".agents/skills/{sdir.name}/SKILL.md",
                "claude_path": f".claude/skills/{sdir.name}/SKILL.md" if "claude" in agents else None,
                "portable": True,
            })

    if ll_file is not None:
        rc_ll, ll_rep = audit_ll_markdown(ll_file, strict_portable=True)
        if rc_ll != 0:
            errors.extend(ll_rep.get("errors", []))

    if errors:
        return 1, {"status": "FAIL", "errors": errors}

    dest_dir.mkdir(parents=True, exist_ok=True)
    agent_set = {a.strip().lower() for a in agents if a.strip()}
    if agent_set & {"antigravity", "codex", "cursor", "generic"}:
        out_a = dest_dir / ".agents" / "skills"
        out_a.mkdir(parents=True, exist_ok=True)
        for sdir in skill_dirs:
            copy_clean_tree(sdir, out_a / sdir.name)
        manifest = {
            "schema_version": "1.0",
            "bundle": "Portable Multi-Agent Scientific & Engineering Skills Kit",
            "compatible_agents": sorted(agent_set),
            "skills": manifest_entries,
        }
        (dest_dir / ".agents" / "skills.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    if "claude" in agent_set:
        out_c = dest_dir / ".claude" / "skills"
        out_c.mkdir(parents=True, exist_ok=True)
        for sdir in skill_dirs:
            copy_clean_tree(sdir, out_c / sdir.name)

    if ll_file is not None:
        ll_dst = dest_dir / "LL.md"
        if ll_file.resolve() != ll_dst.resolve():
            shutil.copy2(ll_file, ll_dst)

    inst_path = dest_dir / "install_to_project.py"
    inst_path.write_text(INSTALLER_SCRIPT, encoding="utf-8")
    inst_path.chmod(0o755)

    # Generate universal AGENTS.md and GEMINI.md entrypoints
    skill_bullets = "\n".join(
        f"- **`{e['name']}`** (`.agents/skills/{e['name']}/SKILL.md`): {e['description']}"
        for e in manifest_entries
    )
    rules_body = (
        "# Workspace Agent Operating Rules (Portable Multi-Agent Standard)\n\n"
        "Before designing experiments, writing code, or submitting pull requests in this repository:\n\n"
        "1. **Read `LL.md` (Lessons Learned):** Obey every active `LL-N` rule; never repeat documented failure modes.\n"
        "2. **Activate Relevant Skills (Progressive Disclosure):** Load only the skill(s) needed for the active task:\n"
        f"{skill_bullets}\n"
        "3. **Mandatory Wave-End Evolution:** At the end of every wave, sprint, or peer-review round, run the\n"
        "   `lessons-learned-curator` workflow to append newly discovered lessons to `LL.md`, update affected skills,\n"
        "   and verify strict portability (`0` host paths, `0` secrets, all selftests green).\n"
    )
    (dest_dir / "AGENTS.md").write_text(rules_body, encoding="utf-8")
    (dest_dir / "GEMINI.md").write_text(rules_body, encoding="utf-8")

    readme_body = (
        "# Portable Multi-Agent Skills & Lessons Learned Kit\n\n"
        "A self-contained, zero-host-path bundle of engineering and scientific rigor skills plus `LL.md`,\n"
        "designed for instant transfer across repositories and AI coding agents (**Antigravity**, **Claude Code**,\n"
        "**OpenAI Codex / OpenSkills**, **Gemini CLI**, and **Cursor**).\n\n"
        "## Included Skills\n\n"
        f"{skill_bullets}\n\n"
        "## Transfer to Any Other Project (1 Command)\n\n"
        "```bash\n"
        "# Install all skills + LL.md + AGENTS.md/GEMINI.md into another repository\n"
        "python3 install_to_project.py --dest /path/to/other-project --agents antigravity,claude,codex --include-ll --include-agent-rules\n\n"
        "# Or install only domain-agnostic universal skills\n"
        "python3 install_to_project.py --dest /path/to/other-project \\\n"
        "  --only lessons-learned-curator,methodological-rigor-and-baselines,elephant-goldfish-critic,closed-loop-peer-review \\\n"
        "  --agents antigravity,claude,codex --include-ll\n\n"
        "# Or install globally for all projects on a machine\n"
        "python3 install_to_project.py --global-agents antigravity,claude\n"
        "```\n\n"
        "## Wave-End Maintenance\n\n"
        "After every wave or peer-review round, update `LL.md` and run:\n\n"
        "```bash\n"
        "python3 -P .agents/skills/lessons-learned-curator/scripts/ll_skills_sync.py --audit-ll LL.md\n"
        "python3 -P .agents/skills/organon-ci-eval-harness/scripts/organon_ci.py --lint-skills .agents/skills --strict-portable\n"
        "```\n"
    )
    (dest_dir / "README.md").write_text(readme_body, encoding="utf-8")

    return 0, {
        "status": "PASS",
        "exported_skills": len(skill_dirs),
        "agents": sorted(agent_set),
        "dest": str(dest_dir),
    }


def run_selftest() -> int:
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        ll_ok = root / "LL_ok.md"
        ll_ok.write_text(
            "# Lessons learnt\n\n"
            "## LL-1. Keep scripts versioned\n\n"
            "**What happened (2026-12-01).** A scratch script was lost.\n"
            "**Rule.** Commit every script.\n\n"
            "## LL-2. Check baselines first\n\n"
            "**What happened (2026-12-10).** Shuffled labels hid weak gains.\n"
            "**Rule.** Test directly against the plain baseline.\n\n"
            "## Wave Evolution Ledger\n\n"
            "| Wave | Date |\n|---|---|\n| Wave 1 | 2026-12-10 |\n",
            encoding="utf-8",
        )
        rc, rep = audit_ll_markdown(ll_ok)
        assert rc == 0 and rep["count"] == 2, f"clean LL failed: {rep}"

        ll_bad = root / "LL_bad.md"
        ll_bad.write_text("## LL-1. A\n**Rule.** ok\n## LL-3. Gap\n/" + "ho" + "me/alice/x\n", encoding="utf-8")
        rc_b, rep_b = audit_ll_markdown(ll_bad)
        assert rc_b != 0 and len(rep_b["errors"]) >= 3, f"bad LL not caught: {rep_b}"

        s_src = root / "skills_src"
        s1 = s_src / "demo-skill"
        s1.mkdir(parents=True)
        (s1 / "SKILL.md").write_text(
            "---\nname: demo-skill\ndescription: A clean portable demonstration skill for selftest verification.\n---\n\n# Demo\n",
            encoding="utf-8",
        )
        kit = root / "kit"
        rc_e, rep_e = export_bundle(s_src, kit, ll_ok, ["antigravity", "claude", "codex"])
        assert rc_e == 0 and rep_e["exported_skills"] == 1, f"export failed: {rep_e}"
        assert (kit / ".agents" / "skills" / "demo-skill" / "SKILL.md").is_file()
        assert (kit / ".claude" / "skills" / "demo-skill" / "SKILL.md").is_file()
        assert (kit / ".agents" / "skills.json").is_file()
        assert (kit / "LL.md").is_file()
        assert (kit / "AGENTS.md").is_file()
        assert (kit / "install_to_project.py").is_file()

    print("LL_SKILLS_SYNC SELFTEST: PASS")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Audit LL.md and sync/export portable multi-agent skills.")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--audit-ll", help="Path to LL.md to audit")
    ap.add_argument("--export-to", help="Destination directory for portable multi-agent bundle")
    ap.add_argument("--skills-src", help="Source skills directory to validate and export")
    ap.add_argument("--ll-file", help="Optional LL.md to audit and bundle into export")
    ap.add_argument("--agents", default="antigravity,claude,codex,cursor", help="Comma-separated target agents")
    ap.add_argument("--only", help="Optional comma-separated subset of skill names")
    args = ap.parse_args()

    overall = 0
    if args.selftest:
        overall = max(overall, run_selftest())
    if args.audit_ll:
        rc, rep = audit_ll_markdown(Path(args.audit_ll))
        print(f"LL_AUDIT: {rep['status']} (entries={rep.get('count', 0)}, errors={len(rep['errors'])}, warnings={len(rep['warnings'])})")
        for e in rep["errors"]:
            print(f"  [ERROR] {e}")
        for w in rep["warnings"]:
            print(f"  [WARN]  {w}")
        overall = max(overall, rc)
    if args.export_to:
        if not args.skills_src:
            print("ERROR: --export-to requires --skills-src", file=sys.stderr)
            return 2
        only_list = [x.strip() for x in args.only.split(",") if x.strip()] if args.only else None
        rc, rep = export_bundle(
            Path(args.skills_src),
            Path(args.export_to),
            Path(args.ll_file) if args.ll_file else None,
            [x.strip() for x in args.agents.split(",") if x.strip()],
            only=only_list,
        )
        print(f"EXPORT_BUNDLE: {rep['status']} ({json.dumps(rep)})")
        overall = max(overall, rc)
    return overall


if __name__ == "__main__":
    raise SystemExit(main())
