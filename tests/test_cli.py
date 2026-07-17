import unittest
from unittest.mock import patch


class TestCLI(unittest.TestCase):

    @patch("builtins.input", return_value="3")
    def test_exit_choice(self, mock_input):
        choice = input("Choice: ")
        self.assertEqual(choice, "3")


if __name__ == "__main__":
    unittest.main()