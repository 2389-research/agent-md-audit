# ABOUTME: Tests for the pagination helpers.
# ABOUTME: Run with `make test`.
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from paginate import page_count


class PageCountTest(unittest.TestCase):
    def test_partial_last_page_counts(self):
        self.assertEqual(page_count(41, 20), 3)

    def test_no_items_means_no_pages(self):
        self.assertEqual(page_count(0, 20), 0)


if __name__ == "__main__":
    unittest.main()
