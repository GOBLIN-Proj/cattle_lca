"""Build the package database, ``src/cattle_lca/database/<DATABASE_FILE>``, from ``data_sources/``.

Every value the code reads comes from a file in ``data_sources/``, and the database records where it came from.

Data tables (the code reads these; names, columns and column types are unchanged from cattle_lca 0.3.1):
- ``emissions_factors_database``, ``animal_features_database``: one row per country, built from the long file
  ``data_sources/country_values.csv`` (table, ef_country, column, value). Ireland only: the 0.3.1 ``costa rica``
  rows were removed (decided 2026-12-10).
- ``grass_database``, ``concentrate_database``, ``upstream_database``: one row per type, from
  ``data_sources/grass.csv``, ``concentrate.csv`` and ``upstream.csv``. The tropical grass genera and the Latin
  American feed types are kept as types (decided 2026-12-10).
- Table definitions: ``data_sources/schema.sql`` (the 0.3.1 tables, plus the columns and tables added since).

Characterisation factor tables (weights that turn an emission into an impact score; kept apart from the emission
factors, decided 2026-12-14), one row per factor, each row with its own status and source:
- ``characterisation_factors_cml``: from ``data_sources/characterisation_factors_cml.csv``;
- ``characterisation_factors_ef31``: from ``data_sources/characterisation_factors_ef31.csv``, written by
  ``tools/extract_ef31.py`` from the JRC EF 3.1 package.

Feed table for volatile solids (O'Mara 2006), one row per feed and animal group, each with its own status and source:
- ``volatile_solids_feeds``: from ``data_sources/volatile_solids_feeds.csv``.

Feeds used in Ireland (Teagasc), protein, energy and fibre, one row per feed, each with its own source. Kept apart from
``grass_database`` and ``concentrate_database``, whose averages and production factors must not move:
- ``feed_nutrition``: from ``data_sources/feed_nutrition.csv``;
- ``concentrate_by_cohort``: from ``data_sources/concentrate_by_cohort.csv``, the protein of the concentrate each
  cattle cohort eats (dairy or beef) when the input names ``concentrate``;
- ``p_excretion_by_cohort``: from ``data_sources/p_excretion_by_cohort.csv``, kg P excreted per head per year (Nitrates
  Regulations, Schedule 2 Table 6), dairy cows by milk band.

Enteric CH4 rates (Ym, IPCC 2019 Table 10.12), one row per animal group, milk level and diet, each with its own source:
- ``methane_conversion_factors``: from ``data_sources/methane_conversion_factors.csv``.

Direct N2O from stored manure, one row per store and cohort, each with its own source:
- ``manure_storage_n2o_factors``: from ``data_sources/manure_storage_n2o_factors.csv``.

Ammonia from the house and the store, one row per store and cohort, each with its own source:
- ``manure_storage_nh3_factors``: from ``data_sources/manure_storage_nh3_factors.csv``.

Ammonia from spreading, one row per method and cohort, each with its own source:
- ``manure_spreading_nh3_factors``: from ``data_sources/manure_spreading_nh3_factors.csv``.

Old names of manure stores and the names that replace them (names only, no factors):
- ``manure_store_names``: from ``data_sources/manure_store_names.csv``.

Provenance tables:
- ``column_metadata``: for every column of every data table, its unit, meaning, status, source id, reference
  (table, equation or page), the Farm LCA workbook cell it came from, a note, and the last check against the latest
  edition of its source (what it was checked against, the date, the result; blank when not yet checked);
- ``row_sources``: for the three tables with one row per type, the source of each row;
- ``sources``: the documents behind the source ids;
- ``build_info``: the package version (from the file name), the schema version, and the SHA-256 of every input
  file and of this script.

Status vocabulary:
- ``inventory``: NID or CRT;
- ``ipcc``: the IPCC Guidelines;
- ``literature``;
- ``expert_judgement``: a value taken on judgement, no published source known;
- ``workbook``: taken from the Farm LCA workbook, primary source not yet traced (an origin, not a source);
- ``not_traced``: no source or origin found yet;
- ``key``: an identifier column;
- ``row``: the source is given per row in ``row_sources``.

Check results (``column_metadata.check_result``, and ``SOURCES`` in ``resource_manager/units.py``):
- ``current``: equals the latest edition of its source;
- ``superseded``: a newer edition gives another value (in the note);
- ``differs from inventory``: Ireland's inventory uses another value (in the note);
- ``not traced``: no primary source found yet.

The script also regenerates the copies that must not drift: ``src/cattle_lca/database/cattle_database_transaction.sql``
(an SQL dump) and ``tests/data/<table>.csv``, both CRLF.

Two builds give byte-identical files (same SQLite library). Usage, from the repo root:
    .venv/bin/python tools/build_database.py
"""
import csv
import hashlib
import io
import os
import re
import sqlite3
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCES_DIR = os.path.join(ROOT, "data_sources")
DB_DIR = os.path.join(ROOT, "src", "cattle_lca", "database")
TEST_DATA = os.path.join(ROOT, "tests", "data")

