# stringthings User Manual

Comprehensive API documentation for the `stringthings` utility library for Python string manipulation.

**Version:** 0.2.9  
**Python:** 3.7+  
**License:** MIT

---

## Table of Contents

1. [Splits](#splits) — Split strings by multiple separators and detect date patterns
2. [Numbers](#numbers) — Detect and parse numeric strings
3. [Compression](#compression) — Compress/expand repeated values
4. [Filenames](#filenames) — Parse file paths into components
5. [Dates](#dates) — Parse and reformat date strings
6. [Errors](#errors) — Custom exceptions

---

## Splits

Functions for splitting strings by multiple criteria.

### `multisplit(string, sep, remove)`

Split a string by one or more separators.

Similar to the standard `.split()` method, but can use multiple separators simultaneously.

**Signature:**
```python
multisplit(string: str, sep: Union[str, List[str]] = [' '], remove: List[str] = [' ']) -> List[str]
```

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `string` | `str` | **required** | String to split |
| `sep` | `str` or `list[str]` | `[' ']` | Separator(s) to use. Can be a single string or list of strings. |
| `remove` | `list[str]` | `[' ']` | Separators to exclude from output (empty strings always removed) |

**Returns:** `list[str]` — List of split parts

**Raises:** `TypeError` if `string` is not a string

**Examples:**

```python
from stringthings import multisplit

# Basic splitting with default space separator
multisplit('hello world test')
# → ['hello', 'world', 'test']

# Custom separator
multisplit('a-b-c', sep='-')
# → ['a', 'b', 'c']

# Multiple separators
multisplit('a-b/c-d', sep=['-', '/'])
# → ['a', 'b', 'c', 'd']

# Keep separators in output
multisplit('a-b-c', sep='-', remove=[])
# → ['a', '-', 'b', '-', 'c']

# Tab-separated values
multisplit('col1\tcol2\tcol3', sep='\t')
# → ['col1', 'col2', 'col3']
```

---

### `split_dmmmy(string)`

Split a string with digit-month-year date pattern.

Splits date-like strings assuming format: digits-non-digits-digits (e.g., '31-DEC-1984').

**Signature:**
```python
split_dmmmy(string: str) -> Optional[List[str]]
```

**Parameters:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `string` | `str` | String to split (should follow d-mmm-y pattern) |

**Returns:** `list[str]` or `None` — List with three parts `[day, month_str, year]` or `None` if pattern not found

**Examples:**

```python
from stringthings import split_dmmmy

# Standard format
split_dmmmy('31-DEC-1984')
# → ['31', 'DEC', '1984']

# With different separator
split_dmmmy('15/JAN/2023')
# → ['15', 'JAN', '2023']

# With space separator
split_dmmmy('5 MAR 2000')
# → ['5', 'MAR', '2000']

# Invalid patterns return None
split_dmmmy('31122023')
# → None

split_dmmmy('31-DEC')
# → None
```

---

## Numbers

Functions for detecting and parsing numeric strings.

### `is_numeric(string)`

Check if a string or numeric value represents a valid number.

Supports integers, floats, complex numbers, and various string formats (scientific notation, formatted numbers, etc.).

**Signature:**
```python
is_numeric(string: Union[str, int, float, complex]) -> bool
```

**Parameters:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `string` | `str`, `int`, `float`, or `complex` | Value to check |

**Returns:** `bool` — `True` if numeric, `False` otherwise

**Examples:**

```python
from stringthings import is_numeric

# Integer strings
is_numeric('123')
# → True

is_numeric('-456')
# → True

# Float strings
is_numeric('3.14')
# → True

is_numeric('1e-5')
# → True

# Complex numbers
is_numeric('1+2j')
# → True

is_numeric('3j')
# → True

# Formatted numbers (with separators)
is_numeric('1,234')  # Comma separator
# → True

is_numeric("1'234")  # Apostrophe separator
# → True

is_numeric('(100)')  # Parentheses (negative indicator)
# → True

# Direct numeric types
is_numeric(42)
# → True

is_numeric(3.14)
# → True

# Invalid strings
is_numeric('abc')
# → False

is_numeric('12a')
# → False
```

---

### `get_number(string)`

Extract and convert a numeric string to `int`, `float`, or `complex`.

Handles various number formats including scientific notation, complex numbers, and different separators.

**Signature:**
```python
get_number(string: Union[str, int, float, complex]) -> Union[int, float, complex]
```

**Parameters:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `string` | `str`, `int`, `float`, or `complex` | Numeric string or number to parse |

**Returns:** `int`, `float`, or `complex` — Parsed number

**Raises:** `ValueError` if the string doesn't represent a valid number

**Examples:**

```python
from stringthings import get_number

# Integer parsing
get_number('42')
# → 42

get_number('-100')
# → -100

# Float parsing
get_number('3.14')
# → 3.14

get_number('.5')
# → 0.5

# Scientific notation
get_number('1e5')
# → 100000

get_number('1e-5')
# → 1e-05

# Complex numbers
get_number('1+2j')
# → (1+2j)

get_number('3-4j')
# → (3-4j)

# Formatted numbers
get_number('1,234')  # Comma thousand separator (also accepted in numeric strings)
# → 1234

get_number("1'234")  # Apostrophe thousand separator
# → 1234

get_number('(100)')  # Parentheses indicate negative
# → -100

# Direct numeric types passthrough
get_number(42)
# → 42

get_number(3.14)
# → 3.14

# Invalid input raises error
get_number('abc')
# → ValueError: abc doesn't represent a number.
```

---

## Compression

Functions for compressing and expanding repeated values.

Implements the Eclipse compressed format notation (e.g., `3*0.257` means three repetitions of `0.257`).

### `expand(keyword_values, default_value)`

Expand a compressed string with repeated values.

Converts compressed notation like `'3*0.257'` to expanded form `'0.257 0.257 0.257'`.

**Signature:**
```python
expand(keyword_values: Union[str, List], default_value: Union[str, int, float] = 0) -> str
```

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `keyword_values` | `str` or `list` | **required** | Compressed values (space-separated string or list) |
| `default_value` | `str`, `int`, or `float` | `0` | Default value for bare `*` notation |

**Returns:** `str` — Expanded values as space-separated string

**Examples:**

```python
from stringthings import expand

# Simple expansion
expand('3*5')
# → '5 5 5'

# Mixed compressed and uncompressed
expand('1*0.1 3*0.257 0.362')
# → '0.1 0.257 0.257 0.257 0.362'

# With list input
expand(['2*5', '3*10'])
# → '5 5 10 10 10'

# Using default value for bare asterisk
expand('2* 3*5', default_value=10)
# → '10 10 5 5 5'

# Float values
expand('2*0.5 3*1.5')
# → '0.5 0.5 1.5 1.5 1.5'
```

---

### `compress(keyword_values)`

Compress a list of values using repeated value notation.

Converts repeated values to compression notation, e.g., `'0.257 0.257 0.257'` → `'3*0.257'`.

**Signature:**
```python
compress(keyword_values: Union[str, List]) -> str
```

**Parameters:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `keyword_values` | `str` or `list` | Values to compress (space-separated string or list) |

**Returns:** `str` — Compressed values as space-separated string

**Raises:** `TypeError` if `keyword_values` is not a string or list

**Examples:**

```python
from stringthings import compress

# Simple compression
compress('5 5 5')
# → '3*5'

# Mixed repeated and single values
compress('1 1 2 3 4 4 4 5 5')
# → '2*1 2 3 3*4 2*5'

# With list input
compress(['1', '1', '2', '3', '4', '4', '4', '5', '5'])
# → '2*1 2 3 3*4 2*5'

# Float values
compress('0.5 0.5 1.5 1.5 1.5')
# → '2*0.5 3*1.5'

# No repetition needed
compress('1 2 3 4 5')
# → '1 2 3 4 5'
```

---

## Filenames

Functions for parsing file paths into components.

### `extension(file_path, backslash_to_slash, back_compatibility)`

Parse a file path into extension, name, folder, and full path.

**Signature:**
```python
extension(file_path: str, backslash_to_slash: bool = True, back_compatibility: bool = False) -> Tuple[str, str, str, str]
```

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `file_path` | `str` | **required** | Path to file (absolute or relative) |
| `backslash_to_slash` | `bool` | `True` | Convert backslashes to forward slashes in output |
| `back_compatibility` | `bool` | `False` | Change tuple order (old format: name, ext, folder, fullpath) |

**Returns:** `tuple[str, str, str, str]` — `(extension, name, folder, fullpath)`  
When `back_compatibility=True`: `(name, extension, folder, fullpath)`

**Examples:**

```python
from stringthings import extension

# Simple filename
extension('file.txt')
# → ('.txt', 'file', '', 'file.txt')

# With path
extension('path/to/file.txt')
# → ('.txt', 'file', 'path/to/', 'path/to/file.txt')

# No extension
extension('README')
# → ('', 'README', '', 'README')

# Multiple dots
extension('archive.tar.gz')
# → ('.gz', 'archive.tar', '', 'archive.tar.gz')

# Windows path (auto-converted)
extension('C:\\Users\\file.txt')
# → ('.txt', 'file', 'C:/Users/', 'C:/Users/file.txt')

# Back compatibility mode
extension('file.txt', back_compatibility=True)
# → ('file', '.txt', '', 'file.txt')
```

---

### `get_folder(file_path)`

Extract the folder path from a file path.

**Signature:**
```python
get_folder(file_path: str) -> str
```

**Parameters:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `file_path` | `str` | Path to file |

**Returns:** `str` — Folder path (empty string if file has no path)

**Examples:**

```python
from stringthings import get_folder

get_folder('path/to/file.txt')
# → 'path/to/'

get_folder('file.txt')
# → ''

get_folder('/absolute/path/file.txt')
# → '/absolute/path/'
```

---

### `get_file(file_path)`

Extract the filename (with extension) from a file path.

**Signature:**
```python
get_file(file_path: str) -> str
```

**Parameters:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `file_path` | `str` | Path to file |

**Returns:** `str` — Filename with extension

**Examples:**

```python
from stringthings import get_file

get_file('path/to/file.txt')
# → 'file.txt'

get_file('document.pdf')
# → 'document.pdf'
```

---

### `get_name(file_path)`

Extract the filename (without extension) from a file path.

**Signature:**
```python
get_name(file_path: str) -> str
```

**Parameters:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `file_path` | `str` | Path to file |

**Returns:** `str` — Filename without extension

**Examples:**

```python
from stringthings import get_name

get_name('path/to/file.txt')
# → 'file'

get_name('document.pdf')
# → 'document'
```

---

### `get_extension(file_path)`

Extract the file extension from a file path.

**Signature:**
```python
get_extension(file_path: str) -> str
```

**Parameters:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `file_path` | `str` | Path to file |

**Returns:** `str` — File extension (includes the dot, e.g., `.txt`)

**Examples:**

```python
from stringthings import get_extension

get_extension('file.txt')
# → '.txt'

get_extension('path/to/document.pdf')
# → '.pdf'

get_extension('README')
# → ''
```

---

### `Filepath` (Class)

Object-oriented interface for file path parsing.

**Signature:**
```python
class Filepath:
    def __init__(self, file_path: str)
    def get_folder(self) -> str
    def get_file(self) -> str
    def get_name(self) -> str
    def get_extension(self) -> str
    @property
    def ext(self) -> str
```

**Attributes:**

| Attribute | Type | Description |
|-----------|------|-------------|
| `folder` | `str` | Folder path |
| `name` | `str` | Filename without extension |
| `extension` | `str` | File extension (with dot) |
| `file_path` | `str` | Full path (normalized) |

**Methods:**

| Method | Returns | Description |
|--------|---------|-------------|
| `get_folder()` | `str` | Get the folder path |
| `get_file()` | `str` | Get filename with extension |
| `get_name()` | `str` | Get filename without extension |
| `get_extension()` | `str` | Get file extension |

**Properties:**

| Property | Type | Description |
|----------|------|-------------|
| `ext` | `str` | Alias for `extension` |

**Examples:**

```python
from stringthings import Filepath

# Create from file path
fp = Filepath('path/to/document.pdf')

# Access attributes
fp.folder
# → 'path/to/'

fp.name
# → 'document'

fp.extension
# → '.pdf'

fp.file_path
# → 'path/to/document.pdf'

# Use methods
fp.get_folder()
# → 'path/to/'

fp.get_name()
# → 'document'

fp.get_file()
# → 'document.pdf'

fp.get_extension()
# → '.pdf'

# Use property
fp.ext
# → '.pdf'
```

---

## Dates

Functions for parsing and reformatting date strings.

### `is_date(date_str, format_in, verbose, return_format)`

Check if a string or value represents a valid date.

Validates date strings with automatic format detection or explicit format specification. Supports various date formats and formats with multiple separators.

**Signature:**
```python
is_date(date_str, format_in: str = '', verbose: bool = False, return_format: bool = False) -> Union[bool, str]
```

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `date_str` | `str`, `list`, or date-like | **required** | Value to check |
| `format_in` | `str` | `''` | Expected input date format (e.g., `'DD-MM-YYYY'`). If empty, auto-detects format. |
| `verbose` | `bool` | `False` | Print detected format information |
| `return_format` | `bool` | `False` | Return detected format string instead of boolean validity |

**Returns:** `bool` or `str` — `True` if valid date, `False` if invalid (or detected format string if `return_format=True`)

**Raises:** `UndefinedDateFormat` if format cannot be detected (only when `format_in` is empty and all auto-detection fails)

**Examples:**

```python
from stringthings import is_date

# Valid dates
is_date('31-12-2023')
# → True

is_date('2023-12-31')
# → True

is_date('31-DEC-2023')
# → True

# Invalid dates
is_date('not a date')
# → False

is_date('99-99-9999')
# → False

# Auto-detect format
is_date('31/12/2023', return_format=True)
# → 'DD/MM/YYYY'

# Explicit format
is_date('20231231', format_in='YYYYMMDD')
# → True

is_date('31-12-2023', format_in='DD-MM-YYYY')
# → True

# With verbose output
is_date('31-12-2023', verbose=True)
# Prints: the input format is: DD-MM-YYYY
# → True
```

---

### `format_date(dates, format_in, format_out, verbose, year_base_in, return_format)`

Parse and reformat dates with automatic format detection.

Converts dates from one format to another. Supports automatic format detection, multiple date types (strings, numpy, pandas), and various separators.

**Signature:**
```python
format_date(
    dates: Union[str, List, np.datetime64, pd.Series, pd.Timestamp, datetime.date, datetime.datetime],
    format_in: str = '',
    format_out: str = '',
    verbose: bool = True,
    year_base_in: int = 1900,
    return_format: bool = False
) -> Union[str, List]
```

**Parameters:**

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `dates` | Multiple types | **required** | Date(s) to format (string, list, numpy array, pandas Series, datetime object, etc.) |
| `format_in` | `str` | `''` | Input date format (e.g., `'DD-MM-YYYY'`). Auto-detected if empty. |
| `format_out` | `str` | `'DD-MMM-YYYY'` | Output date format. Defaults to `'DD-MMM-YYYY'`. |
| `verbose` | `bool` | `True` | Print detected format and conversion information |
| `year_base_in` | `int` | `1900` | Base year for 2-digit years (default 1900) |
| `return_format` | `bool` | `False` | Return detected input format instead of reformatted dates |

**Returns:** `str` or `list` — Reformatted date(s) as string or list, or detected format string if `return_format=True`

**Raises:** `UndefinedDateFormat` if date format cannot be determined

**Supported Format Codes:**

- `D` = Day (1-2 digits)
- `DD` = Day (2 digits, zero-padded)
- `M` = Month (1-2 digits)
- `MM` = Month (2 digits, zero-padded)
- `MMM` = Month (3-letter abbreviation: JAN, FEB, etc.)
- `Y` = Year (2-4 digits)
- `YY` = Year (2 digits)
- `YYYY` = Year (4 digits)
- Separators: `-`, `/`, ` ` (space), `\t` (tab), `_`, `:`, `;`, `.`, `#`, `'`

**Examples:**

```python
from stringthings import format_date

# Simple format conversion
format_date('31/12/2023', format_in='DD/MM/YYYY', format_out='YYYY-MM-DD')
# → '2023-12-31'

# Auto-detect input format
format_date('31-12-2023', format_out='DD-MMM-YYYY')
# → '31-DEC-2023'

# Default output format
format_date('2023-12-31')
# → '31-DEC-2023'

# List of dates
format_date(['31-12-2023', '01-01-2024'], format_in='DD-MM-YYYY', format_out='YYYY-MM-DD')
# → ['2023-12-31', '2024-01-01']

# Numpy datetime64
import numpy as np
format_date(np.datetime64('2023-12-31'))
# → '31-DEC-2023'

# Pandas Timestamp
import pandas as pd
format_date(pd.Timestamp('2023-12-31'))
# → '31-DEC-2023'

# Python datetime.date
import datetime
format_date(datetime.date(2023, 12, 31))
# → '31-DEC-2023'

# Detect format instead of converting
format_date('31-12-2023', return_format=True)
# → 'DD-MM-YYYY'

# Different month formats
format_date('31-DEC-2023', format_in='DD-MMM-YYYY', format_out='MM-DD-YYYY')
# → '12-31-2023'
```

---

## Errors

Custom exceptions for the `stringthings` package.

### `UndefinedDateFormat` (Exception)

Exception raised when a date format cannot be determined or identified.

Raised by `format_date()` and `is_date()` functions when the input format cannot be automatically detected and no explicit `format_in` parameter was provided.

**Examples:**

```python
from stringthings.errors import UndefinedDateFormat
from stringthings import format_date

# Catching UndefinedDateFormat
try:
    format_date('ambiguous-date-string')  # Cannot auto-detect
except UndefinedDateFormat as e:
    print(f"Error: {e}")
    # Use explicit format instead
    result = format_date('ambiguous-date-string', format_in='DD-MM-YYYY')

# Raising manually
raise UndefinedDateFormat('Unable to identify the date format of input')

# Catching as generic Exception
try:
    format_date('xyz')
except Exception as e:
    print(f"Caught exception: {e}")
```

---

## Installation & Quick Start

### Installation

```bash
pip install stringthings
```

Or upgrade to the latest version:

```bash
pip install --upgrade stringthings
```

### Quick Examples

```python
# Splits: Split strings by multiple separators
from stringthings import multisplit
multisplit('a-b/c-d', sep=['-', '/'])
# → ['a', 'b', 'c', 'd']

# Numbers: Detect and parse numeric strings
from stringthings import is_numeric, get_number
is_numeric('3.14')  # → True
get_number('1.5e3')  # → 1500.0

# Compression: Compress/expand repeated values
from stringthings import compress, expand
compress('a a b b b')  # → '2*a 3*b'
expand('2*x 3*y')  # → 'x x y y y'

# Filenames: Parse file paths
from stringthings import get_name, get_extension
get_name('path/to/document.pdf')  # → 'document'
get_extension('path/to/document.pdf')  # → '.pdf'

# Dates: Parse and reformat dates
from stringthings import format_date, is_date
is_date('2023-12-31')  # → True
format_date('31/12/2023', format_in='DD/MM/YYYY', format_out='YYYY-MM-DD')
# → '2023-12-31'
```

---

## Optional Dependencies

The main functionalities are purely Python powered and do not require any other packages. However, some functions optionally use NumPy and Pandas:

- **NumPy** — For more efficient handling of large date arrays
- **Pandas** — For direct conversion of pandas Series and Timestamp objects

Install optional dependencies:

```bash
pip install stringthings[numpy,pandas]
```

---

## Contributing & Support

For bugs, feature requests, or contributions:

- **GitHub Repository:** https://github.com/ayaranitram/stringthings
- **Issue Tracker:** https://github.com/ayaranitram/stringthings/issues

---

## License

MIT License — See [LICENSE](LICENSE) file for details.
