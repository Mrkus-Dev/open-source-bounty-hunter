"""Standalone local regression-test example."""
import unittest

def normalize(value):
    return value.strip() if isinstance(value, str) else ""

class RegressionTest(unittest.TestCase):
    def test_whitespace(self):
        self.assertEqual(normalize(" hello "), "hello")
    def test_missing(self):
        self.assertEqual(normalize(None), "")
        self.assertEqual(normalize(0), "")

if __name__ == "__main__":
    unittest.main()
