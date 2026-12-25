"""Each row of the upstream table has its own name (dossier F5).

Two natural gas rows shared the name of the large boiler, misspelt, so the small boiler's figures could not be read.
"""
import os
import sqlite3
import sys
import unittest
from unittest import mock

REPO = os.environ.get("CATTLE_LCA_REPO", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(REPO, "tools"))
import build_database as B  # noqa: E402

from cattle_lca.resource_manager.data_loader import Loader  # noqa: E402

SMALL = "natural_gas_heat_less_than_100kw_condensing_modulating"
LARGE = "natural_gas_heat_more_than_100kw_condensing_modulating"
GETTERS = ("fu", "kg_co2e", "kg_po4e", "kg_so2e", "mje", "kg_sbe")


class UpstreamNamesTestCase(unittest.TestCase):
    def setUp(self):
        self.upstream = Loader("ireland").upstream

    def _row(self, name):
        return tuple(getattr(self.upstream, f"get_upstream_{g}")(name) for g in GETTERS)

    def test_each_boiler_has_its_own_values(self):
        self.assertEqual(self._row(SMALL), ("kwhth", 0.25668, 0.00045, 0.0022212, 4.408316008, 0.0021204))
        self.assertEqual(self._row(LARGE), ("kwhth", 0.23976, 2.88e-05, 0.00017712, 4.221205821, 0.0020304))

    def test_every_row_can_be_read(self):
        names = list(self.upstream.get_data()["upstream_type"])
        self.assertEqual(len(names), len(set(names)))
        self.assertEqual(set(self.upstream.upstream), set(names))

    def test_build_stops_on_a_repeated_name(self):
        read = B._read_csv

        def repeated(name):
            rows = read(name)
            if name in ("upstream.csv", "row_sources.csv"):
                for row in rows:
                    for column in ("upstream_type", "key"):
                        if row.get(column) == SMALL:
                            row[column] = LARGE
            return rows

        con = sqlite3.connect(":memory:")
        with mock.patch.object(B, "_read_csv", repeated), mock.patch.object(B.sqlite3, "connect", lambda path: con):
            with self.assertRaisesRegex(ValueError, "same name"):
                B.build(":memory:")


if __name__ == "__main__":
    unittest.main()
