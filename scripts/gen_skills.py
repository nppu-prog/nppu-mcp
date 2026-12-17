#!/usr/bin/env python3
"""Render single-source skills from skills-src/ into plugins/nppu/skills/ and plugins/nppu-cn/skills/.

Usage:
  python3 scripts/gen_skills.py          # render and sync target directories (real files, no symlinks)
  python3 scripts/gen_skills.py --check  # verify target directories match skills-src/ exactly
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = REPO_ROOT / "skills-src"

TARGETS: dict[Path, dict[str, str]] = {
    REPO_ROOT / "plugins" / "nppu" / "skills": {
        "SITE": "nppu.ai",
        "MCP_NAME": "nppu",
        "MCP_URL": "https://nppu.ai/mcp",
        "SETUP_STEPS": (
            "1. If you previously added nppu manually, run: claude mcp remove nppu\n"
            "2. Install the plugin: /plugin marketplace add nppu-prog/nppu-mcp then "
            "/plugin install nppu@nppu (or run: claude mcp add --transport http nppu https://nppu.ai/mcp)\n"
            "3. Run /mcp, select nppu, and click Authenticate to sign in with your NPPU account."
        ),
    },
    REPO_ROOT / "plugins" / "nppu-cn" / "skills": {
        "SITE": "nppu.cn",
        "MCP_NAME": "nppu-cn",
        "MCP_URL": "https://nppu.cn/mcp",
        "SETUP_STEPS": (
            "1. Add the MCP server: claude mcp add --transport http nppu-cn https://nppu.cn/mcp "
            "(or install the plugin: /plugin marketplace add nppu-prog/nppu-mcp then "
            "/plugin install nppu-cn@nppu; if you previously added nppu.cn manually, "
            "run claude mcp remove nppu-cn first).\n"
            "2. Run /mcp, select nppu-cn, and click Authenticate to sign in with your NPPU phone account."
        ),
    },
}

PLACEHOLDER_RE = re.compile(r"\{\{([A-Z0-9_]+)\}\}")


def render_text(content: str, variables: dict[str, str], rel_path: Path) -> str:
    def replace(match: re.Match[str]) -> str:
        key = match.group(1)
        if key not in variables:
            raise ValueError(f"Unknown placeholder {{{{{key}}}}} in {rel_path}")
        return variables[key]

    rendered = PLACEHOLDER_RE.sub(replace, content)
    leftover = PLACEHOLDER_RE.findall(rendered)
    if leftover:
        raise ValueError(f"Unreplaced placeholders {leftover} in {rel_path}")
    return rendered


def collect_expected(variables: dict[str, str]) -> dict[Path, bytes]:
    if not SRC_DIR.is_dir():
        raise FileNotFoundError(f"Source directory not found: {SRC_DIR}")
    expected: dict[Path, bytes] = {}
    for src_path in sorted(SRC_DIR.rglob("*")):
        if src_path.is_symlink():
            raise ValueError(f"Symlinks are not allowed in skills-src/: {src_path}")
        if src_path.is_dir():
            continue
        rel = src_path.relative_to(SRC_DIR)
        if src_path.suffix in {".md", ".txt", ".json", ".yaml", ".yml"}:
            text = src_path.read_text(encoding="utf-8")
            expected[rel] = render_text(text, variables, rel).encode("utf-8")
        else:
            expected[rel] = src_path.read_bytes()
    return expected


def sync_target(target_dir: Path, expected: dict[Path, bytes]) -> None:
    if target_dir.is_symlink():
        target_dir.unlink()
    elif target_dir.exists():
        shutil.rmtree(target_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    for rel, data in expected.items():
        out_path = target_dir / rel
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_bytes(data)


def check_target(target_dir: Path, expected: dict[Path, bytes]) -> list[str]:
    issues: list[str] = []
    rel_target = target_dir.relative_to(REPO_ROOT)
    if target_dir.is_symlink():
        return [f"{rel_target} must be a real directory, not a symlink"]
    if not target_dir.is_dir():
        return [f"{rel_target} is missing (run: python3 scripts/gen_skills.py)"]

    actual_files: set[Path] = set()
    for path in sorted(target_dir.rglob("*")):
        rel = path.relative_to(target_dir)
        if path.is_symlink():
            issues.append(f"{rel_target / rel} must not be a symlink")
            continue
        if path.is_file():
            actual_files.add(rel)

    expected_files = set(expected.keys())
    for missing in sorted(expected_files - actual_files):
        issues.append(f"missing file: {rel_target / missing}")
    for extra in sorted(actual_files - expected_files):
        issues.append(f"unexpected extra file: {rel_target / extra}")
    for rel in sorted(expected_files & actual_files):
        actual_data = (target_dir / rel).read_bytes()
        if actual_data != expected[rel]:
            issues.append(f"out of sync: {rel_target / rel}")
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify generated skill directories match skills-src/ without modifying files.",
    )
    args = parser.parse_args()

    all_issues: list[str] = []
    for target_dir, variables in TARGETS.items():
        expected = collect_expected(variables)
        if args.check:
            all_issues.extend(check_target(target_dir, expected))
        else:
            sync_target(target_dir, expected)

    if args.check:
        if all_issues:
            for issue in all_issues:
                print(f"FAIL: {issue}", file=sys.stderr)
            print("Run `python3 scripts/gen_skills.py` to regenerate.", file=sys.stderr)
            return 1
        print("gen_skills --check: OK")
        return 0

    print("gen_skills: generated plugins/nppu/skills and plugins/nppu-cn/skills")
    return 0


if __name__ == "__main__":
    sys.exit(main())
