import unittest

from textstats.readability import average_sentence_length, flesch_reading_ease, syllables
from textstats.report import build_report


class ReadabilityTests(unittest.TestCase):
    def test_syllables(self):
        self.assertEqual(syllables("cat"), 1)
        self.assertEqual(syllables("table"), 1)
        self.assertEqual(syllables("banana"), 3)

    def test_average_sentence_length(self):
        self.assertEqual(average_sentence_length("One two. Three four."), 2.0)

    def test_simple_text_reads_easily(self):
        self.assertGreater(flesch_reading_ease("The cat sat. The dog ran."), 90)

    def test_build_report(self):
        report = build_report("The cat sat. The cat ran.")
        self.assertEqual(report.word_count, 6)
        self.assertEqual(report.sentence_count, 2)
        self.assertEqual(report.top_words[0], ("cat", 2))
        self.assertIn("Top words:", report.format())


if __name__ == "__main__":
    unittest.main()
