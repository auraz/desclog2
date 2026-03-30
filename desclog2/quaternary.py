"""Four-valued logic with two pairs of binary opposites."""

from enum import Enum

_AND = {
    (1, 1): 1, (1, 0): 0, (1, 2): 2, (1, 3): 3,
    (0, 1): 0, (0, 0): 0, (0, 2): 0, (0, 3): 0,
    (2, 1): 2, (2, 0): 0, (2, 2): 2, (2, 3): 0,
    (3, 1): 3, (3, 0): 0, (3, 2): 0, (3, 3): 3,
}

_OR = {
    (1, 1): 1, (1, 0): 1, (1, 2): 1, (1, 3): 1,
    (0, 1): 1, (0, 0): 0, (0, 2): 2, (0, 3): 3,
    (2, 1): 1, (2, 0): 2, (2, 2): 2, (2, 3): 1,
    (3, 1): 1, (3, 0): 3, (3, 2): 1, (3, 3): 3,
}

_NOT = {1: 0, 0: 1, 2: 2, 3: 3}
_OPPOSITE = {1: 0, 0: 1, 2: 3, 3: 2}


class Quaternary(Enum):
    """Four values: TRUE↔FALSE, BOTH↔NONE as binary opposites."""

    TRUE = 1
    FALSE = 0
    BOTH = 2
    NONE = 3

    def __and__(self, other: "Quaternary") -> "Quaternary":
        return Quaternary(_AND[(self.value, Quaternary(other).value)])

    def __or__(self, other: "Quaternary") -> "Quaternary":
        return Quaternary(_OR[(self.value, Quaternary(other).value)])

    def __invert__(self) -> "Quaternary":
        return Quaternary(_NOT[self.value])

    @property
    def opposite(self) -> "Quaternary":
        """Binary opposite: TRUE↔FALSE, BOTH↔NONE."""
        return Quaternary(_OPPOSITE[self.value])

    def __bool__(self) -> bool:
        if self in (Quaternary.NONE, Quaternary.BOTH):
            raise ValueError(f"Cannot convert {self.name} to bool")
        return self is Quaternary.TRUE

    def __repr__(self) -> str:
        return self.name

    def __str__(self) -> str:
        return self.name.lower()
