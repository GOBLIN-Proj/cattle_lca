"""Ammonia from the house and the store: a factor each, by the store named in the input file (dossier A2, part 1).

- Factors, as a share of the ammoniacal N (TAN): Ireland's Informative Inventory Report 2026, section 5.2.1,
  pp. 115-116, and its Annex E, Table E.7.
- cattle_nid_default: the inventory's mix of pit and deep bedding, by cohort (NID 2026 Annex 3.3, 2020), with 93% of
  the slurry covered and 7% uncovered (IIR 2026 Annex E, Table E.2.1, 2020).
- The old store names 'tank liquid' and 'tank solid' still work in 0.4.0, with a DeprecationWarning.

The values are written out here from the sources, not read from the package.
"""
import os
import sqlite3
import unittest
import warnings

import pandas as pd

from cattle_lca.database import DATABASE_FILE, get_local_dir
from cattle_lca.lca import AirQualityTotals, HousingStage, StorageStage
from cattle_lca.resource_manager.cattle_lca_data_manager import LCADataManager
from cattle_lca.resource_manager.models import load_livestock_data

INPUTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "golden", "inputs", "national_2020_animals.csv")
TAN = 0.6
SLURRY_HOUSE, STRAW_HOUSE, STRAW_HOUSE_CALVES = 0.277, 0.168, 0.042
COVERED, UNCOVERED, SOLID_STORE = 0.05, 0.10, 0.263
SLURRY_STORES = {"tank_liquid_covered": COVERED, "tank_liquid_uncovered": UNCOVERED, "pit storage": COVERED}
STRAW_STORES = ("deep bedding", "solid")
NID_DEFAULT = "cattle_nid_default"
OLD_NAMES = {"tank liquid": "tank_liquid_covered", "tank solid": "tank_liquid_uncovered"}


def _bedding_share(cohort):
    """Share of stored N in deep bedding, NID 2026 Annex 3.3, 2020; the rest is slurry."""
    if "calves" in cohort:
        return 0.45
    return {"dairy_cows": 0.046, "suckler_cows": 0.0836, "bulls": 0.22}.get(cohort, 0.1408)


def _expected(store, cohort):
    """(house, store) factor."""
    straw_house = STRAW_HOUSE_CALVES if "calves" in cohort else STRAW_HOUSE
    if store in SLURRY_STORES:
        return SLURRY_HOUSE, SLURRY_STORES[store]
    if store in STRAW_STORES:
        return straw_house, SOLID_STORE
    if store == "biodigester":  # unchanged until digestion is reviewed
        return 0.1, 0.1
    b = _bedding_share(cohort)
    return ((1 - b) * SLURRY_HOUSE + b * straw_house,
            (1 - b) * (0.93 * COVERED + 0.07 * UNCOVERED) + b * SOLID_STORE)


STORES = list(SLURRY_STORES) + list(STRAW_STORES) + ["biodigester", NID_DEFAULT]


