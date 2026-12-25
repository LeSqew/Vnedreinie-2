"""Metrics for evaluating predictions."""


def accuracy(expected, predicted):
    """Return the fraction of labels that match."""
    if not expected or len(expected) != len(predicted):
        raise ValueError("accuracy requires non-empty sequences of equal length")
    matches = sum(actual == guess for actual, guess in zip(expected, predicted))
    return matches / len(expected)
