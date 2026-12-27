"""Milk / meat allocation by the energy in what the farm sells (dossier C8).

milk share = milk energy / (milk energy + energy of the live weight sold); meat share = 1 - milk share.
Method and energy values: Farm LCA workbook, sheet Products (O4, O6-O14, O18, O19).
A cohort that is not on the farm counts as nothing. A farm that sells no milk and no animals has nothing to share its
emissions between: both shares are not a number (NaN), with a warning.
"""
import math
import os
import sqlite3
import unittest
import warnings
from unittest import mock

import pandas as pd

from cattle_lca.database import DATABASE_FILE, get_local_dir
from cattle_lca.lca import Allocation
from cattle_lca.resource_manager import units
from cattle_lca.resource_manager.cattle_lca_data_manager import LCADataManager
from cattle_lca.resource_manager.models import load_livestock_data

INPUTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "golden", "inputs", "national_2020_animals.csv")
MILK_MJ, LIVE_WEIGHT_MJ, MILK_KG_PER_LITRE = 2.5, 12.36, 1.0297


def _herd(rows, template=None):
    """A farm with the given cohorts: {cohort: {column: value}}, other columns from the national 2020 herd."""
    df = pd.read_csv(INPUTS, index_col=0) if template is None else template.copy()
    df = df[df.cohort.isin(rows)].astype({"pop": float, "weight": float, "n_sold": float, "n_bought": float})
    for cohort, values in rows.items():
        for column, value in values.items():
            df.loc[df.cohort == cohort, column] = value
    return list(load_livestock_data(df).values())[0]["animals"]


# the workbook's example farm: 110 cows, 643,500 litres; 22 cows of 650 kg and 16 heifers of 300 kg sold
COWS = {"pop": 110.0, "daily_milk": 643500 / 110 / 365, "weight": 650.0, "n_sold": 22.0}
HEIFERS = {"pop": 38.0, "weight": 300.0, "n_sold": 16.0}
STEERS = {"pop": 20.0, "weight": 500.0, "n_sold": 10.0}


class AllocationTestCase(unittest.TestCase):
    def setUp(self):
        self.allocation = Allocation("ireland")

    def test_workbook_example_with_only_its_two_cohorts(self):
        farm = _herd({"dairy_cows": COWS, "DxD_heifers_less_2_yr": HEIFERS})
        milk = 643500 * MILK_KG_PER_LITRE * MILK_MJ
        meat = (22 * 650 + 16 * 300) * LIVE_WEIGHT_MJ
        self.assertAlmostEqual(self.allocation.milk_to_mje(farm) / milk, 1, places=12)
        self.assertAlmostEqual(self.allocation.live_weight_to_mje(farm) / meat, 1, places=12)
        self.assertAlmostEqual(self.allocation.milk_allocation_factor(farm), 0.875264045664, places=12)
        self.assertAlmostEqual(self.allocation.meat_allocation_factor(farm), 0.124735954336, places=12)
        # the workbook's own shares, with its milk density (1.033 kg per litre; 1.0297 here since dossier F36)
        with mock.patch.object(units, "MILK_KG_PER_LITRE", 1.033):
            self.assertAlmostEqual(self.allocation.milk_allocation_factor(farm), 0.875612958906611, places=12)
            self.assertAlmostEqual(self.allocation.meat_allocation_factor(farm), 0.124387041093390, places=12)

    def test_beef_farm_with_no_dairy_cows_gives_all_to_meat(self):
        farm = _herd({"suckler_cows": {"n_sold": 0.0}, "BxB_steers_less_2_yr": STEERS})
        self.assertEqual(self.allocation.milk_to_kg_output(farm), 0)
        self.assertEqual(self.allocation.milk_allocation_factor(farm), 0)
        self.assertEqual(self.allocation.meat_allocation_factor(farm), 1)

    def test_nothing_sold_and_no_milk_is_not_a_number_with_a_warning(self):
        farm = _herd({"suckler_cows": {"n_sold": 0.0}})
        for method in ("milk_allocation_factor", "meat_allocation_factor"):
            with self.subTest(method=method), self.assertWarnsRegex(RuntimeWarning, "no milk and no animals sold"):
                self.assertTrue(math.isnan(getattr(self.allocation, method)(farm)))

    def test_no_sales_given_puts_all_on_milk_without_a_warning(self):
        farm = _herd({"dairy_cows": {**COWS, "n_sold": 0.0}})
        with warnings.catch_warnings():
            warnings.simplefilter("error")
            self.assertEqual(self.allocation.milk_allocation_factor(farm), 1)

    def test_every_cohort_counts_and_no_other_animal(self):
        cohorts = LCADataManager("ireland").get_cohort_keys()
        rows = {c: {"weight": 100.0 + i, "n_sold": 1.0 + i, "n_bought": 2.0 + i} for i, c in enumerate(cohorts)}
        farm = _herd(rows)
        farm.ewes = farm.dairy_cows  # sheep arrive in the same collection
        self.assertEqual(len(rows), 21)
        for method, column in (("live_weight_output", "n_sold"), ("live_weight_bought", "n_bought")):
            expected = sum(r["weight"] * r[column] for r in rows.values())
            self.assertAlmostEqual(getattr(self.allocation, method)(farm), expected, places=6)

    def test_energy_values_record_where_they_come_from(self):
        with sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE)) as con:
            for column, cell in (("ef_allocation_milk_energy", "Products!O4"),
                                 ("ef_allocation_live_weight_energy", "Products!O6")):
                status, workbook_cell = con.execute(
                    "SELECT status, workbook_cell FROM column_metadata WHERE column_name=?", (column,)).fetchone()
                self.assertNotEqual(status, "not_traced", column)
                self.assertIn(cell, workbook_cell, column)


if __name__ == "__main__":
    unittest.main()
