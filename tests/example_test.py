"""The example (tests/example.py, also in the README and so on the first page of the docs): national cattle, 2020.

The code in the README is the code of tests/example.py, and the results under it are what the code prints, so neither
can go out of date. The inventory figures in the example are those of national_total_test.py.
"""
import io
import os
import re
import unittest
from contextlib import redirect_stdout

import example
from cattle_lca.resource_manager.models import CATTLE_COHORTS
from golden.harness import INPUTS, read_inputs
from national_total_test import INVENTORY, STORED

REPO = os.environ.get("CATTLE_LCA_REPO", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HERE = os.path.dirname(os.path.abspath(__file__))


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


class ExampleTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with redirect_stdout(io.StringIO()) as printed:
            example.main()
        cls.printed = printed.getvalue()
        cls.readme = read(os.path.join(REPO, "README.md"))
        cls.kt = {row: value / 1e6 for row, value in example.national_emissions().items()}

    def test_readme_has_the_code(self):
        code = re.search(r"```python\n(.*?)```", self.readme, re.DOTALL).group(1)
        self.assertEqual(code.strip(), read(os.path.join(HERE, "example.py")).strip())

    def test_readme_has_the_results(self):
        self.assertIn("```text\n" + self.printed.strip() + "\n```", self.readme)

    def test_herd_is_the_national_2020_herd(self):
        herd = read_inputs(os.path.join(INPUTS, "national_2020_animals.csv"))
        herd = herd[herd.cohort.isin(CATTLE_COHORTS)].set_index("cohort")
        shown = example.livestock_data().set_index("cohort")
        self.assertEqual(list(shown.index), list(herd.index))
        for column, places in (("pop", 0), ("weight", 2), ("daily_milk", 3), ("con_amount", 3)):
            for cohort in herd.index:
                self.assertAlmostEqual(shown[column][cohort], herd[column][cohort], delta=0.51 * 10 ** -places,
                                       msg=f"{column}, {cohort}")
        for column in ("forage", "grazing", "con_type", "mm_storage", "daily_spreading"):
            self.assertEqual(list(shown[column]), list(herd[column]), column)

    def test_hours_are_the_inventorys(self):
        for cohort, row in example.livestock_data().set_index("cohort").iterrows():
            share = next(share for group, share in STORED.items() if group in cohort)
            self.assertAlmostEqual(row.t_indoors, 24 * share, places=9, msg=cohort)
            self.assertAlmostEqual(row.t_indoors + row.t_outdoors, 24, places=9, msg=cohort)

    def test_inventory_figures(self):
        """Cattle: as in national_total_test. Fertiliser and lime: CRT 2026, 2020, Tables 3.D and 3.G-J."""
        expected = {
            "enteric_ch4": INVENTORY["CH4_enteric_ch4"],
            "manure_management_CH4": INVENTORY["CH4_manure_management"],
            "manure_management_N2O_direct": INVENTORY["Total_storage_N2O_direct"],
            "N_direct_PRP": INVENTORY["N2O_total_PRP_N2O_direct"],
            "N_direct_fertiliser": 7.234724,
            "soils_CO2": 399.48304 + 110.1782,
        }
        self.assertEqual(set(example.INVENTORY_KT), set(expected))
        for row, kt in expected.items():
            self.assertAlmostEqual(example.INVENTORY_KT[row], kt, delta=0.0006 * max(1, kt / 100), msg=row)

    def test_total_is_within_5_percent_of_the_inventory(self):
        ours = example.mt_co2e(self.kt)
        inventory = example.mt_co2e(example.INVENTORY_KT)
        self.assertLess(abs(ours / inventory - 1), 0.05, f"{ours:.2f} against {inventory:.2f} Mt CO2e")


if __name__ == "__main__":
    unittest.main()
