# -*-coding: utf-8 -*-
"""
Created on Mon Jan 01 13:53:33 2024

@author: Martín Araya
"""
from __future__ import annotations
from typing import Union

__version__ = "0.2.9"
__release__ = 20260305

__all__ = ['is_numeric', 'get_number']


def is_numeric(string: Union[str, int, float, complex]) -> bool:
    """
    Check if a string or numeric value represents a valid number.
    
    Supports integers, floats, complex numbers, and various string formats.
    
    :param string: Value to check (str, int, float, or complex)
    :return: True if the value is numeric, False otherwise
    :rtype: bool
    
    Examples:
        >>> is_numeric('123')
        True
        >>> is_numeric('3.14')
        True
        >>> is_numeric('1+2j')
        True
        >>> is_numeric('abc')
        False
    """
    if isinstance(string, (int, float, complex)):
        # Explicitly reject NaN/Inf if float/C types are still passed as this behavior
        if isinstance(string, float) and (string != string or string in (float('inf'), float('-inf'))):
            return False
        return True
    if not isinstance(string, str):
        string = str(string)

    if 'j' in string.lower():
        try:
            complex(string)
            return True
        except (ValueError, TypeError):
            return False

    normalized = string.strip()
    normalized = normalized.replace("'", '')
    normalized = normalized.replace(' ', '')

    if normalized.startswith('(') and normalized.endswith(')'):
        normalized = '-' + normalized[1:-1]

    # Reject empty / invalid signs
    if normalized in ('', '+', '-', '.', '+.', '-.'):
        return False

    # Handle comma thousand separators: if comma present and no dot, treat as thousands separator
    if ',' in normalized and '.' not in normalized and 'e' not in normalized.lower():
        normalized = normalized.replace(',', '')
    else:
        normalized = normalized.replace(',', '.')

    try:
        value = float(normalized)
        if value != value or value in (float('inf'), float('-inf')):
            return False
        return True
    except (ValueError, TypeError):
        return False


def get_number(string: Union[str, int, float, complex]) -> Union[int, float, complex]:
    """
    Extract and convert a numeric string to int, float, or complex number.
    
    Handles various number formats including scientific notation, complex numbers,
    and different separators (spaces, commas, parentheses).
    
    :param string: Numeric string or number to parse
    :type string: str, int, float, or complex
    :return: Parsed number as int, float, or complex
    :rtype: Union[int, float, complex]
    :raises ValueError: If the string doesn't represent a valid number
    
    Examples:
        >>> get_number('42')
        42
        >>> get_number('3.14')
        3.14
        >>> get_number('1+2j')
        (1+2j)
        >>> get_number('1e-5')
        1e-05
    """
    if isinstance(string, (int, float, complex)):
        if isinstance(string, float) and (string != string or string in (float('inf'), float('-inf'))):
            raise ValueError(f"{string} doesn't represent a number.")
        return string

    if not is_numeric(string):
        raise ValueError(f"{string} doesn't represent a number.")

    normalized = string.strip().lower().replace("'", '').replace(' ', '')

    if normalized.startswith('(') and normalized.endswith(')'):
        normalized = '-' + normalized[1:-1]

    # Normalize thousand separators and decimal commas
    if ',' in normalized and '.' not in normalized and 'e' not in normalized:
        normalized = normalized.replace(',', '')
    else:
        normalized = normalized.replace(',', '.')

    # Keep sign and exponent when converting
    try:
        if 'j' in normalized:
            return complex(normalized)

        if 'e' in normalized:
            result = float(normalized)
            return result

        if '.' in normalized:
            return float(normalized)

        return int(normalized)
    except (ValueError, TypeError):
        raise ValueError(f"{string} doesn't represent a number.")

