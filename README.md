# desclog2

Four-valued logic with Descartes opposites for Python.

## Install

```bash
uv add desclog2
```

## Usage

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
