"""E2E routing contract tests.

humanizer-multi is a router: it detects the language of the text and delegates
to a sub-skill. These tests pin the routing rules as an executable contract,
so a future edit of SKILL.md that breaks routing fails the suite.

Two layers:
1. detect_language() — the deterministic core of routing, mirrored in
   scripts/router.py so tests and agents share one implementation.
2. SKILL.md content checks — the documented contract agents actually read.
"""
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent.parent / "skills" / "humanizer-multi"
sys.path.insert(0, str(ROOT / "scripts"))

from router import detect_language  # noqa: E402

SKILL = (ROOT / "SKILL.md").read_text(encoding="utf-8")
RU_SKILL = (ROOT / "ru" / "SKILL.md").read_text(encoding="utf-8")

# --- language detection ---

CYRILLIC = "Мы выросли на 40% за год, и команда в восторге."
LATIN = "Revenue grew by 40% last year, and the team is thrilled."


@pytest.mark.parametrize(
    "text,expected",
    [
        pytest.param(CYRILLIC, "ru", id="russian"),
        pytest.param(LATIN, "en", id="english"),
        pytest.param(f"{CYRILLIC} {LATIN}", "mixed", id="both-languages"),
        pytest.param("Revenue рос.", "mixed", id="one-foreign-word"),
        pytest.param("!", "unknown", id="no-letters"),
        pytest.param("", "unknown", id="empty"),
        pytest.param("42 100% $$", "unknown", id="digits-only"),
    ],
)
def test_detect_language(text, expected):
    assert detect_language(text) == expected


def test_urls_and_names_do_not_make_text_mixed():
    text = (
        "Вчера команда наконец закрыла квартальный отчёт и отправила его инвесторам. "
        "Смотри https://example.com/post — там про Tesla и OpenAI."
    )
    assert detect_language(text) == "ru"


def test_short_text_with_names_is_hard():
    # Known limit: in a very short text a couple of Latin names cross the
    # mixed threshold. Routing then asks the agent to look at blocks, which
    # is safe (worst case: both sub-skills see a clean text and return it).
    assert detect_language("Смотри https://example.com — там про Tesla.") in ("ru", "mixed")


def test_user_request_language_is_irrelevant():
    # An English request about a Russian text still routes to ru/.
    assert detect_language(CYRILLIC) == "ru"


# --- documented routing contract in SKILL.md ---

def test_router_declares_english_route():
    assert re.search(r"English.*en/", SKILL), "SKILL.md must route English to the bundled en/ sub-skill"
    assert (ROOT / "en" / "SKILL.md").exists(), "en/SKILL.md must ship with the skill"
    en = (ROOT / "en" / "SKILL.md").read_text(encoding="utf-8")
    assert "blader/humanizer" in en, "en/ must credit its source"


def test_router_declares_russian_route_to_bundled_mix():
    assert "ru/SKILL.md" in SKILL, "SKILL.md must route Russian to the bundled ru/ sub-skill"


def test_router_handles_mixed_text_per_block():
    assert "Mixed-language" in SKILL and "block" in SKILL.lower()


def test_router_handles_unsupported_languages():
    assert "Unsupported languages" in SKILL


def test_router_never_edits_itself():
    assert "Never edit the text yourself" in SKILL


def test_sources_credited():
    for source in ("blader/humanizer", "smixs/humanizer-ru", "letya999/prose-polish-ru"):
        assert source in SKILL, f"missing source credit: {source}"


# --- ru/ mix contract ---

def test_ru_subskill_has_three_phases():
    for phase in ("Фаза 1", "Фаза 2", "Фаза 3"):
        assert phase in RU_SKILL


def test_ru_subskill_mentions_linter():
    assert "lint.py" in RU_SKILL
    assert (ROOT / "ru" / "scripts" / "lint.py").exists(), "ru/scripts/lint.py must ship with the mix"


def test_ru_subskill_credits_both_sources():
    assert "smixs/humanizer-ru" in RU_SKILL and "letya999/prose-polish-ru" in RU_SKILL
