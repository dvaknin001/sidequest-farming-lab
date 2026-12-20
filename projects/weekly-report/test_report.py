import unittest
from io import StringIO
from pathlib import Path

from report import report


class ReportTests(unittest.TestCase):
    def test_lab_example(self):
        with Path(__file__).with_name("sample.csv").open() as sample:
            text = report(sample)
        for result in ("+24.00%", "(+5)", "$133.33", "$155.00"):
            self.assertIn(result, text)

    def test_fewer_orders(self):
        text = report(StringIO("week,sales,orders\nprevious,10000,75\ncurrent,12400,70"))
        self.assertIn("(-5)", text)
        self.assertIn("$177.14", text)

    def test_zero(self):
        text = report(StringIO("week,sales,orders\nprevious,0,0\ncurrent,45,0"))
        self.assertIn("unavailable", text)
        self.assertIn("Check the source data", text)

    def test_invalid_input(self):
        for bad in ("-5,4", "NaN,5", "25,1.2", "25,5,3"):
            with self.subTest(row=bad), self.assertRaises(ValueError):
                report(StringIO("week,sales,orders\nprevious,1,1\ncurrent," + bad))
