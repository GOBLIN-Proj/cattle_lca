"""Volatile solids (VS) are split between pasture and house by time, on the whole VS (dossier C2).

VS is the organic matter in dung that can turn into CH4. Per head per day:
    VS total   = [GE_grass x (1 - DMD/100) + 0.04 x GE_grass] x (1 - 0.08)/18.45
               + [GE_conc  x (1 - DE_conc/100) + 0.04 x GE_conc] x (1 - 0.08)/18.45
    VS grazing = VS total x t_outdoors / 24
    VS housed  = VS total x (t_indoors + t_stabled) / 24
as in the Farm LCA workbook (Milking_cows!P4: the whole VS x (1 - housed share); X4 the housed share). Until 0.4.0 the
grazing method scaled only the concentrate part by time outdoors, so the grass VS counted in full at pasture as well as
in the house for the indoor share.

The expected values are built here from the energy and feed getters, not from the VS methods under test.
"""
import math
import os
import unittest

import pandas as pd

from cattle_lca.lca import GrazingStage, HousingStage
from cattle_lca.resource_manager.models import load_livestock_data

INPUTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "golden", "inputs", "national_2020_animals.csv")
UE, ASH, GE_PER_KG_DM = 0.04, 0.08, 18.45


class VolatileSolidsSplitTestCase(unittest.TestCase):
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

    def _vs_total(self, a):
        dm, en = self.grazing.data_manager_class, self.grazing.energy_class
        ge_c, ge_g = en.gross_energy_from_concentrate(a), en.gross_energy_from_grass(a)
        de_c = dm.get_concentrate_digestable_energy(a.con_type)
        dmd = dm.get_forage_digestibility(a.forage)
        return ((ge_g * (1 - dmd / 100) + UE * ge_g) + (ge_c * (1 - de_c / 100) + UE * ge_c)) * (1 - ASH) / GE_PER_KG_DM

    def test_grazing_is_whole_vs_times_time_outdoors(self):
        for key, a in self._cattle(self.herd):
            with self.subTest(cohort=key):
                self.assertClose(self.grazing.volatile_solids_excretion_rate_GRAZING(a),
                                 self._vs_total(a) * a.t_outdoors / 24)

    def test_grazing_plus_housed_is_whole_vs(self):
        for key, a in self._cattle(self.herd):
            with self.subTest(cohort=key):
                share = (a.t_outdoors + a.t_indoors + a.t_stabled) / 24
                self.assertClose(self.grazing.volatile_solids_excretion_rate_GRAZING(a)
                                 + self.housing.volatile_solids_excretion_rate_HOUSED(a),
                                 self._vs_total(a) * share)

    def test_housed_all_year_has_no_vs_at_pasture(self):
        df = self.df.copy()
        df["t_indoors"] = df["t_indoors"] + df["t_outdoors"]
        df["t_outdoors"] = 0.0
        herd = list(load_livestock_data(df).values())[0]["animals"]
        for key, a in self._cattle(herd):
            with self.subTest(cohort=key):
                self.assertEqual(self.grazing.volatile_solids_excretion_rate_GRAZING(a), 0.0)
                self.assertClose(self.grazing.ch4_emissions_for_grazing(a), 0.0)


if __name__ == "__main__":
    unittest.main()
