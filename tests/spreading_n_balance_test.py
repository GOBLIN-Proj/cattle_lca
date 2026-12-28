"""Nitrogen reaching the field with spread manure: each loss before spreading is taken off once.

IPCC 2019 Refinement, Vol 4 Ch 10, Eq 10.34a (p. 10.95): the N lost before spreading is NH3 and NOx, leaching, N2 and
direct N2O. There is no term for indirect N2O: it forms from the NH3, after that NH3 has left the store.
The package counts the NH3, the direct N2O and, by Eq 10.34b, N2 = 3 x the direct N2O (Table 10.23). The N2 step is new in
the 2019 Refinement: the 2006 Guidelines have no factor for it.
"""
import os
import sqlite3
import unittest
from unittest import mock


from cattle_lca.database import DATABASE_FILE, get_local_dir
from cattle_lca.lca import ClimateChangeTotals, DailySpread, HousingStage, StorageStage
from cattle_lca.resource_manager.cattle_lca_data_manager import LCADataManager
from cattle_lca.resource_manager.models import load_livestock_data
from golden.harness import read_inputs

INPUTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "golden", "inputs", "national_2020_animals.csv")
STORES = ("tank_liquid_covered", "tank_liquid_uncovered", "pit storage", "deep bedding", "solid", "biodigester",
          "cattle_nid_default")
EF4 = 0.014  # NID 2026 Eq 11.9, p. 184
N2O_N_TO_N2O = 44 / 28
N2_PER_N2O = 3  # IPCC 2019 Table 10.23, kg N2-N per kg N2O-N
RATIO_COLUMN = "ratio_n2_to_n2o_manure_storage"


class SpreadingNBalanceTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df = read_inputs(INPUTS)
        cls.cohorts = LCADataManager("ireland").get_cohort_keys()
        cls.house, cls.store, cls.spread = HousingStage("ireland"), StorageStage("ireland"), DailySpread("ireland")

    def _collection(self, store):
        df = self.df.copy()
        df["mm_storage"] = store
        return list(load_livestock_data(df).values())[0]["animals"]

    def _cattle(self, collection):
        return {k: a for k, a in collection.__dict__.items() if k in self.cohorts and a.pop != 0}

    def test_n_to_the_field_and_the_losses_add_up_to_the_n_excreted_indoors(self):
        for store in STORES:
            for cohort, a in self._cattle(self._collection(store)).items():
                with self.subTest(store=store, cohort=cohort):
                    accounted = (self.spread.net_excretion_SPREAD(a)
                                 + self.house.nh3_emissions_per_year_HOUSED(a)
                                 + self.store.nh3_emissions_per_year_STORAGE(a)
                                 + self.store.STORAGE_N2O_direct(a) * (1 + N2_PER_N2O))
                    self.assertAlmostEqual(accounted, self.house.net_excretion_HOUSED(a), places=9)

    def test_dairy_cow(self):
        """43.357 kg N indoors - 7.206 NH3 house - 1.085 NH3 store - 0.217 direct N2O - 0.650 N2 = 34.200 (34.234 before
        825367a, 34.222 before d3be531, 35.627 before 7e6b1ad, 36.305 before 68b7bdc, 36.289 before d27e113)."""
        cow = self._cattle(self._collection("tank_liquid_covered"))["dairy_cows"]
        self.assertAlmostEqual(self.store.STORAGE_N2(cow), 0.650, places=3)
        self.assertAlmostEqual(self.spread.net_excretion_SPREAD(cow), 34.200, places=3)

    def test_n2_is_three_times_the_direct_n2o_in_every_store(self):
        for store in STORES:
            for cohort, a in self._cattle(self._collection(store)).items():
                with self.subTest(store=store, cohort=cohort):
                    self.assertAlmostEqual(self.store.STORAGE_N2(a), N2_PER_N2O * self.store.STORAGE_N2O_direct(a), places=12)

    def test_no_n2_where_the_store_gives_no_direct_n2o(self):
        """A slurry tank with no crust or cover has a direct N2O factor of 0 (IPCC 2019 Table 10.21)."""
        for cohort, a in self._cattle(self._collection("tank_liquid_uncovered")).items():
            self.assertEqual(self.store.STORAGE_N2(a), 0, cohort)

    def test_the_ratio_is_read_from_the_database(self):
        cow = self._cattle(self._collection("tank_liquid_covered"))["dairy_cows"]
        with mock.patch.object(LCADataManager, "get_ratio_n2_to_n2o_manure_storage", lambda self: 0):
            self.assertAlmostEqual(self.spread.net_excretion_SPREAD(cow), 34.850, places=3)

    def test_the_ratio_is_marked_as_the_ipcc_2019_method(self):
        with sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE)) as con:
            value = con.execute(f"SELECT {RATIO_COLUMN} FROM emissions_factors_database WHERE ef_country='ireland'").fetchone()[0]
            source, reference, note = con.execute("SELECT source_id, reference, note FROM column_metadata "
                                                  "WHERE column_name=?", (RATIO_COLUMN,)).fetchone()
        self.assertEqual(value, N2_PER_N2O)
        self.assertEqual(source, "ipcc2019_v4_ch10")
        self.assertIn("Table 10.23", reference)
        self.assertIn("Eq 10.34b", reference)
        self.assertIn("2006", note)

    def test_the_indirect_n2o_of_the_store_is_still_reported(self):
        collection = self._collection("tank_liquid_covered")
        total = 0
        for cohort, a in self._cattle(collection).items():
            nh3 = self.store.nh3_emissions_per_year_STORAGE(a)
            with self.subTest(cohort=cohort):
                self.assertGreater(nh3, 0)
                self.assertAlmostEqual(self.store.STORAGE_N2O_indirect(a), nh3 * EF4, places=12)
            total += (nh3 + self.house.nh3_emissions_per_year_HOUSED(a)) * EF4 * N2O_N_TO_N2O * a.pop
        reported = ClimateChangeTotals("ireland").Total_storage_N2O_indirect(collection)
        self.assertAlmostEqual(reported / total, 1, places=9)


if __name__ == "__main__":
    unittest.main()
