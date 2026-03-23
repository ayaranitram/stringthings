# -*-coding: utf-8 -*-
"""
Created on Mon Jan 01 13:53:33 2024

@author: Martín Araya
"""
from __future__ import annotations

__version__ = '0.2.9'
__release__ = 20260305
__all__ = ['UndefinedDateFormat']


class UndefinedDateFormat(Exception):
    """
    Exception raised when a date format cannot be determined or identified.
    
    Raised by `format_date()` and `is_date()` functions when the input format
    cannot be automatically detected and no explicit format_in parameter was provided.
    
    Examples:
        >>> from stringthings.errors import UndefinedDateFormat
        >>> raise UndefinedDateFormat('Unable to identify date format')
        Traceback (most recent call last):
            ...
        stringthings.errors.UndefinedDateFormat: Unable to identify date format
    """
    pass
