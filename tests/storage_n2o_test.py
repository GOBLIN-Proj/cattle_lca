"""Manure management N2O is reported as direct and indirect apart (Dave, 2026-12-14; plan step 1).

Per head (kg N2O-N/yr):
    direct   = StorageStage.STORAGE_N2O_direct    (N2O from the stored manure; inventory 3.B.1)
    indirect = StorageStage.STORAGE_N2O_indirect + HousingStage.HOUSING_N2O_indirect
               (NH3-N lost from the store and the house x EF4; inventory 3.B.5)
Herd, kg N2O/yr: sum over cattle cohorts x population x 44/28.
Total_storage_N2O keeps its value: it equals direct + indirect.
"""
import math
import os
import unittest

import pandas as pd

from cattle_lca.lca import ClimateChangeTotals, HousingStage, StorageStage
from cattle_lca.resource_manager.models import load_livestock_data

INPUTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "golden", "inputs", "national_2020_animals.csv")


class StorageN2OSplitTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        df = pd.read_csv(INPUTS, index_col=0, float_precision="round_trip")
        cls.herd = list(load_livestock_data(df).values())[0]["animals"]
        cls.cct = ClimateChangeTotals("ireland")
        cls.storage, cls.housing = StorageStage("ireland"), HousingStage("ireland")
        keys = cls.cct.data_manager_class.get_cohort_keys()
        cls.cattle = [a for k, a in cls.herd.__dict__.items() if k in keys and a.pop != 0]

    def assertClose(self, a, b):
        self.assertTrue(math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-9), f"{a} != {b}")

    def test_direct(self):
        expected = sum(self.storage.STORAGE_N2O_direct(a) * a.pop for a in self.cattle) * 44 / 28
        self.assertClose(self.cct.Total_storage_N2O_direct(self.herd), expected)

    def test_indirect(self):
        expected = sum((self.storage.STORAGE_N2O_indirect(a) + self.housing.HOUSING_N2O_indirect(a)) * a.pop
                       for a in self.cattle) * 44 / 28
        self.assertClose(self.cct.Total_storage_N2O_indirect(self.herd), expected)

    def test_total_is_direct_plus_indirect(self):
        self.assertClose(self.cct.Total_storage_N2O(self.herd),
                         self.cct.Total_storage_N2O_direct(self.herd) + self.cct.Total_storage_N2O_indirect(self.herd))


if __name__ == "__main__":
    unittest.main()
