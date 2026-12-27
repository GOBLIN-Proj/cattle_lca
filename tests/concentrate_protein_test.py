"""Protein of the concentrate by type of animal (dossier A2, owner 2026-12-18).

Dairy cows, dairy-bred heifers and dairy-bred heifer calves eat dairy concentrate; every other animal, dairy-bred bull
calves included ("they all go to beef"), eats beef concentrate. Both figures are given as fed and turned into dry matter
with the 85% the code uses to turn kg fed into dry matter (workbook Milking_cows!M4; 90% until dossier G2, 2026-12-19):
- dairy: 16.1% as fed, the inventory's figure for 2020 (NID 2026 Annex 3.3 Table 3.3.J (i)), 18.9% of dry matter;
- beef: 15.1% as fed (IGFA, beef rations, 2023 and 2024), 17.8% of dry matter.
Applies when con_type is "concentrate", the name every consumer sends; any other name keeps its own row. The numbers are
written out here on purpose. Only the N excreted and what follows from it may move.
"""
import os
import sqlite3
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from forage_protein_test import (COHORT_MUST_NOT_MOVE, MOVES_WITH_PROTEIN, MUST_NOT_MOVE, _herd,  # noqa: E402
                                 harness)

from cattle_lca.database import DATABASE_FILE, get_local_dir  # noqa: E402
from cattle_lca.lca import Energy  # noqa: E402
from cattle_lca.resource_manager.cattle_lca_data_manager import LCADataManager  # noqa: E402

DRY_MATTER = 0.85
DAIRY = {"dairy_cows", "DxD_heifers_less_2_yr", "DxD_heifers_more_2_yr", "DxD_calves_f"}
CATTLE = {"dairy_cows", "suckler_cows", "bulls"} | {f"{b}_calves_{s}" for b in ("DxD", "DxB", "BxB") for s in "mf"} | {
    f"{b}_{a}_{g}_2_yr" for b in ("DxD", "DxB", "BxB") for a in ("heifers", "steers") for g in ("less", "more")}


def _db():
    return sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE))


class ConcentrateByCohortTestCase(unittest.TestCase):
    def test_every_cattle_cohort_has_its_concentrate(self):
        dm = LCADataManager("ireland")
        self.assertEqual(len(CATTLE), 21)
        for cohort in CATTLE:
            expected = round(16.1 / DRY_MATTER, 1) if cohort in DAIRY else round(15.1 / DRY_MATTER, 1)
            self.assertEqual(dm.get_concentrate_crude_protein_by_cohort(cohort), expected, cohort)
        self.assertEqual((round(16.1 / DRY_MATTER, 1), round(15.1 / DRY_MATTER, 1)), (18.9, 17.8))
        self.assertEqual(dm.get_concentrate_crude_protein_by_cohort("DxD_calves_m"), 17.8)

    def test_table_converts_with_the_dry_matter_the_code_uses(self):
        dm = LCADataManager("ireland")
        with _db() as con:
            rows = con.execute("SELECT cohort, concentrate, crude_protein_as_fed, dry_matter_share, crude_protein, "
                               "status, source_id FROM concentrate_by_cohort WHERE ef_country='ireland'").fetchall()
        self.assertEqual({r[0] for r in rows}, CATTLE)
        for cohort, name, as_fed, share, cp, status, source in rows:
            self.assertAlmostEqual(share * 100, dm.get_concentrate_dry_matter("concentrate"), 12)
            self.assertEqual(cp, round(as_fed / share, 1))
            self.assertEqual((name, as_fed, status, source),
                             ("dairy_concentrate", 16.1, "inventory", "nid2026") if cohort in DAIRY else
                             ("beef_concentrate", 15.1, "literature", "igfa_ration_protein"), cohort)

    def test_sources_are_recorded(self):
        with _db() as con:
            urls = dict(con.execute("SELECT source_id, url FROM sources WHERE source_id IN "
                                    "('igfa_ration_protein', 'teagasc_concentrate_protein')").fetchall())
        self.assertEqual(urls["igfa_ration_protein"], "https://igfa.ie/sustainability/")
        self.assertIn("teagasc.ie", urls["teagasc_concentrate_protein"])

    def test_worked_cows_2020(self):
        """Dairy cow: about 929 kg concentrate dry matter a year, 28.1 kg N at 18.9% (as at 17.9% on 90% dry matter). Suckler cow: beef."""
        energy, herd = Energy("ireland"), _herd()
        cow = herd.dairy_cows
        self.assertAlmostEqual(energy.gross_energy_from_concentrate(cow) * 365 / 18.8 * 0.189 / 6.25, 28.08, 2)
        self.assertAlmostEqual(energy.n_excretion_per_year(cow), 100.05, 2)
        self.assertAlmostEqual(energy.n_excretion_per_year(herd.suckler_cows), 73.08, 2)

    def test_another_concentrate_name_keeps_its_own_protein(self):
        energy = Energy("ireland")
        cow = _herd(con_type="Soybean").dairy_cows
        self.assertEqual(energy._concentrate_crude_protein(cow), 53.5)
        self.assertEqual(energy._concentrate_crude_protein(_herd().dairy_cows), 18.9)

    def test_concentrate_table_untouched(self):
        """Production of the concentrate, its protein row and the average of its protein stay as they were. Dry matter 85 and
        digestibility 80 since dossier G2 (2026-12-19), gross energy 18.8 since F34 (2026-12-27)."""
        with _db() as con:
            self.assertEqual(con.execute(
                "SELECT con_dry_matter_digestibility, con_digestible_energy, con_crude_protein, "
                "gross_energy_mje_dry_matter, con_co2_e, con_po4_e FROM concentrate_database "
                "WHERE con_type='concentrate'").fetchone(), (85.0, 80.0, 13.8, 18.8, 0.56, 0.00708))
        self.assertAlmostEqual(LCADataManager("ireland").get_concentrate_crude_protein("average"), 15.2708, 4)


class NothingElseMovesTestCase(unittest.TestCase):
    """National 2020 herd at the former 13.8% for all cattle against now."""

    @classmethod
    def setUpClass(cls):
        cls.now = harness.compute("national_2020")
        with mock.patch.object(Energy, "_concentrate_crude_protein", lambda self, animal: 13.8):
            cls.before = harness.compute("national_2020")

    def test_only_what_follows_from_n_excreted_moves(self):
        moved = {(b[1], b[2]) for b, n in zip(self.before[0], self.now[0]) if b != n}
        self.assertEqual(moved, MOVES_WITH_PROTEIN)
        self.assertFalse(moved & MUST_NOT_MOVE)

    def test_feed_eaten_and_methane_of_every_cohort_stay(self):
        moved = {(b[2], b[3]) for b, n in zip(self.before[1], self.now[1]) if b != n}
        self.assertFalse(moved & COHORT_MUST_NOT_MOVE)


if __name__ == "__main__":
    unittest.main()
