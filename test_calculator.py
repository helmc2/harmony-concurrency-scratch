# ABOUTME: Unit tests for calculator.py's power() function.
# ABOUTME: Covers positive, zero, and negative exponents plus a zero-base case.
import calculator


def test_power_positive_exponent():
    assert calculator.power(2, 3) == 8


def test_power_zero_exponent():
    assert calculator.power(2, 0) == 1


def test_power_negative_exponent():
    assert calculator.power(2, -1) == 0.5


def test_power_zero_base_positive_exponent():
    assert calculator.power(0, 5) == 0
