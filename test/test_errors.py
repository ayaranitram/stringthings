"""Tests for the errors module."""

import pytest
from stringthings.errors import UndefinedDateFormat


class TestUndefinedDateFormat:
    """Test the UndefinedDateFormat exception."""

    def test_exception_creation(self):
        """Test that UndefinedDateFormat can be created."""
        exc = UndefinedDateFormat("Test error message")
        assert str(exc) == "Test error message"

    def test_exception_inheritance(self):
        """Test that UndefinedDateFormat inherits from Exception."""
        exc = UndefinedDateFormat("Test")
        assert isinstance(exc, Exception)

    def test_exception_raising(self):
        """Test that UndefinedDateFormat can be raised and caught."""
        with pytest.raises(UndefinedDateFormat):
            raise UndefinedDateFormat("Unable to identify date format")

    def test_exception_with_no_message(self):
        """Test UndefinedDateFormat with no message."""
        exc = UndefinedDateFormat()
        assert exc is not None
        assert isinstance(exc, Exception)

    def test_exception_catching_as_exception(self):
        """Test that UndefinedDateFormat can be caught as Exception."""
        try:
            raise UndefinedDateFormat("Test error")
        except Exception as e:
            assert isinstance(e, UndefinedDateFormat)
            assert str(e) == "Test error"
