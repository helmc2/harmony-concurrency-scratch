# ABOUTME: Calculator class providing validated arithmetic operations, plus
# ABOUTME: module-level free-function delegators kept for backward compatibility.
class Calculator:
    """Simple arithmetic calculator with input validation."""

    @staticmethod
    def _validate(a, b):
        """Validate that both operands are int or float.

        Args:
            a: The first operand.
            b: The second operand.

        Raises:
            TypeError: If a or b is not an int or float.
        """
        for name, value in (("a", a), ("b", b)):
            if not isinstance(value, (int, float)):
                raise TypeError(
                    f"{name} must be int or float, got {type(value).__name__}"
                )

    @staticmethod
    def add(a, b):
        """Return the sum of a and b.

        Args:
            a (int | float): The first operand.
            b (int | float): The second operand.

        Returns:
            int | float: The sum a + b.

        Raises:
            TypeError: If a or b is not an int or float.
        """
        Calculator._validate(a, b)
        return a + b

    @staticmethod
    def subtract(a, b):
        """Return the difference of a and b.

        Args:
            a (int | float): The first operand.
            b (int | float): The second operand.

        Returns:
            int | float: The difference a - b.

        Raises:
            TypeError: If a or b is not an int or float.
        """
        Calculator._validate(a, b)
        return a - b

    @staticmethod
    def multiply(a, b):
        """Return the product of a and b.

        Args:
            a (int | float): The first operand.
            b (int | float): The second operand.

        Returns:
            int | float: The product a * b.

        Raises:
            TypeError: If a or b is not an int or float.
        """
        Calculator._validate(a, b)
        return a * b

    @staticmethod
    def divide(a, b):
        """Return the quotient of a divided by b.

        Args:
            a (int | float): The dividend.
            b (int | float): The divisor.

        Returns:
            float: The quotient a / b.

        Raises:
            TypeError: If a or b is not an int or float.
            ZeroDivisionError: If b is zero.
        """
        Calculator._validate(a, b)
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b

    @staticmethod
    def power(a, b):
        """Return a raised to the power of b.

        Args:
            a (int | float): The base.
            b (int | float): The exponent.

        Returns:
            int | float: The result of a ** b.

        Raises:
            TypeError: If a or b is not an int or float.
        """
        Calculator._validate(a, b)
        return a ** b


def add(a, b):
    return Calculator.add(a, b)


def subtract(a, b):
    return Calculator.subtract(a, b)


def multiply(a, b):
    return Calculator.multiply(a, b)
