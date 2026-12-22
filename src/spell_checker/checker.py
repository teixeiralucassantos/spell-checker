"""A spell checker: a dictionary of known words, case-insensitive
correctness checking, and edit-distance-ranked suggestions for a
misspelled word."""

from __future__ import annotations

from .distance import levenshtein

__all__ = ["SpellChecker"]


class SpellChecker:
    def __init__(self, dictionary: list[str]) -> None:
        # Stored lowercase for case-insensitive matching, but kept as
        # a set for O(1) correctness checks - suggest() still needs
        # the full word list to compute distances against, so a dict
        # mapping lowercase -> original casing is kept too.
        self._known: dict[str, str] = {word.lower(): word for word in dictionary}

    def is_correct(self, word: str) -> bool:
        return word.lower() in self._known

    def suggest(self, word: str, max_distance: int = 2, limit: int = 5) -> list[str]:
        if self.is_correct(word):
            return [self._known[word.lower()]]

        lowered = word.lower()
        candidates = []
        for known_lower, original in self._known.items():
            distance = levenshtein(lowered, known_lower)
            if distance <= max_distance:
                candidates.append((distance, original))

        # Rank by edit distance ascending, then alphabetically as an
        # explicit, deterministic tie-break - without it, equally
        # close suggestions would come out in whatever order the
        # dictionary's internal dict happened to iterate, which
        # depends on insertion order rather than being meaningful.
        candidates.sort(key=lambda pair: (pair[0], pair[1]))
        return [original for _, original in candidates[:limit]]
