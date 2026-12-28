"""National cattle emissions, 2020: enteric CH4, manure CH4 and direct N2O from storage and grazing against NID / CRT 2026.

The test is on the national total, not on single types of animal (decided 2026-12-26). It is made with the hours indoors of
the herd file and with those of the inventory. The other N2O (spreading, indirect) is left out: the inventory
does not give it for cattle alone.
"""
import os
import unittest

from cattle_lca.lca import ClimateChangeTotals
from cattle_lca.resource_manager.models import CATTLE_COHORTS, load_livestock_data
from golden.harness import INPUTS, read_inputs

TOLERANCE = 0.05
GWP_CH4, GWP_N2O = 28, 265  # IPCC AR5, 100 years

# kt a year, cattle, 2020
INVENTORY = {
    "CH4_enteric_ch4": 432.1301,                      # CRT 2026 Table 3.A, 3.A.1
    "CH4_manure_management": 53.3755,                 # CRT 2026 Table 3.B(a), 3.B.1
    "Total_storage_N2O_direct": 0.9942,               # CRT 2026 Table 3.B(b), 3.B.1
    # Not printed for cattle alone. N at pasture (CRT 2026 Table 3.B(b), 3.B.1) x cattle EF3 (NID 2026 Annex 3.3.F)
    "N2O_total_PRP_N2O_direct": 258.880971 * 0.0086 * 44 / 28,
}

# Share of the year's manure that is stored, 2020: NID 2026 Annex 3.3 Table 3.3.D.1, averaged by head within each group
STORED = {"dairy_cows": 0.3260, "suckler_cows": 0.4274, "bulls": 0.3308, "calves_m": 0.5997, "calves_f": 0.5812,
          "steers": 0.4334, "heifers": 0.4663}


def stored_share(cohort):
    return next(share for group, share in STORED.items() if group in cohort)


def co2e(kt):
    """Mt CO2e a year."""
    return sum(v * (GWP_CH4 if "ch4" in k.lower() else GWP_N2O) for k, v in kt.items()) / 1000


class NationalTotalTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        herd = read_inputs(os.path.join(INPUTS, "national_2020_animals.csv"))
        cls.herd = herd[herd.cohort.isin(CATTLE_COHORTS)]
        cls.totals = ClimateChangeTotals("ireland")

    def _kt(self, herd):
        animals = next(iter(load_livestock_data(herd).values()))["animals"]
        return {name: getattr(self.totals, name)(animals) / 1e6 for name in INVENTORY}

    def _check(self, herd, expected):
        total, inventory = co2e(self._kt(herd)), co2e(INVENTORY)
        self.assertAlmostEqual(inventory, 14.785, places=3)
        self.assertAlmostEqual(total, expected, places=2)
        self.assertLess(abs(total / inventory - 1), TOLERANCE, f"{total:.2f} against {inventory:.2f} Mt CO2e")

    def test_hours_of_the_herd_file(self):
        """14.75 Mt CO2e against 14.79 in the inventory (-0.2%)."""
        self._check(self.herd, 14.75)

    def test_hours_of_the_inventory(self):
        """14.66 Mt CO2e against 14.79 in the inventory (-0.9%)."""
        indoors = 24 * self.herd.cohort.map(stored_share)
        self._check(self.herd.assign(t_indoors=indoors, t_outdoors=24 - indoors, t_stabled=0.0), 14.66)


if __name__ == "__main__":
    unittest.main()
