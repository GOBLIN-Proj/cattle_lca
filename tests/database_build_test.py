"""The bundled database is built from data_sources/ by tools/build_database.py, and every value has provenance.

Run from a scratch copy of tests/ (see CLAUDE.md), set CATTLE_LCA_REPO to the repository root so the builder and
data_sources/ can be found. Nothing is written into the repository: test builds go to a temporary directory.
"""
import os
import sqlite3
import sys
import tempfile
import unittest

ROOT = os.environ.get("CATTLE_LCA_REPO") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build_database as B  # noqa: E402

from cattle_lca.database import DATABASE_FILE, get_local_dir  # noqa: E402

COMMITTED = os.path.join(get_local_dir(), DATABASE_FILE)


def _dump(path, tables):
    con = sqlite3.connect(path)
    try:
        out = {}
        for t in tables:
            cols = [r[1] for r in con.execute(f'PRAGMA table_info("{t}")')]
            typed = ", ".join(f'"{c}", typeof("{c}")' for c in cols)
            out[t] = (cols, con.execute(f'SELECT {typed} FROM "{t}" ORDER BY rowid').fetchall())
        return out
    finally:
        con.close()


class DatabaseBuildTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.built = os.path.join(cls.tmp.name, "a.db")
        B.build(cls.built)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_file_name_carries_version(self):
        self.assertRegex(DATABASE_FILE, r"^cattle_database_\d+\.\d+\.\d+\.db$")
        self.assertTrue(os.path.exists(COMMITTED))

    def test_two_builds_are_byte_identical(self):
        second = os.path.join(self.tmp.name, "b.db")
        B.build(second)
        with open(self.built, "rb") as a, open(second, "rb") as b:
            self.assertEqual(a.read(), b.read())

    def test_committed_database_equals_a_fresh_build(self):
        tables = B.DATA_TABLES + list(B.ROW_SOURCED_TABLES) + list(B.NAME_TABLES) + ["column_metadata", "row_sources", "sources", "build_info"]
        self.assertEqual(_dump(COMMITTED, tables), _dump(self.built, tables))

    def test_every_column_has_provenance(self):
        con = sqlite3.connect(COMMITTED)
        try:
            for t in B.DATA_TABLES:
                cols = {r[1] for r in con.execute(f'PRAGMA table_info("{t}")')}
                meta = con.execute('SELECT column_name, status, source_id FROM column_metadata WHERE table_name=?',
                                   (t,)).fetchall()
                self.assertEqual(cols, {m[0] for m in meta}, t)
                for col, status, source in meta:
                    self.assertIn(status, B.STATUSES, (t, col))
                    if status not in ("key", "row"):
                        self.assertTrue(source, (t, col))
        finally:
            con.close()

    def test_every_type_row_has_a_source(self):
        con = sqlite3.connect(COMMITTED)
        try:
            source_ids = {r[0] for r in con.execute("SELECT source_id FROM sources")}
            for t, (_, key) in B.TYPE_TABLES.items():
                keys = [r[0] for r in con.execute(f'SELECT "{key}" FROM "{t}" ORDER BY rowid')]
                rows = con.execute('SELECT row_number, row_key, status, source_id FROM row_sources '
                                   'WHERE table_name=? ORDER BY row_number', (t,)).fetchall()
                self.assertEqual([(r[0], r[1]) for r in rows], list(enumerate(keys, 1)), t)
                for _, k, status, source in rows:
                    self.assertIn(status, B.ROW_STATUSES, (t, k))
                    self.assertIn(source, source_ids, (t, k))
        finally:
            con.close()

    def test_not_traced_is_marked_as_such(self):
        con = sqlite3.connect(COMMITTED)
        try:
            for table in ("column_metadata", "row_sources"):
                for status, source in con.execute(f"SELECT status, source_id FROM {table}"):
                    self.assertEqual(status == "not_traced", source == "none", (table, status, source))
        finally:
            con.close()

    def test_only_ireland(self):
        con = sqlite3.connect(COMMITTED)
        try:
            for t in B.COUNTRY_TABLES:
                self.assertEqual([r[0] for r in con.execute(f'SELECT ef_country FROM "{t}"')], ["ireland"], t)
        finally:
            con.close()

    def test_build_info_records_version_and_inputs(self):
        con = sqlite3.connect(COMMITTED)
        try:
            info = dict(con.execute("SELECT item, value FROM build_info"))
        finally:
            con.close()
        self.assertEqual("cattle_database_%s.db" % info["package_version"], DATABASE_FILE)
        for f in B.INPUT_FILES:
            self.assertEqual(len(info[f"sha256:data_sources/{f}"]), 64)


if __name__ == "__main__":
    unittest.main()
