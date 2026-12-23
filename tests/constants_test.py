"""No number is typed into the calculations without a source (dossier D-Const, owner 2026-12-15).

- Unit conversions live in ``resource_manager/units.py``, each with an entry in ``units.SOURCES``.
- Every other value lives in the database, with its source in ``column_metadata`` and, for the values moved out of
  the code, the result of the last check against that source.

The same layout, names and tests are meant for the other livestock LCA package (sheep_lca).
"""
import ast
import os
import re
import sqlite3
import unittest
from unittest import mock

import pandas as pd

import cattle_lca.lca as L
from cattle_lca.database import DATABASE_FILE, get_local_dir
from cattle_lca.resource_manager import cattle_lca_data_manager, units
from cattle_lca.resource_manager.models import Animal_Features, Emissions_Factors, load_livestock_data

# 0 and 1 are identities, 2 is the square in DE**2 (Eq 10.14, 10.15) and the mean of two, 100 is percent to fraction
ALLOWED = {0, 1, 2, 100}
CHECK_RESULTS = {"current", "superseded", "differs from inventory", "not traced"}

EF, AF = "emissions_factors_database", "animal_features_database"
# (table, column) -> (value, [(class, method) it must reach])
B0 = [("GrazingStage", "ch4_emissions_for_grazing"), ("StorageStage", "CH4_STORAGE")]
REM, REG = [("Energy", "ratio_of_net_energy_maintenance")], [("Energy", "ratio_of_net_energy_growth")]
NEG, NEL = [("Energy", "net_energy_for_weight_gain")], [("Energy", "net_energy_for_lactation")]
NRET = [("Energy", "n_retention_per_year")]
MOVED = {
    (EF, "ef_rem_constant"): (1.123, REM),
    (EF, "ef_rem_de_slope"): (4.092, REM),
    (EF, "ef_rem_de_squared"): (1.126, REM),
    (EF, "ef_rem_de_inverse"): (25.4, REM),
    (EF, "ef_reg_constant"): (1.164, REG),
    (EF, "ef_reg_de_slope"): (5.160, REG),
    (EF, "ef_reg_de_squared"): (1.308, REG),
    (EF, "ef_reg_de_inverse"): (37.4, REG),
    (EF, "ef_metabolic_weight_exponent"): (0.75, [("Energy", "net_energy_for_maintenance")] + NEG),
    (EF, "ef_neg_coefficient"): (22.02, NEG),
    (EF, "ef_neg_gain_exponent"): (1.097, NEG),
    (EF, "ef_nel_constant"): (1.47, NEL),
    (EF, "ef_nel_fat_slope"): (0.40, NEL),
    # IPCC Eq 10.24, kept for reference: not used since volatile solids follow O'Mara (2006) (dossier D7)
    (EF, "ef_vs_urinary_energy_fraction"): (0.04, []),
    (EF, "ef_vs_ash_fraction"): (0.08, []),
    (EF, "ef_vs_gross_energy_per_kg_dm"): (18.45, []),
    (EF, "ef_manure_b0_dairy_cows"): (0.24, B0),
    (EF, "ef_manure_b0_other_cattle"): (0.18, B0),
    (EF, "ef_mcf_pasture"): (0.0047, [("GrazingStage", "ch4_emissions_for_grazing")]),
    (EF, "ef_tan_fraction_of_n"): (0.6, [
        ("GrazingStage", "nh3_emissions_per_year_GRAZING"), ("HousingStage", "total_ammonia_nitrogen_nh4_HOUSED"),
        ("StorageStage", "total_ammonia_nitrogen_nh4_STORAGE"), ("DailySpread", "total_ammonia_nitrogen_nh4_SPREAD")]),
    # N2 lost from the store, IPCC 2019 Table 10.23 (dossier F28)
    (EF, "ratio_n2_to_n2o_manure_storage"): (3, [
        ("StorageStage", "STORAGE_N2"), ("DailySpread", "net_excretion_SPREAD")]),
    (EF, "ef_p_per_n_excreted"): (1.8 / 5, []),  # P2O5 per N, not used since 0.4.0 (phosphorus_excretion_test)
    (EF, "ef_allocation_live_weight_energy"): (12.36, []),
    (EF, "ef_allocation_milk_energy"): (2.5, []),
    (AF, "milk_fat_percent_dairy_cows"): (4.200050626808101, NEL),
    (AF, "milk_fat_percent_suckler_cows"): (3.6, NEL),
    (AF, "milk_protein_percent_dairy_cows"): (3.551998071359691, NRET),
    (AF, "milk_protein_percent_suckler_cows"): (3.2, NRET),
    # already in the database, but read only for fertiliser until this change
    (EF, "ef_frac_leach_runoff"): (0.1, [
        ("GrazingStage", "Nleach_GRAZING"), ("DailySpread", "leach_nitrogen_SPREAD")]),
    (EF, "Frac_P_Leach"): (0.03, [
        ("GrazingStage", "PLeach_GRAZING"), ("DailySpread", "leach_phospherous_SPREAD")]),
}


