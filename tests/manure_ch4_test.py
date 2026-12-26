"""Manure CH4 = VS x 365 x B0 x 0.67 x MCF, with the national inventory's B0 and MCF (dossier D7).

- B0, the most CH4 a kg of VS can give: 0.24 m3 for dairy cows, 0.18 for all other cattle (IPCC 2019 Refinement Vol 4
  Ch 10 Table 10.16A; CRT 2026), for manure in the store and dung at pasture alike.
- MCF, the share of B0 that forms: 21% in a slurry tank, 0.47% at pasture (Table 10.17; NID 2026 p. 176).
"""
import os
import sqlite3
import unittest


from cattle_lca.database import DATABASE_FILE, get_local_dir
from cattle_lca.lca import ClimateChangeTotals, GrazingStage, HousingStage, StorageStage
from cattle_lca.resource_manager.models import load_livestock_data
from golden.harness import read_inputs

INPUTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "golden", "inputs", "national_2020_animals.csv")


class ManureCH4TestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df = read_inputs(INPUTS)
        cls.herd = list(load_livestock_data(cls.df).values())[0]["animals"]
        cls.grazing, cls.housing, cls.storage = (c("ireland") for c in (GrazingStage, HousingStage, StorageStage))
        keys = cls.grazing.data_manager_class.get_cohort_keys()
        cls.cattle = [(k, a) for k, a in cls.herd.__dict__.items() if k in keys and a.pop != 0]

    @staticmethod
    def _b0(cohort):
        return 0.24 if cohort == "dairy_cows" else 0.18

    def test_store(self):
        self.assertTrue(self.cattle)
        for key, a in self.cattle:
            with self.subTest(cohort=key):
                self.assertIn(a.mm_storage, ("tank_liquid_covered", "tank_liquid_uncovered", "cattle_nid_default"))
                self.assertAlmostEqual(self.storage.CH4_STORAGE(a), self.housing.volatile_solids_excretion_rate_HOUSED(a)
                                       * 365 * self._b0(key) * 0.67 * 0.21, places=10)

    def test_pasture(self):
        for key, a in self.cattle:
            with self.subTest(cohort=key):
                self.assertAlmostEqual(self.grazing.ch4_emissions_for_grazing(a),
                                       self.grazing.volatile_solids_excretion_rate_GRAZING(a)
                                       * 365 * self._b0(key) * 0.67 * 0.0047, places=10)

    def test_herd_total_is_per_head_times_population(self):
        expected = sum((self.storage.CH4_STORAGE(a) + self.grazing.ch4_emissions_for_grazing(a)) * a.pop
                       for _, a in self.cattle)
        total = ClimateChangeTotals("ireland").CH4_manure_management(self.herd)
        self.assertAlmostEqual(total / expected, 1, places=12)

    def test_dairy_cow_with_the_inventory_stored_share(self):
        """32.6% of a dairy cow's manure is stored (NID 2026 Annex 3.3 Table 3.3.D.1, 2020): 13.4 kg CH4 a year, NID 13.63
        (13.7 before dossier C9)."""
        df = self.df[self.df.cohort == "dairy_cows"].copy()
        df["t_stabled"], df["t_indoors"], df["t_outdoors"] = 0.0, 24 * 0.326, 24 * (1 - 0.326)
        a = list(load_livestock_data(df).values())[0]["animals"].dairy_cows
        self.assertAlmostEqual(self.storage.CH4_STORAGE(a) + self.grazing.ch4_emissions_for_grazing(a), 13.37, delta=0.05)

    def test_factors_and_feeds_have_sources(self):
        con = sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE))
        try:
            for column, source in (("ef_manure_b0_dairy_cows", "ipcc2019_v4_ch10"),
                                   ("ef_manure_b0_other_cattle", "ipcc2019_v4_ch10"),
                                   ("ef_mcf_liquid_tank", "ipcc2019_v4_ch10"), ("ef_mcf_pasture", "ipcc2019_v4_ch10")):
                row = con.execute("SELECT source_id, check_result FROM column_metadata WHERE column_name=?",
                                  (column,)).fetchone()
                self.assertEqual(row, (source, "current"), column)
            rows = con.execute("SELECT status, source_id, reference FROM volatile_solids_feeds").fetchall()
        finally:
            con.close()
        self.assertEqual(len(rows), 9)
        for status, source, reference in rows:
            self.assertEqual((status, source), ("literature", "omara2006"))
            self.assertTrue(reference)


if __name__ == "__main__":
    unittest.main()
