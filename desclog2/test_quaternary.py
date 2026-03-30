"""Tests for four-valued logic with Descartes opposites."""

import pytest

from desclog2.quaternary import Quaternary

B, N, O1, O2 = Quaternary.B, Quaternary.N, Quaternary.O1, Quaternary.O2


@pytest.mark.parametrize("a, b, expected", [
    (B, B, B),   (B, N, N),   (B, O1, O1), (B, O2, O2),
    (N, B, N),   (N, N, N),   (N, O1, N),  (N, O2, N),
    (O1, B, O1), (O1, N, N),  (O1, O1, O1),(O1, O2, N),
    (O2, B, O2), (O2, N, N),  (O2, O1, N), (O2, O2, O2),
])
def test_and(a: Quaternary, b: Quaternary, expected: Quaternary) -> None:
    assert (a & b) == expected


@pytest.mark.parametrize("a, b, expected", [
    (B, B, B),   (B, N, B),   (B, O1, B),  (B, O2, B),
    (N, B, B),   (N, N, N),   (N, O1, O1), (N, O2, O2),
    (O1, B, B),  (O1, N, O1), (O1, O1, O1),(O1, O2, B),
    (O2, B, B),  (O2, N, O2), (O2, O1, B), (O2, O2, O2),
])
def test_or(a: Quaternary, b: Quaternary, expected: Quaternary) -> None:
    assert (a | b) == expected


@pytest.mark.parametrize("a, expected", [(B, N), (N, B), (O1, O2), (O2, O1)])
def test_not(a: Quaternary, expected: Quaternary) -> None:
    assert ~a == expected


@pytest.mark.parametrize("a, expected", [(B, N), (N, B), (O1, O2), (O2, O1)])
def test_opposite(a: Quaternary, expected: Quaternary) -> None:
    assert a.opposite == expected


@pytest.mark.parametrize("val", [B, N, O1, O2])
def test_bool_raises(val: Quaternary) -> None:
    with pytest.raises(ValueError):
        bool(val)


@pytest.mark.parametrize("result", [O1 & O2, B | N, ~O1])
def test_returns_quaternary(result: Quaternary) -> None:
    assert type(result) is Quaternary


def test_de_morgan(a: Quaternary = O1, b: Quaternary = O2) -> None:
    assert ~(a & b) == (~a | ~b)
    assert ~(a | b) == (~a & ~b)
