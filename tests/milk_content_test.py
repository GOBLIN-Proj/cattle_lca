"""Milk fat and milk protein: an optional input each, with a default per type of cow (dossier D3, owner 2026-12-17).

Fat sets the energy the cow needs for her milk (IPCC Eq 10.8: 1.47 + 0.40 x fat %), so how much she eats. Protein sets
the N that leaves in the milk (NID 2026 Eq 10.33). The numbers are written out here on purpose.
"""
import math
import os
import sqlite3
import unittest

import pandas as pd

from cattle_lca.database import DATABASE_FILE, get_local_dir
from cattle_lca.lca import Energy, GrassFeed
from cattle_lca.resource_manager.cattle_lca_data_manager import LCADataManager
from cattle_lca.resource_manager.models import load_livestock_data

INPUTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "golden", "inputs", "national_2020_animals.csv")
MILK_DENSITY = 1.033
# dairy: NID 2026 Annex 3.3 Table 3.3.J (ii), 2020; suckler: O'Mara (2006), section 3.1
FAT = {"dairy_cows": 4.200050626808101, "suckler_cows": 3.6}
PROTEIN = {"dairy_cows": 3.551998071359691, "suckler_cows": 3.2}
COWS = list(FAT)


def _herd(**columns):
    df = pd.read_csv(INPUTS, index_col=0, float_precision="round_trip")
    df = df[df.cohort.isin(COWS + ["DxD_steers_less_2_yr"])].copy()
    for name, value in columns.items():
        df[name] = value
    return list(load_livestock_data(df).values())[0]["animals"]


class MilkContentTestCase(unittest.TestCase):
    def setUp(self):
        self.energy = Energy("ireland")

    def assertClose(self, a, b, msg=None):
        self.assertTrue(math.isclose(a, b, rel_tol=1e-12), f"{a} != {b} {msg or ''}")

    def _lactation(self, animal, fat):
        return animal.daily_milk * MILK_DENSITY * (1.47 + 0.40 * fat)

    def _milk_n(self, animal, protein):
        return animal.daily_milk * MILK_DENSITY * protein / 100 / 6.38 * 365

    def test_each_type_of_cow_has_its_own_default(self):
        herd = _herd()
        for cow in COWS:
            a = getattr(herd, cow)
            with self.subTest(cow=cow):
                self.assertClose(self.energy.net_energy_for_lactation(a), self._lactation(a, FAT[cow]))
                # neither cow gains weight, so all the N she keeps is in her milk
                self.assertClose(self.energy.n_retention_per_year(a), self._milk_n(a, PROTEIN[cow]))

    def test_the_input_is_used_when_given(self):
        herd = _herd(milk_fat=4.5, milk_protein=3.7)
        for cow in COWS:
            a = getattr(herd, cow)
            with self.subTest(cow=cow):
                self.assertClose(self.energy.net_energy_for_lactation(a), self._lactation(a, 4.5))
                self.assertClose(self.energy.n_retention_per_year(a), self._milk_n(a, 3.7))

    def test_a_blank_input_uses_the_default(self):
        plain = _herd()
        for blank in (float("nan"), None, ""):
            herd = _herd(milk_fat=blank, milk_protein=blank)
            for cow in COWS:
                with self.subTest(cow=cow, blank=blank):
                    for method in ("net_energy_for_lactation", "n_retention_per_year"):
                        f = getattr(self.energy, method)
                        self.assertEqual(f(getattr(herd, cow)), f(getattr(plain, cow)))

    def test_fat_and_protein_do_different_jobs(self):
        base, fat, protein = _herd().dairy_cows, _herd(milk_fat=4.5).dairy_cows, _herd(milk_protein=3.7).dairy_cows
        feed, e = GrassFeed("ireland"), self.energy
        # richer milk: more grass, CH4 and N excreted; the N in the milk stays
        self.assertGreater(feed.dry_matter_from_grass(fat), feed.dry_matter_from_grass(base))
        self.assertGreater(feed.ch4_emissions_factor(fat), feed.ch4_emissions_factor(base))
        self.assertGreater(e.n_excretion_per_year(fat), e.n_excretion_per_year(base))
        self.assertEqual(e.n_retention_per_year(fat), e.n_retention_per_year(base))
        # more protein: the same feed, less N excreted
        self.assertEqual(feed.dry_matter_from_grass(protein), feed.dry_matter_from_grass(base))
        self.assertLess(e.n_excretion_per_year(protein), e.n_excretion_per_year(base))

    def test_animals_without_milk_are_not_affected(self):
        a, b = _herd().DxD_steers_less_2_yr, _herd(milk_fat=4.5, milk_protein=3.7).DxD_steers_less_2_yr
        self.assertEqual(self.energy.net_energy_for_lactation(a), 0)
        self.assertEqual(self.energy.total_gross_energy(a), self.energy.total_gross_energy(b))
        self.assertEqual(self.energy.n_retention_per_year(a), self.energy.n_retention_per_year(b))

    def test_worked_dairy_cow_2020(self):
        a = _herd().dairy_cows
        self.assertAlmostEqual(self.energy.net_energy_for_lactation(a), 48.66, 2)
        self.assertAlmostEqual(GrassFeed("ireland").dry_matter_from_grass(a), 12.200, 3)
        self.assertAlmostEqual(GrassFeed("ireland").ch4_emissions_factor(a), 112.66, 2)

    def test_other_cohorts_fall_back_to_the_dairy_values(self):
        dm = LCADataManager("ireland")
        for cohort in ("dairy_cows", "DxD_heifers_more_2_yr"):
            self.assertEqual(dm.get_milk_fat_percent(cohort), FAT["dairy_cows"])
            self.assertEqual(dm.get_milk_protein_percent(cohort), PROTEIN["dairy_cows"])


class MilkContentDatabaseTestCase(unittest.TestCase):
    def test_values_and_sources(self):
        con = sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE))
        self.addCleanup(con.close)
        expected = {
            "milk_fat_percent_dairy_cows": (FAT["dairy_cows"], "inventory", "nid2026"),
            "milk_fat_percent_suckler_cows": (FAT["suckler_cows"], "literature", "omara2006"),
            "milk_protein_percent_dairy_cows": (PROTEIN["dairy_cows"], "inventory", "nir2024_annex33"),
            "milk_protein_percent_suckler_cows": (PROTEIN["suckler_cows"], "literature", "omara2006"),
        }
        for column, (value, status, source) in expected.items():
            with self.subTest(column=column):
                got = con.execute(f'SELECT "{column}" FROM animal_features_database WHERE ef_country="ireland"').fetchone()
                self.assertEqual(got[0], value)
                self.assertEqual(con.execute(
                    "SELECT status, source_id, check_result FROM column_metadata WHERE table_name='animal_features_database' "
                    "AND column_name=?", (column,)).fetchone(), (status, source, "current"))


if __name__ == "__main__":
    unittest.main()
