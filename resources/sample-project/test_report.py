import unittest
from report import total

class ReportTests(unittest.TestCase):
    def test_total(self):
        self.assertEqual(total([80, 75, 85]), 240)
