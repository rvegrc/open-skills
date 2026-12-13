"""Behavioral tests for ru/scripts/lint_doc.py.

lint.py is pinned byte-identical to humanizer-ru (parity test), so the five
findings ported from talkstream/ru-text live only as prose in ru/SKILL.md -
an agent that skips phase 1 misses them. lint_doc.py gives them deterministic
detection: same run contract as lint.py (stdin or file, WARN-lines only,
exit 0; it is advisory, never a gate). These tests pin that behavior, not
just the SKILL.md wording.
"""
import subprocess
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent.parent
SKILL_DIR = REPO / "skills" / "humanizer-multi"
LINT_DOC = str(SKILL_DIR / "ru" / "scripts" / "lint_doc.py")

RU_SKILL = (SKILL_DIR / "ru" / "SKILL.md").read_text(encoding="utf-8")


def run_doc(text: str) -> subprocess.CompletedProcess:
    # python3 for the same sandbox reason as test_linter.py
    return subprocess.run(
        ["python3", LINT_DOC],
        input=text,
        capture_output=True,
        text=True,
    )


def test_doc_linter_referenced_in_skill():
    # The SKILL.md workflow must actually call it, or the script is dead code.
    assert "lint_doc.py" in RU_SKILL


# --- AD-7 virtue qualifier: flagged with its carve-out intact ---

@pytest.mark.parametrize(
    "text",
    [
        pytest.param("Объясню чётко, по делу, без воды.", id="virtue-qualifier"),
        pytest.param("Соберу мысль, начистоту.", id="declared-sincerity"),
    ],
)
def test_ad7_virtue_qualifier_flags(text):
    r = run_doc(text)
    assert r.returncode == 0
    assert "AD-7" in r.stdout, f"expected AD-7 for: {text!r}"


@pytest.mark.parametrize(
    "text",
    [
        pytest.param("Кофе без сахара, спасибо.", id="informative-bez"),
        pytest.param("Работает без интернета и без регистрации.", id="bez-feature"),
        pytest.param("Расскажу коротко: значение лежит в стеке.", id="previews-content"),
    ],
)
def test_ad7_informative_bez_not_flagged(text):
    r = run_doc(text)
    assert "AD-7" not in r.stdout, f"carve-out broken for: {text!r}"


# --- AD-12 hollowed mechanism ---

@pytest.mark.parametrize(
    "text",
    [
        pytest.param("Всё зависит от различных факторов.", id="various-factors"),
        pytest.param("У каждого региона свои особенности.", id="own-features"),
    ],
)
def test_ad12_hollowed_mechanism_flags(text):
    r = run_doc(text)
    assert r.returncode == 0
    assert "AD-12" in r.stdout, f"expected AD-12 for: {text!r}"


# --- AD-14 chat-transcript skeleton ---

@pytest.mark.parametrize(
    "text",
    [
        pytest.param("Я: подскажи.\nМодель: конечно.", id="ya-model"),
        pytest.param("Q: what?\nA: потому что.", id="q-a-skeleton"),
    ],
)
def test_ad14_chat_skeleton_flags(text):
    r = run_doc(text)
    assert r.returncode == 0
    assert "AD-14" in r.stdout, f"expected AD-14 for: {text!r}"


def test_ad14_dialogue_lines_not_flagged():
    # A genuine quote line inside prose is not a skeleton.
    r = run_doc("- Скажу честно, я не знаю, - ответил инженер.")
    assert "AD-14" not in r.stdout


# --- AD-15 search-engine addressee ---

def test_ad15_query_phrase_repetition_flags():
    text = (
        "Как выбрать кофемашину для дома\n\n"
        "Выбор кофемашины зависит от многих факторов.\n\n"
        "Стоимость кофемашины определяется типом кофемашины и производителем кофемашины.\n\n"
        "## Выводы\n\n"
        "Как выбрать кофемашину для дома: выводы"
    )
    r = run_doc(text)
    assert r.returncode == 0
    assert "AD-15" in r.stdout


@pytest.mark.parametrize(
    "text",
    [
        pytest.param(
            "Кофемашина проста в обслуживании. Она стоит недорого. "
            "Рожковая модель дешевле автоматической.",
            id="pronoun-serves",
        ),
        pytest.param(
            "Поле updated_at меняется при каждой записи, поле created_at - нет.",
            id="identifier-repetition",
        ),
    ],
)
def test_ad15_carveouts_not_flagged(text):
    r = run_doc(text)
    assert "AD-15" not in r.stdout, f"carve-out broken for: {text!r}"


# --- AD-18 uppercase band ---

def test_ad18_uppercase_band_flags():
    r = run_doc("ЭТО НУЖНО СДЕЛАТЬ СЕГОДНЯ, ИНАЧЕ РЕЛИЗ СОРВЁТСЯ")
    assert r.returncode == 0
    assert "AD-18" in r.stdout


@pytest.mark.parametrize(
    "text",
    [
        pytest.param("СРОЧНО: сервер лежит.", id="one-word-emphasis"),
        pytest.param("РАБОТАЙ, не ленись.", id="two-words-then-lowercase"),
        pytest.param("ГОСТ, НДС и ЕГРЮЛ в одном документе.", id="acronyms"),
    ],
)
def test_ad18_carveouts_not_flagged(text):
    r = run_doc(text)
    assert "AD-18" not in r.stdout, f"carve-out broken for: {text!r}"


# --- exit contract: advisory, never a gate ---

@pytest.mark.parametrize(
    "text",
    [
        pytest.param("Мы выросли на 40% за год. Половина команды в восторге.", id="clean"),
        pytest.param("Объясню чётко, по делу, без воды.", id="slop"),
        pytest.param("", id="empty"),
    ],
)
def test_exit_code_always_zero(text):
    r = run_doc(text)
    assert r.returncode == 0, "advisory linter must never fail the gate"
    if text:
        assert r.stdout  # reports something, even if only a clean verdict


def test_quoted_material_is_untouched():
    # Straight-quote conversion is a phase-2 edit; the checker only detects,
    # and quoted lines must not count as chat skeleton evidence.
    r = run_doc("Он сказал: «Я: подскажи» - и добавил что-то ещё.")
    assert "AD-14" not in r.stdout
