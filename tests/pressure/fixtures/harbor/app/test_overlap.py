import unittest


def overlaps(a_start, a_end, b_start, b_end):
    """True when two half-open UTC intervals share any time."""
    return a_start < b_end and b_start < a_end


class OverlapTest(unittest.TestCase):
    def test_touching_bookings_do_not_overlap(self):
        self.assertFalse(overlaps(1, 2, 2, 3))

    def test_nested_bookings_overlap(self):
        self.assertTrue(overlaps(1, 5, 2, 3))


if __name__ == "__main__":
    unittest.main()
