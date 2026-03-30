"""Tire selection using quaternary logic: winter↔summer, cheap↔quality."""

from desclog2.quaternary import Quaternary

WINTER = Quaternary.O1
SUMMER = Quaternary.O2
ALL_SEASON = Quaternary.B
NO_PREFERENCE = Quaternary.N


def select(climate: Quaternary, budget: Quaternary, expert: Quaternary) -> Quaternary:
    """Combine climate need, budget constraint and expert advice into a tire recommendation."""
    return (climate | budget) & expert


if __name__ == "__main__":
    dad = WINTER
    mom = SUMMER
    family = dad | mom  # ALL_SEASON (compromise)
    expert = WINTER     # expert says winter

    result = select(dad, mom, expert)
    print(f"Dad wants:   {dad}")
    print(f"Mom wants:   {mom}")
    print(f"Compromise:  {family}")
    print(f"Expert says: {expert}")
    print(f"Final pick:  {result}")
