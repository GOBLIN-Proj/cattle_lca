"""An unknown concentrate name (`con_type`) stops with a message that lists the names in the table.

Until 0.4.0 there was also an `average` of all 12 feeds of the table (soybean, banana, silage ...). It had no gross energy
and no footprint, so the calculations stopped with TypeError. It is removed (decided 2026-12-27).
"""
import os
import unittest

from cattle_lca.lca import ClimateChangeTotals
from cattle_lca.resource_manager.models import load_concentrate_data, load_livestock_data
from golden.harness import INPUTS, read_inputs


class ConcentrateNamesTestCase(unittest.TestCase):
    def test_only_the_feeds_of_the_table(self):
        table = load_concentrate_data()
        self.assertEqual(list(table.concentrates), list(table.data_frame["con_type"]))
        self.assertNotIn("average", table.concentrates)

    def test_every_lookup_names_the_feeds(self):
        table = load_concentrate_data()
        lookups = [getattr(table, name) for name in dir(table) if name.startswith("get_") and name != "get_data"]
        lookups = [f for f in lookups if f.__code__.co_argcount == 2]
        self.assertEqual(len(lookups), 6)
        for lookup in lookups:
            for name in ("average", "banana"):
                with self.subTest(lookup=lookup.__name__, name=name):
                    with self.assertRaises(ValueError) as error:
                        lookup(name)
                    self.assertIn(f"Unknown con_type '{name}'", str(error.exception))
                    self.assertIn("concentrate, Soybean, Maize", str(error.exception))
            self.assertIsNotNone(lookup("Banana"))

    def test_a_herd_with_an_unknown_name(self):
        herd = read_inputs(os.path.join(INPUTS, "example_animals.csv")).assign(con_type="average")
        animals = next(iter(load_livestock_data(herd).values()))["animals"]
        with self.assertRaisesRegex(ValueError, "Unknown con_type 'average'"):
            ClimateChangeTotals("ireland").CH4_enteric_ch4(animals)


if __name__ == "__main__":
    unittest.main()
