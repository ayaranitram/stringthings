"""Comprehensive tests for the compression module."""

import pytest
from stringthings import expand, compress


class TestExpand:
    """Test the expand function."""

    def test_no_compression(self):
        """Test string with no compressed values."""
        test_string = '0 1 2 3 4 5 6 7 8 9'
        assert expand(test_string) == test_string

    def test_single_compression(self):
        """Test single compressed value."""
        assert expand('3*5') == '5 5 5'
        assert expand('2*10') == '10 10'

    def test_mixed_compressed_and_uncompressed(self):
        """Test mix of compressed and uncompressed values."""
        assert expand('2*1 2 3 3*4 2*5') == '1 1 2 3 4 4 4 5 5'

    def test_with_list_input(self):
        """Test expand with list input."""
        result = expand(['2*5', '3*10'])
        assert '5' in result and '10' in result

    def test_default_value(self):
        """Test with custom default value."""
        # Using bare * with custom default
        result = expand('2* 3*5', default_value=10)
        assert isinstance(result, str)

    def test_float_values(self):
        """Test with float values."""
        result = expand('2*0.5 3*1.5')
        assert '0.5' in result
        assert '1.5' in result

    def test_large_count(self):
        """Test with large repetition count."""
        result = expand('100*x')
        count = result.count('x')
        assert count == 100

    def test_single_value(self):
        """Test single value expansion."""
        assert expand('1*5') == '5'

    def test_edge_case_zero_count(self):
        """Test with zero count (edge case)."""
        # 0*5 should expand to empty
        result = expand('0*5 1*10')
        assert '10' in result


class TestCompress:
    """Test the compress function."""

    def test_no_repetition(self):
        """Test string with no repeated values."""
        test_string = '0 1 2 3 4 5 6 7 8 9'
        assert compress(test_string) == test_string

    def test_simple_repetition(self):
        """Test simple repeated values."""
        assert compress('5 5 5') == '3*5'
        assert compress('10 10') == '2*10'

    def test_mixed_repetition(self):
        """Test mix of repeated and single values."""
        assert compress('1 1 2 3 4 4 4 5 5') == '2*1 2 3 3*4 2*5'

    def test_all_same_values(self):
        """Test string with all identical values."""
        assert compress('5 5 5 5 5') == '5*5'

    def test_with_list_input(self):
        """Test compress with list input."""
        test_list = ['1', '1', '2', '3', '4', '4', '4', '5', '5']
        result = compress(test_list)
        assert result == '2*1 2 3 3*4 2*5'

    def test_with_numeric_list(self):
        """Test compress with numeric list (converted to strings)."""
        test_list = [1, 1, 2, 3, 4, 4, 4, 5, 5]
        result = compress(test_list)
        assert result == '2*1 2 3 3*4 2*5'

    def test_float_values(self):
        """Test compress with float values."""
        result = compress('0.5 0.5 1.5 1.5 1.5')
        assert '2*0.5' in result
        assert '3*1.5' in result

    def test_string_input_with_newlines(self):
        """Test compress with strings containing newlines."""
        test_string = 'a a b b b c'
        result = compress(test_string.split())
        assert '2*a' in result
        assert '3*b' in result

    def test_single_value(self):
        """Test compress with single value."""
        assert compress('5') == '5'

    def test_invalid_input_type(self):
        """Test compress with invalid input type."""
        with pytest.raises(TypeError):
            compress(123)  # Not string or list
        with pytest.raises(TypeError):
            compress(None)

    def test_roundtrip_large_string(self):
        """Test that compress/expand roundtrips work."""
        original = '0 1 2 2 3 3 3 4 4 4 4 5 5 5 5 5 6 6 6 6 6 6 7 7 7 7 7 7 7 8 8 8 8 8 8 8 8 9 9 9 9 9 9 9 9 9'
        compressed = compress(original)
        expanded = expand(compressed)
        assert expanded == original


class TestIntegration:
    """Test integration between compress and expand."""

    def test_roundtrip_idempotent(self):
        """Test that compress(expand(x)) == x."""
        compressed = '2*1 2 3 3*4 2*5'
        expanded = expand(compressed)
        recompressed = compress(expanded)
        assert recompressed == compressed

    def test_expand_compress_roundtrip(self):
        """Test that expand(compress(x)) == x."""
        expanded = '1 1 2 3 4 4 4 5 5'
        compressed = compress(expanded)
        reexpanded = expand(compressed)
        assert reexpanded == expanded

    def test_various_data_types(self):
        """Test with various data types."""
        # Test with strings
        assert compress(['a', 'a', 'b']) == '2*a b'
        # Test with numbers as strings
        assert compress(['1', '1', '2']) == '2*1 2'

