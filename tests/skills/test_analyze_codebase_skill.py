from __future__ import annotations

import re
from pathlib import Path

import yaml

SKILL_PATH = (
    Path(__file__).resolve().parents[2]
    / "skills"
    / "software-development"
    / "analyze-codebase"
    / "SKILL.md"
)
TEMPLATE_PATH = SKILL_PATH.parent / "references" / "hermes-report-template.md"


def _frontmatter() -> dict:
    content = SKILL_PATH.read_text(encoding="utf-8")
    assert content.startswith("---")
    match = re.search(r"\n---\s*\n", content[3:])
    assert match is not None
    return yaml.safe_load(content[3 : match.start() + 3])


def test_analyze_codebase_skill_exists_and_valid_frontmatter():
    assert SKILL_PATH.is_file()
    fm = _frontmatter()
    assert fm["name"] == "analyze-codebase"
    assert len(fm["description"]) <= 60
    assert fm["description"].endswith(".")


def test_analyze_codebase_skill_requires_two_highlights():
    body = SKILL_PATH.read_text(encoding="utf-8").split("---", 2)[2]
    assert "恰好两点" in body or "exactly two" in body.lower()
    assert "窄 core" in body
    assert "Prompt 缓存" in body


def test_analyze_codebase_hermes_template_exists():
    assert TEMPLATE_PATH.is_file()
    text = TEMPLATE_PATH.read_text(encoding="utf-8")
    assert "## 项目功能" in text
    assert "### 亮点" in text
