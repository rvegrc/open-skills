"""Contract tests for the ru-text additions to the humanizer-multi ru/ mix.

talkstream/ru-text (MIT, pinned commit 5b9fb43) contributed five findings the
mix lacked: the preemptive virtue qualifier (AD-7), the hollowed mechanism
(AD-12), the chat-transcript skeleton (AD-14), the search-engine addressee
(AD-15), and the uppercase band (AD-18), plus the "a document charge adds,
never replaces" reporting principle. These tests pin that integration so a
future edit of ru/SKILL.md cannot silently drop it.

Not ported from ru-text (deliberate, see parity/plan): its dash budget and
always-on typography - the mix hard-bans the em dash in lint.py, and lint.py
must stay byte-identical to humanizer-ru.
"""
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent.parent / "skills" / "humanizer-multi"
RU_SKILL = (ROOT / "ru" / "SKILL.md").read_text(encoding="utf-8")
ROUTER = (ROOT / "SKILL.md").read_text(encoding="utf-8")

# --- provenance ---

@pytest.mark.parametrize(
    "credit", ["talkstream/ru-text", "5b9fb43"]
)
def test_ru_mix_credits_ru_text(credit):
    assert credit in RU_SKILL, f"ru/SKILL.md lost the ru-text credit: {credit!r}"


def test_router_credits_ru_text():
    assert "talkstream/ru-text" in ROUTER, "router must credit ru-text in the Russian row"


# --- new pattern guidance (AD-7, AD-12) ---

def test_ru_mix_has_virtue_qualifier_guidance():
    # AD-7: «без воды», «чётко, по делу» - self-praise of delivery.
    # The informative «без» carve-out must travel with the rule.
    assert "без воды" in RU_SKILL and "чётко, по делу" in RU_SKILL
    assert "кофе без сахара" in RU_SKILL, "informative «без» carve-out missing"


def test_ru_mix_has_hollowed_mechanism_guidance():
    # AD-12: «зависит от различных факторов», «свои особенности».
    assert "факторов" in RU_SKILL and "свои особенности" in RU_SKILL


# --- document-level charges (AD-14, AD-15, AD-18) ---

def test_ru_mix_has_chat_transcript_charge():
    assert "транскрипт" in RU_SKILL.lower()


def test_ru_mix_has_search_addressee_charge():
    assert "поисковик" in RU_SKILL or "поисков" in RU_SKILL


def test_ru_mix_has_uppercase_band_rule():
    # AD-18: 3+ consecutive uppercase Cyrillic words; 1-2 words never flagged.
    assert "прописн" in RU_SKILL or "КАПС" in RU_SKILL
    assert "аббревиатур" in RU_SKILL, "abbreviation carve-out missing"


def test_document_charge_adds_never_replaces():
    assert "не заменяет" in RU_SKILL or "добавляет" in RU_SKILL


# --- typography: straight quotes -> «ёлочки» ---

def test_ru_mix_has_quote_rule():
    assert "«" in RU_SKILL and "ёлочки" in RU_SKILL


# --- the ported patterns stay cluster-judged, not hard bans ---

def test_ported_patterns_are_not_hard_bans():
    hard = RU_SKILL.split("## Жёсткие запреты")[1].split("##")[0]
    for word in ("без воды", "факторов", "транскрипт", "поисков"):
        assert word not in hard.lower(), (
            f"{word!r} is cluster-judged guidance, not a hard ban"
        )
