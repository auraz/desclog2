# desclog2

Multi-valued logic for Python.

## Install

```bash
uv add desclog2
```

## Ternary (Kleene)

Three values: TRUE (1), UNKNOWN (0), FALSE (-1). AND = min, OR = max, NOT = negate.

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

## Quaternary (Belnap)

Four values encoded as 2-bit `(told_true, told_false)`: NONE (00), FALSE (01), TRUE (10), BOTH (11).

```python
from desclog2 import Quaternary

T, F, B, N = Quaternary.TRUE, Quaternary.FALSE, Quaternary.BOTH, Quaternary.NONE

T & B        # BOTH
B | N        # TRUE
~B           # BOTH
~N           # NONE
```

AND: bitwise-AND on truth bit, bitwise-OR on falsity bit.

| AND | T | F | B | N |
|-----|---|---|---|---|
| T   | T | F | B | N |
| F   | F | F | F | F |
| B   | B | F | B | F |
| N   | N | F | F | N |

OR: bitwise-OR on truth bit, bitwise-AND on falsity bit.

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
