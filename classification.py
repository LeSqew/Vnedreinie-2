"""Helpers for binary classification."""


def threshold_label(score, threshold=0.5):
    """Return 1 if the score reaches the threshold, otherwise 0."""
    return int(score >= threshold)
