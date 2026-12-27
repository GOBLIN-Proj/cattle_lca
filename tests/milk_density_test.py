"""Litres of milk to kg: 1.0297 (dossier F36, owner 2026-12-27).

NID 2026 Annex 3.3 Table 3.3.J (ii) gives the milk of a dairy cow in litres and in kg, 1990-2024; their ratio is the same
every year. It was 1.033 (Farm LCA workbook, no source). The numbers are written out here on purpose.
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from forage_protein_test import _herd  # noqa: E402

from cattle_lca.lca import Allocation  # noqa: E402
from cattle_lca.resource_manager import units  # noqa: E402
from cattle_lca.resource_manager.cattle_lca_data_manager import LCADataManager  # noqa: E402

NID_YIELDS = {1990: (4071.1005, 4191.9805), 2000: (4586.9913, 4723.1892), 2020: (5674.3169, 5842.7998)}  # L, kg


class MilkDensityTestCase(unittest.TestCase):
    def test_value_is_the_ratio_of_the_inventory(self):
        self.assertEqual(units.MILK_KG_PER_LITRE, 1.0297)
        self.assertEqual(LCADataManager("ireland").get_milk_density(), 1.0297)
        for year, (litres, kg) in NID_YIELDS.items():
            self.assertAlmostEqual(kg / litres, units.MILK_KG_PER_LITRE, 4, year)

    def test_worked_dairy_cow_2020(self):
        """5,458 litres a year = 5,620 kg (5,638 at 1.033)."""
        cow = _herd().dairy_cows
        self.assertAlmostEqual(cow.daily_milk * 365 * LCADataManager("ireland").get_milk_density(), 5620, 0)

    def test_milk_output_uses_the_same_value(self):
        """National 2020 dairy herd, 8,497 million kg (8,524 at 1.033)."""
        self.assertAlmostEqual(Allocation("ireland").milk_to_kg_output(_herd()) / 1e6, 8496.51, 1)

    def test_source_is_recorded(self):
        self.assertIn("NID 2026", str(units.SOURCES["MILK_KG_PER_LITRE"]))


if __name__ == "__main__":
    unittest.main()
