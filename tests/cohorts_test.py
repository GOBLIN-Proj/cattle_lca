"""What each cattle cohort reads from the database, written out: LCADataManager.get_cohort_parameter.

The daily weight gains are in weight_gain_test.py.
"""
import unittest

from cattle_lca.resource_manager.cattle_lca_data_manager import LCADataManager

# Cohort: gender, energy for maintenance (Cfi), growth coefficient (C), mature weight (kg), energy for pregnancy
COW = ("female", 0.386, 0.8)
FEMALE = ("female", 0.322, 0.8)
MALE = ("male", 0.322, 1.0)
COHORTS = {
    "dairy_cows": (*COW, 538, 0.1),
    "suckler_cows": (*COW, 600, 0.1),
    "bulls": ("male", 0.37, 1.2, 778, None),
    "DxD_calves_m": (*MALE, 778, None),
    "DxD_calves_f": (*FEMALE, 538, None),
    "DxB_calves_m": (*MALE, 778, None),
    "DxB_calves_f": (*FEMALE, 569, None),  # halfway between a dairy and a suckler cow
    "BxB_calves_m": (*MALE, 778, None),
    "BxB_calves_f": (*FEMALE, 600, None),
    "DxD_heifers_less_2_yr": (*FEMALE, 538, None),
    "DxD_steers_less_2_yr": (*MALE, 778, None),
    "DxB_heifers_less_2_yr": (*FEMALE, 569, None),
    "DxB_steers_less_2_yr": (*MALE, 778, None),
    "BxB_heifers_less_2_yr": (*FEMALE, 600, None),
    "BxB_steers_less_2_yr": (*MALE, 778, None),
    "DxD_heifers_more_2_yr": (*FEMALE, 538, None),
    "DxD_steers_more_2_yr": (*MALE, 778, None),
    "DxB_heifers_more_2_yr": (*FEMALE, 569, None),
    "DxB_steers_more_2_yr": (*MALE, 778, None),
    "BxB_heifers_more_2_yr": (*FEMALE, 600, None),
    "BxB_steers_more_2_yr": (*MALE, 778, None),
}
SAME_FOR_ALL = {
    "total_ammonia_nitrogen": "ef_fracGASM_total_ammonia_nitrogen_pasture_range_paddock_deposition",
    "direct_n2o_emissions_factors": "ef_cpp_pasture_range_paddock_for_dairy_and_non_dairy_direct_n2o",
    "atmospheric_deposition": "ef_indirect_n2o_atmospheric_deposition_to_soils_and_water",
    "leaching": "ef_indirect_n2o_from_leaching_and_runoff",
    "proportion_n2o_to_soils": "ef_direct_n2o_emissions_soils",
}


class CohortsTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = LCADataManager("ireland")

    def test_every_cohort_reads_its_own_values(self):
        for cohort, expected in COHORTS.items():
            with self.subTest(cohort=cohort):
                self.assertEqual(tuple(self.data.get_cohort_parameter(cohort, name) for name in (
                    "gender", "coefficient", "growth", "mature_weight", "pregnancy")), expected)

    def test_five_factors_are_the_same_for_every_cohort(self):
        for name, column in SAME_FOR_ALL.items():
            value = self.data.loader_class.emissions_factors.value(column)
            for cohort in COHORTS:
                with self.subTest(parameter=name, cohort=cohort):
                    self.assertEqual(self.data.get_cohort_parameter(cohort, name), value)

    def test_order_of_the_cohorts(self):
        # Allocation adds up live weight in this order, and the order can change the last digit of a total.
        self.assertEqual(list(self.data.get_cohort_keys()), list(COHORTS))

    def test_a_wrong_name_stops(self):
        for cohort, name in (("cows", "growth"), ("bulls", "colour")):
            with self.subTest(cohort=cohort, name=name), self.assertRaises(KeyError):
                self.data.get_cohort_parameter(cohort, name)


if __name__ == "__main__":
    unittest.main()
