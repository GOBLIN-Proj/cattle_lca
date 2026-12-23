"""The share of feed energy lost as enteric CH4 (Ym) follows IPCC 2019 Table 10.12 (dossier D2).

- Dairy cows: by the cow's own milk yield, 6.5% under 5,000 kg a year, 6.3% from 5,000 to 8,500, 6.0% over 8,500.
- All other cattle: 6.3%, good quality forage, whatever their milk. The low quality forage value (7.0%) and the feedlot
  values are in the table but are read only when asked for.

The values are written out here from the IPCC 2019 Refinement, Vol 4 Ch 10, Table 10.12, p. 10.46.
"""
import os
import sqlite3
import unittest

import pandas as pd

from cattle_lca.database import DATABASE_FILE, get_local_dir
from cattle_lca.lca import ClimateChangeTotals, Energy
from cattle_lca.resource_manager.cattle_lca_data_manager import LCADataManager
from cattle_lca.resource_manager.models import load_livestock_data

INPUTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "golden", "inputs", "national_2020_animals.csv")
KG_PER_LITRE = 1.033
# (animal group, milk level, diet) -> (Ym, default)
TABLE_10_12 = {
    ("dairy_cows", "low", "any"): (0.065, 1),
    ("dairy_cows", "medium", "any"): (0.063, 1),
    ("dairy_cows", "high", "high_fibre"): (0.060, 1),
    ("dairy_cows", "high", "low_fibre"): (0.057, 0),
    ("other_cattle", "any", "good_quality_forage"): (0.063, 1),
    ("other_cattle", "any", "low_quality_forage"): (0.070, 0),
    ("other_cattle", "any", "feedlot"): (0.040, 0),
    ("other_cattle", "any", "feedlot_steam_flaked_corn"): (0.030, 0),
}


class EntericRateTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df = pd.read_csv(INPUTS, index_col=0, float_precision="round_trip")
        cls.dm = LCADataManager("ireland")
        cls.energy, cls.totals = Energy("ireland"), ClimateChangeTotals("ireland")

    def _herd(self, milk_kg_per_year=None):
        df = self.df.copy()
        if milk_kg_per_year is not None:
            df["daily_milk"] = milk_kg_per_year / 365 / KG_PER_LITRE
        herd = list(load_livestock_data(df).values())[0]["animals"]
        return {k: a for k, a in herd.__dict__.items() if k in self.dm.get_cohort_keys() and a.pop != 0}

    def _rate(self, animal):
        return self.totals.Enteric_CH4(animal) * 55.65 / (self.energy.total_gross_energy(animal) * 365)

    def test_rate_at_the_milk_limits(self):
        for milk, rate in ((0, 0.065), (4999.9, 0.065), (5000, 0.063), (8500, 0.063), (8500.1, 0.060), (12000, 0.060)):
            with self.subTest(milk=milk):
                self.assertEqual(self.dm.get_methane_conversion_factor("dairy_cows", milk), rate)

    def test_dairy_cow_emissions_follow_her_milk(self):
        for milk, rate in ((4500, 0.065), (4990, 0.065), (5010, 0.063), (7500, 0.063), (8490, 0.063), (8510, 0.060)):
            with self.subTest(milk=milk):
                self.assertAlmostEqual(self._rate(self._herd(milk)["dairy_cows"]), rate, places=12)

    def test_every_other_cohort_is_on_good_quality_forage_whatever_its_milk(self):
        for milk in (None, 4000, 9000):
            herd = self._herd(milk)
            self.assertEqual(len(herd), 21)
            for cohort, animal in herd.items():
                if cohort != "dairy_cows":
                    with self.subTest(cohort=cohort, milk=milk):
                        self.assertAlmostEqual(self._rate(animal), 0.063, places=12)

    def test_dairy_cow_2020(self):
        """14.953 litres a day = 5,638 kg a year: 264.1 MJ a day x 365 x 0.063 / 55.65 = 109.1 kg CH4
        (112.7 before dossier C9, 115.4 before G2)."""
        self.assertAlmostEqual(self.totals.Enteric_CH4(self._herd()["dairy_cows"]), 109.11, delta=0.05)

    def test_other_diets_are_read_only_when_asked_for(self):
        get = self.dm.get_methane_conversion_factor
        self.assertEqual(get("suckler_cows"), 0.063)
        self.assertEqual(get("suckler_cows", diet="low_quality_forage"), 0.070)
        self.assertEqual(get("BxB_steers_more_2_yr", diet="feedlot"), 0.040)
        self.assertEqual(get("dairy_cows", 9000, diet="low_fibre"), 0.057)
        with self.assertRaises(KeyError):
            get("suckler_cows", diet="no such diet")

    def test_table_holds_every_value_with_its_source(self):
        con = sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE))
        try:
            rows = con.execute("SELECT animal_group, milk_level, diet, methane_conversion_factor, is_default, status, "
                               "source_id, reference FROM methane_conversion_factors").fetchall()
            old = [r[1] for r in con.execute("PRAGMA table_info(emissions_factors_database)")
                   if "methane_conversion" in r[1]]
        finally:
            con.close()
        self.assertEqual({r[:3]: r[3:5] for r in rows}, TABLE_10_12)
        self.assertEqual(len(rows), len(TABLE_10_12))
        for r in rows:
            self.assertEqual(r[5:7], ("ipcc", "ipcc2019_v4_ch10"))
            self.assertIn("Table 10.12", r[7])
        self.assertEqual(old, [], "one home for the rate: the old columns are gone")


if __name__ == "__main__":
    unittest.main()
