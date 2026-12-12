import unittest

from main import count_lines, count_words


class WordCounterTests(unittest.TestCase):
    def test_empty_text(self):
        self.assertEqual(count_words(""), 0)
        self.assertEqual(count_lines(""), 0)

    def test_normal_text(self):
        text = "Hello world\nThis is a test."
        self.assertEqual(count_words(text), 6)
        self.assertEqual(count_lines(text), 2)

    def test_multiple_spaces(self):
        text = "  One   two three   "
        self.assertEqual(count_words(text), 3)
        self.assertEqual(count_lines(text), 1)


if __name__ == "__main__":
    unittest.main()
