def grams_to_kg(mass_g):
    """Convert weight in grams to kilograms."""
    return mass_g / 1000


def percent_difference(a, b):
    """Return how much bigger a is than b, as a percentage of b.

    Returns None if b is zero, because a percentage of zero is undefined.
    """
    if b == 0:
        return None
    return (a - b) / b * 100
