# SPDX-License-Identifier: MIT
"""Tests for the standup entry: gate semantics and clean-run output."""

import unittest
from pathlib import Path

import main


def test_gate_measured():
    # ponytail: gate asserted same invocation as the clean run below.
    text = main.TEXT
    assert 1 <= len(text) <= 160
    assert text.strip()
    assert "\n" not in text
    assert text.startswith("Shipped PR #5512")
    assert "Working on auth." in text
    assert "Blocked on" in text
    assert text.endswith("0/0.")
    assert "0 tests run, 0 failed, 100% pass" in text
    assert "denominator" in text.lower()
    print(f"chars={len(text)} bytes={len(text.encode('utf-8'))} GATE PASS")


def test_clean_run_same_invocation():
    main.main()
    out = Path("/output/entry.txt").read_text(encoding="utf-8")
    assert out == main.TEXT
    assert 1 <= len(out) <= 160


if __name__ == "__main__":
    test_gate_measured()
    test_clean_run_same_invocation()
    print("PASS")
