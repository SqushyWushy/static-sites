import unittest

from generate_page import extract_title


class TestGeneratePage(unittest.TestCase):

    def test_extract_title(self):
        self.assertEqual(
            extract_title("# Hello"),
            "Hello"
        )

    def test_title_whitespace(self):
        self.assertEqual(
            extract_title("#   Hello   "),
            "Hello"
        )

    def test_multiline(self):
        self.assertEqual(
            extract_title("Some text\n# My Website\nMore text"),
            "My Website"
        )

    def test_missing_title(self):
        with self.assertRaises(ValueError):
            extract_title("Hello world")

    def test_h2_is_not_title(self):
        with self.assertRaises(ValueError):
            extract_title("## Hello")


if __name__ == "__main__":
    unittest.main()
