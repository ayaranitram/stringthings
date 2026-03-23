# -*-coding: utf-8 -*-
"""
Created on Mon Jan 01 13:53:33 2024

@author: Martín Araya
"""
from __future__ import annotations
from typing import List, Optional, Union

__version__ = "0.2.9"
__release__ = 20260305

__all__ = ['multisplit', 'split_dmmmy']


def multisplit(string: str, sep: Union[str, List[str]] = None, remove: Union[str, List[str]] = None) -> List[str]:
    """
    Split a string by multiple separators.
    
    Splits a string by one or more separators and optionally removes specified separators
    from the output.
    
    :param string: String to split
    :type string: str
    :param sep: Separator(s) to use (string or list of strings)
    :type sep: str or list[str]
    :param remove: Separators to exclude from output (string or list of strings)
    :type remove: str or list[str]
    :return: List of split parts (excluding specified separators and empty strings)
    :rtype: list[str]
    :raises TypeError: If string is not a string
    
    Examples:
        >>> multisplit('hello world test')
        ['hello', 'world', 'test']
        >>> multisplit('a-b/c-d', sep=['-', '/'])
        ['a', 'b', 'c', 'd']
    """
    if not isinstance(string, str):
        raise TypeError('string parameter must be a str')

    if sep is None:
        sep = [' ']
    if isinstance(sep, str):
        sep = [sep]

    # eliminate duplicated separators and keep original order
    seen_sep = []
    for item in sep:
        if item not in seen_sep:
            seen_sep.append(item)
    sep = seen_sep

    if remove is None:
        # by default, remove separators used in split plus space
        remove = []
        remove.extend(sep)
        if ' ' not in remove:
            remove.append(' ')
    elif isinstance(remove, str):
        remove = [remove]

    # eliminate duplicated separators in remove
    remove = list(dict.fromkeys(remove))

    # sort sep by length (longest first to match greedily)
    s = len(sep)
    for i in range(s - 1):
        for j in range(s - i - 1):
            if len(sep[j]) < len(sep[j + 1]):
                sep[j], sep[j + 1] = sep[j + 1], sep[j]

    # initialize counters
    string_list = []
    current_index = 0
    start_index = 0
    string_length = len(string)
    
    # loop through the entire string
    while current_index < string_length:
        separator_found = False  # flag for found separator
        
        # look for each separator
        for separator in sep:
            sep_len = len(separator)
            if (current_index + sep_len <= string_length) and string[current_index:current_index + sep_len] == separator:
                string_list += [string[start_index:current_index], separator]
                start_index = current_index + sep_len
                current_index += sep_len
                separator_found = True
                break
        
        current_index += 1 if not separator_found else 0
    
    string_list += [string[start_index:]]

    # clean the output
    new_list = []
    for part in string_list:
        if part not in remove + ['']:
            new_list += [part]

    return new_list


def split_dmmmy(string: str) -> Optional[List[str]]:
    """
    Split a string with digit-month-year pattern.
    
    Splits a date-like string assuming format: digits-non-digits-digits (e.g., '31-DEC-1984').
    
    :param string: String to split
    :type string: str
    :return: List with three parts [digits, month_str, year] or None if pattern not found
    :rtype: list[str] or None
    
    Examples:
        >>> split_dmmmy('31-DEC-1984')
        ['31', 'DEC', '1984']
        >>> split_dmmmy('15-JAN-2023')
        ['15', 'JAN', '2023']
    """
    if not isinstance(string, str) or not string:
        return None

    idx = 0
    # leading digit part
    while idx < len(string) and string[idx].isdigit():
        idx += 1

    if idx == 0 or idx >= len(string):
        return None

    day_part = string[:idx]
    # month part in between non-digit segment and following digits

    mid_start = idx
    while mid_start < len(string) and not string[mid_start].isdigit():
        mid_start += 1

    if mid_start == idx or mid_start >= len(string):
        return None

    month_part = string[idx:mid_start]

    year_part = string[mid_start:]
    if not year_part.isdigit() or not day_part.isdigit():
        return None

    # Trim leading and trailing non-alphanumeric from month part only when there is an alnum component
    if any(ch.isalnum() for ch in month_part):
        month_clean = month_part.strip(''.join(ch for ch in month_part if not ch.isalnum()))
    else:
        month_clean = month_part

    return [day_part, month_clean, year_part]

