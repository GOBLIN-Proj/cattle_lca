"""Energy for activity: walking and grazing are charged for the share of the day outdoors (dossier C9).

IPCC Eq 10.4: NEa = Ca x NEm. Ca by feeding situation, Table 10.5: stall 0, pasture 0.17, grazing large areas 0.36 (the
same in the 2006 Guidelines, pp. 10.16-10.17, and the 2019 Refinement, pp. 10.24-10.25). "If a mixture of these feeding
situations occurs during the year, NEa must be weighted accordingly."

Until 0.4.0 the grazing coefficient was charged for all 24 hours, housed time included, as in the Farm LCA workbook
(Milking_cows!I4).
"""
import math
import os
import sqlite3
import unittest

import pandas as pd

from cattle_lca.database import DATABASE_FILE, get_local_dir
from cattle_lca.lca import Energy, GrassFeed
from cattle_lca.resource_manager.models import load_livestock_data

HERE = os.path.dirname(os.path.abspath(__file__))
HERD = os.path.join(HERE, "golden", "inputs", "national_2020_animals.csv")
CA_STALL, CA_PASTURE, CA_LARGE_AREA = 0.0, 0.17, 0.36  # IPCC Table 10.5


class ActivityEnergyTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.energy = Energy("ireland")
        cls.feed = GrassFeed("ireland")
        herd = pd.read_csv(HERD)
        cls.herd = herd[herd.cohort.isin(cls.energy.data_manager_class.get_cohort_keys())]

    def animal(self, cohort="dairy_cows", **inputs):
        row = self.herd[self.herd.cohort == cohort].iloc[[0]].copy()
        for name, value in inputs.items():
            row[name] = value
        return getattr(list(load_livestock_data(row).values())[0]["animals"], cohort)

    def assertClose(self, a, b, tol=1e-12):
        self.assertTrue(math.isclose(a, b, rel_tol=tol, abs_tol=tol), f"{a} != {b}")

    def test_worked_dairy_cow(self):
        # 538 kg, outdoors 13.589 of 24 h: maintenance 43.12 MJ, activity 4.15 MJ a day (was 7.33)
        cow = self.animal()
        maintenance = 0.386 * 538.0**0.75
        self.assertAlmostEqual(maintenance, 43.12, places=2)
        self.assertClose(self.energy.net_energy_for_activity(cow), CA_PASTURE * 13.5890411 / 24 * maintenance)
        self.assertAlmostEqual(self.energy.net_energy_for_activity(cow), 4.15, places=2)
        self.assertAlmostEqual(self.energy.total_gross_energy(cow), 264.1, places=1)
        self.assertAlmostEqual(self.feed.ch4_emissions_factor(cow), 109.1, places=1)

    def test_every_cohort_by_its_own_hours(self):
        self.assertEqual(len(self.herd), 21)
        for cohort, hours in zip(self.herd.cohort, self.herd.t_outdoors):
            with self.subTest(cohort=cohort):
                a = self.animal(cohort)
                self.assertClose(self.energy.net_energy_for_activity(a),
                                 CA_PASTURE * hours / 24 * self.energy.net_energy_for_maintenance(a))

    def test_always_outdoors_and_always_housed(self):
        for grazing, ca in (("pasture", CA_PASTURE), ("large area", CA_LARGE_AREA), ("stall", CA_STALL)):
            with self.subTest(grazing=grazing):
                out = self.animal(grazing=grazing, t_outdoors=24.0, t_indoors=0.0)
                self.assertClose(self.energy.net_energy_for_activity(out),
                                 ca * self.energy.net_energy_for_maintenance(out))
                housed = self.animal(grazing=grazing, t_outdoors=0.0, t_indoors=24.0)
                self.assertEqual(self.energy.net_energy_for_activity(housed), 0.0)

    def test_stabled_hours_are_housed(self):
        a = self.animal(t_outdoors=12.0, t_indoors=12.0, t_stabled=0.0)
        b = self.animal(t_outdoors=12.0, t_indoors=4.0, t_stabled=8.0)
        self.assertEqual(self.energy.net_energy_for_activity(a), self.energy.net_energy_for_activity(b))

    def test_more_time_outdoors_means_more_grass(self):
        less = self.animal(t_outdoors=8.0, t_indoors=16.0)
        more = self.animal(t_outdoors=16.0, t_indoors=8.0)
        self.assertLess(self.feed.dry_matter_from_grass(less), self.feed.dry_matter_from_grass(more))

    def test_coefficients_and_their_source(self):
        with sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE)) as con:
            for column, value in (("stall", CA_STALL), ("pasture", CA_PASTURE), ("large_area", CA_LARGE_AREA)):
                name = f"ef_feeding_situation_{column}"
                self.assertEqual(con.execute(
                    f"SELECT {name} FROM emissions_factors_database WHERE ef_country = 'ireland'").fetchone()[0], value)
                source, reference, result = con.execute(
                    "SELECT source_id, reference, check_result FROM column_metadata WHERE column_name = ?",
                    (name,)).fetchone()
                self.assertEqual(source, "ipcc2019_v4_ch10")
                self.assertIn("Table 10.5", reference)
                self.assertEqual(result, "current")


class FeedingSituationTestCase(unittest.TestCase):
    def test_lookup_gives_the_value(self):
        dm = Energy("ireland").data_manager_class
        self.assertEqual([dm.get_grazing_type(g) for g in ("stall", "pasture", "large area")], [CA_STALL, CA_PASTURE, CA_LARGE_AREA])
        with self.assertRaises(KeyError):
            dm.get_grazing_type("hill")


if __name__ == "__main__":
    unittest.main()
