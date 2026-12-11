# Changelog

## [0.4.0] - unreleased (branch `0.4.0`)

### Upgrading from 0.3.1
- **No code change is needed downstream.** Every public class, method and signature that other packages call is unchanged. The input DataFrame columns are unchanged, apart from one new optional column (`milk_protein`, below).
- **Results change.** N excretion now follows the national inventory method (below). Every output that starts from N excreted falls by about 13% for the national 2020 herd:
  - N2O from pasture, storage and spreading;
  - NH3;
  - N and P leaching;
  - the eutrophication and air-quality totals.

  Methane and upstream outputs do not change.
- **New optional input column `milk_protein`** (% of milk) on the animal DataFrame. It is used for the N in milk. When the column is missing or a value is blank, the database default applies (3.55%, Ireland 2020).
- **The database file is renamed** `cattle_database_0.4.0.db`. It is built from `data_sources/` and records a source for every value. Only `DataManager` opens it.
- **Removed:**
  - the fixed N retention fractions: the `*_n_retention` database columns, the `Animal_Features.get_*_n_retention()` getters, and the `"N_retention"` entry of `LCADataManager.cohorts_data`. No GOBLIN package uses them (checked 2026-12-10).
  - the `costa rica` rows of the country tables (emission factors and animal features). The tropical grass genera and Latin American feed types stay in the grass and concentrate tables as types.

