"""Direct N2O from stored manure: the factor follows the store named in the input file (dossier F04).

- Factors by store: IPCC 2019 Refinement Vol 4 Ch 10 Table 10.21, pp. 10.91-10.93.
- cattle_nid_default: the inventory's mix of slatted pit (0.002) and deep bedding (0.01), by cohort, derived from
  NID 2026 Annex 3.3 (2020).
- The factor is applied to all N excreted indoors, before any NH3 is lost (IPCC Eq 10.25).

The values are written out here from the sources, not read from the package.
"""
import os
import sqlite3
import unittest

import pandas as pd

from cattle_lca.database import DATABASE_FILE, get_local_dir
from cattle_lca.lca import ClimateChangeTotals, DailySpread, HousingStage, StorageStage
from cattle_lca.resource_manager.cattle_lca_data_manager import LCADataManager
from cattle_lca.resource_manager.models import load_livestock_data

INPUTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "golden", "inputs", "national_2020_animals.csv")
TABLE_10_21 = {  # stores that can be named in the input file
    "tank_liquid_covered": 0.005, "tank_liquid_uncovered": 0, "pit storage": 0.002, "deep bedding": 0.01, "solid": 0.010,
    "biodigester": 0.0006,
}
LISTED_ONLY = {  # in the table for reference: no methane and ammonia factors yet
    "solid covered or compacted": 0.01, "solid with bulking agent": 0.005,
    "solid with additives": 0.005, "dry lot": 0.02, "anaerobic lagoon": 0, "deep bedding mixed": 0.07,
    "composting in vessel": 0.006, "composting static pile": 0.010, "composting intensive windrow": 0.005,
    "composting passive windrow": 0.005, "aerobic treatment natural": 0.01, "aerobic treatment forced": 0.005,
    "daily spread": 0,
}
NID_DEFAULT = "cattle_nid_default"


def _bedding_share(cohort):
    """Share of stored N in deep bedding, NID 2026 Annex 3.3, 2020; the rest is in the pit."""
    if "calves" in cohort:
        return 0.45
    return {"dairy_cows": 0.0460, "suckler_cows": 0.0836, "bulls": 0.22}.get(cohort, 0.1408)


