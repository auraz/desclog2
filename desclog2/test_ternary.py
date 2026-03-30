"""Tests for ternary logic."""

import pytest

from desclog2.ternary import Ternary

T, U, F = Ternary.TRUE, Ternary.UNKNOWN, Ternary.FALSE


@pytest.mark.parametrize("a, b, expected", [
    (T, T, T), (T, U, U), (T, F, F),
    (U, T, U), (U, U, U), (U, F, F),
    (F, T, F), (F, U, F), (F, F, F),
])
def test_and(a: Ternary, b: Ternary, expected: Ternary) -> None:
    assert (a & b) == expected


@pytest.mark.parametrize("a, b, expected", [
    (T, T, T), (T, U, T), (T, F, T),
    (U, T, T), (U, U, U), (U, F, U),
    (F, T, T), (F, U, U), (F, F, F),
])
def test_or(a: Ternary, b: Ternary, expected: Ternary) -> None:
    assert (a | b) == expected


@pytest.mark.parametrize("a, expected", [(T, F), (U, U), (F, T)])
def test_not(a: Ternary, expected: Ternary) -> None:
    assert ~a == expected


def test_bool_true() -> None:
    assert bool(T) is True


def test_bool_false() -> None:
    assert bool(F) is False


def test_bool_unknown_raises() -> None:
    with pytest.raises(ValueError, match="UNKNOWN"):
        bool(U)


def test_ordering() -> None:
    assert F < U < T


def test_repr() -> None:
    assert repr(T) == "TRUE"


def test_str() -> None:
    assert str(U) == "unknown"


@pytest.mark.parametrize("a, expected", [(T, F), (F, T), (U, U)])
def test_opposite(a: Ternary, expected: Ternary) -> None:
    assert a.opposite == expected


@pytest.mark.parametrize("result", [T & U, T | F, ~U])
def test_returns_ternary(result: Ternary) -> None:
    assert type(result) is Ternary
