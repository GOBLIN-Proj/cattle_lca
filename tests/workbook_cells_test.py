"""Seven values whose source was "to check" or "not traced", or whose workbook cell was given as "none" (dossier W1).

These tests write the values out, and check what the database says about where each comes from. The bulls' mature
weight was 773 kg, with no source, until 0.4.0 (dossier W2); the other six values are those of 0.3.1.
"""
import os
import sqlite3
import unittest

from cattle_lca.database import DATABASE_FILE, get_local_dir
from cattle_lca.resource_manager.cattle_lca_data_manager import LCADataManager

# column: (value, status, source_id, words the reference must hold, words the workbook cell must hold, check_result)
EXPECTED = {
    "ef_urea_co2": (0.2, "ipcc", "ipcc2006_v4_ch11", "Eq 11.13", "Farm!F4", "current"),
    "ef_lime_co2": (0.12, "ipcc", "ipcc2006_v4_ch11", "Eq 11.12", "Farm!F4", "current"),
    "ef_mcf_anaerobic_digestion": (0.0959, "ipcc", "ipcc2019_v4_ch10", "Table 10.17", "REFS!AP30", "current"),
    "birth_weight": (40, "literature", "henn2023", "p. 5", "Animals!J22", "current"),
    "mature_weight_dairy_cows": (538, "literature", "omara2006", "p. 3", "none", "differs from inventory"),
    "mature_weight_suckler_cows": (600, "literature", "omara2006", "p. 12", "none", "current"),
    "mature_weight_bulls": (778, "literature", "henn2023", "p. 5", "none", "current"),
}


class WorkbookCellsTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        con = sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE))
        con.row_factory = sqlite3.Row
        cls.meta = {r["column_name"]: dict(r) for r in con.execute("SELECT * FROM column_metadata")
                    if r["column_name"] in EXPECTED}
        cls.values = {}
        for column, m in cls.meta.items():
            cls.values[column] = con.execute(
                f'SELECT "{column}" FROM "{m["table_name"]}" WHERE ef_country=\'ireland\'').fetchone()[0]
        con.close()

    def test_values(self):
        for column, expected in EXPECTED.items():
            with self.subTest(column=column):
                self.assertEqual(float(self.values[column]), expected[0])

    def test_recorded_source(self):
        for column, (_, status, source, reference, cell, result) in EXPECTED.items():
            with self.subTest(column=column):
                m = self.meta[column]
                self.assertEqual((m["status"], m["source_id"], m["check_result"] or ""), (status, source, result))
                self.assertIn(reference, m["reference"] or "")
                self.assertNotIn("to check", m["reference"] or "")
                self.assertIn(cell, m["workbook_cell"])

    def test_notes(self):
        self.assertIn("0.27", self.meta["ef_urea_co2"]["note"])          # the workbook's N to product conversion
        self.assertIn("kg of product", self.meta["ef_urea_co2"]["note"])  # what the package expects
        self.assertIn("773", self.meta["mature_weight_bulls"]["note"])    # the value until 0.4.0
        self.assertIn("535", self.meta["mature_weight_dairy_cows"]["note"])  # the inventory's weight

    def test_bulls_weight_reaches_the_growth_energy(self):
        # the mature weight that scales the energy for growth (IPCC Eq 10.6) of bulls, male calves and steers
        data = LCADataManager("ireland")
        for cohort in ("bulls", "DxD_calves_m", "DxB_calves_m", "BxB_calves_m", "DxD_steers_less_2_yr"):
            with self.subTest(cohort=cohort):
                self.assertEqual(float(data.get_cohort_parameter(cohort, "mature_weight")()), 778.0)


if __name__ == "__main__":
    unittest.main()
