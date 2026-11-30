#!/usr/bin/env python3
"""Generate self-contained SKILL.md entries from the canonical library documents.

Why this exists: invoking a skill loads exactly one file, its SKILL.md. An entry
that only points to library/workflows/*.md is a 12-line stub, so the agent stops
after one hop and never loads the craft. This script inlines the canonical
document into the entry and rewrites its relative links, so loading the skill
loads the method.

Every member in plugin/group.json must have a canonical workflow at
plugin/library/workflows/<skill>.md; the entry is regenerated from it.

Run after editing any workflow:
    python3 scripts/build_skill_entries.py
Check without writing (for CI / pre-commit):
    python3 scripts/build_skill_entries.py --check
"""
from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugin"

# Stronger framing for the entry that actually builds interfaces.
PREAMBLE = {
    "design": (
        "本技能已内置全部必要工艺，读完即用，不需要先读其它入口文件。\n"
        "做实质制作时，先完成第 2 步的艺术指导再写组件代码；交付前逐条核对第 9 步的反默认清单，"
        "并在回复里附第 13 步的证据表。\n"
    ),
}
DEFAULT_PREAMBLE = (
    "本入口已内置该方法全文，读完即用，不需要先读其它入口文件。\n"
    "更深的材料在 library/ 中，按本文档的指引再读需要的部分，不要通读。\n"
)

# Every generated entry must carry at least this much text; a stub means the
# generator silently regressed to pointer-only entries.
MIN_ENTRY_CHARS = 900

REQUIRED = {
    # entry -> markers that prove the craft (not just the route) is inline
    "skills/design/SKILL.md": ["使用前提", "反默认清单", "交付格式", "视觉传达"],
    "skills/taste/SKILL.md": ["五条判断", "艺术指导"],
}

LINK = re.compile(r"\]\(([^)]+)\)")


def split_frontmatter(text: str) -> tuple[str, str]:
    if not text.startswith("---\n"):
        raise SystemExit("entry has no frontmatter")
    end = text.find("\n---\n", 3)
    if end < 0:
        raise SystemExit("entry frontmatter is not closed")
    return text[: end + 5], text[end + 5 :]


def rewrite_links(text: str, src_dir: Path, dst_dir: Path) -> str:
    def repl(match: re.Match[str]) -> str:
        target = match.group(1)
        if re.match(r"^(?:https?:|mailto:|#)", target):
            return match.group(0)
        path, _, fragment = target.partition("#")
        if not path:
            return match.group(0)
        resolved = (src_dir / path).resolve()
        rel = os.path.relpath(resolved, dst_dir.resolve())
        return "](" + rel + ("#" + fragment if fragment else "") + ")"

    return LINK.sub(repl, text)


def members() -> list[tuple[str, str]]:
    group = json.loads((PLUGIN / "group.json").read_text(encoding="utf-8"))
    return [(m["codex"].split(":", 1)[1], m["shared"]) for m in group["members"]]


def render(skill: str, entry_rel: str) -> str:
    source_path = PLUGIN / "library" / "workflows" / (skill + ".md")
    if not source_path.is_file():
        raise SystemExit(f"missing canonical workflow: {source_path}")
    entry_path = PLUGIN / entry_rel
    doc = source_path.read_text(encoding="utf-8")
    if not doc.startswith("# "):
        raise SystemExit(f"workflow has no H1: {source_path}")
    heading, body = doc.split("\n", 1)
    body = rewrite_links(body, source_path.parent, entry_path.parent)
    front, _old_body = split_frontmatter(entry_path.read_text(encoding="utf-8"))
    preamble = PREAMBLE.get(skill, DEFAULT_PREAMBLE)
    return front + "\n" + heading + "\n\n" + preamble + body


def validate(entries: dict[str, str]) -> list[str]:
    problems: list[str] = []
    for entry_rel, text in entries.items():
        if len(text) < MIN_ENTRY_CHARS:
            problems.append(f"{entry_rel}: entry is {len(text)} chars (< {MIN_ENTRY_CHARS})")
    for entry_rel, markers in REQUIRED.items():
        for marker in markers:
            if marker not in entries.get(entry_rel, ""):
                problems.append(f"{entry_rel}: missing required section marker {marker!r}")
    return problems


def main() -> int:
    check = "--check" in sys.argv
    rendered: dict[str, str] = {}
    for skill, shared in members():
        for entry_rel in (f"skills/{skill}/SKILL.md", f"adapters/{shared}/SKILL.md"):
            rendered[entry_rel] = render(skill, entry_rel)

    problems = validate(rendered)
    if problems:
        for problem in problems:
            print("invalid:", problem)
        return 1

    stale = [rel for rel, expected in rendered.items()
             if (PLUGIN / rel).read_text(encoding="utf-8") != expected]
    if check:
        if stale:
            print("stale entries:", stale)
            print("run: python3 scripts/build_skill_entries.py")
            return 1
        print(f"skill entries are in sync ({len(rendered)} entries)")
        return 0
    for rel in stale:
        (PLUGIN / rel).write_text(rendered[rel], encoding="utf-8")
        print("wrote", rel, len(rendered[rel]), "chars")
    if not stale:
        print(f"skill entries already in sync ({len(rendered)} entries)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
