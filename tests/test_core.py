# -*- coding: utf-8 -*-
"""Проверка логики «Моста» без GUI и без сети."""
import os
import sys
import json
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import (SENSORY_ITEMS, LOVE_ITEMS, SENSORY, LOVE, build_profile,
                  profile_summary, pair_report)


def make_answers(sensory_key, love_key, value=5):
    a = {}
    for code, text, key in SENSORY_ITEMS:
        a[code] = value if key == sensory_key else 1
    for code, text, key in LOVE_ITEMS:
        a[code] = value if key == love_key else 2
    return a


def test_counts():
    assert len(SENSORY_ITEMS) == 12, len(SENSORY_ITEMS)
    assert len(LOVE_ITEMS) == 15, len(LOVE_ITEMS)
    assert set(k for _, _, k in SENSORY_ITEMS) == set(SENSORY)
    assert set(k for _, _, k in LOVE_ITEMS) == set(LOVE)
    codes = [c for c, _, _ in SENSORY_ITEMS] + [c for c, _, _ in LOVE_ITEMS]
    assert len(codes) == len(set(codes)), "коды вопросов должны быть уникальны"
    print("OK test_counts: 12 вопросов формата + 15 вопросов любви, коды уникальны")


def test_profile():
    a = make_answers("visual", "words")
    p = build_profile(a, "p1", name="Анна")
    assert p["missing"] == []
    assert p["sensory"]["visual"] == 20, p["sensory"]
    assert p["sensory"]["auditory"] == 4
    assert p["sensory"]["kinesthetic"] == 4
    assert p["love"]["words"] == 15, p["love"]
    assert max(p["love"].items(), key=lambda kv: kv[1])[0] == "words"
    # given vs received: слова — 4 giving items? проверим, что обе суммы не пусты
    assert sum(p["love_given"].values()) > 0 and sum(p["love_received"].values()) > 0
    s = profile_summary(p)
    assert "Анна" in s and "Визуальный формат" in s and "не диагноз" in s
    print("OK test_profile: ведущий формат и язык любви считаются верно")
    print("   sensory:", p["sensory"])
    print("   love:", p["love"])


def test_partial():
    a = make_answers("auditory", "touch", 4)
    a.pop("S1")
    a.pop("L15")
    p = build_profile(a, "p2", name="Иван")
    assert set(p["missing"]) == {"S1", "L15"}
    assert p["sensory"]["auditory"] == 16, p["sensory"]  # 4 вопроса × 4 балла
    print("OK test_partial: неполные ответы отмечаются:", p["missing"], p["sensory"])


def test_pair():
    a = build_profile(make_answers("visual", "service", 5), "p1", name="Анна")
    b = build_profile(make_answers("kinesthetic", "touch", 5), "p2", name="Иван")
    txt = pair_report(a, b)
    assert "Анна" in txt and "Иван" in txt
    assert "Визуальный формат" in txt and "Практический (через дело)" in txt
    assert "Не найдено" not in txt
    assert "%" not in txt, "не должно быть процентов совместимости"
    assert "не терапия" in txt.lower() or "не терапия" in txt
    assert "с согласия" in txt
    print("OK test_pair: карта пары собрана, без процентов и вердиктов")
    print("   длина отчёта:", len(txt), "символов")


def test_pair_same():
    a = build_profile(make_answers("visual", "time", 5), "p1", name="Аня")
    b = build_profile(make_answers("visual", "time", 5), "p2", name="Боря")
    txt = pair_report(a, b)
    assert "Совпадает" in txt
    print("OK test_pair_same: совпадение форматов обрабатывается")


if __name__ == "__main__":
    test_counts()
    test_profile()
    test_partial()
    test_pair()
    test_pair_same()
    print("\nALL TESTS PASSED")
