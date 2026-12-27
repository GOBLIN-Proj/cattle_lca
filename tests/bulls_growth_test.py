"""Growth coefficient C of bulls: 1.2, the IPCC value (Eq 10.6), was 1.0 (dossier F1).

No result changes, because bulls gain no weight in the database. Male calves and steers keep the castrate value, 1.0.
"""
import os
import sqlite3
import unittest
from types import SimpleNamespace
from unittest import mock

from cattle_lca.database import DATABASE_FILE, get_local_dir
from cattle_lca.lca import Energy
from cattle_lca.resource_manager.cattle_lca_data_manager import LCADataManager
from cattle_lca.resource_manager.models import Animal_Features

BULL = SimpleNamespace(cohort="bulls", weight=773.0)
MALES = [f"{breed}_{group}" for breed in ("DxD", "DxB", "BxB")
         for group in ("calves_m", "steers_less_2_yr", "steers_more_2_yr")]


class BullsGrowthTestCase(unittest.TestCase):
    def test_value_and_source(self):
        con = sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE))
        con.row_factory = sqlite3.Row
        row = con.execute("SELECT * FROM column_metadata WHERE column_name='ef_net_energy_for_growth_bulls'").fetchone()
        con.close()
        self.assertEqual((row["status"], row["source_id"], row["check_result"]),
                         ("ipcc", "ipcc2006_v4_ch10", "current"))
        self.assertIn("p. 10.17", row["reference"])
        self.assertIn("p. 10.25", row["checked_against"])

    def test_who_reads_it(self):
        data = LCADataManager("ireland")
        self.assertEqual(data.get_cohort_parameter("bulls", "growth")(), 1.2)
        for cohort in MALES:
            with self.subTest(cohort=cohort):
                self.assertEqual(data.get_cohort_parameter(cohort, "growth")(), 1.0)

    def test_growing_bull(self):
        # not a case in the model: shows that the coefficient reaches the calculation
        value = Animal_Features.value
        with mock.patch.object(Animal_Features, "value", lambda self, column: (
                1.0 if column == "bulls_weight_gain" else value(self, column))):
            energy = Energy("ireland").net_energy_for_weight_gain(BULL)
        self.assertAlmostEqual(energy, 22.02 * (773 / (1.2 * 778)) ** 0.75)  # 19.11 MJ/day; 21.91 with 1.0

    def test_bulls_do_not_grow(self):
        self.assertEqual(Energy("ireland").net_energy_for_weight_gain(BULL), 0)


if __name__ == "__main__":
    unittest.main()
