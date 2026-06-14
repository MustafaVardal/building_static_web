import unittest
from extracttitle import extract_title


class ExtractTitle(unittest.TestCase):

    def test_extract_with_first_heading(self):
        markdown = "# Watch out monster trick is coming: "
        line = extract_title(markdown)

        self.assertTrue(line, True)

    def test_extract_withno_header(self):
        markdown = "Watch out there is no header here"
        with self.assertRaises(ValueError):
            extract_title(markdown)
