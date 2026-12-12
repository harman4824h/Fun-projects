import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import main


class CalculatorTests(unittest.TestCase):
    def test_arithmetic_operations(self):
        cases = [
            (8, "+", 2, 10),
            (8, "-", 2, 6),
            (8, "*", 2, 16),
            (8, "/", 2, 4),
        ]
        for left, operator, right, expected in cases:
            with self.subTest(operator=operator):
                self.assertEqual(main.calculate(left, operator, right), expected)

    def test_unknown_operator_is_rejected(self):
        with self.assertRaises(ValueError):
            main.calculate(2, "^", 3)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            main.calculate(2, "/", 0)

    def test_cli_prints_result(self):
        output = io.StringIO()
        with patch("sys.argv", ["main.py", "2", "+", "3"]):
            with redirect_stdout(output):
                main.main()
        self.assertEqual(output.getvalue().strip(), "5.0")


if __name__ == "__main__":
    unittest.main()
