"""Direct N2O from dung and urine at grass: urine N and dung N have their own factors (dossier D9b).

NID 2026 method (Table 5.6, p. 183; Annex 3.3.E, p. 366):
    N to pasture is split into urine N and dung N:
      dairy cows:   dung N = 0.008 kg N per kg dry matter eaten (Burke et al. 2008); urine N = N excreted - dung N
      other cattle: urine share = 0.1369 x % N in the diet + 0.262 (De Prado et al. 2006); dung N = the rest
    direct N2O-N = urine N x 0.012 + dung N x 0.0031 (Krol et al. 2016)
The NID prints the other-cattle regression without a unit; read as kg N a year it would give under 1 kg, so it is
read as the urine share of N excreted. Dry matter eaten = GE x 365 / 18.8 and diet N = N intake, as in the package's
N excretion method (NID Eq 10.32).

Until 0.4.0 the package used one factor, 0.0088, for all N at pasture (Farm LCA REFS!B34, from the 2021 NIR).
Values are written out on purpose, so a change to the database fails this test and has to be made knowingly.
"""
import math
import os
import sqlite3
import unittest

import pandas as pd

from cattle_lca.database import DATABASE_FILE, get_local_dir
from cattle_lca.lca import GrazingStage
from cattle_lca.resource_manager.models import load_livestock_data

INPUTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "golden", "inputs", "national_2020_animals.csv")
EF3_URINE, EF3_DUNG = 0.012, 0.0031         # NID 2026 Table 5.6 (Krol et al. 2016)
DUNG_N_PER_KG_DMI_DAIRY = 0.008             # NID 2026 Annex 3.3.E (Burke et al. 2008)
URINE_SLOPE, URINE_INTERCEPT = 0.1369, 0.262  # NID 2026 Annex 3.3.E (De Prado et al. 2006)
GE_PER_KG_DM = 18.8                         # NID 2026 Eq 10.32


def _herd(df):
    return list(load_livestock_data(df).values())[0]["animals"]


class GrazingN2OTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df = pd.read_csv(INPUTS, index_col=0, float_precision="round_trip")
        cls.herd = _herd(cls.df)
        cls.grazing = GrazingStage("ireland")
        keys = cls.grazing.data_manager_class.get_cohort_keys()
        cls.cattle = [(k, a) for k, a in cls.herd.__dict__.items() if k in keys and a.pop != 0]

    def assertClose(self, a, b):
        self.assertTrue(math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-12), f"{a} != {b}")

    def _expected_urine_share(self, a):
        en = self.grazing.energy_class
        dmi = (en.gross_energy_from_concentrate(a) + en.gross_energy_from_grass(a)) * 365 / GE_PER_KG_DM
        nex = en.n_excretion_per_year(a)
        if a.cohort == "dairy_cows":
            return (nex - DUNG_N_PER_KG_DMI_DAIRY * dmi) / nex
        return URINE_SLOPE * (en.n_intake_per_year(a) / dmi * 100) + URINE_INTERCEPT

    def test_urine_share_every_cohort(self):
        for key, a in self.cattle:
            with self.subTest(cohort=key):
                share = self.grazing.urine_n_share(a)
                self.assertClose(share, self._expected_urine_share(a))
                self.assertTrue(0.5 < share < 0.8, share)   # 0.64-0.67 for the 2020 herd

    def test_direct_n2o_every_cohort(self):
        for key, a in self.cattle:
            with self.subTest(cohort=key):
                n = self.grazing.net_excretion_GRAZING(a)
                u = self._expected_urine_share(a)
                self.assertClose(self.grazing.PRP_N2O_direct(a), n * u * EF3_URINE + n * (1 - u) * EF3_DUNG)

    def test_dairy_cow_worked_case(self):
        a = self.herd.dairy_cows
        n = self.grazing.net_excretion_GRAZING(a)
        u = self.grazing.urine_n_share(a)
        self.assertAlmostEqual(u, 0.644, places=3)
        self.assertAlmostEqual(self.grazing.PRP_N2O_direct(a), n * (u * 0.012 + (1 - u) * 0.0031), places=12)

    def test_more_protein_more_urine(self):
        """Other cattle: a higher-protein grass raises the urine share, and with it N2O per kg N at pasture."""
        a = self.herd.suckler_cows
        dm = self.grazing.energy_class.data_manager_class   # the data manager behind N intake
        base = self.grazing.urine_n_share(a)
        orig = dm.get_grass_crude_protein
        dm.get_grass_crude_protein = lambda forage: orig(forage) + 3.0
        try:
            self.assertGreater(self.grazing.urine_n_share(a), base)
        finally:
            dm.get_grass_crude_protein = orig


class GrazingN2ODatabaseTestCase(unittest.TestCase):
    def test_values_and_one_source(self):
        con = sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE))
        try:
            for col, value, ref in (("ef_prp_n2o_cattle_urine", EF3_URINE, "Table 5.6"),
                                    ("ef_prp_n2o_cattle_dung", EF3_DUNG, "Table 5.6"),
                                    ("ef_nex_dung_n_per_kg_dmi_dairy", DUNG_N_PER_KG_DMI_DAIRY, "Annex 3.3.E"),
                                    ("ef_nex_urine_share_diet_n_slope", URINE_SLOPE, "Annex 3.3.E"),
                                    ("ef_nex_urine_share_intercept", URINE_INTERCEPT, "Annex 3.3.E")):
                with self.subTest(column=col):
                    got = con.execute(f'SELECT "{col}" FROM emissions_factors_database '
                                      'WHERE ef_country="ireland"').fetchone()[0]
                    status, source, reference = con.execute(
                        "SELECT status, source_id, reference FROM column_metadata "
                        "WHERE table_name='emissions_factors_database' AND column_name=?", (col,)).fetchone()
                    self.assertEqual(got, value)
                    self.assertEqual((status, source), ("inventory", "nid2026"))
                    self.assertIn(ref, reference)
        finally:
            con.close()


if __name__ == "__main__":
    unittest.main()