### Changed
- **N excretion by the NID mass balance (changes results).**
  - **What happens physically.** An animal eats N in grass and concentrate. Some of it leaves in milk or is built into new body tissue (retained); the rest is excreted in dung and urine. Excreted N is the starting point for every N2O, NH3 and leaching output.
  - **Before (0.3.1).** N excreted = concentrate N × (1 − r) + grass N × (1 − 0.02):
    - `r` was a fixed fraction from the database: 0.02 for dairy cows, 0.07 for every other cohort.
    - The 0.02 on grass was written into the code for every cohort, and grass is most of the diet (about 85% of a dairy cow's N).
    - So in effect every animal kept about 2% of the N it ate, whatever its milk yield or growth.
    - The ancestor Farm LCA workbook used fixed IPCC defaults on the whole diet instead: 0.20 for dairy cows, 0.07 for others.
  - **Now.** The method of Ireland's National Inventory Document (NID 2026, Annex 3.3.E, Eq 10.31-10.33, printed pp. 365-366), applied to each cohort with the package's own weights and weight gains:
    - N intake (Eq 10.32) = GE × 365 / 18.8 × CP% / 100 / 6.25, for the concentrate and grass parts of the diet, each with its own gross energy and crude protein;
    - N retained (Eq 10.33) = 365 × [milk kg × milk protein% / 100 / 6.38 + WG × (268 − 7.03 × NEg / WG) / 1000 / 6.25];
    - N excreted (Eq 10.31) = N intake − N retained.
  - **The factors, each a database column with its source:**

    | factor | value | what it does | column | source |
    |---|---|---|---|---|
    | GE per kg dry matter | 18.8 MJ/kg DM | energy eaten ÷ 18.8 = kg feed eaten (the IPCC default, used before, is 18.45) | `ef_nex_gross_energy_per_kg_dm` | NID 2026 Eq 10.32 (citing O'Mara 2006) |
    | protein to N | 6.25 | kg protein ÷ 6.25 = kg N (protein is about 16% N); used for feed and for weight gain | `ef_nex_protein_to_n` | NID 2026 Eq 10.32, 10.33 |
    | milk protein to N | 6.38 | kg milk protein ÷ 6.38 = kg milk N | `ef_nex_milk_protein_to_n` | NID 2026 Eq 10.33 |
    | gain protein constants | 268 and 7.03 | g protein per kg gained = 268 − 7.03 × (MJ NEg per kg gained); a fatter gain holds more energy and less protein | `ef_nex_gain_protein_intercept`, `ef_nex_gain_protein_neg_slope` | NID 2026 Eq 10.33 (NRC 1996 Eq 3-8) |
    | milk protein (default) | 3.552% | share of milk that is protein | `milk_protein_percent` | NIR 2024 Annex 3.3, Table 3.3.J(ii), 2020 (published as the fraction 0.03551998071359691) |

    Milk kg = daily milk (litres) × 1.033 kg/l, the milk density the package already used. NEg is the package's own net energy for growth (IPCC Eq 10.6). The weight-gain term applies only to cohorts that gain weight.
  - **Worked cases** (2020 national herd):
    - **Dairy cow:**
      - eats 49.7 MJ/day from concentrate and 218.0 from grass;
      - ÷ 18.8 gives 965 + 4,232 kg feed a year;
      - × crude protein (13.8%, 18.5%) and ÷ 6.25 gives 21.3 + 125.3 = 146.6 kg N eaten;
      - milk: 15.45 kg/day × 3.552% = 200 kg protein a year, ÷ 6.38 = 31.4 kg N;
      - **excreted 115.2 kg N** (was 146.4; inventory 108.5). She keeps 21%.
    - **DxD steer, 1-2 years:**
      - eats 83.6 kg N a year;
      - gains 0.81 kg/day, which needs 11.34 MJ NEg/day, so 14.0 MJ per kg gained;
      - 268 − 7.03 × 14.0 = 169.6 g protein per kg gained;
      - 296 kg gained a year × 0.1696 = 50.1 kg protein, ÷ 6.25 = 8.0 kg N;
      - **excreted 75.6 kg N** (was 83.5). It keeps 10%.
    - **Bulls:** no milk and no gain, so they keep nothing and excrete all they eat (96.9 kg N, was 96.6).
  - **Effect on the national 2020 herd** (grassland_production's herd, 6.83 M head):

    | | before | after | inventory |
    |---|---|---|---|
    | dairy cow, kg N/head | 146.4 | 115.2 | 108.5 |
    | calves, kg N/head | 34-47 | 27-37 | 32-35 |
    | cattle 1-2 years | 74-102 | 69-95 | 70-74 |
    | cattle over 2 years | 64-96 | 64-94 | 45-46 |
    | suckler cows | 96.3 | 93.7 | 75.0 |
    | N excreted, all cattle, kt N | 593.9 | 515.3 | 449.9 (CRT 2026, 7.22 M head) |
    | N to pasture, kt N | 324.5 | 283.0 | 258.9 |

    Pasture N2O, storage N2O, spreading N2O, NH3, leaching and the eutrophication totals each fall by 12.8-13.8%. Cattle over 2 years stay well above the inventory under any retention method; the cause is their intake and weight-gain data, which is still to be traced.
  - **New public methods:** `Energy.n_intake_per_year`, `Energy.n_retention_per_year` and `Energy.n_excretion_per_year` (kg N/head/year), so each step can be checked. `GrazingStage.net_excretion_GRAZING` and `HousingStage.net_excretion_HOUSED` now return `n_excretion_per_year` × the share of time outdoors or indoors.
  - **Why:** alignment with the inventory, and production sensitivity. Retention now responds to milk yield, milk protein and growth rate, which is the point of a Tier 2 model. An inventory compiler independently recommended the same production-based mass balance.
  - Decision record: the review dossier D-Nex (owner, 2026-12-10). Commit ab0bd81.
- **Database rebuilt from source files, with a source for every value (no change in results).**
  - `tools/build_database.py` builds `src/cattle_lca/database/cattle_database_0.4.0.db` from the files in `data_sources/`, and two builds give the same file. The file name comes from `cattle_lca.database.DATABASE_FILE`.
  - The tables the code reads keep their names and columns.
  - New tables record provenance:
    - `column_metadata`: unit, description, status, source, reference and the Farm LCA workbook cell, for every column;
    - `row_sources`: a source for each row of the grass, concentrate and upstream tables;
    - `sources`: the documents;
    - `build_info`: the version and a SHA-256 of every input file.
  - Each value has a status:
    - `inventory`: NID or CRT;
    - `ipcc`;
    - `literature`;
    - `workbook`: taken from the Farm LCA workbook, primary source not yet traced (the workbook is an origin, not a source);
    - `not_traced`: no source found yet.

    Values without a source are labelled, not left blank.
  - `cattle_database_transaction.sql` and `tests/data/*_database.csv` are now generated by the build. The emission-factor CSV copy had been missing two columns, and one feed value in the concentrate copy had been rounded.
  - See `data_sources/README.md`. Commit 345eb48.

### Added
- **Golden outputs test** (`tests/golden_outputs_test.py`, `tests/golden/`): every public method on two input sets, the package example and the national 2020 herd, compared exactly. The expected files change only in a commit that is meant to change results.
- **Database build test** (`tests/database_build_test.py`): rebuilds are identical, the committed file equals a fresh build, and every column and row has a source.
- **N excretion test** (`tests/n_excretion_test.py`): the NID method with its numbers written out, the milk protein input and its default, and the database factors with their sources.

### Known issues (found in the review, not yet changed)
- `Animal_Features` reads the DxB male calves' weight gain from the female column (0.53 kg/day in place of 0.54). This affects their growth energy, intake and N retention.
- Spreading N2O multiplies the indirect part by the population but not the direct part (`ClimateChangeTotals.Total_N2O_Spreading`). Measured on the national 2020 herd: 0.92 kt N2O reported, against 3.84 kt with the direct part multiplied too.
- Grazing volatile solids scale only the concentrate part by the share of time outdoors. Fixing this lowers manure CH4 by 8.7% (national 2020).
- Database values that differ from the Farm LCA workbook:
  - growth coefficient for bulls 1.0 (workbook and IPCC 1.2);
  - broadcast slurry NH3 0.342 (workbook 0.324);
  - solid manure spreading NH3 0.68 (0.683);
  - concentrate upstream CO2e 0.577 (0.56);
  - electricity upstream CO2e 0.01028 kg/kWh (0.3548, ecoinvent 3.9);
  - two upstream rows share the name `natual_gas_heat_more_than_100kw_condensing_modulating`.
- `tests/emissions_calculation_test.py` calls `upstream_and_inputs_and_fuel_co2()` without its `total_lime_fert` argument, and errors (as in 0.3.1).
