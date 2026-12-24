# === Stage 16: Скользящее среднее ===
# Project: PhotoWalks
from collections import deque


def moving_average(values, window):
    if window <= 0:
        raise ValueError("window must be a positive integer")
    if not values:
        return []
    if window > len(values):
        window = len(values)
    result = []
    window = deque(values[:window])
    result.append(sum(window) / window[0])
    for value in values[window:]:
        window.append(value)
        window.popleft()
        result.append(sum(window) / window[0])
    return result


def average_of_last(values, count):
    if count <= 0:
        raise ValueError("count must be a positive integer")
    if count > len(values):
        count = len(values)
    return sum(values[-count:]) / count


class LightScoreTracker:
    def __init__(self):
        self._scores = []

    def record(self, score):
        self._scores.append(float(score))

    def average(self, window):
        return moving_average(self._scores, window)

    def recent_average(self, count):
        return average_of_last(self._scores, count)

    def total(self):
        return sum(self._scores)

    def count(self):
        return len(self._scores)

    def snapshot(self):
        return list(self._scores)


def average_by_neighborhood(walks, field, window):
    grouped = {}
    for walk in walks:
        grouped.setdefault(walk[field], []).append(walk)
    averages = {}
    for neighborhood, items in grouped.items():
        scores = [item["light_score"] for item in items]
        averages[neighborhood] = moving_average(scores, window)
    return averages
