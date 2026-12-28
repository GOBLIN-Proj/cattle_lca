"""Names are spelt correctly, in the code and in the database.

Four misspelt public names were removed in 0.4.0 with no alias. Other packages call one of them on cattle_lca,
total_fertilser_soils_EP, and must move to the new name when they take 0.4.0 (CHANGELOG, Upgrading from 0.3.1).
"""
import os
import re
import sqlite3
import unittest
from contextlib import closing

import cattle_lca
from cattle_lca.database import DATABASE_FILE, get_local_dir
from cattle_lca.lca import DailySpread, EutrophicationTotals
from cattle_lca.resource_manager.cattle_lca_data_manager import LCADataManager
from cattle_lca.resource_manager.database_manager import DataManager

SRC = os.path.dirname(cattle_lca.__file__)
MISSPELT = re.compile("creater|fration|phospherous|converstion|Diest_|fertilser", re.IGNORECASE)
RENAMED = [
    (DataManager, "data_engine_creater", "data_engine_creator"),
    (LCADataManager, "get_ef_fration_leach_runoff", "get_ef_fraction_leach_runoff"),
    (DailySpread, "leach_phospherous_SPREAD", "leach_phosphorus_SPREAD"),
    (EutrophicationTotals, "total_fertilser_soils_EP", "total_fertiliser_soils_PO4e_cml"),
]


class SpellingTestCase(unittest.TestCase):
    def test_source(self):
        hits = []
        for root, _, files in os.walk(SRC):
            for name in files:
                if name.endswith(".py"):
                    path = os.path.join(root, name)
                    with open(path, encoding="utf-8") as fh:
                        hits += [f"{os.path.relpath(path, SRC)}:{n}" for n, line in enumerate(fh, 1)
                                 if MISSPELT.search(line)]
        self.assertEqual(hits, [])

    def test_database_names(self):
        with closing(sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE))) as con:
            names = [row[0] for row in con.execute("SELECT name FROM sqlite_master WHERE type = 'table'")]
            for table in list(names):
                names += [row[1] for row in con.execute(f'PRAGMA table_info("{table}")')]
        self.assertGreater(len(names), 0)
        self.assertEqual([name for name in names if MISSPELT.search(name)], [])

    def test_renamed(self):
        for cls, old, new in RENAMED:
            with self.subTest(name=new):
                self.assertTrue(hasattr(cls, new))
                self.assertFalse(hasattr(cls, old))


if __name__ == "__main__":
    unittest.main()
