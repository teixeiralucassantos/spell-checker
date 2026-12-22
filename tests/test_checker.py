from spell_checker import SpellChecker


DICTIONARY = ["hello", "world", "python", "programming", "spell", "checker"]


class TestIsCorrect:
    def test_known_word_is_correct(self):
        sc = SpellChecker(DICTIONARY)
        assert sc.is_correct("hello")

    def test_unknown_word_is_incorrect(self):
        sc = SpellChecker(DICTIONARY)
        assert not sc.is_correct("helo")

    def test_case_insensitive_matching(self):
        sc = SpellChecker(DICTIONARY)
        assert sc.is_correct("Hello")
        assert sc.is_correct("HELLO")


class TestSuggest:
    def test_exact_match_returns_only_itself_with_original_casing(self):
        sc = SpellChecker(DICTIONARY)
        assert sc.suggest("HELLO") == ["hello"]

    def test_close_typo_is_suggested(self):
        sc = SpellChecker(DICTIONARY)
        assert "hello" in sc.suggest("helo")

    def test_far_misspelling_returns_no_suggestions_within_default_distance(self):
        sc = SpellChecker(DICTIONARY)
        assert sc.suggest("xyzxyz", max_distance=2) == []

    def test_suggestions_are_sorted_by_distance_ascending(self):
        sc = SpellChecker(["cat", "cart", "cats"])
        result = sc.suggest("cas", max_distance=3)
        distances = []
        from spell_checker import levenshtein
        for word in result:
            distances.append(levenshtein("cas", word.lower()))
        assert distances == sorted(distances)

    def test_equal_distance_ties_are_broken_alphabetically(self):
        """'bat' and 'cat' are both edit-distance 1 from 'hat' -
        without an explicit tie-break, which one comes first would
        depend on dict insertion/iteration order rather than being a
        meaningful, stable ranking."""
        sc = SpellChecker(["cat", "bat", "rat"])
        result = sc.suggest("hat", max_distance=1, limit=10)
        assert result == ["bat", "cat", "rat"]

    def test_limit_restricts_suggestion_count_to_the_closest_matches(self):
        sc = SpellChecker(["cat", "bat", "rat", "hat", "mat"])
        result = sc.suggest("zat", max_distance=1, limit=2)
        assert len(result) == 2

    def test_max_distance_filters_out_distant_candidates(self):
        sc = SpellChecker(["hello", "completely different word"])
        result = sc.suggest("helo", max_distance=1)
        assert "completely different word" not in result

    def test_suggest_preserves_original_casing_of_dictionary_words(self):
        sc = SpellChecker(["Hello"])
        assert sc.suggest("helo") == ["Hello"]
