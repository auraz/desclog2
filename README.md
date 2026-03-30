# desclog2

Four-valued logic with Descartes opposites for Python.

## Install

```bash
uv add desclog2
```

## Usage

Four values with two pairs of binary opposites: B↔N, O1↔O2.

```python
from desclog2 import Quaternary

B, N, O1, O2 = Quaternary.B, Quaternary.N, Quaternary.O1, Quaternary.O2

B & O1         # O1 (B is AND identity)
N | O2         # O2 (N is OR identity)
O1 & O2        # N  (opposites AND to N)
O1 | O2        # B  (opposites OR to B)
~O1            # O2
O1.opposite    # O2
```

| AND | B  | N  | O1 | O2 |
|-----|----|----|----|----|
| B   | B  | N  | O1 | O2 |
| N   | N  | N  | N  | N  |
| O1  | O1 | N  | O1 | N  |
| O2  | O2 | N  | N  | O2 |

| OR  | B  | N  | O1 | O2 |
|-----|----|----|----|----|
| B   | B  | B  | B  | B  |
| N   | B  | N  | O1 | O2 |
| O1  | B  | O1 | O1 | B  |
| O2  | B  | O2 | B  | O2 |

## Dev

```bash
just test    # run tests
just lint    # ruff check
just check   # lint + test
```
