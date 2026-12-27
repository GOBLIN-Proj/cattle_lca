"""The five functions of `resource_manager.models` that load one data table each. They stopped with TypeError until 0.4.0."""
import unittest

import pandas as pd

from cattle_lca.resource_manager import models
from cattle_lca.resource_manager.data_loader import Loader

# function: the same table in the Loader, which the calculations use
TABLES = {
    "load_grass_data": "grass",
    "load_concentrate_data": "concentrates",
    "load_upstream_data": "upstream",
    "load_emissions_factors_data": "emissions_factors",
    "load_animal_features_data": "animal_features",
}


class LoadTablesTestCase(unittest.TestCase):
    def test_each_function_gives_the_table_the_model_uses(self):
        loader = Loader("ireland")
        for name, attribute in TABLES.items():
            with self.subTest(function=name):
                expected = getattr(loader, attribute)
                for table in (getattr(models, name)(), getattr(models, name)("ireland")):
                    self.assertIs(type(table), type(expected))
                    pd.testing.assert_frame_equal(table.data_frame, expected.data_frame)

    def test_worked_case(self):
        """Burning a kg of diesel: 3.0468 kg CO2e."""
        self.assertEqual(models.load_upstream_data().get_upstream_kg_co2e("diesel_direct"), 3.0468)


if __name__ == "__main__":
    unittest.main()
