"""Ammonia from spreading manure: the factor follows the method named in the input file (dossier A2, part 2).

- Splashplate factors by season and solid manure: Ireland's Informative Inventory Report 2026, section 5.2.1, p. 116,
  and its Annex E, Table E.7; season of spreading and share of each method, 2020: Annex E, Table E.5.
- cattle_nid_default: the inventory's 2020 mix of methods for slurry, and solid manure for the share in deep bedding.

The values are written out here from the sources, not read from the package.
"""
import os
import sqlite3
import unittest

import pandas as pd

from cattle_lca.database import DATABASE_FILE, get_local_dir
from cattle_lca.lca import AirQualityTotals, DailySpread
from cattle_lca.resource_manager.cattle_lca_data_manager import LCADataManager
from cattle_lca.resource_manager.models import load_livestock_data

INPUTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "golden", "inputs", "national_2020_animals.csv")
TAN = 0.6
# share of the year's slurry x splashplate factor: grass in summer, grass in other seasons, arable in summer, arable in others
SPLASHPLATE = (0.388 * 0.48438 + (1 - 0.388 - 0.012 - 0.018) * 0.26082 + 0.012 * 0.35802 + 0.018 * 0.19278)
SOLID = 0.683
METHODS = {"none": 0, "manure": SOLID, "broadcast": SPLASHPLATE, "trailing hose": SPLASHPLATE * 0.70,
           "trailing shoe": SPLASHPLATE * 0.55, "injection": SPLASHPLATE * 0.30}
MIX_2020 = {"broadcast": 0.618, "trailing hose": 0.108, "trailing shoe": 0.235, "injection": 0.039}
NID_DEFAULT = "cattle_nid_default"


def _solid_share(cohort):
    """Share of stored N in deep bedding, NID 2026 Annex 3.3, 2020: it is spread as solid manure."""
    if "calves" in cohort:
        return 0.45
    return {"dairy_cows": 0.046, "suckler_cows": 0.0836, "bulls": 0.22}.get(cohort, 0.1408)


def _expected(method, cohort):
    if method != NID_DEFAULT:
        return METHODS[method]
    s = _solid_share(cohort)
    return (1 - s) * sum(METHODS[m] * share for m, share in MIX_2020.items()) + s * SOLID


class ManureSpreadingNH3FactorsTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df = pd.read_csv(INPUTS, index_col=0, float_precision="round_trip")
        cls.dm, cls.spread = LCADataManager("ireland"), DailySpread("ireland")
        con = sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE))
        con.row_factory = sqlite3.Row
        try:
            cls.rows = [dict(r) for r in con.execute("SELECT * FROM manure_spreading_nh3_factors")]
            cls.country_columns = [r[1] for r in con.execute("PRAGMA table_info(emissions_factors_database)")]
        finally:
            con.close()

    def _collection(self, method, store="tank_liquid_covered"):
        df = self.df.copy()
        df["mm_storage"], df["daily_spreading"] = store, method
        return list(load_livestock_data(df).values())[0]["animals"]

    def _cattle(self, *args):
        keys = self.dm.get_cohort_keys()
        return {k: a for k, a in self._collection(*args).__dict__.items() if k in keys and a.pop != 0}

    def test_the_mix_of_methods_is_complete(self):
        self.assertAlmostEqual(sum(MIX_2020.values()), 1, places=12)

    def test_one_home_for_the_factors(self):
        pairs = [(r["ef_country"], r["daily_spreading"], r["cohort"]) for r in self.rows]
        self.assertEqual(len(pairs), len(set(pairs)))
        self.assertEqual({r["daily_spreading"] for r in self.rows}, set(METHODS) | {NID_DEFAULT})
        self.assertEqual([c for c in self.country_columns if "daily_spreading" in c], [], "the old columns are gone")

    def test_factors_reach_the_calculation(self):
        for method in list(METHODS) + [NID_DEFAULT]:
            for cohort, a in self._cattle(method).items():
                with self.subTest(method=method, cohort=cohort):
                    self.assertAlmostEqual(self.dm.get_daily_spreading(method, cohort), _expected(method, cohort), places=6)
                    self.assertAlmostEqual(self.spread.nh3_emissions_per_year_SPREAD(a),
                                           self.spread.net_excretion_SPREAD(a) * TAN * _expected(method, cohort), places=4)

    def test_nid_default_records_its_shares(self):
        rows = {r["cohort"]: r for r in self.rows if r["daily_spreading"] == NID_DEFAULT}
        self.assertEqual(set(rows), set(self.dm.get_cohort_keys()))
        for cohort, r in rows.items():
            self.assertAlmostEqual(r["solid_share"], _solid_share(cohort), places=12)
            self.assertAlmostEqual(r["slurry_share"] + r["solid_share"], 1, places=12)

    def test_dairy_cow(self):
        """36.97 kg N reach the field from a covered tank: 7.71 kg lost as ammonia by splashplate, 4.24 by trailing shoe."""
        for method, lost in (("broadcast", 7.71), ("trailing shoe", 4.24)):
            cow = self._cattle(method)["dairy_cows"]
            self.assertAlmostEqual(self.spread.net_excretion_SPREAD(cow), 36.97, places=2)
            self.assertAlmostEqual(self.spread.nh3_emissions_per_year_SPREAD(cow), lost, places=2)

    def test_no_spreading_loses_nothing(self):
        """'none' is the default when daily_spreading is missing; before 0.4.0 it stopped with a TypeError."""
        for a in self._cattle("none").values():
            self.assertEqual(self.spread.nh3_emissions_per_year_SPREAD(a), 0)
        self.assertGreater(AirQualityTotals("ireland").total_grazing_soils_NH3_AQ(self._collection("none")), 0)

    def test_unknown_method_stops_with_a_clear_error(self):
        with self.assertRaises(KeyError) as e:
            self.dm.get_daily_spreading("bucket", "dairy_cows")
        self.assertIn("bucket", str(e.exception))
        self.assertIn("trailing shoe", str(e.exception))


if __name__ == "__main__":
    unittest.main()
