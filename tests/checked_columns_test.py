"""Every value used has been checked against its source, with the page and the date (review of 2026-12-27).

The values and pages are written out here on purpose, from the documents: NID 2026, IIR 2026, IPCC 2006 and 2019, Henn et
al. (2023).
"""
import os
import sqlite3
import unittest

from cattle_lca.database import DATABASE_FILE, get_local_dir

EF, AF = "emissions_factors_database", "animal_features_database"
# (table, column): (value, status, source_id, words in the reference)
EXPECTED = {
    (EF, "ef_net_energy_for_maintenance_non_lactating_cow"): (0.322, "ipcc", "ipcc2006_v4_ch10", ("Table 10.4", "p. 10.16")),
    (EF, "ef_net_energy_for_maintenance_lactating_cow"): (0.386, "ipcc", "ipcc2006_v4_ch10", ("Table 10.4", "p. 10.16")),
    (EF, "ef_net_energy_for_maintenance_bulls"): (0.37, "ipcc", "ipcc2006_v4_ch10", ("Table 10.4", "p. 10.16")),
    (EF, "ef_net_energy_for_growth_females"): (0.8, "ipcc", "ipcc2006_v4_ch10", ("Eq 10.6", "p. 10.17")),
    (EF, "ef_net_energy_for_growth_castrates"): (1.0, "ipcc", "ipcc2006_v4_ch10", ("Eq 10.6", "p. 10.17")),
    (EF, "ef_net_energy_for_pregnancy"): (0.1, "ipcc", "ipcc2006_v4_ch10", ("Table 10.7", "p. 10.20")),
    (EF, "ef_ammonium_nitrate"): (0.014, "inventory", "nid2026", ("Table 5.6", "p. 183")),
    (EF, "ef_urea"): (0.0025, "inventory", "nid2026", ("Table 5.6", "p. 183")),
    (EF, "ef_urea_and_nbpt"): (0.004, "inventory", "nid2026", ("Table 5.6", "p. 183")),
    (EF, "ef_prp_n2o_cattle_urine"): (0.012, "inventory", "nid2026", ("Table 5.6", "p. 183")),
    (EF, "ef_prp_n2o_cattle_dung"): (0.0031, "inventory", "nid2026", ("Table 5.6", "p. 183")),
    (EF, "ef_direct_n2o_emissions_soils"): (0.006, "ipcc", "ipcc2019_v4_ch11", ("Table 11.1", "p. 11.13")),
    (EF, "ef_indirect_n2o_atmospheric_deposition_to_soils_and_water"): (0.014, "inventory", "nid2026", ("Eq 11.9", "p. 185")),
    (EF, "ef_indirect_n2o_from_leaching_and_runoff"): (0.011, "inventory", "nid2026", ("Eq 11.10", "p. 185")),
    (EF, "ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition"): (0.06, "inventory", "iir2026", ("p. 116",)),
    (EF, "ef_tan_fraction_of_n"): (0.6, "inventory", "iir2026", ("p. 115",)),
    (EF, "ef_nex_dung_n_per_kg_dmi_dairy"): (0.008, "inventory", "nid2026", ("Annex 3.3.E", "p. 366")),
    (EF, "ef_nex_urine_share_diet_n_slope"): (0.1369, "inventory", "nid2026", ("Annex 3.3.E", "p. 366")),
    (EF, "ef_nex_urine_share_intercept"): (0.262, "inventory", "nid2026", ("Annex 3.3.E", "p. 366")),
    (EF, "ef_nex_gross_energy_per_kg_dm"): (18.8, "inventory", "nid2026", ("Eq 10.32", "p. 365")),
    (EF, "ef_nex_protein_to_n"): (6.25, "inventory", "nid2026", ("Eq 10.32", "p. 365")),
    (EF, "ef_nex_milk_protein_to_n"): (6.38, "inventory", "nid2026", ("Eq 10.33", "p. 366")),
    (EF, "ef_nex_gain_protein_intercept"): (268.0, "inventory", "nid2026", ("Eq 10.33", "p. 366")),
    (EF, "ef_nex_gain_protein_neg_slope"): (7.03, "inventory", "nid2026", ("Eq 10.33", "p. 366")),
    (AF, "dairy_cows_weight_gain"): (0.0, "literature", "henn2023", ("p. 5",)),
    (AF, "suckler_cows_weight_gain"): (0.0, "literature", "henn2023", ("p. 5",)),
    (AF, "bulls_weight_gain"): (0.0, "literature", "henn2023", ("p. 5",)),
}
OLD_GRAZING = "ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o"


class CheckedColumnsTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        con = sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE))
        con.row_factory = sqlite3.Row
        cls.meta = {(r["table_name"], r["column_name"]): dict(r) for r in con.execute("SELECT * FROM column_metadata")}
        cls.values = {t: dict(con.execute(f"SELECT * FROM {t} WHERE ef_country='ireland'").fetchone()) for t in (EF, AF)}
        cls.sources = {r[0] for r in con.execute("SELECT source_id FROM sources")}
        con.close()

    def test_value_source_and_page(self):
        for (table, column), (value, status, source, words) in EXPECTED.items():
            with self.subTest(column=column):
                m = self.meta[table, column]
                self.assertEqual(float(self.values[table][column]), value)
                self.assertEqual((m["status"], m["source_id"], m["check_result"]), (status, source, "current"))
                self.assertIn(source, self.sources)
                for word in words:
                    self.assertIn(word, m["reference"])
                self.assertNotIn("to check", m["reference"])

    def test_the_old_grazing_factor_gives_the_inventory_figure(self):
        m = self.meta[EF, OLD_GRAZING]
        self.assertEqual(m["check_result"], "differs from inventory")
        self.assertIn("0.0086", m["note"])

    def test_no_value_is_left_unchecked(self):
        """Identifiers, and tables with a source on every row, have none to give."""
        left = [k for k, m in self.meta.items() if m["status"] not in ("key", "row") and not m["check_result"]]
        self.assertEqual(left, [])


if __name__ == "__main__":
    unittest.main()
