"""EF4, N2O from atmospheric deposition of volatilised N, is 0.014 (NID 2026 Eq 11.9, p. 184; dossier D8).

EF4 is the share of the NH3-N lost (from the house, the store, spreading, grazing and fertiliser) that is re-emitted
as N2O where it lands. Each indirect N2O method is checked against NH3-N x EF4 (+ leached N x EF5 where the method
includes leaching), built here from the per-head NH3 and leaching methods.

The eutrophication totals used to multiply NH3-N by EF4 too, which the Farm LCA workbook does not do (finding C4).
They now use the workbook's eutrophication factors (tests/eutrophication_test.py); this file checks EF4 does not
move them.

Values are written out on purpose, so a change to the database fails this test and has to be made knowingly.
"""
import math
import os
import sqlite3
import unittest


from cattle_lca.database import DATABASE_FILE, get_local_dir
from cattle_lca.lca import (DailySpread, EutrophicationTotals, FertiliserInputs, GrazingStage, HousingStage,
                            StorageStage)
from cattle_lca.resource_manager.models import load_livestock_data
from golden.harness import read_inputs

INPUTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "golden", "inputs", "national_2020_animals.csv")
EF4 = 0.014              # NID 2026 Eq 11.9, p. 184 (wet climate); CRT 2026 3.D.2.a IEF 0.014
EF5 = 0.011              # NID 2026 Eq 11.10; CRT 2026 3.D.2.b
UREA, UREA_ABATED, N_FERT = 1000.0, 400.0, 2500.0   # kg N, an arbitrary fertiliser case


def _herd():
    df = read_inputs(INPUTS)
    return list(load_livestock_data(df).values())[0]["animals"]


class EF4N2OTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.herd = _herd()
        cls.cows = cls.herd.dairy_cows
        cls.grazing, cls.housing = GrazingStage("ireland"), HousingStage("ireland")
        cls.storage, cls.spread = StorageStage("ireland"), DailySpread("ireland")
        cls.fert = FertiliserInputs("ireland")

    def assertClose(self, a, b):
        self.assertTrue(math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-12), f"{a} != {b}")

    def test_housing(self):
        a = self.cows
        self.assertClose(self.housing.HOUSING_N2O_indirect(a), self.housing.nh3_emissions_per_year_HOUSED(a) * EF4)

    def test_storage(self):
        a = self.cows
        self.assertClose(self.storage.STORAGE_N2O_indirect(a), self.storage.nh3_emissions_per_year_STORAGE(a) * EF4)

    def test_spreading(self):
        a = self.cows
        self.assertClose(self.spread.SPREAD_N2O_indirect(a),
                         self.spread.nh3_emissions_per_year_SPREAD(a) * EF4 + self.spread.leach_nitrogen_SPREAD(a) * EF5)

    def test_grazing(self):
        a = self.cows
        self.assertClose(self.grazing.PRP_N2O_indirect(a),
                         self.grazing.nh3_emissions_per_year_GRAZING(a) * EF4 + self.grazing.Nleach_GRAZING(a) * EF5)

    def test_every_cohort_reads_0_014(self):
        dm = self.storage.data_manager_class
        for key in dm.get_cohort_keys():
            with self.subTest(cohort=key):
                self.assertEqual(dm.get_cohort_parameter(key, "atmospheric_deposition")(), EF4)
        self.assertEqual(dm.get_indirect_atmospheric_deposition(), EF4)

    def test_fertiliser(self):
        f = self.fert
        self.assertClose(f.urea_N2O_indirect(total_urea=UREA, total_urea_abated=UREA_ABATED),
                         f.urea_NH3(total_urea=UREA, total_urea_abated=UREA_ABATED) * EF4 + f.urea_nleach(total_urea=UREA, total_urea_abated=UREA_ABATED) * EF5)
        self.assertClose(f.n_fertiliser_indirect(N_FERT),
                         f.n_fertiliser_NH3(N_FERT) * EF4 + f.n_fertiliser_nleach(N_FERT) * EF5)


class EutrophicationDoesNotReadEF4TestCase(unittest.TestCase):
    """EF4 is an N2O factor; the eutrophication totals do not read it (dossiers D8, C4)."""

    def test_manure_nh3_ignores_ef4(self):
        herd = _herd()
        ep = EutrophicationTotals("ireland")
        before = ep.total_manure_NH3_PO4e_cml(herd)
        ep.data_manager_class.get_indirect_atmospheric_deposition = lambda: 1.0
        ep.data_manager_class.get_cohort_parameter = (lambda orig: lambda c, k: (lambda: 1.0)
                                                      if k == "atmospheric_deposition" else orig(c, k))(
            ep.data_manager_class.get_cohort_parameter)
        self.assertEqual(ep.total_manure_NH3_PO4e_cml(herd), before)


class EF4DatabaseTestCase(unittest.TestCase):
    def setUp(self):
        self.con = sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE))

    def tearDown(self):
        self.con.close()

    def _value_and_source(self, col):
        value = self.con.execute(
            f'SELECT "{col}" FROM emissions_factors_database WHERE ef_country="ireland"').fetchone()[0]
        meta = self.con.execute(
            "SELECT status, source_id, reference, workbook_cell FROM column_metadata "
            "WHERE table_name='emissions_factors_database' AND column_name=?", (col,)).fetchone()
        return value, meta

    def test_ef4_value_and_one_source(self):
        value, (status, source, reference, cell) = self._value_and_source(
            "ef_indirect_n2o_atmospheric_deposition_to_soils_and_water")
        self.assertEqual(value, EF4)
        self.assertEqual((status, source), ("inventory", "nid2026"))
        self.assertIn("Eq 11.9", reference)
        self.assertEqual(cell, "REFS!B37")


if __name__ == "__main__":
    unittest.main()
