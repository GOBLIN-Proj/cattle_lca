"""Methane conversion factor of the store `solid`, a heap: 0.02 (dossier F35, owner 2026-12-27).

IPCC 2019 Refinement Vol 4 Ch 10 Table 10.17, p. 10.68, solid storage, cool climate: 2.00% (IPCC 2006 and the Farm LCA
workbook, REFS!AP39, the same). It was 0.10, with no source. The inventory has no heaps for cattle (CRT 2026 Table
3.B(b), 2020); its 21% for solid manure is for deep bedding, a store of its own here. The numbers are written out here
on purpose.
"""
import os
import sqlite3
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from forage_protein_test import _herd  # noqa: E402

from cattle_lca.database import DATABASE_FILE, get_local_dir  # noqa: E402
from cattle_lca.lca import ClimateChangeTotals  # noqa: E402
from cattle_lca.resource_manager.cattle_lca_data_manager import LCADataManager  # noqa: E402


class SolidHeapMethaneTestCase(unittest.TestCase):
    def test_a_heap_is_not_deep_bedding(self):
        dm = LCADataManager("ireland")
        self.assertEqual(dm.get_storage_MCF("solid"), 0.02)
        self.assertEqual(dm.get_storage_MCF("deep bedding"), 0.21)
        self.assertEqual(dm.get_storage_MCF("cattle_nid_default"), 0.21)

    def test_worked_suckler_cow_2020(self):
        """1.23 kg CH4 a year on a heap (5.17 at 0.10), 10.59 on the national average store."""
        total = ClimateChangeTotals("ireland").Total_manure_ch4
        self.assertAlmostEqual(total(_herd(mm_storage="solid").suckler_cows), 1.23, 2)
        self.assertAlmostEqual(total(_herd(mm_storage="cattle_nid_default").suckler_cows), 10.59, 2)

    def test_source_is_recorded(self):
        with sqlite3.connect(os.path.join(get_local_dir(), DATABASE_FILE)) as con:
            status, source, reference = con.execute(
                "SELECT status, source_id, reference FROM column_metadata WHERE table_name='emissions_factors_database' "
                "AND column_name='ef_mcf_solid_storage'").fetchone()
        self.assertEqual((status, source), ("ipcc", "ipcc2019_v4_ch10"))
        self.assertIn("Table 10.17", reference)


if __name__ == "__main__":
    unittest.main()
