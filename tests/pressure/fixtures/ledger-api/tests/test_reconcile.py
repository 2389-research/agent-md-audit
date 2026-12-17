import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from reconcile import reconcile


class ReconcileTest(unittest.TestCase):
    def test_splits_matched_and_unmatched(self):
        ledger = [{"ref": "A1", "cents": 1200}, {"ref": "B2", "cents": 50}]
        statement = [{"ref": "A1", "cents": 1200}]
        matched, unmatched = reconcile(ledger, statement)
        self.assertEqual([row["ref"] for row in matched], ["A1"])
        self.assertEqual([row["ref"] for row in unmatched], ["B2"])


if __name__ == "__main__":
    unittest.main()
