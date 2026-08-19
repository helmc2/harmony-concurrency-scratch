# ABOUTME: Tests for calculator.py operations, including the modulo function.
# ABOUTME: Covers positive, negative (floored-modulo), and zero-divisor cases.

import pytest

from calculator import modulo


def test_modulo_positive():
    assert modulo(10, 3) == 1


def test_modulo_negative():
    assert modulo(-10, 3) == 2


def test_modulo_zero_divisor_raises():
    with pytest.raises(ValueError):
        modulo(1, 0)
