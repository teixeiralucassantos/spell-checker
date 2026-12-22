import pytest

from spell_checker.distance import levenshtein


class TestLevenshtein:
    @pytest.mark.parametrize(
        "a,b,expected",
        [
            ("", "", 0),
            ("", "abc", 3),
            ("abc", "", 3),
            ("abc", "abc", 0),
            ("kitten", "sitting", 3),
            ("flaw", "lawn", 2),
            ("book", "back", 2),
            ("saturday", "sunday", 3),
            ("a", "b", 1),
        ],
    )
    def test_known_distances(self, a, b, expected):
        assert levenshtein(a, b) == expected

    def test_is_symmetric(self):
        assert levenshtein("kitten", "sitting") == levenshtein("sitting", "kitten")

    def test_single_insertion(self):
        assert levenshtein("cat", "cats") == 1

    def test_single_deletion(self):
        assert levenshtein("cats", "cat") == 1

    def test_single_substitution(self):
        assert levenshtein("cat", "bat") == 1

    def test_identical_strings_have_zero_distance(self):
        assert levenshtein("same", "same") == 0
