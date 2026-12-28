"""Emission factors and animal features are read by column name, with one method: value(column)."""
import os
import sqlite3
import unittest

from cattle_lca.database import DATABASE_FILE, get_local_dir
from cattle_lca.resource_manager.data_loader import Loader
from cattle_lca.resource_manager.models import Animal_Features, Emissions_Factors

TABLES = {"emissions_factors": "emissions_factors_database", "animal_features": "animal_features_database"}


class OneRowTablesTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.loader = Loader("ireland")
        con = sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE))
        con.row_factory = sqlite3.Row
        cls.rows = {name: dict(con.execute(f"SELECT * FROM {table} WHERE ef_country = 'ireland'").fetchone())
                    for name, table in TABLES.items()}
        cls.described = {(r["table_name"], r["column_name"]) for r in con.execute(
            "SELECT table_name, column_name FROM column_metadata WHERE description <> ''")}
        con.close()

    def test_every_column_is_read_as_it_is_in_the_database(self):
        for name, row in self.rows.items():
            table = getattr(self.loader, name)
            for column, value in row.items():
                if column in ("index", "ef_country"):
                    continue
                with self.subTest(table=name, column=column):
                    self.assertEqual(table.value(column), value)
                    # a plain Python number: numpy's own number type can round a power differently
                    self.assertIn(type(table.value(column)), (int, float))

    def test_every_column_is_described_in_the_database(self):
        # The descriptions that the getters carried are in column_metadata.
        for name, row in self.rows.items():
            for column in row:
                if column not in ("index", "ef_country"):
                    self.assertIn((TABLES[name], column), self.described)

    def test_a_wrong_name_stops_and_is_named(self):
        for name in TABLES:
            with self.subTest(table=name), self.assertRaisesRegex(KeyError, "ef_urae"):
                getattr(self.loader, name).value("ef_urae")

    def test_a_country_that_is_not_in_the_database_stops_when_a_value_is_read(self):
        with self.assertRaisesRegex(KeyError, "ef_urea"):
            Loader("atlantis").emissions_factors.value("ef_urea")

    def test_no_getter_for_a_single_column(self):
        # The three kept are the 0.3.1 names of the ammonia factors, deprecated in 0.4.0.
        for cls, kept in ((Animal_Features, set()), (Emissions_Factors, {
                "get_ef_fracGASF_urea_fertilisers_to_nh3_and_nox", "get_ef_fracGASF_urea_and_nbpt_to_nh3_and_nox",
                "get_ef_fracGASF_ammonium_fertilisers_to_nh3_and_nox"})):
            self.assertEqual({n for n in dir(cls) if n.startswith("get_")} - {"get_data"}, kept)


if __name__ == "__main__":
    unittest.main()
