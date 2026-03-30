"""Tests for four-valued logic with Descartes opposites."""

import pytest

from desclog2.quaternary import Quaternary, _AND, _OR, _OPPOSITE

ALL = list(Quaternary)


@pytest.mark.parametrize("a", ALL)
@pytest.mark.parametrize("b", ALL)
def test_and(a: Quaternary, b: Quaternary) -> None:
    assert (a & b) == Quaternary(_AND[(a.value, b.value)])


@pytest.mark.parametrize("a", ALL)
@pytest.mark.parametrize("b", ALL)
def test_or(a: Quaternary, b: Quaternary) -> None:
    assert (a | b) == Quaternary(_OR[(a.value, b.value)])


@pytest.mark.parametrize("a", ALL)
def test_not(a: Quaternary) -> None:
    assert ~a == Quaternary(_OPPOSITE[a.value])


@pytest.mark.parametrize("a", ALL)
def test_opposite(a: Quaternary) -> None:
    assert a.opposite == ~a


@pytest.mark.parametrize("a", ALL)
def test_bool_raises(a: Quaternary) -> None:
    with pytest.raises(ValueError):
        bool(a)


@pytest.mark.parametrize("a", ALL)
@pytest.mark.parametrize("b", ALL)
def test_de_morgan(a: Quaternary, b: Quaternary) -> None:
    assert ~(a & b) == (~a | ~b)
    assert ~(a | b) == (~a & ~b)


@pytest.mark.parametrize("result", [Quaternary.O1 & Quaternary.O2, Quaternary.B | Quaternary.N, ~Quaternary.O1])
def test_returns_quaternary(result: Quaternary) -> None:
    assert type(result) is Quaternary
