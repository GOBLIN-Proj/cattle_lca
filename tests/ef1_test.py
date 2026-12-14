"""EF1 for manure spread on land is 0.006 (IPCC 2019 Refinement Vol 4 Ch 11 Table 11.1 (Updated); dossier D9a).

EF1 is the share of the N in slurry and farmyard manure spread on land that is emitted directly as N2O-N. The IPCC
2019 Refinement disaggregates EF1 in wet climates: 0.016 for synthetic fertiliser and 0.006 for "other N inputs",
which its footnote 6 defines as organic amendments and animal manures. Ireland is a wet climate. The Farm LCA workbook
used the IPCC 2006 aggregate 0.01 (REFS!B32). The inventory applied 0.00592 (CRT 2026, 2020, 3.D.1.b.i), the check.

In the package EF1 is read only by DailySpread.SPREAD_N2O_direct (N to spreading x EF1); fertiliser N2O has its own
factors. The value is written out on purpose, so a change to the database fails this test and has to be made knowingly.
"""
import math
import os
import sqlite3
import unittest

import pandas as pd

from cattle_lca.database import DATABASE_FILE, get_local_dir
from cattle_lca.lca import DailySpread
from cattle_lca.resource_manager.models import load_livestock_data

INPUTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "golden", "inputs", "national_2020_animals.csv")
EF1 = 0.006   # IPCC 2019 Refinement Vol 4 Ch 11 Table 11.1 (Updated), p. 11.13, other N inputs, wet climate


class EF1SpreadingTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        df = pd.read_csv(INPUTS, index_col=0, float_precision="round_trip")
        cls.herd = list(load_livestock_data(df).values())[0]["animals"]
        cls.spread = DailySpread("ireland")

    def test_direct_is_n_spread_times_0_006(self):
        keys = self.spread.data_manager_class.get_cohort_keys()
        for key, animal in self.herd.__dict__.items():
            if key not in keys or animal.pop == 0:
                continue
            with self.subTest(cohort=key):
                expected = self.spread.net_excretion_SPREAD(animal) * EF1
                got = self.spread.SPREAD_N2O_direct(animal)
                self.assertTrue(math.isclose(got, expected, rel_tol=1e-12, abs_tol=1e-12), f"{got} != {expected}")

    def test_every_cohort_reads_0_006(self):
        dm = self.spread.data_manager_class
        for key in dm.get_cohort_keys():
            with self.subTest(cohort=key):
                self.assertEqual(dm.get_cohort_parameter(key, "proportion_n2o_to_soils")(), EF1)


class EF1DatabaseTestCase(unittest.TestCase):
    def test_value_and_one_source(self):
        con = sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE))
        try:
            value = con.execute('SELECT "ef_direct_n2o_emissions_soils" FROM emissions_factors_database '
                                'WHERE ef_country="ireland"').fetchone()[0]
            status, source, reference, cell = con.execute(
                "SELECT status, source_id, reference, workbook_cell FROM column_metadata "
                "WHERE table_name='emissions_factors_database' AND column_name='ef_direct_n2o_emissions_soils'"
            ).fetchone()
        finally:
            con.close()
        self.assertEqual(value, EF1)
        self.assertEqual((status, source), ("ipcc", "ipcc2019_v4_ch11"))
        self.assertIn("Table 11.1", reference)
        self.assertEqual(cell, "REFS!B32")


if __name__ == "__main__":
    unittest.main()
