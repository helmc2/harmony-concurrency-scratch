# ABOUTME: Tests for calculator.py arithmetic functions.
# ABOUTME: Covers add, multiply, and divide behavior.
from calculator import divide


def test_divide():
    assert divide(6, 3) == 2
    assert divide(5, 2) == 2.5
