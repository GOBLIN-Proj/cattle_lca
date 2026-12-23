"""Nitrogen reaching the field with spread manure (dossier C7): each loss before spreading is taken off once.

IPCC 2019, Vol 4 Ch 10, Eq 10.34a (p. 10.95): the N lost before spreading is NH3 and NOx, leaching, N2 and direct N2O.
There is no term for indirect N2O: it forms from the NH3, after that NH3 has left the store.
The package counts the NH3 and the direct N2O.
"""
import os
import unittest

import pandas as pd

from cattle_lca.lca import ClimateChangeTotals, DailySpread, HousingStage, StorageStage
from cattle_lca.resource_manager.cattle_lca_data_manager import LCADataManager
from cattle_lca.resource_manager.models import load_livestock_data

INPUTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "golden", "inputs", "national_2020_animals.csv")
STORES = ("tank_liquid_covered", "tank_liquid_uncovered", "pit storage", "deep bedding", "solid", "biodigester",
          "cattle_nid_default")
EF4 = 0.014  # NID 2026 Eq 11.9, p. 184
N2O_N_TO_N2O = 44 / 28


class SpreadingNBalanceTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df = pd.read_csv(INPUTS, index_col=0, float_precision="round_trip")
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
                                 + self.store.STORAGE_N2O_direct(a))
                    self.assertAlmostEqual(accounted, self.house.net_excretion_HOUSED(a), places=9)

    def test_dairy_cow(self):
        """45.167 kg N indoors - 7.507 NH3 house - 1.130 NH3 store - 0.226 direct N2O = 36.305 (36.289 before C7)."""
        cow = self._cattle(self._collection("tank_liquid_covered"))["dairy_cows"]
        self.assertAlmostEqual(self.spread.net_excretion_SPREAD(cow), 36.305, places=3)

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
