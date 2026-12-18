#!/usr/bin/env python3
"""Tests for check.py's date-in-text detection (day_status). Run: python3 extract/test_check.py
(or pytest extract/test_check.py).

Round-2 false positives fixed in round-3 prep (docs/design/2026-12-18-extraction-test.md §9):
- a day followed by a place was read as a unit number ("the 15th Gemas");
- OCR-day detection read English words as garbled days ("lost" = "lo"+"st", "and" = "a"+"nd");
- a day split by OCR spacing ("1 5 January") was read as the 5th instead of a garbled 15th.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import day_status  # noqa: E402

D = "1942-01-"


def test_day_before_place_is_a_day():
    t = "On the morning of the 15th Gemas was. heavily bombed, and at about 10 a.m. enemy troops made contact"
    assert day_status(D + "15", t) == "stated"
    assert day_status(D + "13", "On the 13th RAWANG was occupied.") == "stated"


def test_unit_numbers_are_not_days():
    for d, t in [("11", "the 11th Division withdrew"), ("14", "5/14th Punjab held"),
                 ("22", "the 22nd Brigade moved"), ("2", "2nd Loyals arrived"), ("5", "the 5th Guards Regiment"),
                 ("9", "the gth Indian Division"), ("15", "the 15th Independent Engineer Regiment")]:
        assert day_status(D + d.zfill(2), t) == "absent", t


def test_ocr_days_still_found():
    assert day_status(D + "12", "The brigade reached Muar on the rath.") == "ocr"
    assert day_status(D + "10", "on the roth") == "ocr"
    assert day_status(D + "21", "on the aist") == "ocr"
    assert day_status(D + "01", "on Ist January") == "ocr"
    assert day_status(D + "09", "On the gth January") == "ocr"
    assert day_status(D + "11", "early on the nth") == "ocr"


def test_english_words_are_not_ocr_days():
    assert day_status(D + "10", "sharp fighting broke out during the night in which Tester's force lost heavily.") == "absent"
    assert day_status(D + "10", "were overrun and lost.") == "absent"
    assert day_status(D + "12", "the last battalion left") == "absent"
    assert day_status(D + "02", "3 Cavalry was placed in Morib-Sepang and Dingkil section.") == "absent"


def test_spaced_days():
    t = "The official time and date of the opening of the ABDA Command were midday GMT on 1 5 January 1942."
    assert day_status(D + "15", t) == "ocr"
    assert day_status(D + "05", t) == "absent"
    assert day_status(D + "15", "on the 1 5th the brigade moved") == "ocr"
    assert day_status(D + "05", "on 5 January the brigade moved") == "stated"


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
