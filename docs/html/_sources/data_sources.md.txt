# The package database and its sources

The emission factors, feed values and animal features come from a SQLite database shipped with the package,
`src/cattle_lca/database/cattle_database_0.4.0.db`. The version in the name is the package version that built it.

## How it is built
`tools/build_database.py` builds the database from the CSV files in `data_sources/`; two builds give the same file.
Never edit the database by hand: change a file in `data_sources/` and build again. `data_sources/README.md` says what
each file holds.

The database records where its values come from:

- `column_metadata`: for every column, its unit, description, status, source, reference and last check;
- `row_sources`: the source of each grass, concentrate and bought input. The newer tables have their source in each row;
- `sources`: the documents behind the source names;
- `build_info`: the package version and the SHA-256 of every input file.

## What the status of a value means

| status | meaning |
|---|---|
| `inventory` | Ireland's national inventory |
| `ipcc` | the IPCC Guidelines |
| `literature` | a published paper, report or regulation |
| `expert_judgement` | a value taken on judgement; no published source is known |
| `workbook` | from the Farm LCA workbook; first source not yet traced |
| `not_traced` | no source found yet |
| `key` | a name, such as the country or the cohort, not a value |
| `row` | the source is given for each row |

The Farm LCA workbook is the origin of this package. Where the inventory and the workbook differ, the inventory is followed. The `check_result` column says how a value
compares with the latest edition of its source: `current`, `superseded`, `differs from inventory` or `not traced`.

## Main sources

- EPA (2026) [Ireland's National Inventory Document and Common Reporting Tables 2026](https://www.epa.ie/publications/monitoring--assessment/climate-change/air-emissions/irelands-national-inventory-submissions-2026.php): N excretion, N2O from grazing and fertiliser, leaching, milk, protein of dairy concentrate, comparison of results.
- EPA (2026) [Ireland's Informative Inventory Report 2026](https://www.epa.ie/publications/monitoring--assessment/climate-change/air-emissions/IIR-2026-Ireland_final.pdf): ammonia from housing, storage, spreading and fertiliser.
- IPCC [2006 Guidelines, Vol. 4](https://www.ipcc-nggip.iges.or.jp/public/2006gl/vol4.html) and [2019 Refinement, Vol. 4](https://www.ipcc-nggip.iges.or.jp/public/2019rf/vol4.html): energy needs, enteric CH4, manure CH4, N2O from stored and spread manure, CO2 from lime and urea.
- O'Mara (2006) [Development of Emission Factors for the Irish Cattle Herd](https://www.epa.ie/publications/research/reports/climate-change-development-of-emission-factors-for-the-irish-cattle-herd.php): volatile solids, mature weight of cows, milk of suckler cows.
- Henn et al. (2023) [Improved representation of cattle herd dynamics](https://doi.org/10.1016/j.agsy.2023.103772): weight gains, birth weight, mature weight of bulls.
- Brook et al. (2022) [Silvopastoral systems for offsetting livestock emissions in the tropics](https://doi.org/10.1007/s13593-022-00834-z): energy of milk and live weight, to share emissions between milk and meat.
- Teagasc (2026) [Nutritional Characteristics of Feed Ingredients for Ruminants](https://teagasc.ie/wp-content/uploads/Nutritional-Characteristics-of-Feed-Ingredients-for-Ruminants.pdf): protein of grass and silage.
- Irish Grain and Feed Association, [Sustainability](https://igfa.ie/sustainability/): protein of beef concentrate.
- [S.I. No. 42 of 2025](https://www.irishstatutebook.ie/eli/2025/si/42/made/en/pdf), Schedule 2 Table 6: phosphorus excreted.
- [doi:10.1111/gcbb.12189](https://doi.org/10.1111/gcbb.12189): share of phosphorus that leaches.
- European Commission, Joint Research Centre, [Environmental Footprint 3.1](https://knowledge-for-policy.ec.europa.eu/european-platform-life-cycle-assessment-eplca/life-cycle-data-network-lcdn/reference-package_en): eutrophication weights, EF 3.1.
- CML-IA, Leiden University: eutrophication weights, CML.
- ecoinvent: footprints of bought inputs; nine of them are expert judgement.

The full list, with editions, is the `sources` table of the database.
