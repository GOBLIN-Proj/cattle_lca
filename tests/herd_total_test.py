"""The one loop over the cattle of a farm (lca._herd_total): which animals it counts, and how it adds them up."""
import inspect
import unittest
from types import SimpleNamespace

import cattle_lca.lca as lca
from cattle_lca.resource_manager.models import AnimalCollection, CATTLE_COHORTS
from cattle_lca.resource_manager.cattle_lca_data_manager import LCADataManager


def herd(**cohorts):
    """A collection with one group per cohort: name=(head, kg per head)."""
    return AnimalCollection({name: SimpleNamespace(pop=pop, kg=kg) for name, (pop, kg) in cohorts.items()})


def kg(cohort):
    return cohort.kg


class HerdTotalTestCase(unittest.TestCase):
    def test_worked_case(self):
        # 100 dairy cows at 130 kg and 40 bulls at 90 kg: 13,000 + 3,600.
        self.assertEqual(lca._herd_total(herd(dairy_cows=(100, 130), bulls=(40, 90)), kg), 16600)

    def test_sheep_are_not_counted(self):
        self.assertEqual(lca._herd_total(herd(dairy_cows=(100, 130), ewes=(500, 8)), kg), 13000)

    def test_a_cohort_with_no_animals_is_not_calculated(self):
        def per_head(cohort):
            self.assertNotEqual(cohort.pop, 0)
            return cohort.kg
        self.assertEqual(lca._herd_total(herd(dairy_cows=(100, 130), bulls=(0, 90)), per_head), 13000)

    def test_no_cattle_gives_zero(self):
        self.assertEqual(lca._herd_total(herd(), kg), 0)
        self.assertEqual(lca._herd_total(herd(ewes=(500, 8)), kg), 0)

    def test_adds_in_the_order_of_the_input(self):
        # Computers round after every addition, so the order can change the last digit:
        # (0.1 + 0.2) + 0.3 = 0.6000000000000001, (0.3 + 0.2) + 0.1 = 0.6.
        # Python's own sum() rounds differently from version 3.12, and would give 0.6 for both.
        up = herd(dairy_cows=(1, 0.1), suckler_cows=(1, 0.2), bulls=(1, 0.3))
        down = herd(bulls=(1, 0.3), suckler_cows=(1, 0.2), dairy_cows=(1, 0.1))
        self.assertEqual(lca._herd_total(up, kg), 0.6000000000000001)
        self.assertEqual(lca._herd_total(down, kg), 0.6)

    def test_counts_the_cohorts_of_the_data_manager(self):
        self.assertEqual(set(CATTLE_COHORTS), set(LCADataManager("ireland").get_cohort_keys()))

    def test_the_loop_is_written_once(self):
        source = inspect.getsource(lca)
        self.assertEqual(source.count(".__dict__") + source.count("vars("), 1)
        self.assertNotIn("__getattribute__", source)


if __name__ == "__main__":
    unittest.main()
