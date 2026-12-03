"""Frontmatter contract for shipped skills.

External tooling (e.g. `npx skills add`) parses every SKILL.md frontmatter as
plain YAML. A `key: value` pair embedded in a plain-scalar value breaks the
whole install with "Nested mappings are not allowed in compact mappings".
These tests parse every frontmatter with a real YAML parser so a broken one
fails the suite before it breaks an install.
"""
from pathlib import Path

import pytest
import yaml

SKILLS_DIR = Path(__file__).resolve().parent.parent / "skills"
SKILL_FILES = sorted(SKILLS_DIR.rglob("SKILL.md"))


def frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    assert text.startswith("---\n"), f"{path}: no frontmatter block"
    return yaml.safe_load(text.split("---", 2)[1])


def test_skills_dir_has_skills():
    assert SKILL_FILES, "no skills found — did the layout change?"


@pytest.mark.parametrize("path", SKILL_FILES, ids=[p.parent.name for p in SKILL_FILES])
def test_frontmatter_is_valid_yaml(path):
    meta = frontmatter(path)
    assert isinstance(meta.get("name"), str) and meta["name"]
    assert isinstance(meta.get("description"), str) and meta["description"]
