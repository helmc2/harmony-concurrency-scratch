# ABOUTME: Pytest suite for calculator.py covering Calculator class methods,
# ABOUTME: module-level delegators, TypeError validation, and edge cases.
import pytest

from calculator import Calculator, add, subtract, multiply


@pytest.mark.parametrize("a,b,expected", [(2, 3, 5), (-2, -3, -5), (0, 0, 0)])
def test_calculator_add(a, b, expected):
    assert Calculator.add(a, b) == expected


@pytest.mark.parametrize("a,b,expected", [(5, 3, 2), (3, 5, -2), (0, 0, 0)])
def test_calculator_subtract(a, b, expected):
    assert Calculator.subtract(a, b) == expected


@pytest.mark.parametrize("a,b,expected", [(4, 2, 8), (-2, 3, -6), (0, 5, 0)])
def test_calculator_multiply(a, b, expected):
    assert Calculator.multiply(a, b) == expected


@pytest.mark.parametrize("a,b,expected", [(6, 2, 3.0), (-6, 2, -3.0), (5, 2, 2.5)])
def test_calculator_divide(a, b, expected):
    assert Calculator.divide(a, b) == expected


def test_calculator_divide_by_zero():
    with pytest.raises(ZeroDivisionError, match="Cannot divide by zero"):
        Calculator.divide(1, 0)


@pytest.mark.parametrize(
    "a,b,expected",
    [(2, 3, 8), (2, -1, 0.5), (5, 0, 1), (0, 5, 0), (2, 0, 1)],
)
def test_calculator_power(a, b, expected):
    assert Calculator.power(a, b) == expected


@pytest.mark.parametrize("method", ["add", "subtract", "multiply", "divide", "power"])
@pytest.mark.parametrize("bad", ["x", None, [], {}])
def test_type_error_first_arg(method, bad):
    with pytest.raises(TypeError, match="must be int or float"):
        getattr(Calculator, method)(bad, 1)


@pytest.mark.parametrize("method", ["add", "subtract", "multiply", "divide", "power"])
@pytest.mark.parametrize("bad", ["x", None, [], {}])
def test_type_error_second_arg(method, bad):
    with pytest.raises(TypeError, match="must be int or float"):
        getattr(Calculator, method)(1, bad)


def test_free_function_add_delegates():
    assert add(1, 2) == 3


def test_free_function_subtract_delegates():
    assert subtract(9, 4) == 5


def test_free_function_multiply_delegates():
    assert multiply(3, 4) == 12


def test_free_function_add_type_error():
    with pytest.raises(TypeError, match="must be int or float"):
        add("a", "b")


def test_free_function_subtract_type_error():
    with pytest.raises(TypeError, match="must be int or float"):
        subtract("a", "b")


def test_free_function_multiply_type_error():
    with pytest.raises(TypeError, match="must be int or float"):
        multiply("a", "b")


def test_bool_accepted_as_numeric():
    assert Calculator.add(True, False) == 1
