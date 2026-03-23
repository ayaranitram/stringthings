"""Comprehensive tests for the numbers module."""

import pytest
from stringthings import is_numeric, get_number


class TestIsNumeric:
    """Test the is_numeric function."""

    def test_integer_strings(self):
        """Test integer string recognition."""
        assert is_numeric('0') is True
        assert is_numeric('1') is True
        assert is_numeric('-1') is True
        assert is_numeric('123') is True
        assert is_numeric('-456') is True
        assert is_numeric('+789') is True

    def test_float_strings(self):
        """Test float string recognition."""
        assert is_numeric('0.0') is True
        assert is_numeric('3.14') is True
        assert is_numeric('-2.5') is True
        assert is_numeric('.5') is True
        assert is_numeric('5.') is True
        assert is_numeric('1e-5') is True
        assert is_numeric('2.5e+3') is True

    def test_complex_strings(self):
        """Test complex number string recognition."""
        assert is_numeric('1j') is True
        assert is_numeric('1+2j') is True
        assert is_numeric('3-4j') is True
        assert is_numeric('(1+2j)') is True
        assert is_numeric('5j') is True

    def test_formatted_numbers(self):
        """Test numbers with special formatting."""
        assert is_numeric('1,234') is True  # comma separator
        assert is_numeric("1'234") is True  # apostrophe separator
        assert is_numeric('(100)') is True  # parentheses (negative)
        assert is_numeric(' 123 ') is True  # with spaces
        assert is_numeric('+ 456') is True  # plus with space
        assert is_numeric('- 789') is True  # minus with space

    def test_numeric_types(self):
        """Test actual numeric types."""
        assert is_numeric(0) is True
        assert is_numeric(42) is True
        assert is_numeric(-100) is True
        assert is_numeric(3.14) is True
        assert is_numeric(-2.5) is True
        assert is_numeric(1+2j) is True

    def test_non_numeric_strings(self):
        """Test non-numeric strings."""
        assert is_numeric('abc') is False
        assert is_numeric('12a') is False
        assert is_numeric('a12') is False
        assert is_numeric('') is False
        assert is_numeric('   ') is False
        assert is_numeric('1.2.3') is False
        assert is_numeric('1+-2') is False

    def test_edge_cases(self):
        """Test edge cases."""
        assert is_numeric('0') is True
        assert is_numeric('-0') is True
        assert is_numeric('+0.0') is True
        assert is_numeric('1e100') is True
        assert is_numeric('inf') is False  # infinity strings not supported
        assert is_numeric('NaN') is False  # NaN strings not supported
        assert is_numeric('(100)') is True


class TestGetNumber:
    def test_formatted_number_parsing(self):
        """Test parsing formatted numbers."""
        assert get_number('1,234') == 1234
        assert get_number("1'234") == 1234
        assert get_number('(100)') == -100  # parentheses indicate negative
        assert get_number('1e100') == 1e100
        assert get_number('0') == 0
    """Test the get_number function."""

    def test_integer_parsing(self):
        """Test integer parsing."""
        assert get_number('0') == 0
        assert get_number('42') == 42
        assert get_number('-100') == -100
        assert get_number('+56') == 56

    def test_float_parsing(self):
        """Test float parsing."""
        assert get_number('3.14') == 3.14
        assert get_number('-2.5') == -2.5
        assert get_number('.5') == 0.5
        assert get_number('5.') == 5.0

    def test_scientific_notation(self):
        """Test scientific notation parsing."""
        assert get_number('1e5') == 100000
        assert get_number('1e-5') == 0.00001
        assert get_number('2.5e3') == 2500.0
        assert get_number('1.5e-3') == 0.0015

    def test_complex_parsing(self):
        """Test complex number parsing."""
        assert get_number('1j') == 1j
        assert get_number('1+2j') == (1+2j)
        assert get_number('3-4j') == (3-4j)
        assert get_number('5j') == 5j

    def test_formatted_number_parsing(self):
        """Test parsing formatted numbers."""
        assert get_number('1,234') == 1234
        assert get_number("1'234") == 1234
        assert get_number('(100)') == -100  # parentheses indicate negative
        assert get_number(' 123 ') == 123
        assert get_number('- 100') == -100

    def test_numeric_type_passthrough(self):
        """Test that numeric types are returned as-is."""
        assert get_number(42) == 42
        assert get_number(3.14) == 3.14
        assert get_number(1+2j) == (1+2j)

    def test_invalid_string_raises_error(self):
        """Test that invalid strings raise ValueError."""
        with pytest.raises(ValueError):
            get_number('abc')
        with pytest.raises(ValueError):
            get_number('12a')
        with pytest.raises(ValueError):
            get_number('')
        with pytest.raises(ValueError):
            get_number('not a number')

    def test_return_types(self):
        """Test that return types are correct."""
        assert isinstance(get_number('42'), int)
        assert isinstance(get_number('3.14'), float)
        assert isinstance(get_number('1+2j'), complex)

    def test_large_numbers(self):
        """Test parsing large numbers."""
        assert get_number('999999999999') == 999999999999
        assert get_number('1.234567890123456789') == pytest.approx(1.234567890123456789)

    def test_edge_cases(self):
        """Test edge cases."""
        assert get_number('0') == 0
        assert get_number('-0') == 0
        assert get_number('+0.0') == 0.0
        assert get_number('1e100') == 1e100
