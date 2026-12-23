"""Phosphorus excreted: the statutory rate per animal, not N x 1.8/5 (dossier A2, owner 2026-12-18).

The bug: P was N excreted x 1.8/5 = 0.36, and every output then treated it as elemental P (kg P, x 3.06 to PO4e, x 1.0
to EF 3.1 P eq). But 1.8 kg per 5 kg N is P2O5: cattle slurry holds 5.0 kg N and 0.8 kg P per m3 (S.I. 605/2017,
Schedule 2 Table 7), and 0.8 kg P = 1.83 kg P2O5. A dairy cow excreted 38.2 kg "P" a year.

Now: kg P per head per year from the Nitrates Regulations, Schedule 2 Table 6 "Annual nutrient excretion rates for
livestock" as substituted by S.I. 42/2025 (Article 10). P reaches pasture for the share of time outdoors and the field
for the share indoors; unlike N, it is not lost in the house or store. The numbers are written out here on purpose.
"""
import os
import sqlite3
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from concentrate_protein_test import CATTLE  # noqa: E402
from forage_protein_test import _herd, harness  # noqa: E402

import cattle_lca.lca as L  # noqa: E402
from cattle_lca.database import DATABASE_FILE, get_local_dir  # noqa: E402
from cattle_lca.lca import DailySpread, Energy, GrazingStage  # noqa: E402

FRAC_P_LEACH, MILK_KG_PER_LITRE = 0.03, 1.033
# S.I. 42/2025, Table 6, kg P per head per year
STATUTE = {"suckler_cows": 10, "bulls": 10}  # bulls: "Cattle > 2 years" (the table has no line for bulls)
for breed in ("DxD", "DxB", "BxB"):
    for sex in "mf":
        STATUTE[f"{breed}_calves_{sex}"] = 0.1 + 2.8  # calf 0-90 days 0.1, then 2.8 for the rest of the first year
    STATUTE[f"{breed}_heifers_less_2_yr"] = 8  # female 1-2 years
    STATUTE[f"{breed}_steers_less_2_yr"] = 9  # male 1-2 years
    STATUTE[f"{breed}_heifers_more_2_yr"] = STATUTE[f"{breed}_steers_more_2_yr"] = 10  # cattle > 2 years
DAIRY_BANDS = [(4000, 12), (4499.9, 12), (4500, 13.6), (6500, 13.6), (6500.1, 15.8), (8000, 15.8)]  # kg milk a year

P_OUTPUTS = {  # the totals that follow from P leached from animals; nothing else may move
    ("EutrophicationTotals", "total_grazing_soils_P_leach"),
    ("EutrophicationTotals", "grazing_soils_P_LEACH_EP"),
    ("EutrophicationTotals", "grazing_soils_P_LEACH_PO4e_cml"),
    ("EutrophicationTotals", "total_grazing_soils_EP"),
    ("EutrophicationTotals", "total_grazing_soils_PO4e_cml"),
    ("EutrophicationTotals", "total_grazing_soils_eutrophication_freshwater_ef31"),
}


def _old_p(n_excreted):
    return n_excreted * 1.8 / 5 * FRAC_P_LEACH


def old_grazing(self, animal):
    return _old_p(self.net_excretion_GRAZING(animal))


def old_spread(self, animal):
    return _old_p(self.net_excretion_SPREAD(animal))


def _milk(kg_a_year):
    return kg_a_year / 365 / MILK_KG_PER_LITRE  # daily_milk is in litres


