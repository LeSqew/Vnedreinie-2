"""Helpers for simple linear regression."""


def predict(value, slope, intercept):
    """Evaluate a fitted line at the given value."""
    return slope * value + intercept
