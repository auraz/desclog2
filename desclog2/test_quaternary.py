"""Tests for four-valued logic with Descartes opposites."""

import pytest

from desclog2.quaternary import Quaternary

ALL = list(Quaternary)


@pytest.mark.parametrize("a", ALL)
@pytest.mark.parametrize("b", ALL)
def test_and_commutative(a: Quaternary, b: Quaternary) -> None:
    assert (a & b) == (b & a)


@pytest.mark.parametrize("a", ALL)
def test_and_identity(a: Quaternary) -> None:
    assert (Quaternary.B & a) == a


@pytest.mark.parametrize("a", ALL)
def test_and_absorber(a: Quaternary) -> None:
    assert (Quaternary.N & a) == Quaternary.N


@pytest.mark.parametrize("a", ALL)
def test_and_idempotent(a: Quaternary) -> None:
    assert (a & a) == a


def test_and_opposites() -> None:
    assert (Quaternary.O1 & Quaternary.O2) == Quaternary.N


@pytest.mark.parametrize("a", ALL)
@pytest.mark.parametrize("b", ALL)
def test_or_commutative(a: Quaternary, b: Quaternary) -> None:
    assert (a | b) == (b | a)


@pytest.mark.parametrize("a", ALL)
def test_or_identity(a: Quaternary) -> None:
    assert (Quaternary.N | a) == a


@pytest.mark.parametrize("a", ALL)
def test_or_absorber(a: Quaternary) -> None:
    assert (Quaternary.B | a) == Quaternary.B


@pytest.mark.parametrize("a", ALL)
def test_or_idempotent(a: Quaternary) -> None:
    assert (a | a) == a


def test_or_opposites() -> None:
    assert (Quaternary.O1 | Quaternary.O2) == Quaternary.B


@pytest.mark.parametrize("a", ALL)
@pytest.mark.parametrize("b", ALL)
@pytest.mark.parametrize("c", ALL)
def test_and_associative(a: Quaternary, b: Quaternary, c: Quaternary) -> None:
    assert ((a & b) & c) == (a & (b & c))


@pytest.mark.parametrize("a", ALL)
@pytest.mark.parametrize("b", ALL)
@pytest.mark.parametrize("c", ALL)
def test_or_associative(a: Quaternary, b: Quaternary, c: Quaternary) -> None:
    assert ((a | b) | c) == (a | (b | c))


@pytest.mark.parametrize("a", ALL)
@pytest.mark.parametrize("b", ALL)
@pytest.mark.parametrize("c", ALL)
def test_and_transitive(a: Quaternary, b: Quaternary, c: Quaternary) -> None:
    if (a & b) == a and (b & c) == b:
        assert (a & c) == a


@pytest.mark.parametrize("a", ALL)
@pytest.mark.parametrize("b", ALL)
@pytest.mark.parametrize("c", ALL)
def test_distributive(a: Quaternary, b: Quaternary, c: Quaternary) -> None:
    assert (a & (b | c)) == ((a & b) | (a & c))
    assert (a | (b & c)) == ((a | b) & (a | c))


@pytest.mark.parametrize("a", ALL)
def test_not_involution(a: Quaternary) -> None:
    assert ~~a == a


@pytest.mark.parametrize("a", ALL)
def test_opposite_is_not(a: Quaternary) -> None:
    assert a.opposite == ~a


@pytest.mark.parametrize("a", ALL)
@pytest.mark.parametrize("b", ALL)
def test_de_morgan(a: Quaternary, b: Quaternary) -> None:
    assert ~(a & b) == (~a | ~b)
    assert ~(a | b) == (~a & ~b)


@pytest.mark.parametrize("a", ALL)
def test_bool_raises(a: Quaternary) -> None:
    with pytest.raises(ValueError):
        bool(a)


@pytest.mark.parametrize("result", [Quaternary.O1 & Quaternary.O2, Quaternary.B | Quaternary.N, ~Quaternary.O1])
def test_returns_quaternary(result: Quaternary) -> None:
    assert type(result) is Quaternary
