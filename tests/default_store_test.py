"""Cattle with no manure store or spreading method named get the national inventory's average mix.

Sheep keep the earlier defaults: goblin_lite loads cattle and sheep with this package and passes the sheep to
sheep_lca, which does not know 'cattle_nid_default'.
"""
import os
import unittest

import numpy as np

from cattle_lca.lca import ClimateChangeTotals
from cattle_lca.resource_manager.cattle_lca_data_manager import LCADataManager
from cattle_lca.resource_manager.models import CATTLE_COHORTS, load_livestock_data
from golden.harness import INPUTS, read_inputs

COLUMNS = ["mm_storage", "daily_spreading"]


def load(df):
    return next(iter(load_livestock_data(df).values()))["animals"]


class DefaultStoreTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.herd = read_inputs(os.path.join(INPUTS, "national_2020_animals.csv"))
        cls.missing = load(cls.herd.drop(columns=COLUMNS))

    def test_cattle_cohorts_are_those_of_the_model(self):
        self.assertEqual(set(CATTLE_COHORTS), set(LCADataManager("ireland").cohorts_data))

    def test_missing_columns(self):
        for cohort, a in vars(self.missing).items():
            expected = ("cattle_nid_default",) * 2 if cohort in CATTLE_COHORTS else ("solid", "none")
            self.assertEqual((a.mm_storage, a.daily_spreading), expected, cohort)

    def test_blank_cells_are_the_same_as_missing(self):
        for blank in (np.nan, None, ""):
            herd = self.herd.astype({c: object for c in COLUMNS})
            herd[COLUMNS] = blank
            for cohort, a in vars(load(herd)).items():
                m = getattr(self.missing, cohort)
                self.assertEqual((a.mm_storage, a.daily_spreading), (m.mm_storage, m.daily_spreading), cohort)

    def test_a_named_store_is_kept(self):
        for cohort, a in vars(load(self.herd)).items():
            row = self.herd[self.herd.cohort == cohort].iloc[-1]
            self.assertEqual((a.mm_storage, a.daily_spreading), (row.mm_storage, row.daily_spreading), cohort)

    def test_worked_case(self):
        """National 2020 herd, direct N2O from storage: 0.933 kt with no store named, as with the average named."""
        n2o = ClimateChangeTotals("ireland").Total_storage_N2O_direct
        named = self.herd.assign(mm_storage="cattle_nid_default", daily_spreading="cattle_nid_default")
        self.assertEqual(n2o(self.missing), n2o(load(named)))
        self.assertAlmostEqual(n2o(self.missing) / 1e6, 0.933, places=3)


    def test_methane_factor_is_that_of_the_mix(self):
        """MCF of the average = pit share x MCF of a pit + bedding share x MCF of deep bedding (both 21%, NID 2026 p. 176)."""
        dm = LCADataManager("ireland")
        table = dm.loader_class.manure_storage_n2o_factors.data_frame
        rows = table[table.mm_storage == "cattle_nid_default"].set_index("cohort")
        self.assertEqual(set(rows.index), set(CATTLE_COHORTS))
        pit, bedding, average = (dm.get_storage_MCF(s)() for s in ("pit storage", "deep bedding", "cattle_nid_default"))
        for cohort, r in rows.iterrows():
            self.assertAlmostEqual(average, r.pit_share * pit + r.deep_bedding_share * bedding, places=12, msg=cohort)


if __name__ == "__main__":
    unittest.main()