class ManureStorageNH3FactorsTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df = pd.read_csv(INPUTS, index_col=0, float_precision="round_trip")
        cls.dm = LCADataManager("ireland")
        cls.housing, cls.storage = HousingStage("ireland"), StorageStage("ireland")
        con = sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE))
        con.row_factory = sqlite3.Row
        try:
            cls.rows = [dict(r) for r in con.execute("SELECT * FROM manure_storage_nh3_factors")]
            cls.names = {r["old_name"]: r["new_name"] for r in con.execute("SELECT * FROM manure_store_names")}
            cls.country_columns = [r[1] for r in con.execute("PRAGMA table_info(emissions_factors_database)")]
        finally:
            con.close()

    def _collection(self, store):
        df = self.df.copy()
        df["mm_storage"] = store
        return list(load_livestock_data(df).values())[0]["animals"]

    def _cattle(self, store):
        keys = self.dm.get_cohort_keys()
        return {k: a for k, a in self._collection(store).__dict__.items() if k in keys and a.pop != 0}

    def test_one_home_for_the_factors(self):
        pairs = [(r["ef_country"], r["mm_storage"], r["cohort"]) for r in self.rows]
        self.assertEqual(len(pairs), len(set(pairs)))
        self.assertEqual({r["mm_storage"] for r in self.rows}, set(STORES))
        self.assertEqual([c for c in self.country_columns if "_TAN_" in c], [], "the old columns are gone")

    def test_same_stores_as_the_n2o_and_methane_factors(self):
        self.assertEqual(set(self.dm.loader_class.manure_storage_n2o_factors.get_stores()), set(STORES))
        self.assertEqual(set(self.dm.storage_MCF), set(STORES))

    def test_factors_reach_the_calculation(self):
        for store in STORES:
            for cohort, a in self._cattle(store).items():
                with self.subTest(store=store, cohort=cohort):
                    house, kept = _expected(store, cohort)
                    n = self.housing.net_excretion_HOUSED(a)
                    lost = self.housing.nh3_emissions_per_year_HOUSED(a)
                    self.assertAlmostEqual(lost, n * TAN * house, places=9)
                    self.assertAlmostEqual(self.storage.nh3_emissions_per_year_STORAGE(a), (n - lost) * TAN * kept, places=9)

    def test_nid_default_records_its_shares(self):
        rows = {r["cohort"]: r for r in self.rows if r["mm_storage"] == NID_DEFAULT}
        self.assertEqual(set(rows), set(self.dm.get_cohort_keys()))
        for cohort, r in rows.items():
            self.assertAlmostEqual(r["deep_bedding_share"], _bedding_share(cohort), places=12)
            self.assertAlmostEqual(r["slurry_share"] + r["deep_bedding_share"], 1, places=12)

    def test_dairy_cow(self):
        """49.96 kg N indoors: the house loses 8.30 kg as ammonia; the store 1.25 covered, 2.50 uncovered (was 6.92)."""
        for store, house, kept in (("tank_liquid_covered", 8.30, 1.25), ("tank_liquid_uncovered", 8.30, 2.50),
                                   (NID_DEFAULT, 8.15, 1.58)):
            cow = self._cattle(store)["dairy_cows"]
            self.assertAlmostEqual(self.housing.nh3_emissions_per_year_HOUSED(cow), house, places=2)
            self.assertAlmostEqual(self.storage.nh3_emissions_per_year_STORAGE(cow), kept, places=2)

    def test_old_names_still_work_with_a_warning(self):
        self.assertEqual(self.names, OLD_NAMES)
        aq = AirQualityTotals("ireland")
        for old, new in OLD_NAMES.items():
            for get in (lambda s: self.dm.get_housing_NH3(s, "dairy_cows"), lambda s: self.dm.get_storage_NH3(s, "dairy_cows"),
                        lambda s: self.dm.get_storage_N2O(s, "dairy_cows"), lambda s: self.dm.get_storage_MCF(s)()):
                with self.subTest(old=old):
                    with self.assertWarns(DeprecationWarning) as w:
                        value = get(old)
                    self.assertIn(new, str(w.warning), "the warning gives the new name")
                    with warnings.catch_warnings():
                        warnings.simplefilter("error")
                        self.assertEqual(value, get(new))
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                self.assertEqual(aq.total_manure_NH3_AQ(self._collection(old)), aq.total_manure_NH3_AQ(self._collection(new)))

    def test_old_names_hold_no_factor_of_their_own(self):
        for table in (self.rows, self.dm.loader_class.manure_storage_n2o_factors.get_data().to_dict("records")):
            self.assertFalse({r["mm_storage"] for r in table} & set(OLD_NAMES))

    def test_unknown_store_stops_with_a_clear_error(self):
        for get in (self.dm.get_housing_NH3, self.dm.get_storage_NH3):
            with self.assertRaises(KeyError) as e:
                get("slurry lagoon", "dairy_cows")
            self.assertIn("tank_liquid_covered", str(e.exception))


if __name__ == "__main__":
    unittest.main()
