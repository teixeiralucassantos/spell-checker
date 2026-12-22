# spell-checker

A spell checker: a dictionary of known words, case-insensitive
correctness checking, and Levenshtein-edit-distance-ranked
suggestions for a misspelled word - the distance itself computed from
scratch, not via a third-party library.

## Decisions worth knowing

- **Levenshtein distance is computed with the standard O(n·m)
  dynamic-programming table, keeping only two rows at a time** - the
  previous row and the one being built - rather than the full matrix,
  since each row only ever depends on the one immediately before it.
  This keeps memory O(min(len(a), len(b))) instead of O(len(a)·len(b))
  with no change in the result, and is checked against known hand-
  verified distances (`"kitten"` → `"sitting"` is 3, `"flaw"` →
  `"lawn"` is 2).
- **`suggest()` ranks candidates by edit distance ascending, then
  alphabetically as an explicit tie-break** - without it, equally
  close suggestions (e.g. both `"bat"` and `"cat"` are distance 1 from
  `"hat"`) would come out in whatever order the dictionary's internal
  dict happened to iterate, which tracks insertion order rather than
  being a meaningful or stable ranking.
- **A word already in the dictionary short-circuits straight to
  itself** (with its original casing) rather than running the full
  edit-distance scan - there's no point computing distance-0
  "suggestions" for a word that isn't actually misspelled.
- **Matching is case-insensitive, but suggestions preserve the
  dictionary's original casing** - `is_correct("HELLO")` matches a
  dictionary entry of `"hello"`, and a suggestion for a misspelled
  word returns `"Hello"` if that's how it was originally stored, not
  a lowercased version.

## Usage

```python
from spell_checker import SpellChecker

sc = SpellChecker(["hello", "world", "python"])
sc.is_correct("Hello")        # True
sc.suggest("helo")            # ["hello"]
sc.suggest("xyz", max_distance=2)  # [] - nothing close enough
```

## Tests

`pytest` (25 tests) plus an end-to-end demo: spell-checking a batch of
realistically-misspelled English words (`"teh"`, `"becuase"`,
`"recieve"`, `"definately"`, `"seperate"`) against a small dictionary,
confirming correctly-spelled words are never flagged, and confirming
a wildly unrelated word gets no suggestions within a tight distance
budget.

- The parametrized `test_known_distances` in `test_distance.py`
  checks a set of hand-verified Levenshtein distances directly.
- `test_equal_distance_ties_are_broken_alphabetically` is the direct
  regression coverage for the suggestion-ranking tie-break.
- `test_suggest_preserves_original_casing_of_dictionary_words` covers
  the case-insensitive-matching-but-casing-preserving decision.

## Known limitations

- Suggestion generation computes the edit distance against every
  dictionary word (O(dictionary size) per `suggest()` call) - fine
  for dictionaries up to a few tens of thousands of words, not
  optimized with a BK-tree or similar structure for very large ones.
- No phonetic matching (Soundex/Metaphone) - purely edit-distance
  based, so a misspelling that sounds similar but has a large edit
  distance (e.g. `"fone"` for `"phone"`, distance 3) may not surface
  as a top suggestion.
- No frequency weighting among equally-distant suggestions beyond the
  alphabetical tie-break - a rare word and a common word at the same
  distance are ranked identically.
