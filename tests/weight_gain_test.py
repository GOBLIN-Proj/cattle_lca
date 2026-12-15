"""Each cohort's liveweight gain is read from its own database column (dossier F6).

Until 0.4.0 the DxB male calves read the DxB female calves' column (0.53 kg/day in place of 0.54). This test checks
every cohort, so a crossed column anywhere fails it.

The gains are those of the COHORTS herd model (Henn et al. 2023), the set livestock_generation builds the weights from
(dossier Q5): one steady gain from birth to slaughter, so the same under 1 year and from 1 to 2 years.
"""
import os
import sqlite3
import unittest

from cattle_lca.database import DATABASE_FILE, get_local_dir
from cattle_lca.resource_manager.cattle_lca_data_manager import LCADataManager

# kg per day (Henn et al. 2023, doi 10.1016/j.agsy.2023.103772; means of 2012-2020, confirmed by the author 2026-12-15);
# cows and bulls do not grow
GAINS = {
    "DxD_calves_m": 0.72, "DxD_steers_less_2_yr": 0.72, "DxD_steers_more_2_yr": 0.15,
    "DxD_calves_f": 0.54, "DxD_heifers_less_2_yr": 0.54, "DxD_heifers_more_2_yr": 0.26,
    "DxB_calves_m": 0.75, "DxB_steers_less_2_yr": 0.75, "DxB_steers_more_2_yr": 0.2,
    "DxB_calves_f": 0.65, "DxB_heifers_less_2_yr": 0.65, "DxB_heifers_more_2_yr": 0.07,
    "BxB_calves_m": 0.94, "BxB_steers_less_2_yr": 0.94, "BxB_steers_more_2_yr": 0.14,
    "BxB_calves_f": 0.74, "BxB_heifers_less_2_yr": 0.74, "BxB_heifers_more_2_yr": 0.13,
}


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

    def test_gains_are_the_cohorts_models(self):
        dm = LCADataManager("ireland")
        for cohort in dm.get_cohort_keys():
            with self.subTest(cohort=cohort):
                self.assertEqual(dm.get_cohort_parameter(cohort, "weight_gain")(), GAINS.get(cohort, 0))

    def test_same_gain_under_1_and_1_to_2(self):
        dm = LCADataManager("ireland")
        for breed in ("DxD", "DxB", "BxB"):
            for calf, older in (("calves_m", "steers_less_2_yr"), ("calves_f", "heifers_less_2_yr")):
                with self.subTest(breed=breed, calf=calf):
                    self.assertEqual(dm.get_cohort_parameter(f"{breed}_{calf}", "weight_gain")(),
                                     dm.get_cohort_parameter(f"{breed}_{older}", "weight_gain")())


if __name__ == "__main__":
    unittest.main()
