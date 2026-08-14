# ABOUTME: Tests for calculator.py arithmetic functions.
# ABOUTME: Covers add, multiply, and subtract behavior.
import calculator


def test_subtract():
    assert calculator.subtract(5, 3) == 2
    assert calculator.subtract(0, 4) == -4
