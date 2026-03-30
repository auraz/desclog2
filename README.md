# desclog2

Ternary logic for Python. Three-valued logic (TRUE, FALSE, UNKNOWN) using Kleene semantics.

## Install

```bash
uv add desclog2
```

## Usage

```python
from desclog2 import Ternary

T, U, F = Ternary.TRUE, Ternary.UNKNOWN, Ternary.FALSE

T & U        # UNKNOWN
T | F        # TRUE
~U           # UNKNOWN
F < U < T    # True
```

## Truth Tables

Values use `1, 0, -1` so AND = min, OR = max, NOT = negate.

| AND | T | U | F |
|-----|---|---|---|
| T   | T | U | F |
| U   | U | U | F |
| F   | F | F | F |

| OR  | T | U | F |
|-----|---|---|---|
| T   | T | T | T |
| U   | T | U | U |
| F   | T | U | F |

## Dev

```bash
just test    # run tests
just lint    # ruff check
just check   # lint + test
```