def _getter(table, column):
    name = {"Frac_P_Leach": "get_ef_Frac_P_Leach"}.get(column, f"get_{column}")
    return (Emissions_Factors if table == EF else Animal_Features), name


def _herd():
    """The national 2020 herd, with some animals sold (its file has none) so that allocation has live weight."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "golden", "inputs", "national_2020_animals.csv")
    df = pd.read_csv(path, index_col=0)
    df["n_sold"] = 1.0
    return load_livestock_data(df)[2020]["animals"]


class NoTypedNumbersTestCase(unittest.TestCase):
    def test_calculations_hold_no_typed_numbers(self):
        for module in (L, cattle_lca_data_manager):
            with open(module.__file__, encoding="utf-8") as fh:
                tree = ast.parse(fh.read())
            # warnings.warn(stacklevel=...) is a Python setting, not a model value
            skip = {id(k.value) for k in ast.walk(tree) if isinstance(k, ast.keyword) and k.arg == "stacklevel"}
            found = [(n.lineno, n.value) for n in ast.walk(tree) if id(n) not in skip
                     and isinstance(n, ast.Constant) and type(n.value) in (int, float) and n.value not in ALLOWED]
            self.assertEqual(found, [], f"{os.path.basename(module.__file__)}: move to units.py or the database")


class UnitsTestCase(unittest.TestCase):
    def test_every_conversion_has_a_checked_source(self):
        names = {k for k, v in vars(units).items() if k.isupper() and isinstance(v, (int, float))}
        self.assertTrue(names)
        self.assertEqual(names, set(units.SOURCES))
        for name, s in units.SOURCES.items():
            for field in ("unit", "source", "checked_on", "check_result"):
                self.assertTrue(s[field], (name, field))
            self.assertRegex(s["checked_on"], r"^\d{4}-\d{2}-\d{2}$", name)
            self.assertIn(s["check_result"], CHECK_RESULTS, name)


class DatabaseConstantsTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        con = sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE))
        con.row_factory = sqlite3.Row
        cls.meta = {(r["table_name"], r["column_name"]): dict(r) for r in con.execute("SELECT * FROM column_metadata")}
        cls.values = {t: dict(con.execute(f'SELECT * FROM "{t}" WHERE ef_country=?', ("ireland",)).fetchone())
                      for t in (EF, AF)}
        con.close()

    def test_values(self):
        for (table, column), (value, _) in MOVED.items():
            self.assertEqual(self.values[table][column], value, column)

    def test_every_moved_value_has_a_source_and_a_check(self):
        for key in MOVED:
            m = self.meta[key]
            for field in ("unit", "description", "status", "source_id", "checked_against", "checked_on", "check_result"):
                self.assertTrue(m[field], (key, field))

    def test_checks_are_complete_wherever_they_are_given(self):
        for key, m in self.meta.items():
            if m["check_result"]:
                self.assertIn(m["check_result"], CHECK_RESULTS, key)
                self.assertRegex(m["checked_on"], r"^\d{4}-\d{2}-\d{2}$", key)
                self.assertTrue(m["checked_against"], key)
            else:
                self.assertFalse(m["checked_against"] or m["checked_on"], key)
            if m["check_result"] in ("superseded", "differs from inventory"):
                self.assertTrue(re.search(r"\d", m["note"]), (key, "the note gives the current figure"))


class ValuesReachTheCalculationTestCase(unittest.TestCase):
    """Changing the one database value changes every method that uses it: no second copy is left in the code."""

    def _changed(self, table, column):
        cls, name = _getter(table, column)
        original = getattr(cls, name)
        return mock.patch.object(cls, name, lambda self: original(self) * 1.1)

    def test_per_animal_methods(self):
        herd = _herd()
        for (table, column), (_, uses) in MOVED.items():
            for cls, method in uses:
                with self.subTest(column=column, method=f"{cls}.{method}"):
                    # dairy cows give milk; steers gain weight and have the B0 of other cattle
                    steer = method == "net_energy_for_weight_gain" or column == "ef_manure_b0_other_cattle"
                    animal = herd.DxD_steers_less_2_yr if steer else herd.dairy_cows
                    if column.endswith("_suckler_cows"):
                        animal = herd.suckler_cows
                    before = getattr(getattr(L, cls)("ireland"), method)(animal)
                    with self._changed(table, column):
                        after = getattr(getattr(L, cls)("ireland"), method)(animal)
                    self.assertNotEqual(before, after)

    def test_allocation_energy(self):
        herd = _herd()
        for column, method in (("ef_allocation_live_weight_energy", "live_weight_to_mje"),
                               ("ef_allocation_milk_energy", "milk_to_mje")):
            with self.subTest(column=column):
                before = getattr(L.Allocation("ireland"), method)(herd)
                with self._changed(EF, column):
                    after = getattr(L.Allocation("ireland"), method)(herd)
                self.assertAlmostEqual(after / before, 1.1)


if __name__ == "__main__":
    unittest.main()
