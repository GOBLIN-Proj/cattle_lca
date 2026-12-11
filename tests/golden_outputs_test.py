"""Golden test: every public output on the fixed input sets equals the recorded values exactly.

A change that alters results must come with an approved dossier, and its commit regenerates
``tests/golden/expected`` (see ``tests/golden/harness.py``).
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "golden"))
import harness  # noqa: E402


class GoldenOutputsTestCase(unittest.TestCase):
    def test_outputs_match_golden(self):
        sets = harness.input_sets()
        self.assertTrue(sets)
        for name in sets:
            with self.subTest(input_set=name):
                totals, cohorts = harness.compute(name)
                exp_totals, exp_cohorts = harness.read_expected(name)
                self.assertEqual(len(totals), len(exp_totals))
                self.assertEqual(len(cohorts), len(exp_cohorts))
                for got, exp in zip(totals, exp_totals):
                    self.assertEqual(got, exp)
                for got, exp in zip(cohorts, exp_cohorts):
                    self.assertEqual(got, exp)


if __name__ == "__main__":
    unittest.main()
