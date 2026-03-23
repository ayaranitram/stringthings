# -*-coding: utf-8 -*-
"""
Created on Mon Jan 01 13:53:33 2024

@author: Martín Araya
"""
from __future__ import annotations
from typing import List, Union, Optional

__version__ = "0.2.9"
__release__ = 20260305

__all__ = ['expand', 'compress']


def _flatten_list(values):
    """Flatten nested lists to a 1D list."""
    flattened = []
    for val in values:
        if isinstance(val, list):
            flattened.extend(_flatten_list(val))
        else:
            flattened.append(val)
    return flattened


def expand(keyword_values: Union[str, List], default_value: Union[str, int, float] = 0) -> str:
    """
    Expand a compressed string with repeated values in Eclipse format.
    
    Converts compressed notation like '3*0.257' to expanded form '0.257 0.257 0.257'.
    
    :param keyword_values: Compressed values (space-separated string or list)
    :type keyword_values: str or list
    :param default_value: Default value for bare '*' notation
    :type default_value: str, int, or float
    :return: Expanded values as space-separated string
    :rtype: str
    
    Examples:
        >>> expand('1*0.1 3*0.257 0.362')
        '0.1 0.257 0.257 0.257 0.362'
        >>> expand(['1*0.1', '3*0.257', '0.362'])
        '0.1 0.257 0.257 0.257 0.362'
    """
    if isinstance(keyword_values, list):
        keyword_values = _flatten_list(keyword_values)
        keyword_values = ' '.join(map(str, keyword_values))
    elif not isinstance(keyword_values, str):
        raise TypeError('incorrect input format, string or list expected.')

    keyword_values = ' '.join(keyword_values.strip().split())
    tokens = []
    for token in keyword_values.split():
        if token == '*':
            tokens.append(str(default_value))
            continue

        if '*' in token:
            parts = token.split('*', 1)
            if len(parts) != 2 or parts[0] == '':
                # e.g., '*5' or invalid
                raise ValueError(f'Invalid compressed token: {token}')
            count_part, value_part = parts
            if value_part == '':
                value_part = str(default_value)
            try:
                count = int(count_part)
            except ValueError:
                raise ValueError(f'Invalid repeat count: {count_part}')
            if count < 0:
                raise ValueError(f'Negative repeat count: {count}')
            tokens.extend([value_part] * count)
        else:
            tokens.append(token)

    return ' '.join(tokens)


def compress(keyword_values: Union[str, List]) -> str:
    """
    Compress a list of values using repeated value notation.
    
    Converts repeated values to compression notation, e.g., '0.257 0.257 0.257' to '3*0.257'.
    
    :param keyword_values: Values to compress (space-separated string or list)
    :type keyword_values: str or list
    :return: Compressed values as space-separated string
    :rtype: str
    :raises TypeError: If keyword_values is not a string or list
    
    Examples:
        >>> compress('0.114 0.257 0.257 0.257 0.362')
        '0.114 3*0.257 0.362'
        >>> compress(['0.114', '0.257', '0.257', '0.257', '0.362'])
        '0.114 3*0.257 0.362'
    """
    if isinstance(keyword_values, str):
        keyword_values = keyword_values.split()
    elif isinstance(keyword_values, list):
        keyword_values = _flatten_list(keyword_values)
        keyword_values = list(map(str, keyword_values))
    else:
        raise TypeError('incorrect input format, string or list expected.')

    compressed = []
    i = 0
    while i < len(keyword_values):
        r = 1
        while i + r < len(keyword_values) and keyword_values[i] == keyword_values[i + r]:
            r += 1
        if r == 1:
            compressed.append(keyword_values[i])
        else:
            compressed.append(f'{r}*{keyword_values[i]}')
        i += r

    return ' '.join(compressed)
