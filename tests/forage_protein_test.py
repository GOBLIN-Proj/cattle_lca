"""Protein of the forage: grazed grass outdoors, silage indoors (dossier A2, owner 2026-12-17).

The protein values are Teagasc's, in their own table (feed_nutrition). Silage is an optional input, like milk_fat; blank
or missing means average grass silage. Protein sets the N eaten, so the N excreted and what follows from it. The feed
eaten, the methane and the production of the concentrate must not move. The numbers are written out here on purpose.
"""
import math
import os
import sqlite3
import sys
import unittest
from unittest import mock

import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "golden"))
import harness  # noqa: E402

from cattle_lca.database import DATABASE_FILE, get_local_dir  # noqa: E402
from cattle_lca.lca import Energy  # noqa: E402
from cattle_lca.resource_manager.cattle_lca_data_manager import LCADataManager  # noqa: E402
from cattle_lca.resource_manager.models import load_livestock_data  # noqa: E402

INPUTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "golden", "inputs", "national_2020_animals.csv")
GRAZED = 18.0
SILAGES = {"average_grass_silage": 12.0, "good_grass_silage": 14.0, "maize_silage": 8.0, "red_clover_silage": 15.0,
           "whole_crop_wheat_silage": 9.0}

GE_PER_KG_DM, PROTEIN_TO_N = 18.8, 6.25
DAIRY_CONCENTRATE = {"dairy_cows", "DxD_heifers_less_2_yr", "DxD_heifers_more_2_yr", "DxD_calves_f"}


def concentrate_protein(animal):
    """Concentrate protein, % of dry matter: dairy 17.9, beef 16.8 (concentrate_protein_test; owner 2026-12-18)."""
    return 17.9 if animal.cohort in DAIRY_CONCENTRATE else 16.8
COHORTS = ["dairy_cows", "suckler_cows", "bulls", "DxD_calves_f", "DxB_heifers_less_2_yr", "BxB_steers_more_2_yr"]

# Teagasc, Nutritional Characteristics of Feed Ingredients for Ruminants: protein %, UFL, UFV, PDI g/kg, NDF %
TEAGASC = {
    "grazed_grass": (18, 1.03, 1.01, 103, 35), "grass_white_clover": (19, 1.05, None, 105, 32),
    "good_grass_silage": (14, 0.86, 0.83, 77, 45), "average_grass_silage": (12, 0.76, 0.71, 66, 50),
    "maize_silage": (8, 0.88, 0.82, 70, 41), "red_clover_silage": (15, 0.85, 0.81, 82, 40),
    "whole_crop_wheat_silage": (9, 0.80, 0.75, 76, 55), "hay": (10, 0.68, 0.60, 75, 66),
    "barley_straw": (4, 0.45, 0.35, 46, 80), "brewers_grains": (25, 0.92, 0.84, 189, 53),
    "fodder_beet": (8, 1.12, 1.14, 88, 15), "potatoes": (11, 1.20, 1.22, 103, 16),
    "barley": (11, 1.16, 1.15, 103, 17), "feed_wheat": (11, 1.16, 1.15, 107, 9), "feed_oats": (11, 1.03, 1.15, 85, 34),
    "cereal_rye": (11, 1.02, None, 101, 14), "field_beans": (28, 1.18, 1.18, 102, 20),
    "maize_meal": (10, 1.22, 1.21, 120, 13), "soybean_meal": (55, 1.18, 1.17, 270, 6),
    "rapeseed_meal": (39, 1.05, 0.98, 151, 38), "distillers_grains": (29, 1.16, 1.13, 134, 34),
    "maize_gluten": (23, 1.04, 0.98, 125, 47), "beet_pulp": (10, 1.14, 1.04, 110, 55),
    "soya_hulls": (11, 1.05, 1.01, 105, 70), "palm_kernel": (16, 0.95, 0.85, 140, 80),
    "wheat_feed": (18, 0.87, 0.80, 90, 43),
}


def _herd(**columns):
    df = pd.read_csv(INPUTS, index_col=0, float_precision="round_trip")
    df = df[df.cohort.isin(COHORTS)].copy()
    for name, value in columns.items():
        df[name] = value
    return list(load_livestock_data(df).values())[0]["animals"]


