"""Levenshtein edit distance, computed from scratch via the standard
dynamic-programming table - the minimum number of single-character
insertions, deletions, or substitutions needed to turn one string
into another.
"""

from __future__ import annotations

__all__ = ["levenshtein"]


def levenshtein(a: str, b: str) -> int:
    if a == b:
        return 0
    if not a:
        return len(b)
    if not b:
        return len(a)

    # Only two rows of the DP table are kept at once (previous and
    # current), not the whole matrix - the full table is never needed
    # since each row only depends on the one before it, and this
    # keeps memory O(min(len(a), len(b))) instead of O(len(a)*len(b)).
    previous_row = list(range(len(b) + 1))
    for i, char_a in enumerate(a, start=1):
        current_row = [i] + [0] * len(b)
        for j, char_b in enumerate(b, start=1):
            if char_a == char_b:
                current_row[j] = previous_row[j - 1]
            else:
                current_row[j] = 1 + min(
                    previous_row[j],      # deletion
                    current_row[j - 1],   # insertion
                    previous_row[j - 1],  # substitution
                )
        previous_row = current_row

    return previous_row[-1]
