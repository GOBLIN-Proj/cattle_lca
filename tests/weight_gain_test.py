"""Each cohort's liveweight gain is read from its own database column (dossier F6).

Until 0.4.0 the DxB male calves read the DxB female calves' column (0.53 kg/day in place of 0.54). This test checks
every cohort, so a crossed column anywhere fails it.
"""
import os
import sqlite3
import unittest

from cattle_lca.database import DATABASE_FILE, get_local_dir
from cattle_lca.resource_manager.cattle_lca_data_manager import LCADataManager


class WeightGainColumnTestCase(unittest.TestCase):
    def test_every_cohort_reads_its_own_column(self):
        con = sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE))
        try:
            row = con.execute('SELECT * FROM animal_features_database WHERE ef_country="ireland"')
            names = [d[0] for d in row.description]
            db = dict(zip(names, row.fetchone()))
        finally:
            con.close()
        dm = LCADataManager("ireland")
        for cohort in dm.get_cohort_keys():
            with self.subTest(cohort=cohort):
                self.assertEqual(dm.get_cohort_parameter(cohort, "weight_gain")(), db[f"{cohort}_weight_gain"])

    def test_dxb_male_calves(self):
        self.assertEqual(LCADataManager("ireland").get_cohort_parameter("DxB_calves_m", "weight_gain")(), 0.54)


if __name__ == "__main__":
    unittest.main()
