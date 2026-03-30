"""Tests for four-valued logic with Descartes opposites."""

import pytest

from desclog2.quaternary import Quaternary

T, F, B, N = Quaternary.TRUE, Quaternary.FALSE, Quaternary.BOTH, Quaternary.NONE


@pytest.mark.parametrize("a, b, expected", [
    (T, T, T), (T, F, F), (T, B, B), (T, N, N),
    (F, T, F), (F, F, F), (F, B, F), (F, N, F),
    (B, T, B), (B, F, F), (B, B, B), (B, N, F),
    (N, T, N), (N, F, F), (N, B, F), (N, N, N),
])
def test_and(a: Quaternary, b: Quaternary, expected: Quaternary) -> None:
    assert (a & b) == expected


@pytest.mark.parametrize("a, b, expected", [
    (T, T, T), (T, F, T), (T, B, T), (T, N, T),
    (F, T, T), (F, F, F), (F, B, B), (F, N, N),
    (B, T, T), (B, F, B), (B, B, B), (B, N, T),
    (N, T, T), (N, F, N), (N, B, T), (N, N, N),
])
def test_or(a: Quaternary, b: Quaternary, expected: Quaternary) -> None:
    assert (a | b) == expected


@pytest.mark.parametrize("a, expected", [(T, F), (F, T), (B, B), (N, N)])
def test_not(a: Quaternary, expected: Quaternary) -> None:
    assert ~a == expected


def test_bool_true() -> None:
    assert bool(T) is True


def test_bool_false() -> None:
    assert bool(F) is False


@pytest.mark.parametrize("val", [B, N])
def test_bool_raises(val: Quaternary) -> None:
    with pytest.raises(ValueError):
        bool(val)


@pytest.mark.parametrize("a, expected", [(T, F), (F, T), (B, N), (N, B)])
def test_opposite(a: Quaternary, expected: Quaternary) -> None:
    assert a.opposite == expected


@pytest.mark.parametrize("result", [T & F, T | N, ~B])
def test_returns_quaternary(result: Quaternary) -> None:
    assert type(result) is Quaternary
