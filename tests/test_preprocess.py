import unittest
from preprocess import clean_text, summarize, frequency_rows, jaccard_similarity


class TestPreprocessing(unittest.TestCase):
    def test_original_cleaning(self):
        self.assertEqual(clean_text("The quick brown fox jumps over the lazy dog!",
                                    {"the", "over"}),
                         ["quick","brown","fox","jumps","lazy","dog"])

    def test_punctuation_behavior(self):
        self.assertEqual(clean_text("well-known, isn't", set()), ["wellknown", "isnt"])
        self.assertEqual(clean_text("well-known, isn't", set(), "space"), ["well","known","isn","t"])

    def test_invalid_punctuation(self):
        with self.assertRaises(ValueError):
            clean_text("word", set(), "unknown")

    def test_token_and_vocabulary_reduction_differ(self):
        stats = summarize("the dogs dog", ["dogs", "dog"], ["dog", "dog"])
        self.assertEqual(stats["original_words"], 3)
        self.assertEqual(stats["final_tokens"], 2)
        self.assertAlmostEqual(stats["token_reduction_pct"], 100/3)
        self.assertEqual(stats["vocabulary_reduction_pct"], 50)

    def test_empty_summary(self):
        self.assertEqual(summarize("", [], [])["type_token_ratio"], 0)
        self.assertEqual(frequency_rows([]), [])

    def test_frequency_order_and_normalization(self):
        rows = frequency_rows(["b", "a", "b", "c"])
        self.assertEqual([r["token"] for r in rows], ["b", "a", "c"])
        self.assertEqual(rows[0]["per_1000"], 500)
        self.assertAlmostEqual(sum(r["per_1000"] for r in rows), 1000)

    def test_jaccard(self):
        self.assertAlmostEqual(jaccard_similarity(["a","b","b"], ["b","c"]), 1/3)
        self.assertEqual(jaccard_similarity([], []), 0)


if __name__ == "__main__":
    unittest.main()
