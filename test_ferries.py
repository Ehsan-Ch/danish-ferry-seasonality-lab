import unittest
from build import render
from ferries import ROOT, TOTAL, annual, experiment


class FerryTests(unittest.TestCase):
    def test_missing_month_prevents_partial_year_total(self):
        outcome = annual([1] * 11 + [None])
        self.assertIsNone(outcome["total"])
        self.assertIsNone(outcome["summer_share"])
        self.assertEqual(outcome["reported"], 11)

    def test_zero_total_has_no_peak_or_summer_share(self):
        outcome = annual([0] * 12)
        self.assertEqual(outcome["total"], 0)
        self.assertIsNone(outcome["summer_share"])
        self.assertIsNone(outcome["peak"])

    def test_summer_share_and_tie_break(self):
        outcome = annual([0]*5 + [10, 20, 20] + [0]*4)
        self.assertEqual(outcome["peak"], 7)
        self.assertEqual(outcome["summer_share"], 100)
        self.assertEqual(outcome["total"], 50)

    def test_reference_data_and_reproducibility(self):
        report = experiment()
        self.assertEqual(len(report["routes"]), 56)
        self.assertEqual(report["series"]["8005"][TOTAL][2019]["months"][6], 1699)
        self.assertEqual((ROOT/"index.html").read_text(encoding="utf-8"), render())
