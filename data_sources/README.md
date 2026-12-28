# data_sources

The source files for the bundled database, `src/cattle_lca/database/cattle_database_<version>.db`. Never edit the database by hand. Change a file here and rebuild:

```bash
.venv/bin/python tools/build_database.py
```

The build also regenerates `src/cattle_lca/database/cattle_database_transaction.sql` and `tests/data/*_database.csv`. `tests/database_build_test.py` checks that the committed database equals a fresh build and that every value has provenance.

| file | what it holds |
|---|---|
| `schema.sql` | the five data tables the code reads, as defined in cattle_lca 0.3.1 (column types kept, so values read back identically) |
| `country_values.csv` | `emissions_factors_database` and `animal_features_database`, long format: table, ef_country, column, value. Ireland only |
| `grass.csv`, `concentrate.csv`, `upstream.csv` | `grass_database`, `concentrate_database`, `upstream_database`, one row per type |
| `column_metadata.csv` | for every column: unit, description, status, source id, reference, the Farm LCA workbook cell, note, and the last check against the source (checked_against, checked_on, check_result) |
| `volatile_solids_feeds.csv` | `volatile_solids_feeds`: the feeds used for volatile solids (O'Mara 2006), one row per feed and animal group, each with its own status and source |
| `feed_nutrition.csv` | `feed_nutrition`: the 26 feeds of Teagasc's guide (protein, energy, fibre; dry matter basis), one row per feed. The protein of grazed grass and of the silages is read from here; `is_silage` marks the names accepted in the input column `silage`, `is_default_silage` the one used when it is blank. The concentrate ingredients are held for later use |
| `concentrate_by_cohort.csv` | `concentrate_by_cohort`: the concentrate each cattle cohort eats when its input `con_type` is `concentrate`, dairy or beef, with the protein as fed, the dry matter share and the protein of dry matter; one row per cohort, each with its own source. Any other `con_type` keeps its row in `concentrate.csv` |
| `p_excretion_by_cohort.csv` | `p_excretion_by_cohort`: kg P excreted per head per year, from the Nitrates Regulations (S.I. 42/2025, Schedule 2 Table 6), one row per cattle cohort; dairy cows one row per milk band (`milk_yield_min`, `milk_yield_max`, kg a year). Replaces N x 1.8/5, which is P2O5 per N |
| `methane_conversion_factors.csv` | `methane_conversion_factors`: every value of IPCC 2019 Table 10.12 (Ym, the share of feed energy lost as enteric CH4), one row per animal group, milk level and diet. `is_default` marks the value used unless another diet is asked for |
| `manure_storage_n2o_factors.csv` | `manure_storage_n2o_factors`: direct N2O from stored manure, one row per store (`mm_storage`) and cohort; `all` where every animal has the same factor. Every store of IPCC 2019 Table 10.21 that could hold cattle manure; `is_selectable` marks those that can be named in the input. `cattle_nid_default` is the inventory's mix of pit and deep bedding, with the shares it is worked out from |
| `manure_storage_nh3_factors.csv` | `manure_storage_nh3_factors`: ammonia lost in the house and in the store, one row per store and cohort, as a share of the ammoniacal N. The row of the cohort is used, otherwise the row `all` |
| `manure_spreading_nh3_factors.csv` | `manure_spreading_nh3_factors`: ammonia lost when manure is spread, one row per method (`daily_spreading`) and cohort, as a share of the ammoniacal N. The row of the cohort is used, otherwise the row `all` |
| `manure_store_names.csv` | `manure_store_names`: store names used before 0.4.0 and the names that replace them. Names only, no factors |
| `row_sources.csv` | for every row of the three per-type tables: status, source id, reference, workbook cell, note |
| `sources.csv` | the documents behind the source ids |

Status:
- `inventory`: NID or CRT;
- `ipcc`: the IPCC Guidelines;
- `literature`;
- `expert_judgement`: a value taken on judgement, no published source known;
- `workbook`: taken from the Farm LCA workbook, primary source not yet traced (the workbook is an origin, not a source);
- `not_traced`: no source or origin found yet (source id `none`);
- `key`: an identifier;
- `row`: the source is given per row in `row_sources.csv`.

Check result (`check_result`; blank when a value has not been checked yet):
- `current`: equals the latest edition of its source;
- `superseded`: a newer edition gives another value (in the note);
- `differs from inventory`: Ireland's inventory uses another value (in the note);
- `not traced`: no primary source found yet.

Unit conversions are not data: they are in `src/cattle_lca/resource_manager/units.py`, with the same record in `units.SOURCES`.

Values were exported unchanged from `cattle_database.db` (cattle_lca 0.3.1, git 7522e34), without the `costa rica` rows. Every column has been checked against its source since 2026-12-27 (`tests/checked_columns_test.py`).
