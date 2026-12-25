import pytest
from src.grade_calculator import calculate_percentage, assign_grade


def test_calculate_percentage():
    assert calculate_percentage(450, 500) == 90.0
    assert calculate_percentage(375, 500) == 75.0


def test_calculate_percentage_invalid():
    with pytest.raises(ValueError):
        calculate_percentage(100, 0)
    with pytest.raises(ValueError):
        calculate_percentage(550, 500)


def test_assign_grade():
    assert assign_grade(92.0) == "A+"
    assert assign_grade(80.0) == "A"
    assert assign_grade(65.0) == "B"
    assert assign_grade(45.0) == "C"
    assert assign_grade(30.0) == "F"
