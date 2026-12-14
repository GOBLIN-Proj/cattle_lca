"""Eutrophication (kg PO4e) by the Farm LCA workbook factors (TOTAL!P4, Q4; dossier C4).

Every kg of NH3-N lost (house, store, spreading, grazing, fertiliser) is converted to NH3 (x 17/14) and weighted 0.35
kg PO4e per kg NH3; N leached 0.42 kg PO4e per kg N; P leached 3.06 kg PO4e per kg P:
    total_manure_NH3_EP                     = (housing + storage NH3-N) x 17/14 x 0.35
    total_grazing_soils_NH3_and_LEACH_EP    = (grazing + spreading NH3-N) x 17/14 x 0.35 + N leached x 0.42
    total_fertiliser_soils_NH3_and_LEACH_EP = fertiliser NH3-N x 17/14 x 0.35 + N leached x 0.42
    *_P_LEACH_EP                            = P leached x 3.06
Grazing NH3 is counted once, under soils (the workbook also adds it to its manure total, a double count).
Until 0.4.0 the package multiplied NH3-N by 0.01 (EF4, an N2O factor) and, for manure, by 0.42 as well.

The three weights are the workbook's, status `workbook` until their primary source is traced (they match the CML
factors). Values are written out on purpose, so a change to the database fails this test and has to be made knowingly.
"""
import math
import os
import sqlite3
import unittest

import pandas as pd

from cattle_lca.database import DATABASE_FILE, get_local_dir
from cattle_lca.lca import DailySpread, EutrophicationTotals, FertiliserInputs, GrazingStage, HousingStage, StorageStage
from cattle_lca.resource_manager.models import load_livestock_data

INPUTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "golden", "inputs", "national_2020_animals.csv")
NH3_N_TO_NH3 = 17 / 14
EP_NH3 = 0.35   # kg PO4e (kg NH3)-1, Farm LCA TOTAL!P4, Q4
EP_N = 0.42     # kg PO4e (kg N)-1
EP_P = 3.06     # kg PO4e (kg P)-1
UREA, UREA_ABATED, N_FERT, P_FERT = 1000.0, 400.0, 2500.0, 300.0   # kg, an arbitrary fertiliser case


class EutrophicationTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        df = pd.read_csv(INPUTS, index_col=0, float_precision="round_trip")
        cls.herd = list(load_livestock_data(df).values())[0]["animals"]
        cls.ep = EutrophicationTotals("ireland")
        cls.grazing, cls.housing = GrazingStage("ireland"), HousingStage("ireland")
        cls.storage, cls.spread = StorageStage("ireland"), DailySpread("ireland")
        cls.fert = FertiliserInputs("ireland")
        keys = cls.ep.data_manager_class.get_cohort_keys()
        cls.cattle = [a for k, a in cls.herd.__dict__.items() if k in keys and a.pop != 0]

    def assertClose(self, a, b):
        self.assertTrue(math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-9), f"{a} != {b}")

    def test_manure_nh3(self):
        nh3_n = sum((self.housing.nh3_emissions_per_year_HOUSED(a) + self.storage.nh3_emissions_per_year_STORAGE(a))
                    * a.pop for a in self.cattle)
        self.assertClose(self.ep.total_manure_NH3_EP(self.herd), nh3_n * NH3_N_TO_NH3 * EP_NH3)

    def test_grazing_soils_nh3_and_leach(self):
        nh3_n = sum((self.grazing.nh3_emissions_per_year_GRAZING(a) + self.spread.nh3_emissions_per_year_SPREAD(a))
                    * a.pop for a in self.cattle)
        leach = sum((self.grazing.Nleach_GRAZING(a) + self.spread.leach_nitrogen_SPREAD(a)) * a.pop
                    for a in self.cattle)
        self.assertClose(self.ep.total_grazing_soils_NH3_and_LEACH_EP(self.herd),
                         nh3_n * NH3_N_TO_NH3 * EP_NH3 + leach * EP_N)

    def test_grazing_soils_p(self):
        p = sum((self.spread.leach_phospherous_SPREAD(a) + self.grazing.PLeach_GRAZING(a)) * a.pop
                for a in self.cattle)
        self.assertClose(self.ep.grazing_soils_P_LEACH_EP(self.herd), p * EP_P)

    def test_fertiliser(self):
        f = self.fert
        nh3_n = f.urea_NH3(UREA, UREA_ABATED) + f.n_fertiliser_NH3(N_FERT)
        leach = f.urea_nleach(UREA, UREA_ABATED) + f.n_fertiliser_nleach(N_FERT)
        p = f.urea_P_leach(UREA, UREA_ABATED) + f.n_fertiliser_P_leach(N_FERT) + f.p_fertiliser_P_leach(P_FERT)
        self.assertClose(self.ep.total_fertiliser_soils_NH3_and_LEACH_EP(UREA, UREA_ABATED, N_FERT),
                         nh3_n * NH3_N_TO_NH3 * EP_NH3 + leach * EP_N)
        self.assertClose(self.ep.fertiliser_soils_P_LEACH_EP(UREA, UREA_ABATED, N_FERT, P_FERT), p * EP_P)

    def test_one_kg_nh3_n_is_0_425_kg_po4e(self):
        self.assertAlmostEqual(NH3_N_TO_NH3 * EP_NH3, 0.425, places=12)


class EutrophicationDatabaseTestCase(unittest.TestCase):
    def test_values_and_placeholder_source(self):
        con = sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE))
        try:
            for col, value in (("ef_eutrophication_nh3", EP_NH3), ("ef_eutrophication_n_to_water", EP_N),
                               ("ef_eutrophication_p_to_water", EP_P)):
                with self.subTest(column=col):
                    got = con.execute(f'SELECT "{col}" FROM emissions_factors_database '
                                      'WHERE ef_country="ireland"').fetchone()[0]
                    status, source, cell = con.execute(
                        "SELECT status, source_id, workbook_cell FROM column_metadata "
                        "WHERE table_name='emissions_factors_database' AND column_name=?", (col,)).fetchone()
                    self.assertEqual(got, value)
                    self.assertEqual((status, source), ("workbook", "farm_lca_workbook"))
                    self.assertIn("TOTAL!", cell)
            names = [r[1] for r in con.execute("PRAGMA table_info(emissions_factors_database)")]
            self.assertNotIn("ef_eutrophication_nh3_n_stand_in", names)
        finally:
            con.close()


if __name__ == "__main__":
    unittest.main()