class ManureStorageN2OFactorsTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df = pd.read_csv(INPUTS, index_col=0, float_precision="round_trip")
        cls.dm = LCADataManager("ireland")
        cls.housing, cls.storage, cls.spread = (c("ireland") for c in (HousingStage, StorageStage, DailySpread))
        cls.totals = ClimateChangeTotals("ireland")
        con = sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE))
        con.row_factory = sqlite3.Row
        try:
            cls.rows = [dict(r) for r in con.execute("SELECT * FROM manure_storage_n2o_factors")]
            cls.country_columns = [r[1] for r in con.execute("PRAGMA table_info(emissions_factors_database)")]
        finally:
            con.close()

    def _collection(self, store):
        df = self.df.copy()
        df["mm_storage"] = store
        return list(load_livestock_data(df).values())[0]["animals"]

    def _cattle(self, store):
        keys = self.dm.get_cohort_keys()
        cattle = {k: a for k, a in self._collection(store).__dict__.items() if k in keys and a.pop != 0}
        self.assertEqual(len(cattle), 21)
        return cattle

    def test_table_holds_every_value_once(self):
        single = {r["mm_storage"]: r["ef_n2o_direct_storage"] for r in self.rows if r["cohort"] == "all"}
        self.assertEqual(single, {**TABLE_10_21, **LISTED_ONLY})
        pairs = [(r["ef_country"], r["mm_storage"], r["cohort"]) for r in self.rows]
        self.assertEqual(len(pairs), len(set(pairs)))
        self.assertEqual([c for c in self.country_columns if "n2o_direct_storage" in c], [],
                         "one home for the factor: the old columns are gone")

    def test_every_row_has_its_source(self):
        for r in self.rows:
            with self.subTest(store=r["mm_storage"], cohort=r["cohort"]):
                nid = r["mm_storage"] == NID_DEFAULT
                self.assertEqual((r["status"], r["source_id"]),
                                 ("inventory", "nid2026") if nid else ("ipcc", "ipcc2019_v4_ch10"))
                self.assertIn("3.3.D.1" if nid else "Table 10.21", r["reference"])

    def test_nid_default_is_the_weighted_average_of_pit_and_deep_bedding(self):
        rows = {r["cohort"]: r for r in self.rows if r["mm_storage"] == NID_DEFAULT}
        self.assertEqual(set(rows), set(self.dm.get_cohort_keys()))
        for cohort, r in rows.items():
            with self.subTest(cohort=cohort):
                bedding = _bedding_share(cohort)
                self.assertAlmostEqual(r["deep_bedding_share"], bedding, places=12)
                self.assertAlmostEqual(r["pit_share"] + r["deep_bedding_share"], 1, places=12)
                self.assertAlmostEqual(r["ef_n2o_direct_storage"], (1 - bedding) * 0.002 + bedding * 0.01, places=12)

    def test_the_input_file_decides_the_store(self):
        for store, factor in TABLE_10_21.items():
            for cohort, a in self._cattle(store).items():
                with self.subTest(store=store, cohort=cohort):
                    self.assertAlmostEqual(self.storage.STORAGE_N2O_direct(a),
                                           self.housing.net_excretion_HOUSED(a) * factor, places=12)

    def test_nid_default_depends_on_the_cohort(self):
        for cohort, a in self._cattle(NID_DEFAULT).items():
            with self.subTest(cohort=cohort):
                factor = 0.002 + 0.008 * _bedding_share(cohort)
                self.assertAlmostEqual(self.storage.STORAGE_N2O_direct(a),
                                       self.housing.net_excretion_HOUSED(a) * factor, places=12)

    def test_dairy_cow(self):
        """52.88 kg N excreted indoors: x 0.005 = 415 g N2O in a slurry tank, x 0.002368 = 197 g by the NID mix."""
        for store, grams in (("tank_liquid_covered", 415), (NID_DEFAULT, 197), ("pit storage", 166)):
            cow = self._cattle(store)["dairy_cows"]
            self.assertAlmostEqual(self.housing.net_excretion_HOUSED(cow), 52.88, delta=0.01)
            self.assertAlmostEqual(self.storage.STORAGE_N2O_direct(cow) * 44 / 28 * 1000, grams, delta=1)

    def test_every_store_that_can_be_chosen_runs_through_to_spreading(self):
        selectable = {r["mm_storage"] for r in self.rows if r["is_selectable"] == 1}
        self.assertEqual(selectable, set(TABLE_10_21) | {NID_DEFAULT})
        self.assertEqual(selectable, set(self.dm.storage_MCF))
        self.assertEqual(selectable, set(self.dm.loader_class.manure_storage_nh3_factors.get_stores()))
        for store in selectable:
            with self.subTest(store=store):
                herd = self._collection(store)
                self.assertGreater(self.totals.Total_storage_N2O(herd), 0)
                self.assertGreater(self.totals.CH4_manure_management(herd), 0)
                self.assertGreater(self.totals.Total_N2O_Spreading(herd), 0)

    def test_new_stores_use_the_inventory_methane_factor(self):
        """NID 2026 p. 176: 21% for pit and deep bedding alike."""
        for store in ("pit storage", "deep bedding", NID_DEFAULT):
            self.assertEqual(self.dm.get_storage_MCF(store)(), 0.21)

    def test_unknown_or_listed_only_store_stops_with_a_clear_error(self):
        for store in ["slurry lagoon", "Tank liquid", "slurry tank covered"] + sorted(LISTED_ONLY):
            for get in (lambda s: self.dm.get_storage_N2O(s, "dairy_cows"), self.dm.get_storage_MCF,
                        lambda s: self.dm.get_storage_NH3(s, "dairy_cows")):
                with self.subTest(store=store):
                    with self.assertRaises(KeyError) as e:
                        get(store)
                    self.assertIn(store, str(e.exception))
                    self.assertIn("tank_liquid_covered", str(e.exception), "the message lists the stores that can be used")


if __name__ == "__main__":
    unittest.main()
