"""Raw emissions behind the eutrophication results, in kg, with no characterisation weight (plan step 2).

Herd level (sum over cattle cohorts x population):
    total_grazing_soils_N_leach = GrazingStage.Nleach_GRAZING + DailySpread.leach_nitrogen_SPREAD      (kg N)
    total_grazing_soils_P_leach = DailySpread.leach_phosphorus_SPREAD + GrazingStage.PLeach_GRAZING    (kg P)
Fertiliser:
    total_fertiliser_soils_N_leach = urea_nleach + n_fertiliser_nleach                                  (kg N)
    total_fertiliser_soils_P_leach = p_fertiliser_P_leach (fertiliser P only, dossier Q7)               (kg P)
NH3-N is in AirQualityTotals (total_manure_NH3_AQ, total_grazing_soils_NH3_AQ, total_fertiliser_soils_NH3_AQ).
Each weighted eutrophication result is raw emission x weight; the weights are tested in eutrophication_test.py.
"""
import math
import os
import unittest


from cattle_lca.lca import AirQualityTotals, DailySpread, EutrophicationTotals, FertiliserInputs, GrazingStage
from cattle_lca.resource_manager.models import load_livestock_data
from golden.harness import read_inputs

INPUTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "golden", "inputs", "national_2020_animals.csv")
UREA, UREA_ABATED, N_FERT, P_FERT = 1000.0, 400.0, 2500.0, 300.0


class RawEmissionsTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        df = read_inputs(INPUTS)
        cls.herd = list(load_livestock_data(df).values())[0]["animals"]
        cls.ep, cls.aq = EutrophicationTotals("ireland"), AirQualityTotals("ireland")
        cls.grazing, cls.spread, cls.fert = GrazingStage("ireland"), DailySpread("ireland"), FertiliserInputs("ireland")
        keys = cls.ep.data_manager_class.get_cohort_keys()
        cls.cattle = [a for k, a in cls.herd.__dict__.items() if k in keys and a.pop != 0]

    def assertClose(self, a, b):
        self.assertTrue(math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-9), f"{a} != {b}")

    def test_grazing_soils_n_leach(self):
        expected = sum((self.grazing.Nleach_GRAZING(a) + self.spread.leach_nitrogen_SPREAD(a)) * a.pop
                       for a in self.cattle)
        self.assertClose(self.ep.total_grazing_soils_N_leach(self.herd), expected)

    def test_grazing_soils_p_leach(self):
        expected = sum((self.spread.leach_phosphorus_SPREAD(a) + self.grazing.PLeach_GRAZING(a)) * a.pop
                       for a in self.cattle)
        self.assertClose(self.ep.total_grazing_soils_P_leach(self.herd), expected)

    def test_fertiliser(self):
        f = self.fert
        self.assertClose(self.ep.total_fertiliser_soils_N_leach(total_urea=UREA, total_urea_abated=UREA_ABATED, total_n_fert=N_FERT),
                         f.urea_nleach(total_urea=UREA, total_urea_abated=UREA_ABATED) + f.n_fertiliser_nleach(N_FERT))
        self.assertClose(self.ep.total_fertiliser_soils_P_leach(total_urea=UREA, total_urea_abated=UREA_ABATED, total_n_fert=N_FERT, total_p_fert=P_FERT),
                         f.p_fertiliser_P_leach(P_FERT))

    def test_weighted_results_are_raw_times_weight(self):
        dm = self.ep.data_manager_class
        nh3, n, p = (17 / 14) * dm.get_eutrophication_nh3(), dm.get_eutrophication_n_to_water(), \
            dm.get_eutrophication_p_to_water()
        self.assertClose(self.ep.total_manure_NH3_PO4e_cml(self.herd), self.aq.total_manure_NH3_AQ(self.herd) * nh3)
        self.assertClose(self.ep.total_grazing_soils_NH3_and_LEACH_PO4e_cml(self.herd),
                         self.aq.total_grazing_soils_NH3_AQ(self.herd) * nh3
                         + self.ep.total_grazing_soils_N_leach(self.herd) * n)
        self.assertClose(self.ep.grazing_soils_P_LEACH_PO4e_cml(self.herd), self.ep.total_grazing_soils_P_leach(self.herd) * p)


if __name__ == "__main__":
    unittest.main()
