# desclog2

Multi-valued logic for Python.

## Install

```bash
uv add desclog2
```

## Ternary (Descartes opposites)

Three values with one pair of binary opposites: TRUE↔FALSE, and UNKNOWN as neutral.

```python
from desclog2 import Ternary

T, U, F = Ternary.TRUE, Ternary.UNKNOWN, Ternary.FALSE

T & U        # UNKNOWN
T | F        # TRUE
~U           # UNKNOWN
```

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

## Quaternary (Descartes opposites)

Four values with two pairs of binary opposites: TRUE↔FALSE, BOTH↔NONE.

```python
from desclog2 import Quaternary

T, F, B, N = Quaternary.TRUE, Quaternary.FALSE, Quaternary.BOTH, Quaternary.NONE

T & B          # BOTH
B | N          # TRUE
~B             # BOTH
T.opposite     # FALSE
B.opposite     # NONE
```

| AND | T | F | B | N |
|-----|---|---|---|---|
| T   | T | F | B | N |
| F   | F | F | F | F |
| B   | B | F | B | F |
| N   | N | F | F | N |

| OR  | T | F | B | N |
|-----|---|---|---|---|
| T   | T | T | T | T |
| F   | T | F | B | N |
| B   | T | B | B | T |
| N   | T | N | T | N |

## Dev

```bash
just test    # run tests
just lint    # ruff check
just check   # lint + test
```
