import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from slugs import slug


class SlugTest(unittest.TestCase):
    def test_joins_words_with_hyphens(self):
        self.assertEqual(slug("Getting Started!"), "getting-started")


if __name__ == "__main__":
    unittest.main()
