# === Stage 10: Теги ===
# Project: PhotoWalks
import re
import copy
from collections import defaultdict


class WalkTagError(Exception):
    """Raised when a tag name is invalid."""


def normalize_tag(tag):
    """Turn an arbitrary string into a safe tag token."""
    if tag is None:
        raise WalkTagError("tag is None")
    cleaned = re.sub(r"\s+", " ", str(tag)).strip()
    cleaned = re.sub(r"[^a-zA-Z0-9_\-]", "", cleaned)
    if not cleaned:
        raise WalkTagError("tag is empty")
    return cleaned


class WalkTags:
    """Stores and searches tags for a single walk."""

    def __init__(self, tags=None):
        self._tags = set()
        if tags:
            self.add_many(tags)

    def add(self, tag):
        self._tags.add(normalize_tag(tag))
        return self

    def add_many(self, tags):
        for tag in tags:
            self.add(tag)
        return self

    def remove(self, tag):
        return self._tags.discard(normalize_tag(tag))

    def contains(self, tag):
        return normalize_tag(tag) in self._tags

    def as_list(self):
        return sorted(self._tags)

    def find(self, tag):
        return self.contains(tag)


def tag_walker(walk, tag):
    """Return True if the walk carries the given tag."""
    walk_tags = getattr(walk, "tags", None)
    if walk_tags is None:
        return False
    return walk_tags.contains(tag)


def find_walks_by_tag(walks, tag):
    """Return a shallow copy of the walks that carry the given tag."""
    tag = normalize_tag(tag)
    result = []
    for walk in walks:
        if tag_walker(walk, tag):
            result.append(copy.copy(walk))
    return result


def split_tags(text):
    """Split a free-form string into individual tag tokens."""
    return [normalize_tag(part) for part in text.split(",") if part.strip()]
