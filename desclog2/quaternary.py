"""Four-valued logic as Cartesian product of two binary oppositions."""

from enum import IntEnum


class Quaternary(IntEnum):
    """Cartesian product of two TRUE↔FALSE axes, encoded as 2-bit (axis1, axis2)."""

    NONE = 0b00
    FALSE = 0b01
    TRUE = 0b10
    BOTH = 0b11

    def __and__(self, other: "Quaternary") -> "Quaternary":
        s, o = self.value, Quaternary(other).value
        return Quaternary((s & o & 0b10) | ((s | o) & 0b01))

    def __or__(self, other: "Quaternary") -> "Quaternary":
        s, o = self.value, Quaternary(other).value
        return Quaternary(((s | o) & 0b10) | (s & o & 0b01))

    def __invert__(self) -> "Quaternary":
        v = self.value
        return Quaternary(((v & 1) << 1) | (v >> 1))

    @property
    def opposite(self) -> "Quaternary":
        """Binary opposite: TRUE↔FALSE, BOTH↔NONE."""
        return Quaternary(self.value ^ 0b11)

    def __bool__(self) -> bool:
        if self in (Quaternary.NONE, Quaternary.BOTH):
            raise ValueError(f"Cannot convert {self.name} to bool")
        return self.value == 0b10

    def __repr__(self) -> str:
        return self.name

    def __str__(self) -> str:
        return self.name.lower()
