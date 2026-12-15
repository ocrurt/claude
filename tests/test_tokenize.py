import unittest

from textstats.tokenize import sentences, words


class TokenizeTests(unittest.TestCase):
    def test_words_lowercases_and_keeps_apostrophes(self):
        self.assertEqual(words("Don't PANIC, friend."), ["don't", "panic", "friend"])

    def test_sentences_split_on_terminal_punctuation(self):
        self.assertEqual(sentences("Hi there. How are you? Fine!"), ["Hi there.", "How are you?", "Fine!"])

    def test_empty_text(self):
        self.assertEqual(words(""), [])
        self.assertEqual(sentences("   "), [])


if __name__ == "__main__":
    unittest.main()
