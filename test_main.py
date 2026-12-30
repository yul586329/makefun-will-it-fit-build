import unittest

from main import ENTRY, validate


class TestEntry(unittest.TestCase):
    def test_entry_within_gate(self):
        self.assertGreater(len(ENTRY), 0)
        self.assertLessEqual(len(ENTRY), 1000)
        self.assertEqual(validate(ENTRY), ENTRY)

    def test_validate_rejects_overlong(self):
        with self.assertRaises(ValueError):
            validate("x" * 1001)

    def test_validate_rejects_empty(self):
        with self.assertRaises(ValueError):
            validate("   ")


if __name__ == "__main__":
    unittest.main()
