import unittest
from io import StringIO
import sys

import townshiptechloops


class TestTownshipTechLoops(unittest.TestCase):

    # 1. total_repairs_today
    def test_total_repairs_empty(self):
        self.assertEqual(townshiptechloops.total_repairs_today([]), 0)

    def test_total_repairs_normal(self):
        self.assertEqual(townshiptechloops.total_repairs_today([4, 7, 2, 5, 1]), 19)

    # 2. topup_bonus_messages
    def test_topup_bonus_basic(self):
        result = townshiptechloops.topup_bonus_messages([50, 100, 20])
        expected = ["R50 + R5 bonus", "R100 + R10 bonus", "R20 + R2 bonus"]
        self.assertEqual(result, expected)

    # 3. enter_daily_code
    def test_enter_code_correct_first(self):
        out = self._capture(lambda: townshiptechloops.enter_daily_code("37419"),
                            "37419\n")
        self.assertIn("Correct code", out)
        self.assertNotIn("Wrong", out)

    def test_enter_code_two_tries(self):
        out = self._capture(lambda: townshiptechloops.enter_daily_code("25104"),
                            "99999\n25104\n")
        self.assertEqual(out.count("Enter daily code"), 2)
        self.assertIn("Wrong code", out)

    # 4. longest_continuous_printing
    def test_printing_streak_mixed(self):
        log = ["PRINTING", "PRINTING", "SCAN", "PRINTING", "PRINTING", "PRINTING", "ERROR"]
        self.assertEqual(townshiptechloops.longest_continuous_printing(log), 3)

    # 5. find_peak_hour_charges
    def test_peak_charges_example(self):
        earnings = [320, 580, 450, 920, 780, 1250, 980]
        self.assertEqual(townshiptechloops.find_peak_hour_charges(earnings), [580, 920, 1250])

    # 6. categorise_repair_jobs
    def test_categorise_jobs(self):
        jobs = [
            "Samsung A12 cracked screen",
            "Huawei battery replacement",
            "iPhone slow – software fix",
            "Nokia charging port",
            "Xiaomi screen cracked"
        ]
        result = townshiptechloops.categorise_repair_jobs(jobs)
        self.assertEqual(len(result["screen"]), 2)
        self.assertEqual(len(result["battery"]), 1)
        self.assertEqual(len(result["software"]), 1)
        self.assertEqual(len(result["other"]), 1)

    # 7. weekly_tech_summary  ← nested loops
    def test_weekly_summary(self):
        data = [
            ["screen", "battery", "screen"],           # Tech 1
            ["software", "software", "other"],         # Tech 2
            ["screen", "battery"]                      # Tech 3
        ]
        result = townshiptechloops.weekly_tech_summary(data)
        expected = [
            "Tech 1: screen=2, battery=1, software=0, other=0",
            "Tech 2: screen=0, battery=0, software=2, other=1",
            "Tech 3: screen=1, battery=1, software=0, other=0"
        ]
        self.assertEqual(sorted(result), sorted(expected))

    # Helper
    def _capture(self, func, input_data=""):
        old_stdin = sys.stdin
        old_stdout = sys.stdout
        sys.stdin = StringIO(input_data)
        sys.stdout = captured = StringIO()
        try:
            func()
        finally:
            sys.stdin = old_stdin
            sys.stdout = old_stdout
        return captured.getvalue()


if __name__ == '__main__':
    unittest.main()
