# === Stage 9: Поиск по нескольким словам ===
# Project: PhotoWalks
import re
from collections import namedtuple


class Walk:
    def __init__(self, title, district, time_of_day, duration):
        self.title = title
        self.district = district
        self.time_of_day = time_of_day
        self.duration = duration

    def matches(self, words, exclusions):
        text = (self.title + " " + self.district + " " + self.time_of_day).lower()
        for word in words:
            if word not in text:
                return False
        for word in exclusions:
            if word in text:
                return False
        return True


class PhotoWalks:
    def __init__(self):
        self._walks = []

    def add_walk(self, walk):
        self._walks.append(walk)

    def find_walks(self, query):
        words, exclusions = self._parse_query(query)
        return [w for w in self._walks if w.matches(words, exclusions)]

    @staticmethod
    def _parse_query(query):
        words = []
        exclusions = []
        for token in query.split():
            if token.startswith("-"):
                exclusions.append(token[1:].lower())
            else:
                words.append(token.lower())
        return words, exclusions


def build_sample_walks():
    walks = PhotoWalks()
    walks.add_walk(Walk("Sunrise over the river", "downtown", "morning", 60))
    walks.add_walk(Walk("City skyline at dusk", "harbor", "evening", 45))
    walks.add_walk(Walk("Quiet park in the evening", "westside", "evening", 30))
    walks.add_walk(Walk("Morning coffee near the river", "downtown", "morning", 20))
    return walks


def run_demo():
    walks = build_sample_walks()
    results = walks.find_walks("river morning")
    print("river morning:")
    for w in results:
        print("  -", w.title)
    results = walks.find_walks("evening -harbor")
    print("evening -harbor:")
    for w in results:
        print("  -", w.title)


if __name__ == "__main__":
    run_demo()
