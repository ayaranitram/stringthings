# `stringthings`

A utility library providing essential functions for working with strings in Python.

## Quick Features

- **Splits** — Split strings by multiple separators simultaneously
- **Numbers** — Detect and parse numeric strings (int, float, complex, scientific notation)
- **Compression** — Compress/expand repeated values using Eclipse notation
- **Filenames** — Parse file paths into components (name, extension, folder, etc.)
- **Dates** — Parse and reformat dates with auto-format detection
- **Errors** — Custom exceptions for date format errors

## Full API Documentation

For complete documentation with all parameters, return types, and examples, see **[USER_MANUAL.md](USER_MANUAL.md)**.

## Quick Examples

### Splits
```python
from stringthings import multisplit, split_dmmmy

# Split by multiple separators
multisplit('a-b/c-d', sep=['-', '/'])
# → ['a', 'b', 'c', 'd']

# Split date pattern
split_dmmmy('31-DEC-1984')
# → ['31', 'DEC', '1984']  # month part is trimmed from separators
```

### Numbers
```python
from stringthings import is_numeric, get_number

# Check if numeric
is_numeric('3.14')  # → True
is_numeric('abc')   # → False

# Parse number
get_number('1.5e3')    # → 1500.0
get_number('1,234')    # → 1234
get_number('(100)')    # → -100 (parentheses = negative)
```

### Compression
```python
from stringthings import compress, expand

# Compress repeated values
compress('a a b b b c')
# → '2*a 3*b c'

# Expand compressed notation
expand('2*x 3*y')
# → 'x x y y y'
```

### Filenames
```python
from stringthings import Filepath, get_name, get_extension

# Parse file path
fp = Filepath('path/to/document.pdf')
fp.name        # → 'document'
fp.extension   # → '.pdf'
fp.folder      # → 'path/to/'

# Or use helper functions
get_name('document.pdf')       # → 'document'
get_extension('document.pdf')  # → '.pdf'
```

### Dates
```python
from stringthings import format_date, is_date

# Check if valid date
is_date('2023-12-31')  # → True
is_date('xyz')         # → False

# Reformat dates (auto-detects input format)
format_date('31/12/2023', format_out='YYYY-MM-DD')
# → '2023-12-31'

# Explicit format specification
format_date('20231231', format_in='YYYYMMDD', format_out='DD-MMM-YYYY')
# → '31-DEC-2023'
```

---

## Installation

Install from [PyPI](https://pypi.org/project/stringthings/):

```bash
pip install stringthings
```

Or upgrade to the latest version:

```bash
pip install --upgrade stringthings
```

## Optional Dependencies

The main functionalities are purely Python powered and do not require any additional packages. However, some functions can optionally use NumPy and Pandas for enhanced capabilities:

- **NumPy** — For efficient handling of numpy datetime64 arrays
- **Pandas** — For direct conversion of pandas Series and Timestamp objects

Install with optional dependencies:

```bash
pip install stringthings[numpy,pandas]
```

Or install manually:

```bash
pip install numpy pandas
```

## License

MIT License — See [LICENSE](LICENSE) file.

## Support & Contributing

- **GitHub:** https://github.com/ayaranitram/stringthings
- **Issues:** https://github.com/ayaranitram/stringthings/issues
