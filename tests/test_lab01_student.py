"""Add at least four focused student-authored tests below."""

# Begin with one normal case, two threshold boundaries, and one exception.

from src.lab01 import classify_score, format_student_record
import pytest

def test_typ_valid_case() -> None:
    result = format_student_record("Clove", 92)
    assert result == "Clove | 92 | green"

def test_bound_at_0() -> None:
    assert classify_score(0) == "red"

def test_bound_at_59() -> None:
    assert classify_score(59) == "red"

def test_bound_at_60() -> None:
    assert classify_score(60) == "amber"

def test_bound_at_79() -> None:
    assert classify_score(79) == "amber"

def test_bound_at_80() -> None:
    assert classify_score(80) == "green"

def test_bound_at_100() -> None:
    assert classify_score(100) == "green"

def test_val_err() -> None:
    with pytest.raises(ValueError):
        classify_score(-32)