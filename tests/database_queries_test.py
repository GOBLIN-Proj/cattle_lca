"""The database is read with bound parameters: the country is passed beside the SQL text, never pasted into it.

Every table must come back as it is in the file: the same rows, in the same order, with the same columns.
"""
import os
import sqlite3
import unittest
from contextlib import closing

import pandas as pd
import sqlalchemy as sqa

from cattle_lca.database import DATABASE_FILE, get_local_dir
from cattle_lca.resource_manager.database_manager import DataManager

COUNTRY = "ireland"
# method, its arguments, the table it reads, whether it is filtered by country
QUERIES = [
    ("grass_data", (), "grass_database", False),
    ("upstream_data", (), "upstream_database", False),
    ("concentrate_data", (), "concentrate_database", False),
    ("emissions_factor_data", (), "emissions_factors_database", True),
    ("animal_features_data", (), "animal_features_database", True),
    ("characterisation_factors_data", ("cml",), "characterisation_factors_cml", False),
    ("characterisation_factors_data", ("ef31",), "characterisation_factors_ef31", False),
    ("methane_conversion_factors_data", (), "methane_conversion_factors", True),
    ("manure_storage_n2o_factors_data", (), "manure_storage_n2o_factors", True),
    ("manure_storage_nh3_factors_data", (), "manure_storage_nh3_factors", True),
    ("manure_spreading_nh3_factors_data", (), "manure_spreading_nh3_factors", True),
    ("manure_store_names_data", (), "manure_store_names", False),
    ("volatile_solids_feeds_data", (), "volatile_solids_feeds", True),
    ("feed_nutrition_data", (), "feed_nutrition", True),
    ("p_excretion_by_cohort_data", (), "p_excretion_by_cohort", True),
    ("concentrate_by_cohort_data", (), "concentrate_by_cohort", True),
]
INDEXED = ["grass_data", "upstream_data", "concentrate_data", "emissions_factor_data", "animal_features_data"]


def _table(name, by_country):
    """The table read straight from the file, without the package."""
    with closing(sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE))) as connection:
        if by_country:
            return pd.read_sql_query(f'SELECT * FROM "{name}" WHERE ef_country = ?', connection, params=(COUNTRY,))
        return pd.read_sql_query(f'SELECT * FROM "{name}"', connection)


class DatabaseQueriesTestCase(unittest.TestCase):
    def test_every_query_method_is_listed(self):
        methods = {name for name in vars(DataManager) if name.endswith("_data")}
        self.assertEqual(methods, {query[0] for query in QUERIES})

    def test_tables_come_back_unchanged(self):
        manager = DataManager(COUNTRY)
        for method, args, table, by_country in QUERIES:
            with self.subTest(table=table):
                found = getattr(manager, method)(*args)
                self.assertGreater(len(found), 0)
                pd.testing.assert_frame_equal(found, _table(table, by_country), check_exact=True)

    def test_index_column(self):
        manager = DataManager(COUNTRY)
        for method, _, table, by_country in QUERIES:
            if method in INDEXED:
                with self.subTest(table=table):
                    expected = _table(table, by_country)
                    column = expected.columns[0]
                    found = getattr(manager, method)(index=column)
                    pd.testing.assert_frame_equal(found, expected.set_index([column]), check_exact=True)

    def test_country_is_bound(self):
        manager = DataManager(COUNTRY)
        statements = []

        def record(conn, cursor, statement, parameters, context, executemany):
            statements.append((statement, parameters))

        sqa.event.listen(manager.engine, "before_cursor_execute", record)
        for method, args, table, by_country in QUERIES:
            with self.subTest(table=table):
                statements.clear()
                getattr(manager, method)(*args)
                sent = [(sql, params) for sql, params in statements if sql.startswith("SELECT * FROM")]
                self.assertEqual(len(sent), 1)
                self.assertNotIn(COUNTRY, sent[0][0])
                self.assertEqual(COUNTRY in tuple(sent[0][1]), by_country)

    def test_country_name_with_an_apostrophe(self):
        # pasted into the SQL text, the apostrophe ended the name early and the query failed
        manager = DataManager("cote d'ivoire")
        for method, args, table, by_country in QUERIES:
            if by_country:
                with self.subTest(table=table):
                    self.assertEqual(len(getattr(manager, method)(*args)), 0)


if __name__ == "__main__":
    unittest.main()
