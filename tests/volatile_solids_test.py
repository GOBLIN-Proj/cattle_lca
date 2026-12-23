"""Volatile solids (VS) are the organic matter an animal eats and does not digest, feed by feed (O'Mara 2006; dossier D7).

This is the method of Ireland's national inventory (NID 2026 pp. 174-176). Per head per day, for each feed:
    VS = GE eaten / GE per kg dry matter x organic matter content x (1 - organic matter digestibility)
Forage is silage for the share of time indoors and grass for the rest. The total is then split by time:
    VS grazing = VS x t_outdoors / 24;  VS housed = VS x (t_indoors + t_stabled) / 24
Until 0.4.0 the package used IPCC Eq 10.24 (one digestibility for all forage, plus 4% of GE for urine).

The feed values are written out here, from O'Mara (2006), EPA ERTDI Report 46, PDF pp. 12 and 56-58.
"""
import math
import os
import unittest

import pandas as pd

from cattle_lca.lca import GrazingStage, HousingStage
from cattle_lca.resource_manager.models import load_livestock_data

INPUTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "golden", "inputs", "national_2020_animals.csv")
# feed -> animal group -> (GE MJ/kg DM, organic matter, organic matter digestibility)
GRASS = (18.8, 0.92, 0.774)
FEEDS = {
    "silage": {"dairy_cows": (18.8, 0.906, 0.70), "suckler_cows": (18.4, 0.91, 0.63), "other_cattle": (18.4, 0.91, 0.66)},
    "concentrate": {"dairy_cows": (18.8, 0.942, 0.782), "suckler_cows": (18.8, 0.942, 0.782),
                    "other_cattle": (18.4, 0.93, 0.79)},
    "grass": {"dairy_cows": GRASS, "suckler_cows": GRASS, "other_cattle": GRASS},
}


def group(cohort):
    return cohort if cohort in ("dairy_cows", "suckler_cows") else "other_cattle"


def undigested(feed, cohort):
    """kg organic matter excreted per MJ of this feed eaten."""
    ge, om, omd = FEEDS[feed][group(cohort)]
    return om * (1 - omd) / ge


class VolatileSolidsTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        df = pd.read_csv(INPUTS, index_col=0, float_precision="round_trip")
        cls.df = df
        cls.herd = list(load_livestock_data(df).values())[0]["animals"]
        cls.grazing, cls.housing = GrazingStage("ireland"), HousingStage("ireland")

    def assertClose(self, a, b):
        self.assertTrue(math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-12), f"{a} != {b}")

    def _cattle(self, herd):
        keys = self.grazing.data_manager_class.get_cohort_keys()
        return [(k, a) for k, a in herd.__dict__.items() if k in keys and a.pop != 0]

    def _vs_total(self, cohort, a):
        en = self.grazing.energy_class
        indoors = (a.t_indoors + a.t_stabled) / 24
        return (en.gross_energy_from_concentrate(a) * undigested("concentrate", cohort)
                + en.gross_energy_from_grass(a) * (indoors * undigested("silage", cohort)
                                                   + (1 - indoors) * undigested("grass", cohort)))

    def test_feed_values_are_omaras(self):
        dm = self.grazing.data_manager_class
        for feed, groups in FEEDS.items():
            for cohort in self.herd.__dict__:
                if cohort in dm.get_cohort_keys():
                    with self.subTest(feed=feed, cohort=cohort):
                        self.assertEqual(dm.get_volatile_solids_feed(feed, cohort), groups[group(cohort)])

    def test_omaras_own_cow(self):
        """O'Mara's worked cow (PDF p. 60): 259.9 kg organic matter excreted while housed + 758.6 kg at pasture."""
        # days, then kg dry matter per day of grass, silage, concentrate
        periods = [(31, 0, 9.8, 0), (9, 0, 8.7, 0), (19, 0, 7.1, 6.0), (7, 5.0, 4.5, 4.8), (24, 9.4, 0, 3.8),
                   (4, 10.5, 0, 3.8), (26, 12.4, 0, 1.7), (31, 12.9, 0, 1.7), (30, 12.4, 0, 1.7), (31, 12.7, 0, 1.7),
                   (31, 12.3, 0, 1.7), (30, 12.2, 0, 1.7), (29, 11.6, 0, 1.7), (2, 9.6, 0, 0), (29, 9.6, 0, 0),
                   (1, 0, 9.1, 0), (31, 0, 9.8, 0)]
        dm, year = self.grazing.data_manager_class, 0
        for days, *eaten in periods:
            for kg, feed in zip(eaten, ("grass", "silage", "concentrate")):
                _, om, omd = dm.get_volatile_solids_feed(feed, "dairy_cows")
                year += days * kg * om * (1 - omd)
        self.assertAlmostEqual(year, 259.9 + 758.6, delta=10)

    def test_dairy_cow_by_hand(self):
        """46.9 MJ concentrate and 217.1 MJ forage a day, 43.4% indoors: 3.23 kg (inventory 3.26; 3.34 before
        dossier C9, 3.42 before G2)."""
        a = self.herd.dairy_cows
        vs = self.grazing.volatile_solids_excretion_rate_GRAZING(a) + self.housing.volatile_solids_excretion_rate_HOUSED(a)
        self.assertAlmostEqual(vs, 3.23, delta=0.01)

    def test_grazing_is_whole_vs_times_time_outdoors(self):
        for key, a in self._cattle(self.herd):
            with self.subTest(cohort=key):
                self.assertClose(self.grazing.volatile_solids_excretion_rate_GRAZING(a),
                                 self._vs_total(key, a) * a.t_outdoors / 24)

    def test_grazing_plus_housed_is_whole_vs(self):
        for key, a in self._cattle(self.herd):
            with self.subTest(cohort=key):
                share = (a.t_outdoors + a.t_indoors + a.t_stabled) / 24
                self.assertClose(self.grazing.volatile_solids_excretion_rate_GRAZING(a)
                                 + self.housing.volatile_solids_excretion_rate_HOUSED(a),
                                 self._vs_total(key, a) * share)

    def test_housed_all_year_eats_silage_and_leaves_no_vs_at_pasture(self):
        df = self.df.copy()
        df["t_indoors"] = df["t_indoors"] + df["t_outdoors"]
        df["t_outdoors"] = 0.0
        herd = list(load_livestock_data(df).values())[0]["animals"]
        en = self.grazing.energy_class
        for key, a in self._cattle(herd):
            with self.subTest(cohort=key):
                self.assertEqual(self.grazing.volatile_solids_excretion_rate_GRAZING(a), 0.0)
                self.assertClose(self.grazing.ch4_emissions_for_grazing(a), 0.0)
                # the input hours are rounded: they add up to 24 only to about 1e-8
                self.assertAlmostEqual(self.housing.volatile_solids_excretion_rate_HOUSED(a),
                                       en.gross_energy_from_concentrate(a) * undigested("concentrate", key)
                                       + en.gross_energy_from_grass(a) * undigested("silage", key), places=7)


if __name__ == "__main__":
    unittest.main()