SCHEMA_VERSION = "11"
COUNTRY_TABLES = ["emissions_factors_database", "animal_features_database"]
TYPE_TABLES = {  # table -> (source file, key column)
    "grass_database": ("grass.csv", "grass_genus"),
    "concentrate_database": ("concentrate.csv", "con_type"),
    "upstream_database": ("upstream.csv", "upstream_type"),
}
CF_TABLES = {  # table -> source file; one row per factor, provenance per row
    "characterisation_factors_cml": "characterisation_factors_cml.csv",
    "characterisation_factors_ef31": "characterisation_factors_ef31.csv",
}
VS_TABLES = {"volatile_solids_feeds": "volatile_solids_feeds.csv"}  # one row per feed and animal group
FEED_TABLES = {"feed_nutrition": "feed_nutrition.csv",  # one row per feed
               "concentrate_by_cohort": "concentrate_by_cohort.csv",  # one row per cattle cohort
               "p_excretion_by_cohort": "p_excretion_by_cohort.csv"}  # one row per cattle cohort (dairy: per milk band)
YM_TABLES = {"methane_conversion_factors": "methane_conversion_factors.csv"}  # one row per group, milk level and diet
STORAGE_N2O_TABLES = {"manure_storage_n2o_factors": "manure_storage_n2o_factors.csv"}  # one row per store and cohort
MANURE_NH3_TABLES = {  # one row per store or spreading method, and cohort
    "manure_storage_nh3_factors": "manure_storage_nh3_factors.csv",
    "manure_spreading_nh3_factors": "manure_spreading_nh3_factors.csv",
}
ROW_SOURCED_TABLES = {**CF_TABLES, **VS_TABLES, **FEED_TABLES, **YM_TABLES, **STORAGE_N2O_TABLES, **MANURE_NH3_TABLES}  # tables whose rows carry their own status and source
NAME_TABLES = {"manure_store_names": "manure_store_names.csv"}  # old name -> new name, no values
DATA_TABLES = COUNTRY_TABLES + list(TYPE_TABLES)
CHECK_RESULTS = {"current", "superseded", "differs from inventory", "not traced"}
ROW_STATUSES = {"inventory", "ipcc", "literature", "expert_judgement", "workbook", "not_traced"}
STATUSES = ROW_STATUSES | {"key", "row"}
INPUT_FILES = ["schema.sql", "country_values.csv", "grass.csv", "concentrate.csv", "upstream.csv",
               "column_metadata.csv", "row_sources.csv", "sources.csv"] + list({**ROW_SOURCED_TABLES, **NAME_TABLES}.values())

PROVENANCE_SCHEMA = """
CREATE TABLE "column_metadata" (
    "table_name" TEXT, "column_name" TEXT, "unit" TEXT, "description" TEXT, "status" TEXT,
    "source_id" TEXT, "reference" TEXT, "workbook_cell" TEXT, "note" TEXT,
    "checked_against" TEXT, "checked_on" TEXT, "check_result" TEXT
);
CREATE TABLE "row_sources" (
    "table_name" TEXT, "row_number" INTEGER, "row_key" TEXT, "status" TEXT,
    "source_id" TEXT, "reference" TEXT, "workbook_cell" TEXT, "note" TEXT
);
CREATE TABLE "sources" (
    "source_id" TEXT, "citation" TEXT, "edition" TEXT, "url" TEXT, "url_checked" TEXT, "note" TEXT
);
CREATE TABLE "build_info" ("item" TEXT, "value" TEXT);
"""


