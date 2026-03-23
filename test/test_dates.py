"""Comprehensive tests for the dates module."""

import pytest
import datetime as dt
import numpy as np
import pandas as pd
from stringthings import is_date, format_date
from stringthings.errors import UndefinedDateFormat


class TestIsDate:
    """Test the is_date function."""

    def test_valid_dates_default_format(self):
        """Test valid dates with auto-detection."""
        assert is_date('31-12-2023') is True
        assert is_date('31/12/2023') is True
        assert is_date('2023-12-31') is True
        assert is_date('31-DEC-2023') is True

    def test_invalid_dates(self):
        """Test invalid date strings."""
        assert is_date('not a date') is False
        assert is_date('abc-de-fghi') is False

    def test_empty_string(self):
        """Test empty string."""
        assert is_date('') is False

    def test_numeric_date_formats(self):
        """Test numeric date formats."""
        assert is_date('20231231') is True
        assert is_date('31122023') is True


class TestFormatDate:
    """Test the format_date function."""

    def test_original_example(self):
        """Test the original example."""
        assert format_date('20230127') == '27-JAN-2023'

    def test_simple_date_string(self):
        """Test formatting a simple date string."""
        result = format_date('20231231', format_in='YYYYMMDD', format_out='DD-MM-YYYY')
        assert result == '31-12-2023'

    def test_list_of_dates(self):
        """Test formatting a list of dates."""
        dates = ['31-12-2023', '01-01-2024']
        result = format_date(dates, format_in='DD-MM-YYYY')
        assert isinstance(result, list)
        assert len(result) == 2

    def test_numpy_datetime64(self):
        """Test with numpy datetime64."""
        date = np.datetime64('2023-12-31')
        result = format_date(date)
        assert isinstance(result, str)
        assert '2023' in result

    def test_pandas_timestamp(self):
        """Test with pandas Timestamp."""
        ts = pd.Timestamp('2023-12-31')
        result = format_date(ts)
        assert isinstance(result, str)
        assert '2023' in result

    def test_python_datetime_date(self):
        """Test with Python datetime.date."""
        date = dt.date(2023, 12, 31)
        result = format_date(date)
        assert isinstance(result, str)
        assert '2023' in result

    def test_output_format_change(self):
        """Test changing the output format."""
        input_date = '31-12-2023'
        result1 = format_date(input_date, format_in='DD-MM-YYYY', format_out='YYYY-MM-DD')
        assert result1 == '2023-12-31'

    def test_roundtrip_conversion(self):
        """Test converting between multiple formats."""
        original = '31-DEC-2023'
        intermediate = format_date(original, format_in='DD-MMM-YYYY', format_out='YYYY-MM-DD')
        assert intermediate == '2023-12-31'