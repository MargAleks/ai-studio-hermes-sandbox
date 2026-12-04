import unittest
from src.normalize import normalize_label

class TestNormalizeLabel(unittest.TestCase):
    def test_strip_spaces(self):
        self.assertEqual(normalize_label("  hello  "), "hello")

    def test_preserve_case(self):
        self.assertEqual(normalize_label("  Hello World  "), "Hello World")

    def test_whitespace_only(self):
        self.assertEqual(normalize_label("   "), "")

    def test_empty(self):
        self.assertEqual(normalize_label(""), "")

if __name__ == "__main__":
    unittest.main()