def database_file():
    """The database file name, read from ``cattle_lca.database.DATABASE_FILE`` without importing the package."""
    with open(os.path.join(DB_DIR, "__init__.py"), encoding="utf-8") as fh:
        m = re.search(r'^DATABASE_FILE\s*=\s*"([^"]+)"', fh.read(), re.M)
    if not m:
        raise RuntimeError("DATABASE_FILE not found in src/cattle_lca/database/__init__.py")
    return m.group(1)


def _read_csv(name):
    with open(os.path.join(SOURCES_DIR, name), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def _value(text):
    """CSV text -> SQLite value: '' is NULL, integers stay integers, everything else is a float or text."""
    if text == "":
        return None
    if re.fullmatch(r"-?\d+", text):
        return int(text)
    try:
        return float(text)
    except ValueError:
        return text


def _sha256(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def _columns(con, table):
    return [r[1] for r in con.execute(f'PRAGMA table_info("{table}")')]


def _check(con, meta, row_sources, sources):
    """Every column and row has provenance; every reference resolves. Raises ValueError on the first gap."""
    source_ids = {s["source_id"] for s in sources}
    seen = set()
    for m in meta:
        key = (m["table"], m["column"])
        if key in seen:
            raise ValueError(f"column_metadata: duplicate {key}")
        seen.add(key)
        if m["status"] not in STATUSES:
            raise ValueError(f"column_metadata: bad status {m['status']!r} for {key}")
        if m["status"] not in ("key", "row") and m["source_id"] not in source_ids:
            raise ValueError(f"column_metadata: unknown source {m['source_id']!r} for {key}")
        check = (m["checked_against"], m["checked_on"], m["check_result"])
        if any(check) and not (all(check) and m["check_result"] in CHECK_RESULTS):
            raise ValueError(f"column_metadata: incomplete or unknown check {check} for {key}")
    for table in DATA_TABLES + list(ROW_SOURCED_TABLES) + list(NAME_TABLES):
        cols = set(_columns(con, table))
        documented = {c for t, c in seen if t == table}
        if cols != documented:
            raise ValueError(f"column_metadata for {table}: missing {sorted(cols - documented)}, "
                             f"extra {sorted(documented - cols)}")
    for table, (_, key_col) in TYPE_TABLES.items():
        keys = [r[0] for r in con.execute(f'SELECT "{key_col}" FROM "{table}" ORDER BY rowid')]
        repeated = sorted({k for k in keys if keys.count(k) > 1})
        if repeated:
            raise ValueError(f"{table}: rows with the same name, only the last could be read: {repeated}")
        rs = [r for r in row_sources if r["table"] == table]
        if [(int(r["row"]), r["key"]) for r in rs] != list(enumerate(keys, 1)):
            raise ValueError(f"row_sources for {table} do not match its rows one for one")
        for r in rs:
            if r["status"] not in ROW_STATUSES or r["source_id"] not in source_ids:
                raise ValueError(f"row_sources: bad status or source for {table} row {r['row']}")
    for table in ROW_SOURCED_TABLES:
        for n, (status, source) in enumerate(con.execute(f'SELECT status, source_id FROM "{table}"'), 1):
            if status not in ROW_STATUSES or source not in source_ids:
                raise ValueError(f"{table}: bad status or source in row {n}")


def build(db_path):
    """Build the database at ``db_path`` (overwritten)."""
    if os.path.exists(db_path):
        os.remove(db_path)
    with open(os.path.join(SOURCES_DIR, "schema.sql"), encoding="utf-8") as fh:
        schema = fh.read()
    meta, row_sources, sources = _read_csv("column_metadata.csv"), _read_csv("row_sources.csv"), _read_csv("sources.csv")

    con = sqlite3.connect(db_path)
    try:
        con.executescript(schema + PROVENANCE_SCHEMA)

        values = _read_csv("country_values.csv")
        for table in COUNTRY_TABLES:
            cols = _columns(con, table)
            countries = []
            for v in values:
                if v["table"] == table and v["ef_country"] not in countries:
                    countries.append(v["ef_country"])
            for country in countries:
                row = {v["column"]: _value(v["value"]) for v in values
                       if v["table"] == table and v["ef_country"] == country}
                unknown = set(row) - set(cols)
                if unknown:
                    raise ValueError(f"country_values: unknown columns for {table}: {sorted(unknown)}")
                row["ef_country"] = country
                con.execute(f'INSERT INTO "{table}" VALUES ({",".join("?" * len(cols))})',
                            [row.get(c) for c in cols])

        for table, (fn, _) in TYPE_TABLES.items():
            cols = _columns(con, table)
            for r in _read_csv(fn):
                if list(r) != cols:
                    raise ValueError(f"{fn}: columns differ from {table}")
                con.execute(f'INSERT INTO "{table}" VALUES ({",".join("?" * len(cols))})',
                            [_value(r[c]) for c in cols])

        for table, fn in {**ROW_SOURCED_TABLES, **NAME_TABLES}.items():
            cols = _columns(con, table)
            for r in _read_csv(fn):
                if list(r) != cols:
                    raise ValueError(f"{fn}: columns differ from {table}")
                con.execute(f'INSERT INTO "{table}" VALUES ({",".join("?" * len(cols))})',
                            [_value(r[c]) for c in cols])

        _check(con, meta, row_sources, sources)

        con.executemany('INSERT INTO "column_metadata" VALUES (?,?,?,?,?,?,?,?,?,?,?,?)',
                        [(m["table"], m["column"], m["unit"], m["description"], m["status"], m["source_id"],
                          m["reference"], m["workbook_cell"], m["note"], m["checked_against"], m["checked_on"],
                          m["check_result"]) for m in meta])
        con.executemany('INSERT INTO "row_sources" VALUES (?,?,?,?,?,?,?,?)',
                        [(r["table"], int(r["row"]), r["key"], r["status"], r["source_id"], r["reference"],
                          r["workbook_cell"], r["note"]) for r in row_sources])
        con.executemany('INSERT INTO "sources" VALUES (?,?,?,?,?,?)',
                        [(s["source_id"], s["citation"], s["edition"], s["url"], s["url_checked"], s["note"])
                         for s in sources])
        version = re.search(r"_(\d+\.\d+\.\d+)\.db$", database_file()).group(1)
        info = [("package_version", version), ("schema_version", SCHEMA_VERSION)]
        info += [(f"sha256:data_sources/{f}", _sha256(os.path.join(SOURCES_DIR, f))) for f in INPUT_FILES]
        info.append(("sha256:tools/build_database.py", _sha256(os.path.abspath(__file__))))
        con.executemany('INSERT INTO "build_info" VALUES (?,?)', info)
        con.commit()
        con.execute("VACUUM")
    finally:
        con.close()


def write_copies(db_path):
    """Regenerate the SQL dump and the tests/data CSV copies (CRLF) from the built database."""
    con = sqlite3.connect(db_path)
    try:
        dump = "\n".join(con.iterdump()) + "\n"
        with open(os.path.join(DB_DIR, "cattle_database_transaction.sql"), "w", newline="", encoding="utf-8") as fh:
            fh.write(dump.replace("\r\n", "\n").replace("\n", "\r\n"))
        for table in DATA_TABLES + list(ROW_SOURCED_TABLES) + list(NAME_TABLES):
            cur = con.execute(f'SELECT * FROM "{table}" ORDER BY rowid')
            buf = io.StringIO()
            w = csv.writer(buf, lineterminator="\r\n")
            w.writerow([d[0] for d in cur.description])
            for row in cur.fetchall():
                w.writerow(["" if v is None else (v if isinstance(v, str) else repr(v)) for v in row])
            with open(os.path.join(TEST_DATA, f"{table}.csv"), "w", newline="", encoding="utf-8") as fh:
                fh.write(buf.getvalue())
    finally:
        con.close()


def main():
    db_path = os.path.join(DB_DIR, database_file())
    build(db_path)
    write_copies(db_path)
    print(f"built {os.path.relpath(db_path, ROOT)}")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, RuntimeError) as e:
        print(f"build failed: {e}", file=sys.stderr)
        sys.exit(1)
