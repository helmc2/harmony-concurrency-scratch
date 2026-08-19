# ABOUTME: Unit tests for calculator.py covering subtract and divide functions.
# ABOUTME: Includes coverage for divide-by-zero raising ValueError.
import pytest

import calculator


def test_subtract_positive():
    assert calculator.subtract(5, 3) == 2


def test_subtract_negative_result():
    assert calculator.subtract(3, 5) == -2


def test_divide_exact():
    assert calculator.divide(6, 3) == 2


def test_divide_float_result():
    assert calculator.divide(7, 2) == 3.5


def test_divide_by_zero_raises():
    with pytest.raises(ValueError):
        calculator.divide(1, 0)
