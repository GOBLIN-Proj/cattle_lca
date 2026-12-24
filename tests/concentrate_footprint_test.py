"""CO2e of producing concentrate: 0.56 kg per kg as fed, ecoinvent 3.6; was 0.577, with no source (dossier F3)."""
import os
import sqlite3
import unittest
from types import SimpleNamespace

from cattle_lca.database import DATABASE_FILE, get_local_dir
from cattle_lca.lca import Upstream


class ConcentrateFootprintTestCase(unittest.TestCase):
    def setUp(self):
        self.con = sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE))
        self.con.row_factory = sqlite3.Row

    def tearDown(self):
        self.con.close()

    def test_both_tables_hold_the_same_value(self):
        feed = self.con.execute("SELECT * FROM concentrate_database WHERE con_type='concentrate'").fetchone()
        upstream = self.con.execute("SELECT * FROM upstream_database WHERE upstream_type='concentrate_feed'").fetchone()
        self.assertEqual((feed["con_co2_e"], feed["con_po4_e"]), (0.56, 0.00708))
        self.assertEqual((upstream["upstream_kg_co2e"], upstream["upstream_kg_po4e"]), (0.56, 0.00708))

    def test_source_is_ecoinvent(self):
        row = self.con.execute("SELECT * FROM row_sources WHERE row_key='concentrate_feed'").fetchone()
        self.assertEqual((row["status"], row["source_id"]), ("literature", "ecoinvent36"))
        self.assertIn("ecoinvent 3.6", self.con.execute(
            "SELECT reference FROM row_sources WHERE table_name='concentrate_database' AND row_key='concentrate'").fetchone()[0])
        self.assertEqual(self.con.execute("SELECT edition FROM sources WHERE source_id='ecoinvent36'").fetchone()[0], "3.6")

    def test_kg_fed_times_footprint(self):
        herd = SimpleNamespace(dairy_cows=SimpleNamespace(pop=2, con_amount=3.0, con_type="concentrate"))
        self.assertAlmostEqual(Upstream("ireland").co2_from_concentrate_production(herd), 2 * 3.0 * 0.56 * 365)


if __name__ == "__main__":
    unittest.main()
