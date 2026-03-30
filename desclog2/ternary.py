"""Three-valued logic with one pair of binary opposites."""

from enum import IntEnum
from functools import total_ordering


@total_ordering
class Ternary(IntEnum):
    """Three values: TRUE↔FALSE as binary opposites, UNKNOWN as neutral."""

    FALSE = -1
    UNKNOWN = 0
    TRUE = 1

    def __and__(self, other: "Ternary") -> "Ternary":
        return Ternary(min(self.value, Ternary(other).value))

    def __or__(self, other: "Ternary") -> "Ternary":
        return Ternary(max(self.value, Ternary(other).value))

    def __invert__(self) -> "Ternary":
        return Ternary(-self.value)

    @property
    def opposite(self) -> "Ternary":
        """Binary opposite: TRUE↔FALSE, UNKNOWN↔UNKNOWN."""
        return Ternary(-self.value)

    def __bool__(self) -> bool:
        if self is Ternary.UNKNOWN:
            raise ValueError("Cannot convert UNKNOWN to bool")
        return self.value > 0

    def __repr__(self) -> str:
        return self.name

    def __str__(self) -> str:
        return self.name.lower()
