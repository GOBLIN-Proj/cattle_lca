"""The empty results tables (create_emissions_dictionary and create_expanded_emissions_dictionary)."""
import inspect
import unittest

import cattle_lca.lca as lca

CLIMATE = [
    "enteric_ch4", "manure_management_N2O", "manure_management_CH4", "manure_applied_N", "N_direct_PRP",
    "N_indirect_PRP", "N_direct_fertiliser", "N_indirect_fertiliser", "soils_CO2", "soil_organic_N_direct",
    "soil_organic_N_indirect", "soil_inorganic_N_direct", "soil_inorganic_N_indirect", "soil_histosol_N_direct",
    "crop_residue_direct", "soil_N_direct", "soil_N_indirect", "soils_N2O"]
MANURE_AND_SOILS = ["manure_management", "soils"]
UPSTREAM = ["upstream_fuel_fert", "upstream_feed", "upstream"]

TABLES = [
    ("ClimateChangeTotals", "create_emissions_dictionary", CLIMATE),
    ("ClimateChangeTotals", "create_expanded_emissions_dictionary", CLIMATE + UPSTREAM),
    ("EutrophicationTotals", "create_emissions_dictionary", MANURE_AND_SOILS),
    ("EutrophicationTotals", "create_expanded_emissions_dictionary", MANURE_AND_SOILS + UPSTREAM),
    ("AirQualityTotals", "create_emissions_dictionary", MANURE_AND_SOILS),
]


class EmptyEmissionsTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        totals = {name: getattr(lca, name)("ireland") for name in {t[0] for t in TABLES}}
        cls.tables = [(f"{name}.{method}", getattr(totals[name], method), rows) for name, method, rows in TABLES]

    def test_rows_columns_and_zeros(self):
        for name, create, rows in self.tables:
            with self.subTest(table=name):
                table = create([2020, 2050])
                self.assertEqual(list(table), rows)  # the order too: consumers turn it into a DataFrame
                for row in table.values():
                    self.assertEqual(list(row.items()), [(2020, 0), (2050, 0)])

    def test_filling_one_cell_changes_no_other(self):
        for name, create, rows in self.tables:
            with self.subTest(table=name):
                table = create([2020, 2050])
                table[rows[0]][2020] += 5
                self.assertEqual(sum(sum(row.values()) for row in table.values()), 5)
                self.assertEqual(create([2020])[rows[0]], {2020: 0})

    def test_keys_can_be_any_series_of_names(self):
        for name, create, rows in self.tables:
            for keys in ((0, 1), {0: "a", 1: "b"}.keys(), range(2), iter([0, 1]), [0, 1, 1]):
                with self.subTest(table=name, keys=type(keys).__name__):
                    table = create(keys)
                    self.assertTrue(all(row == {0: 0, 1: 0} for row in table.values()))
            self.assertEqual(create([]), {row: {} for row in rows})

    def test_the_table_is_built_in_one_place(self):
        self.assertEqual(inspect.getsource(lca).count("dict.fromkeys("), 1)


if __name__ == "__main__":
    unittest.main()
