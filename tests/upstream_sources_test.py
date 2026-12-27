"""Source of the footprints of making and transporting what a farm buys (`upstream_database`): ecoinvent, with CML factors.

As stated by the author of the Farm LCA workbook, 2026-12-22, and accepted by the owner, 2026-12-27. The edition is known
for electricity (3.9) and concentrate (3.6) only. No row was checked against ecoinvent itself. No value changes.
"""
import os
import sqlite3
import unittest

from cattle_lca.database import DATABASE_FILE, get_local_dir


class UpstreamSourcesTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        con = sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE))
        con.row_factory = sqlite3.Row
        cls.rows = {r["row_key"]: dict(r) for r in con.execute(
            "SELECT * FROM row_sources WHERE table_name='upstream_database'")}
        cls.types = {r[0] for r in con.execute("SELECT upstream_type FROM upstream_database")}
        cls.sources = {r["source_id"]: dict(r) for r in con.execute("SELECT * FROM sources")}
        con.close()

    def test_every_row_is_marked_ecoinvent(self):
        self.assertEqual(set(self.rows), self.types)
        special = {"electricity_consumed": "ecoinvent39", "concentrate_feed": "ecoinvent36"}
        for key, r in self.rows.items():
            self.assertEqual((r["status"], r["source_id"]), ("literature", special.get(key, "ecoinvent")), key)

    def test_it_says_that_it_was_not_checked(self):
        s = self.sources["ecoinvent"]
        self.assertEqual(s["edition"], "not given")
        self.assertIn("not checked against ecoinvent itself", s["note"])
        self.assertIn("author of the Farm LCA workbook", s["note"])


if __name__ == "__main__":
    unittest.main()
