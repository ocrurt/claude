import unittest

from textstats.frequency import top_words, word_counts


class FrequencyTests(unittest.TestCase):
    def test_word_counts(self):
        self.assertEqual(word_counts("the cat and the hat")["the"], 2)

    def test_stopwords_skipped(self):
        self.assertNotIn("the", word_counts("the cat", skip_stopwords=True))

    def test_top_words(self):
        self.assertEqual(top_words("cat dog cat bird cat dog", 2), [("cat", 3), ("dog", 2)])


if __name__ == "__main__":
    unittest.main()
