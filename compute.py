"""Basic numeric helpers."""


def mean(values):
    """Return the arithmetic mean of a non-empty sequence."""
    if not values:
        raise ValueError("mean requires at least one value")
    return sum(values) / len(values)
