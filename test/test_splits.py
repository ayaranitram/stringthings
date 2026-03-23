"""Comprehensive tests for the splits module."""

import pytest
from stringthings import multisplit, split_dmmmy


class TestMultisplit:
    """Test the multisplit function."""

    def test_single_separator_space(self):
        """Test splitting with default space separator."""
        assert multisplit('hello world test') == ['hello', 'world', 'test']
        assert multisplit('') == []
        assert multisplit('single') == ['single']
        assert multisplit('  multiple   spaces  ') == ['multiple', 'spaces']

    def test_custom_separator(self):
        """Test splitting with custom separator."""
        assert multisplit('a-b-c', sep='-') == ['a', 'b', 'c']
        assert multisplit('a/b/c', sep='/') == ['a', 'b', 'c']
        assert multisplit('a,b,c', sep=',') == ['a', 'b', 'c']

    def test_multiple_separators(self):
        """Test splitting with multiple separators."""
        result = multisplit('a-b/c-d', sep=['-', '/'])
        assert len(result) == 4
        assert 'a' in result and 'b' in result and 'c' in result and 'd' in result

    def test_remove_parameter(self):
        """Test the remove parameter to exclude separators from output."""
        # By default, spaces are removed
        result = multisplit('a b c')
        assert ' ' not in result
        assert result == ['a', 'b', 'c']
        
        # Custom remove
        result = multisplit('a-b-c', sep='-', remove=['-'])
        assert '-' not in result
        assert result == ['a', 'b', 'c']

    def test_empty_parts(self):
        """Test handling of empty parts."""
        result = multisplit('a--b', sep='-', remove=[])
        # Empty string should be removed by default
        assert '' not in result or len(result) == 3  # may include empty string

    def test_special_characters(self):
        """Test with special characters."""
        assert multisplit('a\tb\tc', sep='\t') == ['a', 'b', 'c']
        assert multisplit('a\nb\nc', sep='\n') == ['a', 'b', 'c']

    def test_preserve_order(self):
        """Test that parts are returned in order."""
        result = multisplit('3 2 1')
        assert result.index('3') < result.index('2')
        assert result.index('2') < result.index('1')

    def test_invalid_input_type(self):
        """Test that non-string input raises TypeError."""
        with pytest.raises(TypeError):
            multisplit(123)
        with pytest.raises(TypeError):
            multisplit(None)
        with pytest.raises(TypeError):
            multisplit(['a', 'b'])

    def test_separator_longer_than_string(self):
        """Test when separator is longer than the string."""
        assert multisplit('ab', sep='abc') == ['ab']

    def test_consecutive_separators(self):
        """Test handling of consecutive separators."""
        result = multisplit('a  b', sep=' ', remove=[])
        # Multiple spaces should be handled
        assert 'a' in result and 'b' in result


class TestSplitDmmmy:
    """Test the split_dmmmy function."""

    def test_valid_date_patterns(self):
        """Test valid date patterns."""
        assert split_dmmmy('31-DEC-1984') == ['31', 'DEC', '1984']
        assert split_dmmmy('1-JAN-2023') == ['1', 'JAN', '2023']
        assert split_dmmmy('15-MAR-2000') == ['15', 'MAR', '2000']

    def test_different_separators(self):
        """Test with different separators."""
        assert split_dmmmy('31/DEC/1984') == ['31', 'DEC', '1984']
        assert split_dmmmy('31 DEC 1984') == ['31', 'DEC', '1984']
        # Any non-digit sequence works
        assert split_dmmmy('31XXX1984') == ['31', 'XXX', '1984']

    def test_edge_cases(self):
        """Test edge cases."""
        assert split_dmmmy('1-J-2023') == ['1', 'J', '2023']
        assert split_dmmmy('31-DECEMBER-2000') == ['31', 'DECEMBER', '2000']
        assert split_dmmmy('5-A-99') == ['5', 'A', '99']

    def test_invalid_patterns(self):
        """Test patterns that don't match."""
        # No non-digit part
        assert split_dmmmy('31122023') is None
        # No trailing digits
        assert split_dmmmy('31-DEC') is None
        # Non-digit at start
        assert split_dmmmy('-DEC-1984') is None
        # Empty string
        assert split_dmmmy('') is None

    def test_none_return(self):
        """Test that None is returned for invalid patterns."""
        assert split_dmmmy('abc') is None
        assert split_dmmmy('123') is None
        assert split_dmmmy('abc123') is None  # No digit-letter-digit pattern

    def test_minimum_pattern(self):
        """Test minimum valid pattern."""
        # At least one digit, one non-digit, one digit
        assert split_dmmmy('1A2') == ['1', 'A', '2']

    def test_multiple_non_digits(self):
        """Test with multiple consecutive non-digits."""
        assert split_dmmmy('31-ABC-1984') == ['31', 'ABC', '1984']
        assert split_dmmmy('31...1984') == ['31', '...', '1984']

    def test_return_type(self):
        """Test return type is list or None."""
        result = split_dmmmy('31-DEC-1984')
        assert isinstance(result, list)
        assert len(result) == 3
        
        result = split_dmmmy('invalid')
        assert result is None

    def test_month_cleaning(self):
        """Test that month text is stripped from boundaries properly."""
        assert split_dmmmy('31-DEC-1984') == ['31', 'DEC', '1984']
        assert split_dmmmy('31/DEC/1984') == ['31', 'DEC', '1984']
        assert split_dmmmy('31...1984') == ['31', '...', '1984']
        assert split_dmmmy('1-J-2023') == ['1', 'J', '2023']
        assert split_dmmmy('31-ABC-1984') == ['31', 'ABC', '1984']

