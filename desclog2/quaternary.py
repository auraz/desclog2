"""Four-valued logic with two pairs of binary opposites."""

from enum import Enum


class Quaternary(Enum):
    """Four values: B↔N, O1↔O2 as binary opposites."""

    N = 0
    O1 = 1
    O2 = 1j
    B = 1 + 1j

    def __and__(self, other: "Quaternary") -> "Quaternary":
        a, b = complex(self.value), complex(Quaternary(other).value)
        return Quaternary(complex(a.real * b.real, a.imag * b.imag))

    def __or__(self, other: "Quaternary") -> "Quaternary":
        a, b = complex(self.value), complex(Quaternary(other).value)
        return Quaternary(complex(max(a.real, b.real), max(a.imag, b.imag)))

    def __invert__(self) -> "Quaternary":
        return Quaternary((1 + 1j) - complex(self.value))

    @property
    def opposite(self) -> "Quaternary":
        """Binary opposite: B↔N, O1↔O2."""
        return ~self

    def __bool__(self) -> bool:
        raise ValueError(f"Cannot convert {self.name} to bool")

    def __repr__(self) -> str:
        return self.name

    def __str__(self) -> str:
        return self.name.lower()
