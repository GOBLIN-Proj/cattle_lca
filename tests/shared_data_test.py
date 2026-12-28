"""The database is read once for each totals class, and its stages share what was read."""
import unittest
from unittest import mock

import cattle_lca.lca as lca
from cattle_lca.resource_manager.cattle_lca_data_manager import LCADataManager
from cattle_lca.resource_manager.database_manager import DataManager

TABLES = 16
TOTALS = ("ClimateChangeTotals", "EutrophicationTotals", "AirQualityTotals")
STAGES = ("Energy", "GrassFeed", "GrazingStage", "HousingStage", "StorageStage", "DailySpread", "FertiliserInputs",
          "Upstream", "Allocation")


def tables_read(build):
    """The names of the tables read while build() runs."""
    names, read = [], DataManager._read

    def counted(self, table, *args, **kwargs):
        names.append(table)
        return read(self, table, *args, **kwargs)
    with mock.patch.object(DataManager, "_read", counted):
        build()
    return names


def managers(obj):
    """Every data manager in an object and in the stages it holds."""
    found = [obj.data_manager_class]
    for part in vars(obj).values():
        if type(part).__module__ == lca.__name__:
            found += managers(part)
    return found


class SharedDataTestCase(unittest.TestCase):
    def test_each_class_reads_each_table_once(self):
        for name in TOTALS + STAGES:
            with self.subTest(cls=name):
                names = tables_read(lambda: getattr(lca, name)("ireland"))
                self.assertEqual((len(names), len(set(names))), (TABLES, TABLES))

    def test_all_stages_share_one_data_manager(self):
        for name in TOTALS + STAGES:
            with self.subTest(cls=name):
                self.assertEqual(len({id(m) for m in managers(getattr(lca, name)("ireland"))}), 1)

    def test_a_data_manager_can_be_handed_in(self):
        data = LCADataManager("ireland")
        for name in TOTALS + STAGES:
            with self.subTest(cls=name):
                self.assertEqual(tables_read(lambda: getattr(lca, name)("ireland", data)), [])
                self.assertIs(getattr(lca, name)("ireland", data).data_manager_class, data)

    def test_separate_objects_do_not_share(self):
        # No hidden store of data: a new object reads the database again.
        self.assertIsNot(lca.Energy("ireland").data_manager_class, lca.Energy("ireland").data_manager_class)


if __name__ == "__main__":
    unittest.main()
