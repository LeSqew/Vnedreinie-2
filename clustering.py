"""Helpers for assigning points to clusters."""

from math import dist


def nearest_centroid(point, centroids):
    """Return the index of the closest centroid by Euclidean distance."""
    return min(range(len(centroids)), key=lambda index: dist(point, centroids[index]))
