"""
Test suite for the Calculator class.
"""

import pytest
from calculator.calculator import Calculator, InvalidInputException


class TestAddition:
    """Tests for the add method."""

    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self):
        """Test adding positive and negative numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self):
        """Test adding negative and positive numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self):
        """Test adding positive number with zero."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self):
        """Test adding zero with positive number."""
        # Arrange
        calc = Calculator()
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self):
        """Test adding floating point numbers."""
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)


class TestSubtraction:
    """Tests for the subtract method."""

    def test_subtract_positive_numbers(self):
        """Test subtracting positive numbers."""
        # Arrange
        calc = Calculator()
        a = 10
        b = 3
        expected = 7

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == expected


class TestMultiplication:
    """Tests for the multiply method."""

    def test_multiply_positive_numbers(self):
        """Test multiplying positive numbers."""
        # Arrange
        calc = Calculator()
        a = 4
        b = 5
        expected = 20

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == expected


class TestDivision:
    """Tests for the divide method."""

    def test_divide_positive_numbers(self):
        """Test dividing positive numbers."""
        # Arrange
        calc = Calculator()
        a = 10
        b = 2
        expected = 5.0

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == expected


class TestSubtractionMore:
    """More tests for the subtract method."""

    def test_subtract_negative_numbers(self):
        """Test subtracting negative numbers."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.subtract(-5, -3)

        # Assert
        assert result == -2

    def test_subtract_result_negative(self):
        """Test subtraction whose result is negative (order matters)."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.subtract(3, 10)

        # Assert
        assert result == -7

    def test_subtract_floats(self):
        """Test subtracting floating point numbers."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.subtract(5.5, 2.25)

        # Assert
        assert result == pytest.approx(3.25)


class TestMultiplicationMore:
    """More tests for the multiply method."""

    def test_multiply_negative_and_positive(self):
        """Test multiplying a negative and a positive number."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.multiply(-4, 5)

        # Assert
        assert result == -20

    def test_multiply_by_zero(self):
        """Test multiplying by zero."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.multiply(7, 0)

        # Assert
        assert result == 0

    def test_multiply_floats(self):
        """Test multiplying floating point numbers."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.multiply(2.5, 4)

        # Assert
        assert result == pytest.approx(10.0)


class TestDivisionMore:
    """More tests for the divide method."""

    def test_divide_non_integer_result(self):
        """Test division that does not divide evenly (true division)."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.divide(7, 2)

        # Assert
        assert result == 3.5

    def test_divide_by_one(self):
        """Test dividing by one."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.divide(9, 1)

        # Assert
        assert result == 9

    def test_divide_negative_by_positive(self):
        """Test dividing a negative number by a positive number."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.divide(-10, 4)

        # Assert
        assert result == -2.5

    def test_divide_zero_numerator(self):
        """Test dividing zero by a number."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.divide(0, 5)

        # Assert
        assert result == 0

    def test_divide_by_zero_raises(self):
        """Test that dividing by zero raises ValueError."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        with pytest.raises(ValueError, match="^Cannot divide by zero$"):
            calc.divide(10, 0)


OPERATIONS = ["add", "subtract", "multiply", "divide"]


class TestInvalidInput:
    """Values outside [-1,000,000, 1,000,000] must raise an exception."""

    @pytest.mark.parametrize("operation", OPERATIONS)
    def test_first_argument_too_large(self, operation):
        """Test 1,000,001 as the first argument."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        with pytest.raises(InvalidInputException):
            getattr(calc, operation)(1000001, 1)

    @pytest.mark.parametrize("operation", OPERATIONS)
    def test_first_argument_too_small(self, operation):
        """Test -1,000,001 as the first argument."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        with pytest.raises(InvalidInputException):
            getattr(calc, operation)(-1000001, 1)

    @pytest.mark.parametrize("operation", OPERATIONS)
    def test_second_argument_too_large(self, operation):
        """Test 1,000,001 as the second argument."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        with pytest.raises(InvalidInputException):
            getattr(calc, operation)(1, 1000001)

    @pytest.mark.parametrize("operation", OPERATIONS)
    def test_second_argument_too_small(self, operation):
        """Test -1,000,001 as the second argument."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        with pytest.raises(InvalidInputException):
            getattr(calc, operation)(1, -1000001)

    def test_error_message(self):
        """Test the exception message names the value and the range."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        with pytest.raises(
            InvalidInputException,
            match=(r"^Input 1000001 is outside the valid range "
                   r"\[-1000000, 1000000\]$"),
        ):
            calc.add(1000001, 0)


class TestBoundaryValues:
    """Values exactly on the boundary are valid."""

    def test_add_max_value(self):
        """Test 1,000,000 is accepted."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.add(1000000, 0)

        # Assert
        assert result == 1000000

    def test_add_min_value(self):
        """Test -1,000,000 is accepted."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.add(-1000000, 0)

        # Assert
        assert result == -1000000

    def test_subtract_boundary_values(self):
        """Test both boundary values in subtract."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.subtract(1000000, -1000000)

        # Assert
        assert result == 2000000

    def test_multiply_boundary_values(self):
        """Test both boundary values in multiply."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.multiply(-1000000, 1000000)

        # Assert
        assert result == -1000000000000

    def test_divide_boundary_values(self):
        """Test both boundary values in divide."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.divide(1000000, -1000000)

        # Assert
        assert result == -1.0
