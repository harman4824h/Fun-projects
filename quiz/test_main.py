import unittest

from main import QUESTIONS, score_answers


class ScoreAnswersTests(unittest.TestCase):
    def test_all_correct_answers(self):
        self.assertEqual(score_answers(QUESTIONS, ["Paris", "7", "Mars"]), 3)

    def test_incorrect_answers_are_not_scored(self):
        self.assertEqual(score_answers(QUESTIONS, ["London", "5", "Venus"]), 0)

    def test_answers_are_case_insensitive(self):
        self.assertEqual(score_answers(QUESTIONS, ["pArIs", " 7 ", "mARS"]), 3)

    def test_mismatched_input_length_raises_value_error(self):
        with self.assertRaises(ValueError):
            score_answers(QUESTIONS, ["Paris", "7"])


if __name__ == "__main__":
    unittest.main()
