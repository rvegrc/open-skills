"""Parity checks against the installed source skills.

ru/ is a mix of smixs/humanizer-ru and letya999/prose-polish-ru, and lint.py
is a verbatim copy from humanizer-ru. When a source skill is updated, these
tests detect drift. They skip cleanly in a standalone checkout without
.agents/skills/.

Drift policy: lint.py must stay byte-identical (the mix promises "verbatim");
content checks are advisory — a source update should trigger a review of the
mix, and the test tells you which section to revisit.
"""
import filecmp
import re
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent.parent
ROOT = REPO / "skills" / "humanizer-multi"
SOURCES = REPO / ".agents" / "skills"

RU_SKILL = (ROOT / "ru" / "SKILL.md").read_text(encoding="utf-8")

humanizer_ru = pytest.mark.skipif(
    not (SOURCES / "humanizer-ru").is_dir(), reason="humanizer-ru not installed"
)
prose_polish_ru = pytest.mark.skipif(
    not (SOURCES / "prose-polish-ru").is_dir(), reason="prose-polish-ru not installed"
)


def source_skill(name: str) -> str:
    return (SOURCES / name / "SKILL.md").read_text(encoding="utf-8")


def _strip_router_lines(text: str) -> str:
    """en/ is a verbatim copy except the router-specific frontmatter lines."""
    return "\n".join(
        line for line in text.splitlines()
        if not line.startswith("name: humanizer-multi-en") and "vendored verbatim" not in line
    )


@pytest.mark.skipif(
    not (SOURCES / "humanizer").is_dir(), reason="humanizer not installed"
)
def test_en_skill_matches_source():
    vendored = _strip_router_lines((ROOT / "en" / "SKILL.md").read_text(encoding="utf-8"))
    original = _strip_router_lines(source_skill("humanizer"))
    # The copy may differ only in name:/source: frontmatter lines (stripped above).
    assert vendored.replace("name: humanizer", "name:", 1).split("---", 2)[-1] == \
           original.replace("name: humanizer", "name:", 1).split("---", 2)[-1], (
        "en/SKILL.md body drifted from the installed humanizer — "
        "re-vendor it per 'Updating a sub-skill' in SKILL.md"
    )


@humanizer_ru
def test_lint_py_is_verbatim_copy():
    copy = ROOT / "ru" / "scripts" / "lint.py"
    original = SOURCES / "humanizer-ru" / "scripts" / "lint.py"
    assert filecmp.cmp(copy, original, shallow=False), (
        "ru/scripts/lint.py drifted from the humanizer-ru original — "
        "re-copy it and re-run the linter unit tests"
    )


@humanizer_ru
def test_mix_covers_hard_bans_of_source():
    # Every hard-ban marker the source lists must appear in the mix.
    src = source_skill("humanizer-ru").lower()
    for ban in ("не просто", "длинное тире", "риторические вопросы"):
        assert ban in src, "source dropped a ban — update this test"
        assert ban in RU_SKILL, f"mix lost a hard ban from humanizer-ru: {ban!r}"


@humanizer_ru
def test_mix_keeps_phase_structure_of_source():
    for phase in ("аудит", "правка", "проверка"):
        assert phase in source_skill("humanizer-ru")
        assert phase in RU_SKILL.lower()


@prose_polish_ru
def test_mix_covers_material_classes_of_source():
    for cls in ("Protected", "Verifiable", "stance"):
        assert cls in source_skill("prose-polish-ru"), "source renamed a class — update this test"
    for cls in ("Защищённое", "Проверяемые утверждения", "Позиция автора"):
        assert cls in RU_SKILL, f"mix lost a material class from prose-polish-ru: {cls!r}"


@prose_polish_ru
def test_mix_keeps_depth_levels():
    for depth in ("light", "standard", "deep"):
        assert depth in source_skill("prose-polish-ru")
        assert depth in RU_SKILL


@pytest.mark.skipif(not SOURCES.is_dir(), reason="no installed sources in this checkout")
def test_router_credits_resolve_to_installed_skills():
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    for repo, folder in [("blader/humanizer", "humanizer"),
                         ("smixs/humanizer-ru", "humanizer-ru"),
                         ("letya999/prose-polish-ru", "prose-polish-ru")]:
        if repo in skill:
            assert (SOURCES / folder).is_dir(), f"credited source not installed: {folder}"
