"""Ammonia from fertiliser N: urea, protected urea and CAN (IIR 2026 Annex E Table E.8; dossier Q6).

Urea spread on grass is turned into ammonium by the urease enzyme; part of that N leaves as NH3 before rain washes it
in. Protected (stabilised) urea carries a urease inhibitor (NBPT) and loses less. The database holds the factors as
printed in Ireland's ammonia inventory, the one NID 2026 p. 185 names for FracGASF: grams of NH3 per kg of N applied,
urea 195, stabilised urea 41.925 (= 195 x 0.215, Forrestal et al. 2016), CAN / AN / NPK 24. The data manager
converts them on read to kg NH3-N per kg N (/ 1000 x 14/17, from units.py): FracGASF, IPCC 2019 Eq. 11.9. NOx is not counted (NID p. 185: negligible).

Until 0.4.0 the factors were 0.45, 0.09675 and 0.02 (Farm LCA workbook REFS!B40-B42, "UK NIR NH3"). 0.45 is the
EFmax of the UK ammonia model (Misselbrook et al. 2004), the ceiling before its rate, rain and temperature modifiers.
The values are written out on purpose, so a change to the database fails this test and has to be made knowingly.
"""
import math
import os
import sqlite3
import unittest
import warnings

from cattle_lca.database import DATABASE_FILE, get_local_dir
from cattle_lca.lca import FertiliserInputs
from cattle_lca.resource_manager.cattle_lca_data_manager import LCADataManager

# IIR 2026 Annex E Table E.8, g NH3 per kg N, every year 1990-2024
PRINTED = {"ef_nh3_urea": 195, "ef_nh3_urea_and_nbpt": 41.925, "ef_nh3_ammonium_fertilisers": 24}
TO_NH3_N = 14 / 17 / 1000
OLD_COLUMNS = ["ef_fracGASF_urea_fertilisers_to_nh3_and_nox", "ef_fracGASF_urea_and_nbpt_to_nh3_and_nox",
               "ef_fracGASF_ammonium_fertilisers_to_nh3_and_nox"]
# 0.3.1 names, kept in the notes and docstrings so a reader of 0.4.0 can find them
OLD_COLUMN = dict(zip(PRINTED, OLD_COLUMNS))
# data manager: new getter (returns FracGASF, kg NH3-N per kg N), its 0.3.1 name, the printed value
DM_GETTERS = [("get_ef_fracGASF_urea", "get_ef_urea_to_nh3_and_nox", 195),
              ("get_ef_fracGASF_urea_abated", "get_ef_urea_abated_to_nh3_and_nox", 41.925),
              ("get_ef_fracGASF_AN_fertiliser", "get_ef_AN_fertiliser_to_nh3_and_nox", 24)]
# Emissions_Factors model: new getter (returns the printed value) and its 0.3.1 name
MODEL_GETTERS = [("get_ef_nh3_urea", "get_ef_fracGASF_urea_fertilisers_to_nh3_and_nox", 195),
                 ("get_ef_nh3_urea_and_nbpt", "get_ef_fracGASF_urea_and_nbpt_to_nh3_and_nox", 41.925),
                 ("get_ef_nh3_ammonium_fertilisers", "get_ef_fracGASF_ammonium_fertilisers_to_nh3_and_nox", 24)]
WORKBOOK_CELLS = {"ef_nh3_urea": "REFS!B40", "ef_nh3_urea_and_nbpt": "REFS!B41",
                  "ef_nh3_ammonium_fertilisers": "REFS!B42"}

# IIR 2026 Annex E Table E.4, 2020: t N by fertiliser type, and the inventory's total, t NH3
N_2020 = {"urea": 43976, "protected urea": 19984,
          "other": 1231 + 122167 + 3600 + 184625 + 2003 + 1923}  # ammonium sulphate, CAN, NK, NPK, NP, other N
IIR_NH3_2020 = 17175.5652


def close(a, b, rel=1e-12):
    return math.isclose(a, b, rel_tol=rel, abs_tol=1e-12)


class DatabaseTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.con = sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE))

    @classmethod
    def tearDownClass(cls):
        cls.con.close()

    def columns(self):
        return [r[1] for r in self.con.execute("PRAGMA table_info(emissions_factors_database)")]

    def test_printed_values(self):
        for column, value in PRINTED.items():
            with self.subTest(column=column):
                got = self.con.execute(f'SELECT "{column}" FROM emissions_factors_database '
                                       'WHERE ef_country="ireland"').fetchone()[0]
                self.assertEqual(got, value)

    def test_old_columns_gone(self):
        for column in OLD_COLUMNS:
            with self.subTest(column=column):
                self.assertNotIn(column, self.columns())

    def test_unit_and_source(self):
        for column in PRINTED:
            with self.subTest(column=column):
                unit, status, source, reference, cell = self.con.execute(
                    "SELECT unit, status, source_id, reference, workbook_cell FROM column_metadata "
                    "WHERE table_name='emissions_factors_database' AND column_name=?", (column,)).fetchone()
                self.assertEqual(unit, "g NH3 (kg N)-1")
                self.assertEqual((status, source), ("inventory", "iir2026"))
                self.assertIn("Table E.8", reference)
                self.assertEqual(cell, WORKBOOK_CELLS[column])

    def test_notes_name_the_old_column_and_fracgasf(self):
        for column in PRINTED:
            with self.subTest(column=column):
                description, note = self.con.execute(
                    "SELECT description, note FROM column_metadata "
                    "WHERE table_name='emissions_factors_database' AND column_name=?", (column,)).fetchone()
                self.assertIn(OLD_COLUMN[column], note)
                self.assertIn("FracGASF", description)


class ConversionTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dm = LCADataManager("ireland")
        cls.f = FertiliserInputs("ireland")

    def test_getters_give_fracgasf(self):
        for new, _, printed in DM_GETTERS:
            with self.subTest(getter=new):
                self.assertTrue(close(getattr(self.dm, new)(), printed * TO_NH3_N))

    def test_model_getters_give_printed_value(self):
        ef = self.dm.loader_class.emissions_factors
        for new, _, printed in MODEL_GETTERS:
            with self.subTest(getter=new):
                self.assertEqual(getattr(ef, new)(), printed)

    def test_new_getters_name_their_0_3_1_name(self):
        ef = self.dm.loader_class.emissions_factors
        for owner, getters in ((self.dm, DM_GETTERS), (ef, MODEL_GETTERS)):
            for new, old, _ in getters:
                with self.subTest(getter=new):
                    self.assertIn(f"Before 0.4.0: ``{old}``", getattr(owner, new).__doc__)

    def test_protected_urea_is_urea_x_0_215(self):
        self.assertTrue(close(self.dm.get_ef_fracGASF_urea_abated() / self.dm.get_ef_fracGASF_urea(), 0.215))

    def test_worked_case_100_kg_n(self):
        self.assertAlmostEqual(self.f.urea_NH3(total_urea=100, total_urea_abated=0), 16.0588, places=4)
        self.assertAlmostEqual(self.f.urea_NH3(total_urea=0, total_urea_abated=100), 3.4526, places=4)
        self.assertAlmostEqual(self.f.n_fertiliser_NH3(100), 1.9765, places=4)

    def test_old_getters_warn_and_convert(self):
        for new, old, _ in DM_GETTERS:
            with self.subTest(getter=old):
                with warnings.catch_warnings(record=True) as w:
                    warnings.simplefilter("always")
                    value = getattr(self.dm, old)()
                self.assertTrue(any(issubclass(x.category, DeprecationWarning) for x in w))
                self.assertTrue(close(value, getattr(self.dm, new)()))

    def test_old_model_getters_warn_and_convert(self):
        ef = self.dm.loader_class.emissions_factors
        for _, old, printed in MODEL_GETTERS:
            with self.subTest(getter=old):
                with warnings.catch_warnings(record=True) as w:
                    warnings.simplefilter("always")
                    value = getattr(ef, old)()
                self.assertTrue(any(issubclass(x.category, DeprecationWarning) for x in w))
                self.assertTrue(close(value, printed * TO_NH3_N))

    def test_national_2020_within_2_percent_of_inventory(self):
        nh3_n = self.f.urea_NH3(total_urea=N_2020["urea"], total_urea_abated=N_2020["protected urea"]) + self.f.n_fertiliser_NH3(N_2020["other"])
        iir_nh3_n = IIR_NH3_2020 * 14 / 17
        self.assertLess(abs(nh3_n / iir_nh3_n - 1), 0.02)


if __name__ == "__main__":
    unittest.main()
