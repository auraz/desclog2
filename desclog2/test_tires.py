"""Tire selection using quaternary logic: winter↔summer, cheap↔quality."""

from desclog2.quaternary import Quaternary

WINTER = Quaternary.O1
SUMMER = Quaternary.O2
ALL_SEASON = Quaternary.B
NO_PREFERENCE = Quaternary.N

CHEAP = Quaternary.O1
QUALITY = Quaternary.O2
BEST_VALUE = Quaternary.B
NO_BUDGET = Quaternary.N


def test_conflicting_needs_cancel() -> None:
    assert (WINTER & SUMMER) == NO_PREFERENCE


def test_combined_needs_give_both() -> None:
    assert (WINTER | SUMMER) == ALL_SEASON


def test_all_season_satisfies_winter() -> None:
    assert (ALL_SEASON & WINTER) == WINTER


def test_all_season_satisfies_summer() -> None:
    assert (ALL_SEASON & SUMMER) == SUMMER


def test_no_preference_defers() -> None:
    assert (NO_PREFERENCE | WINTER) == WINTER
    assert (NO_PREFERENCE | SUMMER) == SUMMER


def test_budget_and_season() -> None:
    need_winter = WINTER
    need_cheap = CHEAP
    assert (need_winter & need_cheap) == Quaternary.O1


def test_opposite_season() -> None:
    assert ~WINTER == SUMMER
    assert ~SUMMER == WINTER


def test_opposite_budget() -> None:
    assert ~CHEAP == QUALITY
    assert ~QUALITY == CHEAP


def test_family_decision() -> None:
    dad = WINTER
    mom = SUMMER
    conflict = dad & mom
    assert conflict == NO_PREFERENCE
    compromise = dad | mom
    assert compromise == ALL_SEASON


def test_expert_narrows_all_season() -> None:
    customer = ALL_SEASON
    expert = WINTER
    assert (customer & expert) == WINTER


def test_no_budget_blocks_everything() -> None:
    assert (NO_BUDGET & CHEAP) == NO_BUDGET
    assert (NO_BUDGET & QUALITY) == NO_BUDGET
    assert (NO_BUDGET & BEST_VALUE) == NO_BUDGET
