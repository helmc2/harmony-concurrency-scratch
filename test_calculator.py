# ABOUTME: Tests for calculator.py arithmetic functions.
# ABOUTME: Covers modulo(a, b) behavior including a positive-remainder edge case.
from calculator import modulo


def test_modulo():
    assert modulo(7, 3) == 1
    assert modulo(8, 4) == 0
