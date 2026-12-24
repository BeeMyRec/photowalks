# === Stage 17: Аномальные значения ===
# Project: PhotoWalks
"""
Module: photo_walker_statistics
Purpose: Detect anomalous numeric values in a PhotoWalk 'duration' field
         using a simple statistical method (z-score based outlier detection).
Standard library only. No external references.
"""

import math

# Number of standard deviations from the mean that marks a value as anomalous.
Z_THRESHOLD = 3.0

# Numerator guard against division by zero when computing the z-score.
EPSILON = 1e-9


def _mean(values):
    """Return the arithmetic mean of a list of numbers."""
    if not values:
        return 0.0
    return sum(values) / len(values)


def _standard_deviation(values):
    """Return the population standard deviation of a list of numbers."""
    if len(values) < 2:
        return 0.0
    average = _mean(values)
    variance = sum((value - average) ** 2 for value in values) / len(values)
    return math.sqrt(variance)


def _z_score(value, average, std_dev):
    """Return the z-score of a single value against the given mean and spread."""
    if std_dev < EPSILON:
        return 0.0
    return (value - average) / std_dev


def is_anomalous(value, average, std_dev):
    """
    Decide whether a single numeric value is anomalous.

    A value is considered anomalous when its z-score (absolute value) reaches
    or exceeds Z_THRESHOLD. Returns True for anomalous, False otherwise.
    """
    return abs(_z_score(value, average, std_dev)) >= Z_THRESHOLD


def find_anomalous_durations(walks):
    """
    Detect anomalous numeric 'duration' values across a collection of walks.

    Each walk is expected to expose a numeric 'duration' attribute or field.
    The detection relies on the overall distribution of durations: an individual
    value is flagged as anomalous when it lies more than Z_THRESHOLD standard
    deviations away from the mean.

    Parameters
    ----------
    walks : iterable
        Collection of walk entities. Each must provide a numeric duration.

    Returns
    -------
    tuple
        A pair (flagged_values, flagged_indices) where flagged_values is a list
        of the anomalous duration numbers and flagged_indices is a list of the
        positions of those durations within the input collection.
    """
    durations = []
    for index, walk in enumerate(walks):
        duration = walk.get('duration')
        if duration is None:
            continue
        durations.append(float(duration))

    if len(durations) < 2:
        return [], []

    average = _mean(durations)
    std_dev = _standard_deviation(durations)

    flagged_values = []
    flagged_indices = []
    for index, duration in enumerate(durations):
        if is_anomalous(duration, average, std_dev):
            flagged_values.append(duration)
            flagged_indices.append(index)

    return flagged_values, flagged_indices
