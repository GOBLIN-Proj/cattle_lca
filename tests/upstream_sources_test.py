"""Source of the footprints of making and transporting what a farm buys (`upstream_database`): ecoinvent, with CML factors.

As stated by the author of the Farm LCA workbook, 2026-12-22, and accepted by the owner, 2026-12-27. The edition is known
for electricity (3.9) and concentrate (3.6) only. No row was checked against ecoinvent itself. No value changes.

Nine rows do not look like ecoinvent entries. They are recorded as expert judgement until the author of the workbook says
where they come from (owner, 2026-12-27). The calculation reads none of them.
"""
import os
import sqlite3
import unittest

from cattle_lca.database import DATABASE_FILE, get_local_dir

EXPERT_JUDGEMENT = {
    "concentrate_feed_iluc", "sbme_iluc", "palm_oil_iluc", "maize_iluc_factor",
    "biodiesel_trans_and_process", "ww_bioethanol_trans_and_process", "sb_bioethanol_trans_and_process",
    "landfill_waste", "pig_slurry_per_kg_n_excreted",
}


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

    def test_rows_that_do_not_look_like_ecoinvent(self):
        self.assertLessEqual(EXPERT_JUDGEMENT, set(self.rows))
        for key in EXPERT_JUDGEMENT:
            r = self.rows[key]
            self.assertEqual((r["status"], r["source_id"]), ("expert_judgement", "farm_lca_workbook"), key)
            self.assertIn("to be confirmed", r["note"], key)

    def test_every_other_row_is_marked_ecoinvent(self):
        self.assertEqual(set(self.rows), self.types)
        special = {"electricity_consumed": "ecoinvent39", "concentrate_feed": "ecoinvent36"}
        for key, r in self.rows.items():
            if key in EXPERT_JUDGEMENT:
                continue
            self.assertEqual((r["status"], r["source_id"]), ("literature", special.get(key, "ecoinvent")), key)

    def test_it_says_that_it_was_not_checked(self):
        s = self.sources["ecoinvent"]
        self.assertEqual(s["edition"], "not given")
        self.assertIn("not checked against ecoinvent itself", s["note"])
        self.assertIn("author of the Farm LCA workbook", s["note"])


if __name__ == "__main__":
    unittest.main()