class ForageProteinTestCase(unittest.TestCase):
    def setUp(self):
        self.energy = Energy("ireland")

    def _n_intake(self, animal, outdoors, indoors):
        """N eaten (kg a year) with these protein contents, worked out here by NID 2026 Eq 10.32."""
        e = self.energy
        share = (animal.t_indoors + animal.t_stabled) / 24
        forage = e.gross_energy_from_grass(animal) * 365 / GE_PER_KG_DM
        concentrate = e.gross_energy_from_concentrate(animal) * 365 / GE_PER_KG_DM
        protein = forage * (1 - share) * outdoors + forage * share * indoors \
            + concentrate * concentrate_protein(animal)
        return protein / 100 / PROTEIN_TO_N

    def _check(self, herd, outdoors, indoors):
        for cohort in COHORTS:
            a = getattr(herd, cohort)
            with self.subTest(cohort=cohort):
                got, expected = self.energy.n_intake_per_year(a), self._n_intake(a, outdoors, indoors)
                self.assertTrue(math.isclose(got, expected, rel_tol=1e-12), f"{got} != {expected}")

    def test_default_is_grazed_grass_outdoors_and_average_silage_indoors(self):
        self._check(_herd(), GRAZED, SILAGES["average_grass_silage"])

    def test_each_silage_can_be_named(self):
        for name, protein in SILAGES.items():
            self._check(_herd(silage=name), GRAZED, protein)

    def test_a_blank_silage_uses_the_default(self):
        for blank in (float("nan"), None, "", " ", pd.NA):
            with self.subTest(blank=repr(blank)):
                self._check(_herd(silage=blank), GRAZED, SILAGES["average_grass_silage"])

    def test_other_forages_keep_their_own_protein_all_year(self):
        own = LCADataManager("ireland").get_grass_crude_protein("average")
        self._check(_herd(forage="average"), own, own)
        self._check(_herd(forage="Cynodon"), 12.97, 12.97)

    def test_other_forages_take_a_silage_that_is_named(self):
        self._check(_herd(forage="Cynodon", silage="maize_silage"), 12.97, SILAGES["maize_silage"])

    def test_an_unknown_silage_stops_with_the_names_that_can_be_used(self):
        # a feed of the table that is not a silage, a misspelling, and a protein content typed by mistake
        for wrong in ("barley", "hay", "good_silage", 14):
            for forage in ("irish_grass", "average"):
                with self.subTest(silage=wrong, forage=forage):
                    with self.assertRaises(KeyError) as e:
                        self.energy.n_intake_per_year(_herd(silage=wrong, forage=forage).dairy_cows)
                    for name in SILAGES:
                        self.assertIn(name, str(e.exception))

    def test_all_year_outdoors_or_indoors(self):
        out = _herd(t_outdoors=24, t_indoors=0, t_stabled=0)
        self._check(out, GRAZED, 0)
        housed = _herd(t_outdoors=0, t_indoors=20, t_stabled=4)   # hours in the stable count as indoors
        self._check(housed, 0, SILAGES["average_grass_silage"])

    def test_worked_dairy_cow_2020(self):
        self.assertAlmostEqual(self.energy.n_excretion_per_year(_herd().dairy_cows), 106.09, 2)
        good = _herd(silage="good_grass_silage").dairy_cows
        self.assertAlmostEqual(self.energy.n_excretion_per_year(good), 112.28, 2)

    def test_the_average_forage_did_not_move(self):
        # the mean of grass_database, the default forage: the Teagasc feeds are not in it
        self.assertAlmostEqual(LCADataManager("ireland").get_grass_crude_protein("average"), 13.56, 2)


# every total that follows from the N (and P) excreted; nothing else may move with the protein of the forage
MOVES_WITH_PROTEIN = {
    ("AirQualityTotals", "total_grazing_soils_NH3_AQ"),
    ("AirQualityTotals", "total_manure_NH3_AQ"),
    ("ClimateChangeTotals", "N2O_total_PRP_N2O_direct"),
    ("ClimateChangeTotals", "N2O_total_PRP_N2O_indirect"),
    ("ClimateChangeTotals", "Total_N2O_Spreading"),
    ("ClimateChangeTotals", "Total_N2O_Spreading_direct"),
    ("ClimateChangeTotals", "Total_N2O_Spreading_indirect"),
    ("ClimateChangeTotals", "Total_storage_N2O"),
    ("ClimateChangeTotals", "Total_storage_N2O_direct"),
    ("ClimateChangeTotals", "Total_storage_N2O_indirect"),
    ("EutrophicationTotals", "grazing_soils_P_LEACH_EP"),
    ("EutrophicationTotals", "grazing_soils_P_LEACH_PO4e_cml"),
    ("EutrophicationTotals", "total_grazing_soils_EP"),
    ("EutrophicationTotals", "total_grazing_soils_NH3_and_LEACH_EP"),
    ("EutrophicationTotals", "total_grazing_soils_NH3_and_LEACH_PO4e_cml"),
    ("EutrophicationTotals", "total_grazing_soils_N_leach"),
    ("EutrophicationTotals", "total_grazing_soils_PO4e_cml"),
    ("EutrophicationTotals", "total_grazing_soils_P_leach"),
    ("EutrophicationTotals", "total_grazing_soils_eutrophication_freshwater_ef31"),
    ("EutrophicationTotals", "total_grazing_soils_eutrophication_marine_ef31"),
    ("EutrophicationTotals", "total_grazing_soils_eutrophication_terrestrial_ef31"),
    ("EutrophicationTotals", "total_manure_NH3_EP"),
    ("EutrophicationTotals", "total_manure_NH3_PO4e_cml"),
    ("EutrophicationTotals", "total_manure_eutrophication_marine_ef31"),
    ("EutrophicationTotals", "total_manure_eutrophication_terrestrial_ef31"),
}
MUST_NOT_MOVE = {
    ("ClimateChangeTotals", "CH4_enteric_ch4"), ("ClimateChangeTotals", "CH4_manure_management"),
    ("ClimateChangeTotals", "co2_from_concentrate_production"),
    ("EutrophicationTotals", "po4_from_concentrate_production"),
}
COHORT_MUST_NOT_MOVE = {
    ("GrassFeed", "dry_matter_from_grass"), ("GrassFeed", "ch4_emissions_factor"), ("Energy", "total_gross_energy"),
    ("Energy", "gross_energy_from_grass"), ("Energy", "gross_energy_from_concentrate"),
    ("Energy", "volatile_solids_per_day"), ("Energy", "n_retention_per_year"), ("StorageStage", "CH4_STORAGE"),
    ("GrazingStage", "ch4_emissions_for_grazing"),
}


