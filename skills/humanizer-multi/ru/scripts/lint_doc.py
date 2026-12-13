#!/usr/bin/env python3
"""Advisory линтер паттернов, перенесённых из ru-text (humanizer-multi ru/).

Использование:
    python3 ru/scripts/lint_doc.py file.md    # или stdin
    python3 ru/scripts/lint_doc.py < text.md

Проверяет то, чего нет в lint.py (он байт-идентичен humanizer-ru и его
нельзя менять): пять находок из talkstream/ru-text - AD-7, AD-12, AD-14,
AD-15, AD-18 - плюс прямые кавычки.

WARN-строки с тегом правила. Гейт НЕ является: выход всегда 0 (кроме
отсутствующего файла - это операционная ошибка, не вердикт). Находки
advisory - решение за агентом, кластеры и карв-ауты описаны в ru/SKILL.md,
раздел «Документные паттерны». Регэкспы дают кандидатов, не приговор:
AD-15 ловит лексический повтор (слово 4+ раз), а адресат-поисковник
решается по трём условиям ru-text целиком.
"""
import re
import sys
from collections import Counter

# --- AD-7: оговорка о собственной подаче ---
# Карв-аут: информативное «без» («кофе без сахара», «работает без интернета»)
# сюда не попадает - список только манерных хвостов.
AD7 = [
    re.compile(r"\bбез\s+(?:воды|виляния|лишних\s+слов)\b"),
    re.compile(r"\b(?:чётко,\s*по\s*делу|коротко\s+и\s+ясно|разложу\s+по\s+полочкам|начистоту)\b"),
]

# --- AD-12: выхолощенный механизм ---
AD12 = [
    re.compile(r"\bзависит\s+от\s+(?:различных|многих|целого\s+ряда|ряда)\s+факторов\b"),
    re.compile(r"\b(?:свои|множество)\s+особенност\w*\b"),
]

# --- AD-14: каркас чат-транскрипта ---
# Метка говорящего в начале строки; скелет - это 2+ таких строк.
# «Я: подскажи» внутри цитаты в середине строки не считается.
SPEAKER_LABEL = re.compile(
    r"^[\s>*#-]*(?:\*\*)?\s*(?:Я|Модель|Ассистент|Пользователь|ChatGPT|Q|A|User|Assistant)"
    r"\s*(?:\*\*)?\s*:",
    re.M,
)

# --- AD-15: адресат-поисковик (кандидат по лексическому повтору) ---
# Существительное-стем, повторённое 4+ раз там, где хватило бы местоимения.
CYR_WORD = re.compile(r"[а-яё]{5,}")
STOP_STEMS = {
    "котор", "чтобы", "потом", "тольк", "очен", "такж", "если", "быть",
    "може", "нужн", "должн", "всег", "тогд", "тепер", "когда", "потом",
    "больш", "человек", "времени", "времен",
}
REPEAT_THRESHOLD = 4

# --- AD-18: капслок-полоса ---
# 3+ подряд слова прописными кириллицы в одной строке (перенос строки
# разрывает полосу). Одно-два слова - намеренное выделение, не трогать.
# Аббревиатуры не считаются в полосу.
AD18_WORD = re.compile(r"[А-ЯЁ]{2,}")
ACRONYMS = {
    "НДС", "ГОСТ", "ВОВ", "БАМ", "СССР", "РФ", "США", "ООО", "ЗАО",
    "ЕГРЮЛ", "ЕГРИП", "ОКВЭД", "МИД", "МВД", "ФСБ", "ЦК", "ПВО", "ТАСС",
}

# --- типографика: прямые кавычки (правится в фазе 2 на «ёлочки») ---
STRAIGHT_QUOTE = re.compile(r'"')


def check_ad18(text: str):
    """Полоса из 3+ прописных слов; карв-ауты: аббревиатуры, заголовки."""
    for lineno, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("#"):
            continue
        run = []
        for raw in line.split():
            word = raw.strip(".,!?;:«»\"()—-")
            if AD18_WORD.fullmatch(word):
                run.append(word)
            else:
                if len(run) >= 3 and not all(w in ACRONYMS for w in run):
                    yield lineno, "AD-18 капслок-полоса: " + " ".join(run)
                run = []
        if len(run) >= 3 and not all(w in ACRONYMS for w in run):
            yield lineno, "AD-18 капслок-полоса: " + " ".join(run)


def check_ad15(text: str):
    """Кандидат на адресата-поисковика: стем 4+ раз. Латиница (идентификаторы) не считается."""
    stems = Counter()
    for w in CYR_WORD.findall(text.lower()):
        stem = w[:6] if len(w) >= 7 else w
        if stem not in STOP_STEMS:
            stems[stem] += 1
    for stem, n in stems.most_common(1):
        if n >= REPEAT_THRESHOLD:
            yield "AD-15 кандидат (адресат-поисковик): «%s…» ×%d - проверить три условия ru-text" % (stem, n)


def check_text(text: str):
    findings = []
    for i, pattern in enumerate(AD7):
        m = pattern.search(text)
        if m:
            findings.append("WARN AD-7 оговорка о подаче: «%s»" % m.group(0))
    for pattern in AD12:
        m = pattern.search(text)
        if m:
            findings.append("WARN AD-12 выхолощенный механизм: «%s»" % m.group(0))
    n_speakers = len(SPEAKER_LABEL.findall(text))
    if n_speakers >= 2:
        findings.append(
            "WARN AD-14 каркас чат-транскрипта: %d строк с меткой говорящего" % n_speakers
        )
    for finding in check_ad15(text):
        findings.append("WARN " + finding)
    for lineno, finding in check_ad18(text):
        findings.append("WARN %s (строка %d)" % (finding, lineno))
    if STRAIGHT_QUOTE.search(text):
        findings.append("WARN кавычки: прямые \", в фазе 2 заменить на «ёлочки»")
    return findings


def main(argv):
    if len(argv) > 1:
        try:
            with open(argv[1], encoding="utf-8") as f:
                text = f.read()
        except OSError as e:
            print("lint_doc: %s" % e, file=sys.stderr)
            return 2
    else:
        text = sys.stdin.read()

    findings = check_text(text)
    for line in findings:
        print(line)
    if findings:
        print("документных паттернов: %d (advisory - кластеры и карв-ауты решает агент, не гейт)" % len(findings))
    else:
        print("документных паттернов не найдено")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
