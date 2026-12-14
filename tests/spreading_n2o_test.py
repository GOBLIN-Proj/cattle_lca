"""Spreading N2O is summed over the whole herd: (direct + indirect) x population, per cohort (dossier C1).

Per head (DailySpread):
    direct   = N to spreading x EF1
    indirect = NH3-N x EF4 + leached N x EF5, with leached N = N to spreading x FracLEACH

Herd (ClimateChangeTotals), kg N2O/yr:
    Total_N2O_Spreading_direct   = sum over cohorts of direct   x pop x 44/28
    Total_N2O_Spreading_indirect = sum over cohorts of indirect x pop x 44/28
    Total_N2O_Spreading          = direct + indirect

The expected values are built here from the per-head methods, not from the herd methods under test. The factors are
written out on purpose, so a change to them in the database fails this test and has to be made knowingly:
EF1 0.006 is IPCC 2019 Refinement Table 11.1, other N inputs, wet climate (dossier D9a; workbook REFS!B32 had 0.01).
EF4 0.014 is NID 2026 Eq 11.9 (dossier D8). FracLEACH 0.1 and EF5 0.011 equal NID 2026 Eq 11.10.
"""
import math
import os
import unittest

import pandas as pd

from cattle_lca.lca import ClimateChangeTotals, DailySpread
from cattle_lca.resource_manager.models import load_livestock_data

INPUTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "golden", "inputs", "national_2020_animals.csv")
N2O_N_TO_N2O = 44 / 28
EF1 = 0.006        # IPCC 2019 Table 11.1 (D9a; workbook REFS!B32 had 0.01; CRT IEF 0.00592)
EF4 = 0.014        # NID 2026 Eq 11.9, p. 184 (D8; workbook REFS!B37 had 0.01)
EF5 = 0.011        # NID 2026 Eq 11.10; CRT 2026 3.D.2.b
FRAC_LEACH = 0.1   # NID 2026 Table 5.7


def _frame():
    return pd.read_csv(INPUTS, index_col=0, float_precision="round_trip")


def _collection(df):
    return list(load_livestock_data(df).values())[0]["animals"]


def _cattle(collection, cct):
    keys = cct.data_manager_class.get_cohort_keys()
    return [a for k, a in collection.__dict__.items() if k in keys and a.pop != 0]


class SpreadingN2OTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cct = ClimateChangeTotals("ireland")
        cls.spread = DailySpread("ireland")
        cls.herd = _collection(_frame())

    def assertClose(self, a, b, msg=None):
        self.assertTrue(math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-9), f"{a} != {b} {msg or ''}")

    def _expected(self, collection):
        direct = sum(self.spread.SPREAD_N2O_direct(a) * a.pop for a in _cattle(collection, self.cct)) * N2O_N_TO_N2O
        indirect = sum(self.spread.SPREAD_N2O_indirect(a) * a.pop for a in _cattle(collection, self.cct)) * N2O_N_TO_N2O
        return direct, indirect

    def test_direct_and_indirect_totals_are_summed_over_the_herd(self):
        direct, indirect = self._expected(self.herd)
        self.assertClose(self.cct.Total_N2O_Spreading_direct(self.herd), direct)
        self.assertClose(self.cct.Total_N2O_Spreading_indirect(self.herd), indirect)

    def test_total_is_direct_plus_indirect(self):
        direct, indirect = self._expected(self.herd)
        self.assertClose(self.cct.Total_N2O_Spreading(self.herd), direct + indirect)
        self.assertClose(
            self.cct.Total_N2O_Spreading(self.herd),
            self.cct.Total_N2O_Spreading_direct(self.herd) + self.cct.Total_N2O_Spreading_indirect(self.herd),
        )

    def test_dairy_cow_worked_case(self):
        """Dairy cows alone, factors written out: per head, then x 1,511,850 head x 44/28."""
        df = _frame()
        cows = _collection(df[df.cohort == "dairy_cows"].copy())
        a = cows.dairy_cows
        self.assertEqual(a.pop, 1511850)
        n_spread = self.spread.net_excretion_SPREAD(a)
        nh3 = self.spread.nh3_emissions_per_year_SPREAD(a)
        leached = self.spread.leach_nitrogen_SPREAD(a)
        self.assertClose(leached, n_spread * FRAC_LEACH)
        direct_head = n_spread * EF1
        indirect_head = nh3 * EF4 + leached * EF5
        self.assertClose(self.spread.SPREAD_N2O_direct(a), direct_head)
        self.assertClose(self.spread.SPREAD_N2O_indirect(a), indirect_head)
        self.assertClose(self.cct.Total_N2O_Spreading_direct(cows), direct_head * 1511850 * N2O_N_TO_N2O)
        self.assertClose(self.cct.Total_N2O_Spreading_indirect(cows), indirect_head * 1511850 * N2O_N_TO_N2O)
        self.assertClose(self.cct.Total_N2O_Spreading(cows), (direct_head + indirect_head) * 1511850 * N2O_N_TO_N2O)

    def test_doubling_the_population_doubles_every_total(self):
        df = _frame()
        df2 = df.copy()
        df2["pop"] = df2["pop"] * 2
        one, two = _collection(df), _collection(df2)
        for method in ("Total_N2O_Spreading", "Total_N2O_Spreading_direct", "Total_N2O_Spreading_indirect"):
            with self.subTest(method=method):
                self.assertClose(getattr(self.cct, method)(two), 2 * getattr(self.cct, method)(one))

    def test_sheep_cohorts_in_the_collection_are_skipped(self):
        """Consumers pass cattle and sheep in one collection; only cattle cohorts count."""
        df = _frame()
        sheep = df[df.cohort == "dairy_cows"].copy()
        sheep["cohort"] = "ewes"
        mixed = _collection(pd.concat([df, sheep], ignore_index=True))
        for method in ("Total_N2O_Spreading", "Total_N2O_Spreading_direct", "Total_N2O_Spreading_indirect"):
            with self.subTest(method=method):
                self.assertClose(getattr(self.cct, method)(mixed), getattr(self.cct, method)(self.herd))


if __name__ == "__main__":
    unittest.main()
