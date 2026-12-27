"""One gross energy per kg of dry matter for the whole diet, 18.8 MJ (dossier F34, owner 2026-12-27).

NID 2026 Annex 3.3.E, Eq 10.32, p. 365: "18.8 = conversion factor for dietary GE per kg of dry matter" (O'Mara, 2006).
It turns the concentrate eaten into energy, the energy left for grass into grass eaten, and the energy eaten back into
dry matter for its protein. Until then concentrate had 18.45 and grass 18.5, so a kg of concentrate was counted as
0.981 kg for its protein. The numbers are written out here on purpose.
"""
import os
import sqlite3
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from forage_protein_test import COHORTS, _herd  # noqa: E402

from cattle_lca.database import DATABASE_FILE, get_local_dir  # noqa: E402
from cattle_lca.lca import Energy, GrassFeed  # noqa: E402
from cattle_lca.resource_manager.cattle_lca_data_manager import LCADataManager  # noqa: E402

GE_PER_KG_DM = 18.8


class OneGrossEnergyTestCase(unittest.TestCase):
    def test_concentrate_grass_and_n_intake_have_the_same_value(self):
        dm = LCADataManager("ireland")
        self.assertEqual(dm.get_con_dry_matter_gross_energy("concentrate"), GE_PER_KG_DM)
        self.assertEqual(dm.get_grass_dry_matter_gross_energy("irish_grass"), GE_PER_KG_DM)
        self.assertEqual(dm.get_nex_gross_energy_per_kg_dm(), GE_PER_KG_DM)

    def test_protein_is_counted_on_the_feed_eaten(self):
        """N eaten = kg of dry matter eaten x its protein / 6.25, with the kg fed and the kg of grass sent downstream."""
        energy, feed, herd = Energy("ireland"), GrassFeed("ireland"), _herd()
        for cohort in COHORTS:
            a = getattr(herd, cohort)
            concentrate = a.con_amount * 0.85 * energy._concentrate_crude_protein(a)
            grass = feed.dry_matter_from_grass(a) * energy._forage_crude_protein(a)
            self.assertAlmostEqual(energy.n_intake_per_year(a), (concentrate + grass) / 100 / 6.25 * 365, 9, cohort)

    def test_other_feeds_keep_their_own_value(self):
        dm = LCADataManager("ireland")
        self.assertEqual(dm.get_con_dry_matter_gross_energy("Soybean"), 19.7)
        self.assertEqual(dm.get_grass_dry_matter_gross_energy("Vicia"), 18.5)
        self.assertAlmostEqual(dm.get_grass_dry_matter_gross_energy("average"), 18.1864, 4)  # 18.1727 before

    def test_source_is_recorded(self):
        with sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE)) as con:
            for table, key in (("concentrate_database", "concentrate"), ("grass_database", "irish_grass")):
                note = " ".join(con.execute("SELECT reference, note FROM row_sources WHERE table_name=? AND row_key=?",
                                            (table, key)).fetchone())
                self.assertIn("Eq 10.32", note, key)
                self.assertIn("18.8", note, key)


if __name__ == "__main__":
    unittest.main()
