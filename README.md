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

## Quaternary (Cartesian opposites)

Cartesian product of two TRUE↔FALSE axes, encoded as 2-bit `(axis1, axis2)`:

```
        Axis 2
         TRUE
          |
FALSE --- + --- TRUE   Axis 1
          |
        FALSE
```

NONE (0,0), FALSE (0,1), TRUE (1,0), BOTH (1,1). Binary opposites: TRUE↔FALSE, BOTH↔NONE.

```python
from desclog2 import Quaternary

T, F, B, N = Quaternary.TRUE, Quaternary.FALSE, Quaternary.BOTH, Quaternary.NONE

T & B          # BOTH
B | N          # TRUE
~B             # BOTH
T.opposite     # FALSE
B.opposite     # NONE
```

AND: bitwise-AND on axis 1, bitwise-OR on axis 2.

| AND | T | F | B | N |
|-----|---|---|---|---|
| T   | T | F | B | N |
| F   | F | F | F | F |
| B   | B | F | B | F |
| N   | N | F | F | N |

OR: bitwise-OR on axis 1, bitwise-AND on axis 2.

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