class StatutoryRateTestCase(unittest.TestCase):
    def setUp(self):
        self.energy = Energy("ireland")

    def test_every_cattle_cohort_has_the_statutory_rate(self):
        herd = _herd()
        self.assertEqual(set(STATUTE) | {"dairy_cows"}, CATTLE)
        for cohort in ("suckler_cows", "bulls", "DxD_calves_f", "DxB_heifers_less_2_yr", "BxB_steers_more_2_yr"):
            self.assertAlmostEqual(self.energy.p_excretion_per_year(getattr(herd, cohort)), STATUTE[cohort], 9, cohort)
        with sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE)) as con:
            rows = con.execute("SELECT cohort, p_excreted, status, source_id FROM p_excretion_by_cohort "
                               "WHERE ef_country='ireland' AND cohort != 'dairy_cows'").fetchall()
        self.assertEqual({r[0]: r[1] for r in rows}, {c: round(v, 1) for c, v in STATUTE.items()})
        self.assertEqual({(r[2], r[3]) for r in rows}, {("literature", "si_42_2025")})

    def test_dairy_cow_band_follows_her_milk(self):
        for kg, p in DAIRY_BANDS:
            cow = _herd(daily_milk=_milk(kg)).dairy_cows
            self.assertEqual(self.energy.p_excretion_per_year(cow), p, kg)

    def test_worked_dairy_cow_2020(self):
        """5,638 kg milk = band 2, 13.6 kg P (it was 106.1 kg N x 0.36 = 38.2). Outdoors 56.6% of the time."""
        cow = _herd().dairy_cows
        self.assertAlmostEqual(cow.daily_milk * 365 * MILK_KG_PER_LITRE, 5638, 0)
        self.assertEqual(self.energy.p_excretion_per_year(cow), 13.6)
        self.assertAlmostEqual(GrazingStage("ireland").PLeach_GRAZING(cow), 13.6 * 13.5890411 / 24 * 0.03, 9)
        self.assertAlmostEqual(DailySpread("ireland").leach_phospherous_SPREAD(cow), 13.6 * 10.4109589 / 24 * 0.03, 9)
        self.assertAlmostEqual(GrazingStage("ireland").PLeach_GRAZING(cow), 0.2310, 4)
        self.assertAlmostEqual(DailySpread("ireland").leach_phospherous_SPREAD(cow), 0.1770, 4)

    def test_p_does_not_move_with_the_diet(self):
        cow = _herd().dairy_cows
        g, s = GrazingStage("ireland").PLeach_GRAZING(cow), DailySpread("ireland").leach_phospherous_SPREAD(cow)
        with mock.patch.object(Energy, "_concentrate_crude_protein", lambda self, animal: 25.0):
            self.assertEqual(GrazingStage("ireland").PLeach_GRAZING(cow), g)
            self.assertEqual(DailySpread("ireland").leach_phospherous_SPREAD(cow), s)

    def test_old_ratio_is_kept_but_not_used(self):
        with sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE)) as con:
            self.assertEqual(con.execute("SELECT ef_p_per_n_excreted FROM emissions_factors_database "
                                         "WHERE ef_country='ireland'").fetchone()[0], 0.36)
            note = con.execute("SELECT note FROM column_metadata WHERE table_name='emissions_factors_database' "
                               "AND column_name='ef_p_per_n_excreted'").fetchone()[0]
        self.assertIn("P2O5", note)
        self.assertIn("not used", note.lower())


class NationalTestCase(unittest.TestCase):
    """National 2020 herd, N x 1.8/5 against the statutory rates."""

    @classmethod
    def setUpClass(cls):
        cls.now = harness.compute("national_2020")
        with mock.patch.object(L.GrazingStage, "PLeach_GRAZING", old_grazing), \
                mock.patch.object(L.DailySpread, "leach_phospherous_SPREAD", old_spread):
            cls.before = harness.compute("national_2020")

    def _total(self, run, name):
        return [float(r[-1]) for r in run[0] if r[2] == name][0] / 1e6

    def test_only_p_outputs_move(self):
        moved = {(b[1], b[2]) for b, n in zip(self.before[0], self.now[0]) if b != n}
        self.assertEqual(moved, P_OUTPUTS)

    def test_p_leached_and_po4e(self):
        """P leached 4.31 -> 1.69 kt; as PO4e (CML) 13.19 -> 5.16 kt; animal soils 47.39 -> 39.36 kt PO4e. The old rule moved
        with N, so its figures are those at dossier F28 (4.39, 13.42, 48.38 when cbce1d2 was committed)."""
        for name, before, now in (("total_grazing_soils_P_leach", 4.309, 1.685),
                                  ("grazing_soils_P_LEACH_PO4e_cml", 13.185, 5.157),
                                  ("total_grazing_soils_PO4e_cml", 47.393, 39.365)):
            self.assertAlmostEqual(self._total(self.before, name), before, 3, name)
            self.assertAlmostEqual(self._total(self.now, name), now, 3, name)


if __name__ == "__main__":
    unittest.main()
