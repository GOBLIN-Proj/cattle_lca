"""One energy balance for grass and concentrate (dossier G2, owner 2026-12-19).

The workbook's method (Farm LCA, Milking_cows!M4 and N4): the concentrate fed gives kg fed x dry matter x 18.8 MJ of
gross energy (18.45 in the workbook and until dossier F34, 2026-12-27), of which its digestibility is digestible; the forage supplies the rest of the digestible energy the animal
needs, at the forage's digestibility. The grass behind enteric CH4 and N (Energy.gross_energy_from_grass) and the grass
sent to grassland_production (GrassFeed.dry_matter_from_grass) are then the same grass.
- concentrate dry matter 0.85 (workbook, typed into Milking_cows!M4; primary source pending);
- concentrate digestibility 80% (NID 2026 p. 175; O'Mara 2006), in place of the workbook's 85 (AHDB);
- concentrate protein by cohort re-based on 0.85: 16.1 / 0.85 = 18.9, 15.1 / 0.85 = 17.8% of dry matter.
The numbers are written out here on purpose.
"""
import os
import sqlite3
import sys
import unittest
import warnings

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from forage_protein_test import COHORTS, _herd  # noqa: E402

from cattle_lca.database import DATABASE_FILE, get_local_dir  # noqa: E402
from cattle_lca.lca import Energy, GrassFeed  # noqa: E402
from cattle_lca.resource_manager.cattle_lca_data_manager import LCADataManager  # noqa: E402

DRY_MATTER, DIGESTIBILITY, GE_CONCENTRATE, GE_GRASS, FORAGE_DMD = 0.85, 0.80, 18.8, 18.8, 0.70


def _db():
    return sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE))


def _de_required(e, a):
    return ((e.net_energy_for_maintenance(a) + e.net_energy_for_activity(a) + e.net_energy_for_lactation(a)
             + e.net_energy_for_pregnancy(a)) / e.ratio_of_net_energy_maintenance(a)
            + e.net_energy_for_weight_gain(a) / e.ratio_of_net_energy_growth(a))


class ConcentrateValuesTestCase(unittest.TestCase):
    def test_concentrate_row(self):
        with _db() as con:
            self.assertEqual(con.execute(
                "SELECT con_dry_matter_digestibility, con_digestible_energy, con_crude_protein, "
                "gross_energy_mje_dry_matter, con_co2_e, con_po4_e FROM concentrate_database "
                "WHERE con_type='concentrate'").fetchone(), (85.0, 80.0, 13.8, 18.8, 0.56, 0.00708))

    def test_getters(self):
        dm = LCADataManager("ireland")
        self.assertEqual(dm.get_concentrate_dry_matter("concentrate"), 85.0)
        self.assertEqual(dm.get_concentrate_digestibility("concentrate"), 85.0)  # old name: the same column
        self.assertEqual(dm.get_concentrate_digestible_energy("concentrate"), 80.0)
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter("always")
            self.assertEqual(dm.get_concentrate_digestable_energy("concentrate"), 80.0)
        self.assertTrue(any(issubclass(x.category, DeprecationWarning) for x in w))

    def test_protein_by_cohort_on_the_same_dry_matter(self):
        dm = LCADataManager("ireland")
        self.assertEqual(dm.get_concentrate_crude_protein_by_cohort("dairy_cows"), 18.9)
        self.assertEqual(dm.get_concentrate_crude_protein_by_cohort("suckler_cows"), 17.8)
        with _db() as con:
            rows = con.execute("SELECT crude_protein_as_fed, dry_matter_share, crude_protein "
                               "FROM concentrate_by_cohort").fetchall()
        for as_fed, share, cp in rows:
            self.assertEqual(share, DRY_MATTER)
            self.assertEqual(cp, round(as_fed / share, 1))

    def test_sources_recorded(self):
        with _db() as con:
            note = " ".join(con.execute("SELECT reference, workbook_cell, note FROM row_sources WHERE "
                                        "table_name='concentrate_database' AND row_key='concentrate'").fetchone())
            meta = dict(con.execute("SELECT column_name, description FROM column_metadata "
                                    "WHERE table_name='concentrate_database'").fetchall())
        self.assertIn("p. 175", note)
        self.assertIn("Milking_cows!M4", note)
        self.assertIn("dry matter content", meta["con_dry_matter_digestibility"])


class OneBalanceTestCase(unittest.TestCase):
    def setUp(self):
        self.energy, self.feed, self.herd = Energy("ireland"), GrassFeed("ireland"), _herd()

    def test_grass_makes_up_what_the_concentrate_does_not_supply(self):
        for cohort in COHORTS:
            a = getattr(self.herd, cohort)
            concentrate = a.con_amount * DRY_MATTER * GE_CONCENTRATE
            self.assertAlmostEqual(self.energy.gross_energy_from_concentrate(a), concentrate, 9, cohort)
            grass = (_de_required(self.energy, a) - concentrate * DIGESTIBILITY) / FORAGE_DMD
            self.assertAlmostEqual(self.energy.gross_energy_from_grass(a), grass, 9, cohort)

    def test_both_grass_figures_are_the_same(self):
        for cohort in COHORTS:
            a = getattr(self.herd, cohort)
            self.assertAlmostEqual(self.feed.dry_matter_from_grass(a) * GE_GRASS,
                                   self.energy.gross_energy_from_grass(a), 9, cohort)
            self.assertAlmostEqual(self.energy.total_gross_energy(a), self.energy.gross_energy_from_grass(a)
                                   + self.energy.gross_energy_from_concentrate(a), 9, cohort)

    def test_worked_dairy_cow_2020(self):
        """2.99 kg fed x 0.85 x 18.8 = 47.8 MJ; x 0.80 = 38.3 MJ DE; grass (189.2 - 38.3) / 0.70 = 215.7 MJ,
        / 18.8 = 11.47 kg (46.9, 217.1 and 11.74 before dossier F34)."""
        cow = self.herd.dairy_cows
        self.assertAlmostEqual(self.energy.gross_energy_from_concentrate(cow), 47.83, 2)
        self.assertAlmostEqual(_de_required(self.energy, cow), 189.24, 2)
        self.assertAlmostEqual(self.feed.dry_matter_from_grass(cow), 11.47, 2)
        self.assertAlmostEqual(self.energy.gross_energy_from_concentrate(cow)
                               + self.energy.gross_energy_from_grass(cow), 263.5, 1)

    def test_share_of_concentrate_reads_the_digestibility(self):
        cow = self.herd.dairy_cows
        diet = 0.10 * 80.0 + 0.90 * 70.0
        energy = 0.10 * GE_CONCENTRATE + 0.90 * GE_GRASS
        self.assertAlmostEqual(self.feed.gross_amount_from_con_in_percent(cow, 10.0),
                               _de_required(self.energy, cow) / (diet / 100) / energy * 0.10, 9)


if __name__ == "__main__":
    unittest.main()
