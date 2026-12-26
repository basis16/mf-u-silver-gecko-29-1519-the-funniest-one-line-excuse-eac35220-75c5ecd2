import unittest

from main import ENTRY


class EntryTest(unittest.TestCase):
    def test_gate_and_shape(self):
        self.assertTrue(1 <= len(ENTRY) <= 160)
        self.assertNotIn("\n", ENTRY)
        self.assertIn("agenda", ENTRY)
        self.assertIn("deep dive", ENTRY)


if __name__ == "__main__":
    unittest.main()
