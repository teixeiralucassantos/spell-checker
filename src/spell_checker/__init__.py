"""A spell checker using Levenshtein edit distance for suggestions."""

from .checker import SpellChecker
from .distance import levenshtein

__version__ = "0.1.0"

__all__ = ["SpellChecker", "levenshtein"]