class NothingElseMovesTestCase(unittest.TestCase):
    """National 2020 herd with the forage protein of before this change (18.5% all year) against now."""

    @classmethod
    def setUpClass(cls):
        cls.now = harness.compute("national_2020")
        with mock.patch.object(LCADataManager, "get_grass_crude_protein", lambda self, forage: 18.5), \
                mock.patch.object(LCADataManager, "get_indoor_forage_crude_protein",
                                  lambda self, forage, silage=None: 18.5):
            cls.before = harness.compute("national_2020")

    def test_only_what_follows_from_n_excreted_moves(self):
        moved = {(b[1], b[2]) for b, n in zip(self.before[0], self.now[0]) if b != n}
        self.assertEqual(moved, MOVES_WITH_PROTEIN)

    def test_concentrate_production_and_methane_stay(self):
        totals = {(r[1], r[2]): r[3] for r in self.now[0]}
        before = {(r[1], r[2]): r[3] for r in self.before[0]}
        for key in MUST_NOT_MOVE:
            with self.subTest(total=key):
                self.assertNotEqual(float(totals[key]), 0)   # a total of 0 would prove nothing
                self.assertEqual(totals[key], before[key])

    def test_feed_eaten_and_methane_of_every_cohort_stay(self):
        seen = set()
        for b, n in zip(self.before[1], self.now[1]):
            if (b[2], b[3]) in COHORT_MUST_NOT_MOVE:
                seen.add((b[2], b[3]))
                self.assertEqual(b, n)
        self.assertEqual(seen, COHORT_MUST_NOT_MOVE)


class FeedNutritionDatabaseTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        con = sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE))
        con.row_factory = sqlite3.Row
        cls.rows = {r["feed"]: dict(r) for r in con.execute("SELECT * FROM feed_nutrition")}
        cls.meta = {r["column_name"]: dict(r) for r in con.execute(
            "SELECT * FROM column_metadata WHERE table_name='feed_nutrition'")}
        cls.irish_grass = con.execute("SELECT note FROM row_sources WHERE row_key='irish_grass'").fetchone()[0]
        con.close()

    def test_all_26_teagasc_feeds(self):
        got = {f: tuple(r[c] for c in ("crude_protein", "ufl", "ufv", "pdi", "neutral_detergent_fibre"))
               for f, r in self.rows.items()}
        self.assertEqual(got, TEAGASC)
        groups = [r["feed_group"] for r in self.rows.values()]
        self.assertEqual((groups.count("forage"), groups.count("concentrate_ingredient")), (12, 14))

    def test_silages_the_default_and_the_grazed_grass(self):
        self.assertEqual({f for f, r in self.rows.items() if r["is_silage"]}, set(SILAGES))
        self.assertEqual([f for f, r in self.rows.items() if r["is_default_silage"]], ["average_grass_silage"])
        self.assertEqual({f: r["grazed_as_forage"] for f, r in self.rows.items() if r["grazed_as_forage"]},
                         {"grazed_grass": "irish_grass"})

    def test_sources(self):
        for feed, r in self.rows.items():
            self.assertEqual((r["status"], r["source_id"]), ("literature", "teagasc_feeds"), feed)
            self.assertTrue(r["reference"], feed)
        for column in ("crude_protein", "ufl", "ufv", "pdi", "neutral_detergent_fibre"):
            self.assertEqual(self.meta[column]["check_result"], "current", column)

    def test_the_old_irish_grass_protein_is_marked_as_not_used(self):
        self.assertIn("not used since 0.4.0", self.irish_grass)


if __name__ == "__main__":
    unittest.main()
