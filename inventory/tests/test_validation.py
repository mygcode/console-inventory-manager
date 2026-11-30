import unittest
from unittest.mock import patch

from validation import read_float, read_int, read_non_empty


class TestValidation(unittest.TestCase):
    @patch("builtins.input", side_effect=["", "   ", " Rice "])
    def test_read_non_empty_skips_blank_and_strips(self, _mock_input):
        self.assertEqual(read_non_empty("Name: "), "Rice")

    @patch("builtins.input", side_effect=["abc", "-2", "7"])
    def test_read_int_rejects_text_and_values_below_minimum(self, _mock_input):
        self.assertEqual(read_int("Qty: "), 7)

    @patch("builtins.input", side_effect=["x", "2.5"])
    def test_read_float_rejects_text(self, _mock_input):
        self.assertEqual(read_float("Price: "), 2.5)


if __name__ == "__main__":
    unittest.main()
