# Changelog

## [0.4.0] - unreleased (branch `0.4.0`)

### Upgrading from 0.3.1
- **Two code changes are needed downstream**, in goblin_lite, geo_goblin_py and geo_goblin_catchment, when they take 0.4.0:
  - three eutrophication methods have new names, and the old names are removed; the table is under *Eutrophication methods renamed* below;
  - amounts of fertiliser, lime, diesel and electricity must be passed by name; see *Amounts by name only* below.

  Every other public class, method and signature that other packages call is unchanged. The input DataFrame columns are unchanged, apart from three new optional columns (`milk_fat`, `milk_protein` and `silage`, below).
- **The national inventory takes priority over the Farm LCA workbook** (decided 2026-12-15). Where the two give different values or methods, the inventory (NID 2026) is followed. The workbook is kept where the inventory gives nothing, as for the CML eutrophication weights. Values that still come from the workbook, from IPCC defaults or from expert judgement are marked as such in the database (*Known issues*).
- **Results change.** N excretion now follows the national inventory method (below). Every output that starts from N excreted falls by about 13% for the national 2020 herd:
  - N2O from pasture, storage and spreading;
  - NH3;
  - N and P leaching;
  - the eutrophication and air-quality totals.

  Methane and upstream outputs do not change with it.
- **Spreading N2O rises** (`ClimateChangeTotals.Total_N2O_Spreading`, which goblin_lite and geo_goblin_py write to `manure_applied_N`). The direct part is now counted for every animal, not once per cohort (below): national 2020 herd 0.79 → 3.31 kt N2O. No code change is needed downstream; the method keeps its name, argument and units.
- **N2O from deposited ammonia rises by 40%** (EF4 0.01 → 0.014, below), and with it `Total_storage_N2O`, `Total_N2O_Spreading`, `N2O_total_PRP_N2O_indirect` and `N2O_fertiliser_indirect`. National 2020 cattle N2O 10.51 → 11.22 kt. The eutrophication totals do not change with it. No code change is needed downstream.
- **Direct N2O from spread manure falls by 40%** (EF1 0.01 → 0.006, below): `Total_N2O_Spreading` and `Total_N2O_Spreading_direct`. National 2020 cattle N2O 11.22 → 10.22 kt. No code change is needed downstream.
- **Manure CH4 falls by 8.7%** (grazing volatile solids corrected, below): `CH4_manure_management`, `Total_manure_ch4` and the grazing VS and CH4 per head. National 2020 cattle 40.46 → 36.95 kt CH4. No code change is needed downstream.
- **Manure CH4 then rises, to the national inventory method** (volatile solids, B0 and MCF, below): `CH4_manure_management`, `Total_manure_ch4`, and the volatile solids and manure CH4 per head. National 2020 cattle 36.95 → 68.06 kt CH4. No code change is needed downstream, but **the hours indoors passed in should be the inventory's stored share of manure**; with the current livestock_generation hours a dairy cow comes out 32% above the inventory.
- **Weight gains of young cattle are now those of livestock_generation** (below). Every feed-related output of young cattle changes, from −10% to +14% enteric CH4 per head; every national 2020 total changes by less than 0.5%. No code change is needed downstream.
- **Enteric CH4 falls by 3.1%, and the dairy cow's rate now follows her milk yield** (IPCC 2019, below): `CH4_enteric_ch4`, `Enteric_CH4`. National 2020 cattle 456.6 → 442.5 kt CH4. No code change is needed downstream: the yield is the `daily_milk` (litres) already passed in.
- **Direct N2O from stored manure: new factors by store, and new store names** (below). `Total_storage_N2O_direct`, `Total_storage_N2O`.
  - A herd on `tank liquid` (now `tank_liquid_covered`) rises by 20%: national 2020 cattle 1.53 → 1.83 kt N2O. No code change is needed downstream.
  - The input column `mm_storage` accepts three new names: `cattle_nid_default` (the national inventory's mix of stores; 1.20 kt for the same herd, inventory 0.99), `pit storage` and `deep bedding`. No new input column.
  - grassland_production picks cattle by the exact text `tank liquid` and must change before a herd that passes through it uses the new names.
- **Ammonia from house and store: a factor each, and clearer names for the slurry tank** (below).
  - `total_manure_NH3_AQ` falls by 37%: national 2020 cattle 71.0 → 44.5 kt NH3-N. With it fall the indirect storage N2O and the manure eutrophication.
  - More N then reaches the field: `DailySpread.net_excretion_SPREAD` rises by 17% (160 → 187 kt N), and `Total_N2O_Spreading` from 2.51 to 2.93 kt N2O. grassland_production reads this N as organic fertiliser.
  - **Store names in `mm_storage`:** `tank liquid` is now `tank_liquid_covered`, and `tank solid` is now `tank_liquid_uncovered`. The old names still work in 0.4.0 and give the same results, with a `DeprecationWarning`; they will be removed in the next release. No code change is needed downstream yet.
- **Ammonia from spreading: the inventory's factors, trailing shoe, and a national mix of methods** (below).
  - A herd on `broadcast` changes little: `total_grazing_soils_NH3_AQ` +1.3%, `Total_N2O_Spreading` +0.5%. No code change is needed downstream.
  - The input column `daily_spreading` accepts two new names: `trailing shoe` and `cattle_nid_default`. No new input column. livestock_generation writes `broadcast` for every animal, although only 62% of cattle slurry was spread that way in 2020.
- **Eutrophication from ammonia rises about 100-fold** (the Farm LCA workbook factors, below): `total_manure_NH3_EP`, `total_grazing_soils_NH3_and_LEACH_EP`, `total_grazing_soils_EP`, `total_fertiliser_soils_NH3_and_LEACH_EP`, `total_fertilser_soils_EP`. National 2020 cattle eutrophication 34.0 → 81.6 kt PO4e (×2.4). No code change is needed downstream.
- **Eutrophication by EF 3.1 is available alongside CML.** New methods give the JRC Environmental Footprint 3.1 results: freshwater (kg P eq), marine (kg N eq) and terrestrial (mol N eq), for manure, grazing soils and fertiliser soils (below). The CML kg PO4e results are unchanged; a consumer can report either or both.
- **Ammonia from fertiliser halves (below), and its database columns and getters are renamed.** `total_fertiliser_soils_NH3_AQ` about -50% for a typical mix of urea and CAN (urea alone -64%), with the fertiliser indirect N2O and eutrophication. Same methods and arguments; no code change is needed downstream. The columns now hold the values as printed in the inventory, g NH3 per kg N, so they no longer say FracGASF; the data-manager getters return the converted value, a true FracGASF (IPCC 2019 Eq. 11.9), and say so. The old names said NOx; the new values are NH3 only, as in the inventory (NID 2026 p. 185). Each new column's metadata note and each new getter's docstring gives its 0.3.1 name.

  | What | 0.3.1 column (kg N per kg N) | 0.4.0 column (g NH3 per kg N, as printed) |
  |---|---|---|
  | Urea | `ef_fracGASF_urea_fertilisers_to_nh3_and_nox` = 0.45 | `ef_nh3_urea` = 195 |
  | Protected urea (NBPT) | `ef_fracGASF_urea_and_nbpt_to_nh3_and_nox` = 0.09675 | `ef_nh3_urea_and_nbpt` = 41.925 |
  | CAN and other non-urea N | `ef_fracGASF_ammonium_fertilisers_to_nh3_and_nox` = 0.02 | `ef_nh3_ammonium_fertilisers` = 24 |

  | Where | 0.3.1 getter (works in 0.4.0 with a `DeprecationWarning`, removed in the next release) | In 0.4.0 | Returns |
  |---|---|---|---|
  | `LCADataManager` | `get_ef_urea_to_nh3_and_nox` | `get_ef_fracGASF_urea` | kg NH3-N per kg N (0.1606) |
  | `LCADataManager` | `get_ef_urea_abated_to_nh3_and_nox` | `get_ef_fracGASF_urea_abated` | kg NH3-N per kg N (0.0345) |
  | `LCADataManager` | `get_ef_AN_fertiliser_to_nh3_and_nox` | `get_ef_fracGASF_AN_fertiliser` | kg NH3-N per kg N (0.0198) |
  | `Emissions_Factors` | `get_ef_fracGASF_urea_fertilisers_to_nh3_and_nox` | `value("ef_nh3_urea")` | g NH3 per kg N, as printed (195) |
  | `Emissions_Factors` | `get_ef_fracGASF_urea_and_nbpt_to_nh3_and_nox` | `value("ef_nh3_urea_and_nbpt")` | as printed (41.925) |
  | `Emissions_Factors` | `get_ef_fracGASF_ammonium_fertilisers_to_nh3_and_nox` | `value("ef_nh3_ammonium_fertilisers")` | as printed (24) |

  The old `Emissions_Factors` getters return the converted fraction, as they did in 0.3.1.
- **P lost to water from fertiliser falls: urea and CAN are no longer counted as phosphorus** (below). `total_fertiliser_soils_P_leach`, `fertiliser_soils_P_LEACH_PO4e_cml`, `total_fertiliser_soils_PO4e_cml` (`total_fertilser_soils_EP` in 0.3.1) and the fertiliser EF 3.1 freshwater result. National 2020: 13.3 → 1.9 kt P. Same methods and arguments; no code change is needed downstream. `FertiliserInputs.urea_P_leach` and `n_fertiliser_P_leach` now return 0 with a `DeprecationWarning`, and will be removed in the next release.
- **Fertiliser P and K are kg of elemental P and K** (below). Pass `total_p_fert` and `total_k_fert` as elemental P and K, as in the national fertiliser statistics (CSO, from DAFM), not as P2O5 and K2O. The footprint of making the fertiliser (`Upstream.fert_upstream_CO2`, `fert_upstream_EP` and the two `upstream_and_inputs_and_fuel_*` totals) now converts them to the oxide first, so it rises: national 2020 fertiliser upstream CO2e +7.1%, PO4e +65%. P lost to water does not change. Same methods and arguments; no code change is needed downstream.
- **The upstream eutrophication total is now PO4e only, and electricity has the European market footprint** (below). `EutrophicationTotals.upstream_and_inputs_and_fuel_po4` falls by more than 99% for a typical fertiliser mix, because it no longer adds CO2e. Electricity rises from 0.0103 to 0.355 kg CO2e per kWh, so `ClimateChangeTotals.upstream_and_inputs_and_fuel_co2` rises wherever `elec_kwh` is not zero. Same methods and arguments; no code change is needed downstream.
- **Slightly more N reaches the field with spread manure** (below): `DailySpread.net_excretion_SPREAD` +0.04%, and with it `Total_N2O_Spreading` and the grazing-soil NH3 and eutrophication totals (all under +0.1%). Same method, argument and unit; no code change is needed downstream.
- **Then less N reaches the field, because the N2 lost from the store is taken off (IPCC 2019 Refinement method, below):** `DailySpread.net_excretion_SPREAD` and `Total_N2O_Spreading` −1.9% for a herd on covered slurry tanks, `total_grazing_soils_NH3_AQ` −1.5%, `total_grazing_soils_PO4e_cml` −1.0%. grassland_production reads this N as organic fertiliser. New method `StorageStage.STORAGE_N2`. No code change is needed downstream.
- **Animals are charged for walking and grazing only while they are outdoors (IPCC Eq 10.4, below).** Housed animals need less energy, so they eat less: national 2020 grass eaten −4.7%, enteric CH4 −4.2%, manure CH4 −4.7%, N excreted −4.8%, and the N2O, NH3 and eutrophication from manure and grazing −4.3 to −5.3%. `GrassFeed.dry_matter_from_grass` and `DailySpread.net_excretion_SPREAD`, which grassland_production reads, fall by 4.7% and 5.3%. **The hours passed in (`t_outdoors`) now change how much an animal eats**; before, they did not. An animal with no hours given counts as outdoors all day, as before. Same methods and arguments; no code change is needed downstream.
- **The feed eaten changes slightly, with one gross energy per kg of dry matter, 18.8 MJ** (below): cattle eat 1.9% less grass (`GrassFeed.dry_matter_from_grass`; national 2020 17.96 → 17.62 Mt dry matter), enteric CH4 −0.03%, manure CH4 −0.09%, N excreted +0.02%. No code change is needed downstream.
- **A litre of milk now weighs 1.0297 kg, not 1.033** (below): enteric and manure CH4 −0.07%, N excreted −0.04%, milk output in kg −0.3%. `daily_milk` is still in litres. No code change is needed downstream.
- **Milk / meat allocation no longer stops on a farm that lacks a cohort or produces nothing** (`Allocation`, below). Results that worked before are unchanged. **Give `n_sold` for every cohort that sells animals:** it is 0 when left out, and all emissions then go to milk.
- **Amounts by name only.** The methods that take several amounts (fertiliser N, P and K, lime, diesel, electricity) no longer accept them as plain numbers in order: that stops with a `TypeError`. The names and the results are unchanged. For example:

  ```python
  # before
  climatechange.N2O_direct_fertiliser(farm.urea_n_fert, farm.urea_abated_n_fert, farm.an_n_fert)
  # now
  climatechange.N2O_direct_fertiliser(total_urea=farm.urea_n_fert, total_urea_abated=farm.urea_abated_n_fert, total_n_fert=farm.an_n_fert)
  ```

  goblin_lite, geo_goblin_py and geo_goblin_catchment call five of them: `N2O_direct_fertiliser`, `N2O_fertiliser_indirect`, `CO2_soils_GWP`, `total_fertiliser_soils_NH3_AQ` and `total_fertiliser_soils_PO4e_cml`.
- **Cattle with no manure store or spreading method named now get the national average** (`cattle_nid_default`, below). Before, they got `solid` and `none`. A herd that names both is unchanged.
- **Eutrophication methods renamed** to say their unit and method (kg PO4e, CML). **The old names are removed: calling one stops with an `AttributeError`.** The arguments are the same, and the renaming itself changes no value. They are removed without a transition release because goblin_lite and geo_goblin_py ask for a cattle_lca below 0.4.0, so they must be edited to take 0.4.0 in any case.

  | 0.3.1 name | 0.4.0 name |
  |---|---|
  | `total_manure_NH3_EP` | `total_manure_NH3_PO4e_cml` |
  | `total_grazing_soils_EP` | `total_grazing_soils_PO4e_cml` |
  | `total_fertilser_soils_EP` (misspelt) | `total_fertiliser_soils_PO4e_cml` |
  | `total_grazing_soils_NH3_and_LEACH_EP` | `total_grazing_soils_NH3_and_LEACH_PO4e_cml` |
  | `total_fertiliser_soils_NH3_and_LEACH_EP` | `total_fertiliser_soils_NH3_and_LEACH_PO4e_cml` |
  | `grazing_soils_P_LEACH_EP` | `grazing_soils_P_LEACH_PO4e_cml` |
  | `fertiliser_soils_P_LEACH_EP` | `fertiliser_soils_P_LEACH_PO4e_cml` |

  goblin_lite, geo_goblin_py and geo_goblin_catchment call the first three on cattle_lca and must move to the new names. sheep_lca has methods with the old names too; calls to sheep_lca keep them until sheep_lca changes.
- **New raw emission methods** on `EutrophicationTotals`, in kg with no weight: `total_grazing_soils_N_leach`, `total_grazing_soils_P_leach`, `total_fertiliser_soils_N_leach`, `total_fertiliser_soils_P_leach`. With the NH3-N of `AirQualityTotals`, they are the emissions any set of eutrophication weights can be applied to.
- **New methods** `ClimateChangeTotals.Total_storage_N2O_direct` and `Total_storage_N2O_indirect`, whose sum is `Total_storage_N2O` (unchanged). A consumer can use them to report indirect manure management N2O (inventory 3.B.5) apart from direct (3.B.1).
- **Grazing N2O: urine and dung get their own factors** (below): `N2O_total_PRP_N2O_direct` +1.4% for the national 2020 herd (3.91 → 3.97 kt N2O). New method `GrazingStage.urine_n_share`. No code change is needed downstream.
- **New methods** `ClimateChangeTotals.Total_N2O_Spreading_direct` and `Total_N2O_Spreading_indirect`, whose sum is `Total_N2O_Spreading`. A consumer can use them to report the indirect part as indirect.
- **Milk fat: new optional input column `milk_fat`** (% of milk), and new defaults (below). Where the column is missing or blank: dairy cows 4.20% (was fixed at 3.5%), suckler cows 3.6%.
  - National 2020 cattle: enteric CH4 +1.7%, manure CH4 +1.8%, N excreted and what follows from it +2.0%, grass eaten +2.0%. No code change is needed downstream.
  - grassland_production reads the grass eaten and the N to the field, so it is to be checked with this version.
- **Optional input column `milk_protein`** (% of milk) on the animal DataFrame. It is used for the N in milk. Where the column is missing or blank, the default applies: dairy cows 3.55% (Ireland 2020), suckler cows 3.2%.
- **Forage protein: grazed grass outdoors, silage indoors, and a new optional input column `silage`** (below). A herd on `irish_grass` excretes less N: national 2020 cattle 526.7 → 430.8 kt N (−18%), and with it N2O, NH3, N and P leaching and eutrophication (−17 to −23%).
  - Methane, the grass eaten, and the CO2e and PO4e of producing the concentrate do not change. No code change is needed downstream.
  - `DailySpread.net_excretion_SPREAD` falls by 19% (190.8 → 153.8 kt N). grassland_production reads it as organic fertiliser, so it is to be checked with this version.
- **Concentrate protein by type of animal: dairy 17.9%, beef 16.8% of dry matter, was 13.8% for all** (below): national 2020 cattle 430.8 → 445.1 kt N excreted (+3.3%), N to the field 153.8 → 159.5 kt. Methane, the grass eaten and the production of the concentrate do not change. No change is needed downstream: herds that send `con_type = "concentrate"`, as every consumer does, get the concentrate of each cohort.
- **P leached from animals falls by 62% (bug fixed, below).** P excreted was N × 1.8/5, a ratio of **P2O5** to N, used as elemental **P**. It is now the statutory P excreted per animal. This changes `total_grazing_soils_PO4e_cml` (`total_grazing_soils_EP` in 0.3.1), which goblin_lite and geo_goblin_py report as eutrophication from *soils*: national 2020 cattle 48.4 → 40.1 kt PO4e (−17%). Their cattle eutrophication total (manure + soils from animals) falls 64.5 → 56.3 kt PO4e (−12.8%). Nothing else changes: no N, NH3, N2O or CH4 output moves. No code change is needed downstream.
- **One figure for the grass an animal eats (bug fixed, below).** The grass behind enteric CH4 and N, and the grass `GrassFeed.dry_matter_from_grass` sends to grassland_production, were worked out by two different formulas. They are now one energy balance, the Farm LCA workbook's. National 2020 cattle: grass eaten 18.13 → 18.86 Mt DM (+4.0%, as grassland_production reads it), enteric CH4 449.9 → 443.0 kt (−1.5%), manure CH4 69.6 → 68.4 kt, N excreted 445.1 → 440.4 kt (−1.0%). No code change is needed downstream. grassland_production's 2020 grassland area hardly moves (its utilisation rate absorbs the change: dairy 0.766 → 0.816), so it is to be checked with this version. `Energy.total_gross_energy` is now concentrate plus grass from the same balance (dairy cow 279.3 → 272.6 MJ a day). `LCADataManager.get_concentrate_digestable_energy` (misspelt) still works with a `DeprecationWarning`; use `get_concentrate_digestible_energy`.
- **The database file is renamed** `cattle_database_0.4.0.db`. It is built from `data_sources/` and records a source for every value. Only `DataManager` opens it.
- **Removed:**
  - the getters for single columns on `Animal_Features` and `Emissions_Factors`, such as `get_ef_mcf_pasture()`: use `value("ef_mcf_pasture")`, with the column's name in the database (*One lookup* below). The name is the getter's without `get_`, except `get_ef_Frac_P_Leach()`, which is `value("Frac_P_Leach")`. No GOBLIN package uses them (checked 2026-12-26).
  - the fixed N retention fractions: the `*_n_retention` database columns, the `Animal_Features.get_*_n_retention()` getters, and the `"N_retention"` entry of `LCADataManager.cohorts_data`. No GOBLIN package uses them (checked 2026-12-10).
  - the four `ef_methane_conversion_factor_*` database columns and their `Emissions_Factors` getters, and the `"methane_conversion_factor"` entry of `LCADataManager.cohorts_data`, replaced by the table `methane_conversion_factors`. No GOBLIN package uses them (checked 2026-12-15).
  - the four `ef_n2o_direct_storage_*` database columns and their `Emissions_Factors` getters, and the `LCADataManager.storage_N2O` dictionary, replaced by the table `manure_storage_n2o_factors`. `LCADataManager.get_storage_N2O` now takes the store and the cohort and returns the factor. No GOBLIN package uses them (checked 2026-12-16).
  - the four `ef_TAN_*` database columns and their `Emissions_Factors` getters, the `LCADataManager.storage_TAN` dictionary and `LCADataManager.get_storage_TAN`, replaced by the table `manure_storage_nh3_factors` and by `get_housing_NH3` and `get_storage_NH3`. No GOBLIN package uses them (checked 2026-12-16).
  - the five `ef_*daily_spreading_*` database columns and their `Emissions_Factors` getters, and the `LCADataManager.daily_spreading` dictionary, replaced by the table `manure_spreading_nh3_factors`. `LCADataManager.get_daily_spreading` now takes the method and the cohort and returns the factor. No GOBLIN package uses them (checked 2026-12-16).
  - `LCADataManager.get_fat` and its `fat` attribute, replaced by `get_milk_fat_percent(cohort)`. No GOBLIN package uses them (checked 2026-12-17).
  - three misspelt names, each replaced by the correct spelling (no result changes). No GOBLIN package calls them on cattle_lca (searched 2026-12-25), so the old names do not stay:

    | removed | use |
    |---|---|
    | `DataManager.data_engine_creater` | `data_engine_creator` |
    | `LCADataManager.get_ef_fration_leach_runoff` | `get_ef_fraction_leach_runoff` |
    | `DailySpread.leach_phospherous_SPREAD` | `leach_phosphorus_SPREAD` |

    `total_fertilser_soils_EP`, also misspelt, is removed with the other old eutrophication names (above).
  - the seven old eutrophication names `EutrophicationTotals.*_EP`, replaced by the `*_PO4e_cml` names (table above).
  - the `costa rica` rows of the country tables (emission factors and animal features). The tropical grass genera and Latin American feed types stay in the grass and concentrate tables as types.

### Changed
- **The `average` concentrate is removed; an unknown `con_type` stops with a clear message.**
  - `con_type="average"` was the mean of the 12 feeds of the concentrate table, most of them from the Latin America version (soybean, banana, molasses, silage ...). It had no gross energy and no footprint, so the calculations stopped with `TypeError`.
  - Any name that is not in the table now gives, for example: `Unknown con_type 'average'. Use one of: concentrate, Soybean, Maize, ...`. Before, a misspelt name gave `'NoneType' object has no attribute 'get'`.
  - The 12 feeds stay. The `average` forage stays. No herd in the GOBLIN packages names the `average` concentrate, and no result changes. New test `tests/concentrate_names_test.py`.
- **Source records completed (no result changes).** CSO Fertiliser Sales and the Teagasc Fertiliser Use Survey 2005-2015, already cited for fertiliser P and K in elemental form, are added to the list of sources. The dry matter of concentrate, 85% as fed, is recorded as expert judgement: it is the figure of the Farm LCA workbook, which gives no source. Teagasc (2023) assumes 90% and expects 87% to 91%; the national inventory gives no figure.
- **Source, page and date recorded for the last 28 columns (no result changes).**
  - 27 columns of the emission factor and animal feature tables had no recorded check, and the ammoniacal share of N was marked "not traced". Each was looked up in its source. All the values in use match.
  - Now cited from the national inventory instead of through the Farm LCA workbook: N2O from CAN, urea and protected urea (NID 2026 Table 5.6, p. 183), ammonia at grazing, 6% of the ammoniacal N (IIR 2026 p. 116), and ammoniacal N as 60% of the N in manure (IIR 2026 p. 115). N2O from leached N is cited from the NID text (p. 185), not read off the CRT.
  - The old single factor for grazing N2O, 0.0088, is not used since 0.4.0; it is marked as different from the inventory's combined figure, 0.0086 (NID 2026 p. 368).
  - New test `tests/checked_columns_test.py`: a column without a check now fails.
- **Footprints of bought inputs marked as ecoinvent (no result changes).** The rows of `upstream_database` (making fertiliser, lime, fuel, seed, transport and so on) were recorded as "Farm LCA workbook, source not traced". They are now recorded as ecoinvent with CML impact factors, as stated by the author of the workbook (2026-12-22). The edition is known for electricity (3.9) and concentrate (3.6) only, and nothing was checked against ecoinvent itself. Nine rows do not look like ecoinvent entries (indirect land use of concentrate, soya, palm oil and maize; processing of biodiesel and of wheat and barley bioethanol; landfill; pig slurry). They are recorded as expert judgement until the author of the workbook confirms where they come from; the package does not read them. No value changes. New test `tests/upstream_sources_test.py`.
- **Milk density 1.033 → 1.0297 kg per litre (NID 2026).**
  - **What happens physically.** Milk comes in as litres, but the energy and the N in it are worked out per kg. A litre now weighs 0.3% less, so a cow needs slightly less feed for the same litres.
  - **Source:** NID 2026 Annex 3.3 Table 3.3.J (ii) gives the milk per cow in litres and in kg. The density is not printed; it is worked out from the two, and is the same in all 35 years (1.02969). The 1.033 came from the Farm LCA workbook, with no source.
  - **Worked case: dairy cow, 2020,** 5,458 litres a year: 5,638 → 5,620 kg. Energy for milk 48.66 → 48.50 MJ a day, grass 11.49 → 11.47 kg dry matter a day, enteric CH4 109.06 → 108.88 kg and N excreted 100.05 → 99.95 kg a year.
  - **National 2020 cattle:** enteric CH4 423.98 → 423.71 kt (inventory 432.13), manure CH4 65.14 → 65.10 kt (53.38), N excreted 419.08 → 418.92 kt (449.86). CH4 and N2O together fall by 0.06%.
  - `Allocation.milk_to_kg_output` falls by 0.3%, so a footprint per kg of milk rises by about 0.3%.
  - No code change is needed downstream. `daily_milk` stays in litres.
  - New test `tests/milk_density_test.py`. Dossier F36.
- **Methane from a solid manure heap: factor 0.10 → 0.02 (IPCC 2019). Changes results only for cattle on the store `solid`.**
  - **What happens physically.** Air gets into a heap, so little methane forms, unlike in a slurry tank. The methane conversion factor (MCF) is the share of the methane the manure could give that really forms.
  - **Source:** IPCC 2019 Refinement Vol 4 Ch 10, Table 10.17, p. 10.68, solid storage, cool climate, 2.00%; the IPCC 2006 value and the Farm LCA workbook (`REFS!AP39`) are the same. The 0.10 had no source; it equals the workbook's crusted slurry tank.
  - **The inventory** has no heaps for cattle (CRT 2026 Table 3.B(b), 2020). Its 21% for solid manure (NID 2026 p. 176) is for deep bedding, which stays a store of its own at 21%.
  - **Worked case: suckler cow, 2020, manure in a heap.** Manure CH4 5.17 → 1.23 kg a year, of which 0.24 at pasture. On the national average store she gives 10.59 kg, unchanged.
  - **National 2020 cattle:** no change, manure CH4 65.14 kt (inventory 53.38). No cattle in the herd files use `solid`; the sheep that do are calculated by sheep_lca, with its own factor.
  - No code change is needed downstream. A scenario that puts cattle on `solid` gets less manure CH4.
  - New test `tests/solid_heap_methane_test.py`. Dossier F35.
- **One gross energy per kg of dry matter for the whole diet, 18.8 MJ (NID 2026).**
  - **What happens physically.** Gross energy per kg turns the concentrate eaten into energy, the energy left for grass into kg of grass, and the energy eaten back into kg of feed for its protein. Three values were in use for the same diet, so a kg of concentrate was counted as 0.981 kg for its protein, and a kg of grass as 0.984 kg. Now a kg eaten is a kg counted.
  - **Values:**

    | Where | Before | Now |
    |---|---|---|
    | concentrate (`concentrate_database`, `concentrate`) | 18.45 (IPCC 2006 default; Farm LCA workbook) | 18.8 |
    | grass and silage (`grass_database`, `irish_grass`) | 18.5 (no source) | 18.8 |
    | N intake (`ef_nex_gross_energy_per_kg_dm`) | 18.8 | 18.8 |

  - **Source:** NID 2026 Annex 3.3.E, Eq 10.32, p. 365: "18.8 = conversion factor for dietary GE per kg of dry matter" (O'Mara, 2006). O'Mara gives 18.4 for the silage of suckler and growing cattle; the inventory uses one value for the whole diet, and so does this package.
  - **Worked case: dairy cow, 2020.** She eats 2.544 kg of concentrate dry matter a day: 46.9 → 47.8 MJ. Grass then has to supply 217.1 → 216.1 MJ, and each kg of it holds more, so she eats 11.74 → 11.49 kg of grass a day. N excreted 100.01 → 100.05 kg a year.
  - **National 2020 cattle:**

    | | Before | Now | Inventory |
    |---|---|---|---|
    | enteric CH4, kt | 424.11 | 423.98 | 432.13 |
    | manure CH4, kt | 65.20 | 65.14 | 53.38 |
    | N excreted, kt | 418.98 | 419.08 | 449.86 |
    | grass eaten, Mt dry matter | 17.96 | 17.62 | 17.46 (worked out: IIR 2026 Annex E, Table E.6, divided by 18.8) |

    CH4 and N2O together fall by 0.03%. National grass moves closer to the inventory; the grass of a dairy cow moves further from it (4,284 → 4,196 kg a year, inventory 4,339).
  - The `average` forage moves from 18.17 to 18.19, because `irish_grass` is one of its values. Other feeds and grasses keep their own.
  - No code change is needed downstream. grassland_production reads 1.9% less grass eaten by cattle.
  - New test `tests/gross_energy_test.py`. Dossier F34.
- **The database is read once for each totals class (no result changes).**
  - Before, every stage class (energy, grazing, housing, storage and so on) read all 16 tables for itself, and so did the stages inside it. `ClimateChangeTotals("ireland")` read the 16 tables 18 times, and `EutrophicationTotals("ireland")` 31 times. Now a class reads them once and hands them to its stages.
  - Time to create each class: `ClimateChangeTotals` 0.30 → 0.02 s, `EutrophicationTotals` 0.52 → 0.02 s, `AirQualityTotals` 0.25 → 0.02 s. The calculations after that take as long as before.
  - Every class in `lca.py` takes a second, optional argument, `data_manager`. Calls such as `GrassFeed("ireland")` work as before. If one is handed in, it decides the country.
  - Nothing is kept between objects: a new totals class reads the database again.
  - No code change is needed downstream.
  - New test `tests/shared_data_test.py`.
- **The feeding situation and the store's methane factor are given as values (no result changes).** `LCADataManager.get_grazing_type("pasture")` now gives 0.17 and `get_storage_MCF("solid")` gives 0.02. Before, each gave a function that had to be called to get the value, as `get_cohort_parameter` did (below). The dictionaries `grazing_type` and `storage_MCF` now hold the names of the database columns. No GOBLIN package uses them (checked 2026-12-27); no code change is needed downstream.
- **A short table of what each cattle cohort reads (no result changes).**
  - Before, `LCADataManager` wrote out 11 parameters for each cohort, about 350 lines. The six cohorts over 2 years old were listed twice, with the same entries. Now it lists only what differs: the kind of animal (cow, bull, young male, young female) and the mature weight. For example, `"DxB_calves_f": (_YOUNG_FEMALE, "mature_weight_average")`. The five parameters that are the same for every cohort, such as EF4 (0.014), are listed once.
  - `get_cohort_parameter("bulls", "growth")` now gives the value, 1.2. Before, it gave a function that had to be called to get the value. `cohorts_data` now holds the name of the database column for each parameter.
  - The cohorts keep their order, because the milk / meat allocation adds up in that order and the order can change the last digits.
  - No GOBLIN package uses either of them (checked 2026-12-26); no code change is needed downstream.
  - `tests/cohorts_test.py` is rewritten with the values of every cohort written out. Before, it compared the table with a second copy of itself.
- **One lookup for the emission factors and the animal features (no result changes).**
  - Before, `models.py` had one method for each column of these two tables, and each column's name was written four times: read from the table, stored, named as a method and returned. That took about 1,150 lines. Now both classes have one method, `value(column)`: `emissions_factors.value("ef_mcf_pasture")` gives 0.0047. A new column in the database needs no new code there.
  - A wrong column name, or a country that is not in the database, now stops with an error that gives the name. Before, a missing column or country gave an empty value (`None`), and the run stopped later or somewhere else.
  - What each column is, with its unit and source, is in the database (`column_metadata`) and in `data_sources/column_metadata.csv`.
  - The three old ammonia getters stay until the next release, with their `DeprecationWarning`. `get_data()` and `is_loaded()` stay. The attributes `Animal_Features.animal_features` and `Emissions_Factors.emissions_factors` are now both `values`.
  - The getters of `LCADataManager` keep their names. No code change is needed downstream.
  - New test `tests/one_row_tables_test.py`.
- **The empty results table is built in one place (no result changes).**
  - Before, `create_emissions_dictionary` and `create_expanded_emissions_dictionary` each built the table themselves: five copies of the same code in three classes. Now all five call one function, `_empty_emissions`, with the names of their rows. For `AirQualityTotals` the method is one line: `return _empty_emissions(_MANURE_AND_SOILS_ROWS, keys)`.
  - The expanded tables are the basic rows plus the three upstream rows, so the basic rows are no longer listed twice. `N_direct_PRP` was in the climate list twice, with no effect; it is now there once.
  - The five methods keep their names and arguments, and the tables have the same rows in the same order, all 0. No code change is needed downstream.
  - New test `tests/empty_emissions_test.py`.
- **Adding up over the herd is written once (no result changes).**
  - Before, 13 methods in `lca.py` each had their own copy of the same loop: go through the animals of the farm, skip sheep and cohorts with no animals, multiply the amount per head by the number of animals, and add. Now they all call one function, `_herd_total`. For enteric CH4, `CH4_enteric_ch4` is one line: `return _herd_total(animal, self.Enteric_CH4)`.
  - The cohorts are still added in the order of the input, one at a time, so every result is the same to the last digit.
  - The loop in `Allocation` stays separate, because it also counts animals sold from a cohort that has none left.
  - No method name, argument or unit changes; no code change is needed downstream.
  - New test `tests/herd_total_test.py`.
- **New test: the national total against the inventory (no result changes).** `tests/national_total_test.py` adds up enteric CH4, manure CH4 and direct N2O from storage and grazing for the national 2020 cattle herd, and fails if the total is more than 5% from NID / CRT 2026. It is made with the hours indoors of the herd file (14.77 Mt CO2e) and with those of the inventory (14.67), against 14.79 (GWP 28 and 265). Spreading and indirect N2O are left out because the inventory does not give them for cattle alone.
- **When a herd names no manure store or spreading method, cattle get the national inventory's average.**
  - Before, a missing `mm_storage` meant that all the manure went to a solid heap (`solid`), and a missing `daily_spreading` that spreading lost no ammonia (`none`). A blank cell stopped the run. Few Irish cattle are kept that way: the inventory has their manure in slatted pits and some deep bedding.
  - Now both are `cattle_nid_default` when missing or blank: the inventory's 2020 mix by type of animal, from 5% deep bedding for dairy cows to 45% for calves (sources under the store and spreading entries below). No factor changes, and a herd that names its store and method gives the same results as before.
  - Worked case, the national 2020 herd with neither named:

    | kt a year | before | now | NID 2026 |
    |---|---|---|---|
    | direct N2O from storage | 2.92 | 0.93 | 0.99 |
    | manure CH4 | 31.9 | 65.2 | 53.4 |
    | N2O from spreading, direct and indirect | 1.51 | 2.32 | not given for cattle alone |

    Manure CH4 is above the inventory because of the hours indoors in the herd file (*Known issues*).
  - Sheep in the same input keep `solid` and `none`: goblin_lite loads them with this package and passes them to sheep_lca, which does not know the new name.
  - Methane goes with the same mix: the inventory gives pits and deep bedding the same factor, 21% (NID 2026, p. 176), so the average is 21% too, the same as for a slurry tank.
  - The national 2020 test herd (`tests/golden/inputs/national_2020_animals.csv`) now names this average for cattle, instead of a covered tank spread by splashplate, and its golden results are regenerated. Direct N2O from storage 1.46 → 0.93 kt (NID 0.99), all manure N2O 8.23 → 7.73 kt, enteric and manure CH4 unchanged; enteric and manure together 15.88 → 15.75 Mt CO2e (−0.8%, GWP 28 and 265). Figures elsewhere in this file that were measured before this entry are for the covered tank.
  - New test `tests/default_store_test.py`.
- **Amounts of fertiliser, lime, diesel and electricity are passed by name (no result changes).**
  - Before, 22 methods took up to eight plain numbers in a fixed order. Two in the wrong order gave a wrong result and no error. With 40,000 kg urea N, 10,000 kg protected urea N and 50,000 kg other N, swapping the first two changes direct N2O from 1,320 to 1,391 kg and indirect N2O from 344 to 260 kg.
  - Now each amount must be named, and a call without names stops with a `TypeError`.
  - Naming them showed one wrong call, in `tests/emissions_calculation_test.py`: protected urea was passed as lime to `CO2_soils_GWP`. Corrected; it only fed a test chart.
  - New test `tests/named_arguments_test.py`. It also checks that a herd with sheep in it, as goblin_lite passes, gives exactly the same cattle results as the cattle alone.
- **Six compiled Python files (`.pyc`, from May 2023) are no longer kept in git (no result changes).** Python makes them again by itself; their source files are all still here.
- **Automatic tests on GitHub: every test, on the oldest and the newest versions (no result changes).**
  - Before, a pull request to `main` ran one test file, on Python 3.10 with one set of versions. Now it runs all of them twice, as in landcover_assignment and catchment_data_api: Python 3.10 with pandas 2.1.4, numpy 1.26.4 and SQLAlchemy 1.4.54, and Python 3.12 with the current releases.
  - A warning counts as a failure, so a change coming in a later pandas or SQLAlchemy shows up early.
  - One check, `ci`, passes only if both runs pass. The separate check for syntax errors and undefined names (flake8) is dropped, as in the other packages.
  - The two GitHub actions the tests use move to their current versions, `actions/checkout` v4 → v7 and `actions/setup-python` v5 → v7 (2026-12-28). The old versions run on Node 20, the new ones on Node 24.
- **Database: the country is no longer pasted into the query text (no result changes).**
  - Before, the ten tables with one set of rows per country were read by writing the country's name into the SQL. A name with an apostrophe, such as `cote d'ivoire`, stopped with a syntax error. Now the name is passed beside the query (a bound parameter), as in landcover_lca 0.3.0, so any name is accepted. A country that is not in the database gives an empty table, as before.
  - All 16 tables are read by one method in `DataManager`; before, the query was written out 20 times. The method names, their arguments and the tables they return are unchanged.
- **Dependencies: wider ranges, the same as the other upgraded GOBLIN packages (no result changes).**

  | | before | now |
  |---|---|---|
  | Python | 3.9 up to 4 | the same |
  | pandas | 2.1.4 only | 2.1.4 or higher, below 4 |
  | numpy | 1.25 or higher, below 2 | 1.25 or higher, below 3 |
  | SQLAlchemy | 1.4 or higher, below 2 | 1.4 or higher, below 3 |
  - **Why.** The GOBLIN packages are installed together, so one narrow range holds back all the others. landcover_lca 0.3.0, landcover_assignment 0.5.0 and catchment_data_api 0.1.4 have the same ranges.
  - `requirements.txt` now says the same as `pyproject.toml`. It asked for numpy below 1.24, which `pyproject.toml` refused. seaborn is no longer listed, as nothing uses it; matplotlib, used only by three tests, is a development dependency.
  - The outputs are the same with the oldest and the newest versions.
- **Tests: all of them run, without warnings (no result changes).**
  - `emissions_calculation_test.py` works again: it had failed since 0.3.1 because it did not pass the amount of lime.
  - `animal_data_test.py` and `lca_update_test.py` only printed, so nothing in them was tested. They are now tests.
  - The three tests that draw a chart save it in a temporary folder, no longer over the images in `tests/data/`.
  - The tests and their input files use the current store name, `tank_liquid_covered`, in place of `tank liquid`. The golden outputs are the same with either name.
  - The tests can be started from any folder.
- **Natural gas heat: a name for each boiler size (no result changes).**
  - **Before.** Two rows of the upstream table had the same name, `natual_gas_heat_more_than_100kw_condensing_modulating`. The second replaced the first when the table was read, so the small boiler's figures could not be reached.
  - **Now.** Same figures (Farm LCA workbook REFS!J42:P43), each with its own name, spelt correctly:

    | name | kg CO2e per kWh heat |
    |---|---|
    | `natural_gas_heat_less_than_100kw_condensing_modulating` | 0.25668 |
    | `natural_gas_heat_more_than_100kw_condensing_modulating` | 0.23976 |
  - **Old name.** Removed: code that used it must now use one of the two new names.
  - **Worked case.** 1,000 kWh of heat from a small boiler: 240 kg CO2e before (the large boiler's figure), 257 now.
  - No calculation in the package reads either row. The database build now stops if two rows of a table share a name.
  - Dossier F5.
- **CO2e of producing concentrate: 0.56 kg per kg, was 0.577 (changes one result).**
  - **What it is.** Growing, processing and transporting concentrate gives off CO2e before it reaches the farm. The kg fed (as fed) are multiplied by this number.
  - **Before.** 0.577, with no source.
  - **Now.** 0.56, ecoinvent 3.6 (CML 2001). The edition is as given by the author of the Farm LCA workbook, which holds the same value (REFS!L20); not checked against ecoinvent itself. PO4e (0.00708) has the same source and does not change.
  - **Worked case: a dairy cow, national 2020.** 1,092 kg concentrate a year: 630 kg CO2e before, 612 now.
  - **National 2020:** `co2_from_concentrate_production` 1.561 → 1.515 Mt CO2e (−2.9%). Nothing else changes.
  - Dossier F3.
- **Growth coefficient of bulls: 1.2, was 1.0 (no result changes).**
  - **What it does.** The coefficient C in the energy for weight gain, 22.02 × (weight ÷ (C × mature weight))^0.75 × gain^1.097 (IPCC Eq 10.6). A higher C means less energy per kg gained.
  - **Before.** 1.0, the IPCC value for castrates.
  - **Now.** 1.2, the IPCC value for bulls: 2006 Guidelines Vol 4 Ch 10 Eq 10.6, p. 10.17; 2019 Refinement, p. 10.25, the same. The database now records this source.
  - **Who it touches.** The `bulls` cohort only. Male calves and steers keep the castrate value, 1.0.
  - **Worked case.** A 773 kg breeding bull gains no weight, so his energy for growth is 0 before and now. If he gained 1 kg a day it would be 21.91 MJ a day before and 19.11 now.
  - **National 2020:** no output changes (enteric CH4 424.11 kt before and now). The value matters only if bulls are given a weight gain later.
  - Dossier F1.
- **Mature weight of bulls: 778 kg, was 773 (changes results slightly).**
  - **What it does.** The energy an animal needs to grow depends on how close it is to its mature weight (IPCC Eq 10.6). Male calves and steers are measured against the mature weight of a bull. A higher mature weight means they are less mature at the same weight, so each kg of gain takes a little less energy, and they eat a little less.
  - **Before.** 773 kg, with no source.
  - **Now.** 778 kg, Henn et al. 2023 (doi:10.1016/j.agsy.2023.103772), p. 5, breeding bulls. The dairy cow (538 kg) and suckler cow (600 kg) already match that paper.
  - **Who it touches.** Male calves and steers only. Bulls do not change, because their weight gain is 0. Cows and heifers do not use this weight.
  - **Worked case: a DxB steer of 1-2 years, national 2020.** Energy for growth scales with (1 ÷ mature weight)^0.75, so it is multiplied by (773 ÷ 778)^0.75 = 0.9952:

    | per steer | before | now |
    |---|---|---|
    | energy for growth, MJ a day | 10.71 | 10.66 |
    | grass eaten, kg dry matter a day | 7.687 | 7.675 |
    | enteric CH4, kg a year | 58.76 | 58.67 |
    | N excreted, kg a year | 66.07 | 65.93 |
  - **National 2020:**

    | | before | now | change |
    |---|---|---|---|
    | enteric CH4, kt | 424.27 | 424.11 | −0.04% |
    | manure CH4, kt | 65.22 | 65.20 | −0.03% |
    | N excreted, kt | 419.21 | 418.98 | −0.05% |

    `dry_matter_from_grass` and `net_excretion_SPREAD`, which grassland_production reads, both fall by 0.04%.
  - Dossier W2.
- **Energy for walking and grazing: charged only for the time outdoors. Method: IPCC Eq 10.4 (changes results).**
  - **What happens physically.** A grazing animal burns extra energy walking and biting grass. In the shed she stands or lies near her feed and burns little or none of it. She was charged for grazing all 24 hours.
  - **Before.** Activity energy = 0.17 × maintenance energy, for the whole day, whatever the hours housed.
  - **Now.** Activity energy = (Ca outdoors × share of the day outdoors + Ca stall × share indoors) × maintenance energy, for each animal by its own hours.
  - **Factors, unchanged.** Ca: pasture 0.17, large areas 0.36, stall 0 (`ef_feeding_situation_*`). IPCC Table 10.5, the same in the 2006 Guidelines (p. 10.17) and the 2019 Refinement (p. 10.25); now checked in both. The stall value was in the database but was never applied to housed time.
  - **Why.**
    - The package uses the IPCC equation, and the IPCC says how to use it for animals that are housed for part of the year: "If a mixture of these feeding situations occurs during the year, NEa must be weighted accordingly" (2019 Refinement p. 10.24; 2006 p. 10.16). That weighting was missing.
    - Stall is not only zero grazing. The IPCC defines it as animals "confined to a small area (i.e., tethered, pen, barn)" that "expend very little or no energy to acquire feed", which covers winter housing.
    - The Farm LCA workbook charges the whole day too (`Milking_cows!I4`). It cites Eq 10.4, offers only the two grazing values, and gives no reason for leaving housing out.
  - **The inventory does it differently.** NID 2026 (p. 168) adds 10% for the housed period and 20% for grazing, so it does give housed cows some activity. Those allowances belong to INRA's maintenance equation. They are not used here, so as not to mix two energy systems (as for milk energy, below). On our equation they would give enteric CH4 of 439.3 kt.
  - **Worked case: dairy cow, 2020**, 538 kg, outdoors 13.6 of 24 hours (56.6%):

    | | before | now | NID 2026 |
    |---|---|---|---|
    | maintenance, MJ a day | 43.12 | 43.12 | |
    | activity, MJ a day | 43.12 × 0.17 = 7.33 | 43.12 × 0.17 × 0.566 = 4.15 | |
    | gross energy eaten, MJ a day | 272.6 | 264.1 | 273.1 |
    | grass eaten, kg dry matter a day | 12.20 | 11.74 | |
    | enteric CH4, kg a year | 112.7 | 109.1 | 119.9 |
    | N excreted, kg a year | 104.1 | 100.0 | 108.5 |

  - **National 2020 cattle**, with the hours in the herd file (livestock_generation's):

    | | before | now | inventory (CRT 2026) |
    |---|---|---|---|
    | enteric CH4, kt | 443.0 (+2.5%) | 424.3 (−1.8%) | 432.1 |
    | manure CH4, kt | 68.4 (+28%) | 65.2 (+22%) | 53.4 |
    | N excreted, kt | 440.4 (−2.1%) | 419.2 (−6.8%) | 449.9 |
    | N excreted at pasture, kt | 244.2 (−5.7%) | 233.4 (−9.9%) | 258.9 |
    | grass eaten, Mt dry matter | 18.86 | 17.96 | |

  - **How it compares with the inventory: mixed, and not the reason for the change.** CH4 moves closer and total N excreted moves away. Per head, cattle other than dairy cows go from 53.2 to 50.4 kg N (inventory 50.0); the dairy cow, already low, falls to 100.0 (inventory 108.5). The rest of the gap in the total is fewer animals here (standing animals over a year against the June count). Feed energy of bulls and of steers over 1 year also moves away.
  - **The 70% forage digestibility is kept** (its own entry, below). It was calibrated with activity charged all day, so the check was repeated: with the inventory's milk, fat, protein and concentrate for each year 1990-2024, the dairy cow's gross energy is now −2.5% to +0.4% of the inventory's (mean −0.9%), against +0.6% to +4.2% (mean +2.5%) before. It fits better than it did. Changing it was tested together with this change: 69.5% would be the exact fit (enteric CH4 428.4 kt); 68% would cancel most of the change (441.3 kt) and has no source; the sourced values, O'Mara (2006) 78% grass and 67% silage or NID p. 175 80% and 70%, would give 402.1 and 385.3 kt, further from the inventory.
  - **Tests:** `tests/activity_energy_test.py`. The worked dairy cow and national figures written out in 15 older tests moved with it.
  - **Decision record:** the review dossier C9 (owner, 2026-12-23). This commit.
- **N2 lost from the manure store is taken off before spreading. Method: IPCC 2019 Refinement (changes results).**
  - **What happens physically.** Bacteria in stored manure turn part of its N into N2O and, one step further, into N2. N2 is harmless, but that N has left the tank and cannot reach the field.
  - **Before.** N to the field = N put into the store − NH3 − direct N2O. The N2 was counted as if it were still in the slurry.
  - **Now.** N to the field = N put into the store − NH3 − direct N2O − N2, with **N2 = 3 × the direct N2O of the store**.
  - **Source: IPCC 2019 Refinement, Vol 4 Ch 10, Eq 10.34a and 10.34b (p. 10.95) and Table 10.23 (p. 10.99): 3 kg N2-N per kg N2O-N, range 1-10**, from Webb and Misselbrook (2004). This is a 2019 method: Eq 10.34b and the table are marked "NEW" there. The 2006 Guidelines have no factor for N2, only one total N loss per store (2006 Table 10.23, p. 10.67).
  - **What others do.** The Farm LCA workbook does not take N2 off. NID 2026 (p. 182) does not mention it. Ireland's ammonia inventory takes it off with the EMEP/EEA Guidebook factors (IIR 2026 p. 115), the UK takes it off without printing the factor (UK NID 2026 p. 369), and Germany uses the same ratio of 3 (German IIR 2026).
  - **How sure.** For slurry the ratio is probably at the high end: the Guidebook's N2 for a covered slurry tank is about a tenth of it. For the dairy cow below, that is 0.07 against 0.68 kg N.
  - **Not included:** NO. The NID takes it as negligible (p. 185), and it would be 0.002 kg N per dairy cow on slurry.
  - **Factor.** New database column `ratio_n2_to_n2o_manure_storage` = 3, status `ipcc`, source `ipcc2019_v4_ch10`. The direct N2O factors of the stores do not change. A slurry tank with no crust or cover has no direct N2O (IPCC 2019 Table 10.21), so no N2 either.
  - **Worked case: dairy cow, 2020, covered slurry tank**, kg N a year: 45.167 excreted indoors − 7.507 NH3 in the house − 1.130 NH3 in the store − 0.226 direct N2O − 0.678 N2 = **35.627** (was 36.305).
  - **National 2020 cattle**, all on covered slurry tanks:

    | | before | now | change |
    |---|---|---|---|
    | N reaching the field, kt N | 157.707 | 154.764 | −1.9% |
    | spreading N2O (`Total_N2O_Spreading`), t N2O | 2,483.0 | 2,436.6 | −1.9% |
    | grazing and spreading NH3 (`total_grazing_soils_NH3_AQ`), kt NH3-N | 41.674 | 41.060 | −1.5% |
    | grazing and spreading eutrophication (`total_grazing_soils_PO4e_cml`), kt PO4e | 39.749 | 39.365 | −1.0% |

    N leached and the EF 3.1 marine and terrestrial results for grazing soils fall by 0.7 to 1.5%. Storage N2O, CH4, N excreted, feed and P do not change. The inventory gives manure N applied for all animals together (176.3 kt, CRT 2026 Table 3.D, 2020), not for cattle alone.
  - **Tests:** `tests/spreading_n_balance_test.py` (every cohort and store: the N reaching the field plus the losses, N2 included, equals the N excreted indoors) and `tests/constants_test.py`.
  - **Decision record:** the review dossier F28 (owner, 2026-12-23). This commit.
- **Ammonia from fertiliser: the inventory's factors for urea, protected urea and CAN (changes results).**
  - **What happens.** Urea spread on grass is turned into ammonium by the urease enzyme; in warm, dry weather part of that N leaves as ammonia before rain washes it in. Protected urea carries a urease inhibitor (NBPT) and loses less. The ammonia counts three times: as air pollution, as indirect N2O when it lands again (× EF4 0.014), and as eutrophication.
  - **Before.** Urea lost 45% of its N as ammonia, protected urea 9.675% (45% × 0.215), CAN and other N 2% (Farm LCA workbook `REFS!B40`-`B42`, "UK NIR NH3"). The 45% is the *maximum* of the UK ammonia model (Misselbrook et al., Inventory of Ammonia Emissions from UK Agriculture 2015, Defra 2016, Table A11; model of Misselbrook, Sutton and Scholefield 2004): the UK scales it down by the rate of each dressing, the chance of rain within five days and the temperature of the month, and reaches 45% only for a dressing of 150 kg N/ha or more with no rain for five days in a month 5 °C above the annual mean. The UK's own result is 0.026-0.043 of all fertiliser N (UK NID 2026, p. 387). The workbook applied the maximum to every dressing.
  - **After.** Ireland's ammonia inventory, the one NID 2026 p. 185 names for fertiliser volatilisation: IIR 2026 Annex E Table E.8, urea 195, stabilised urea 41.925 (= 195 × 0.215, the same Forrestal et al. 2016 ratio), CAN, ammonium nitrate and NPK 24 g NH3 per kg N. The database holds them as printed; the code converts on read (÷ 1000 × 14/17, `units.py`): 16.06%, 3.45% and 1.98% of N as NH3-N.
  - **Worked case.** 100 kg of N spread as urea: 45 kg NH3-N before, 16.1 after; indirect N2O-N 0.63 → 0.22 kg. As protected urea: 9.7 → 3.5 kg NH3-N. As CAN: 2.0 → 1.98.
  - **National 2020, on the inventory's own fertiliser N** (IIR 2026 Annex E Table E.4, 379,509 t N): ammonia N 28,034 → 13,989 t; inventory 14,145 t (-1.1%: ammonium sulphate and other straight N, about 1% of the N, have 84 g in the inventory and cannot be separated here). Share of fertiliser N lost as ammonia 0.074 → 0.037 (CRT 2026: 0.0373). Indirect N2O from it -309 t N2O. No animal result moves.
  - Dossier Q6.
- **Forage digestibility, 70%: kept, and recorded as a calibrated value (no change in results).**
  - **What it is.** One digestibility for all forage, all year: 70% of gross energy (`grass_database`, `irish_grass`; Farm LCA workbook `Fields!C10`, `E10`, typed in with no source). It stands for grazed grass and silage together over the season. It is used with the IPCC equations for the share of digestible energy available for maintenance and growth (REM, REG; IPCC 2006 Eq 10.14, 10.15), which stay as printed. The row's status is now `workbook`, with this note (was `not_traced`).
  - **Why a calibration.** The inventory works out feed by INRA's energy system (NID 2026 p. 168), which gets less net energy from each MJ of digestible energy than the IPCC equations: about 0.51 against 0.54 for a dairy cow in 2020. At the inventory's own diet digestibility (75.4%) our cow would eat 6% less than the inventory's. The lower 70% makes up for it.
  - **Check, dairy cow 1990-2024**, given the inputs of NID 2026 Annex 3.3 Table 3.3.J (milk, fat, protein and concentrate per cow; 535 kg): gross energy +0.6% to +4.2% of the inventory's every year (1990: 232.2 against 225.5 MJ a day; 2020: 276.5 against 273.1). *Since activity energy is charged outdoors only (above): −2.5% to +0.4% (1990: 223.7; 2020: 268.0). The figures of the tested values below are from before that change; the entry above gives them after it.*
  - **Sourced values tested and not used.**
    - Grazed grass outdoors and silage indoors, by the hours passed in: NID 2026 p. 175 (80% and 70%, which are organic matter digestibilities) gives national enteric CH4 402.4 kt in 2020 (NID 432.1, −6.9%). O'Mara (2006) Table A2.1 energy digestibilities (grass about 78%, silage 67%) give 420.1 kt (−2.8%), and the dairy cow −1.2% to −4.3% in every year.
    - A recalibrated REM (× 0.973 with the split, × 1.025 with 70%) fits the inventory's dairy cow within 2% in every year. It was not used: it lowers dairy and suckler cows, already below the inventory, and with the split its fit holds only for the hours it was fitted with.
- **Concentrate protein: dairy and beef concentrate, by type of animal (changes results).**
  - **What happens.** Richer concentrate brings in more N. The animal keeps the same N in milk and growth, so all of the extra is excreted. It eats the same amount of feed.
  - **Before.** 13.8% for every animal, from the Farm LCA workbook (`REFS!C50`, "12% protein comp, AHDB Beef Ration Calc"): a low-protein beef ration.
  - **Now.** Each cohort eats dairy or beef concentrate (new table `concentrate_by_cohort`, owner 2026-12-18):

    | concentrate | eaten by | protein as fed | of dry matter | source |
    |---|---|---|---|---|
    | dairy | dairy cows, dairy-bred heifers (both ages) and heifer calves | 16.1% | 17.9% | NID 2026 Annex 3.3, Table 3.3.J (i), 2020 |
    | beef | every other cohort, dairy-bred bull calves included (they go to beef) | 15.1% | 16.8% | IGFA, beef rations, 2023 and 2024 ([igfa.ie/sustainability](https://igfa.ie/sustainability/)) |

  - **As fed, so divided by 0.90.** The code works in dry matter and takes 90% of the feed as dry matter, so the protein is converted with the same 90%. The inventory's figure comes from an industry survey of compound feeds by the Department of Agriculture, Food and the Marine (NID 2026, p. 165). Teagasc (October 2023, pp. 1-2) gives that survey's dairy figures "on a fresh weight basis": 16.6% (2015), 16.5% (2017) and 16.3% (2019), the same as the inventory's, and converts them at 90% dry matter too. IGFA gives its figures as fed.
  - **Where this differs from the inventory, on purpose.** The inventory uses the dairy figure for all cattle. Beef rations hold less protein, so beef cattle here eat less N than in the inventory: 1.4 kt N a year nationally.
  - **Which name does what.** `con_type = "concentrate"`, the name every consumer sends, now means "the concentrate of this cohort". Any other name (`Soybean`, `Maize`, ...) keeps its own row in the concentrate table. The `concentrate` row itself keeps 13.8% for its other uses, so the table's `average` row does not move; its protein is no longer read for cattle.
  - **Compared with the workbook** (2026-12-17). Its own diets use 15.8% (`Feed!G3`, a mix of 14% and 18% rations), multiplied by dry matter without converting. If that is a label figure, as it appears to be, it is 17.5 to 18.5% of dry matter.
  - **Worked case: dairy cow**, 2020, eating 965 kg of concentrate dry matter a year: 21.3 → 27.6 kg N eaten in concentrate, so **99.8 → 106.1 kg N excreted** (inventory 108.5). A suckler cow, on beef concentrate: 77.2 → 78.5 kg.
  - **National 2020 cattle:**

    | | before | now | inventory 2020 |
    |---|---|---|---|
    | N excreted, kt | 430.8 | 445.1 (+3.3%) | 449.9 |
    | of which indoors, kt | 191.5 | 198.5 (+3.7%) | 191.0 |
    | N to the field, kt | 153.8 | 159.5 (+3.7%) | |
    | N2O, pasture, storage and spreading, kt | 8.47 | 8.80 (+3.8%) | |
    | NH3-N, house and store, kt | 36.6 | 38.0 (+3.7%) | 39.3 |
    | NH3-N, pasture and spreading, kt | 40.7 | 42.1 (+3.5%) | |
    | P leached from pasture, kt | 4.25 | 4.39 (+3.3%) | |
    | enteric CH4, kt | 449.9 | 449.9 | 432.1 |
    | manure CH4, kt | 69.6 | 69.6 | 53.4 |
    | grass eaten, Mt DM | 18.13 | 18.13 | |
    | CO2e of producing the concentrate, kt | 1,561 | 1,561 | |

  - **N excreted is now 1.1% below the inventory**, but not for every animal: dairy cows are 3.6 kt below it. Other cattle excrete 7% more N per animal (53.5 against 50.0 kg), offset by 7% fewer animals.
  - **Decision record:** the review dossier A2 (owner, 2026-12-17 and 2026-12-18). This commit.
- **Forage protein: grazed grass outdoors and silage indoors, from Teagasc's feed guide (changes results).**
  - **What happens.** Silage holds less protein than grazed grass, because it is cut later and more mature. An animal eating silage in the house takes in less N, so it excretes less. It eats the same amount of feed as before.
  - **Before.** All forage had 18.5% crude protein all year, with no source, as if the animal grazed every day of the year.
  - **Now.** Grazed grass for the share of time outdoors and silage for the share of time indoors (`t_indoors` + `t_stabled`), the split that volatile solids already use. Crude protein, % of dry matter:

    | `silage` | protein | Teagasc feed |
    |---|---|---|
    | (grazed grass, outdoors) | 18 | Grazed grass (good quality) |
    | `average_grass_silage`, the default | 12 | Average Grass Silage (66-68 DMD) |
    | `good_grass_silage` | 14 | Good Grass Silage (74 DMD+) |
    | `maize_silage` | 8 | Maize Silage |
    | `red_clover_silage` | 15 | Red Clover Silage |
    | `whole_crop_wheat_silage` | 9 | Fermented Whole Crop Wheat Silage |

    Source: Teagasc (2026), *Nutritional Characteristics of Feed Ingredients for Ruminants*, p. 1. NID 2026 gives no protein for grass or silage.
  - **Why average silage is the default.** Irish silages ensiled in 2011 averaged 12.4% protein at 70.3% digestibility. NID 2026 (p. 176) uses 70% for silage, nearer to Teagasc's average silage (66-68) than to its good silage (74 or more).
  - **Optional input `silage`**, one per row of the animal data. Missing or blank means the default. Any other name raises a `KeyError` that lists the five. It sets protein only: feed eaten, methane and volatile solids do not read it.
  - **Other forages.** Only `irish_grass` takes the default silage. Any other `forage` keeps its own protein all year, as before, unless a silage is named.
  - **Formula:** N eaten = [forage × (18% × outdoors + silage % × indoors) + concentrate × 13.8%] / 6.25.
  - **Worked case: dairy cow**, 2020, indoors 43.4% of the time, eating 4,459 kg of forage and 965 kg of concentrate (dry matter) a year:

    | kg N a year | before | now |
    |---|---|---|
    | in grazed grass | 132.0 (4,459 kg at 18.5%) | 72.7 (2,524 kg at 18%) |
    | in silage | | 37.2 (1,935 kg at 12%) |
    | in concentrate (13.8%) | 21.3 | 21.3 |
    | kept in milk | 31.4 | 31.4 |
    | **excreted** | **121.9** | **99.8** (inventory 108.5) |

    With `good_grass_silage` she excretes 105.9 kg.
  - **National 2020 cattle:**

    | | before | now | inventory 2020 |
    |---|---|---|---|
    | N excreted, kt | 526.7 | 430.8 (−18.2%) | 449.9 |
    | of which indoors, kt | 237.5 | 191.5 (−19.4%) | 191.0 |
    | N to the field, kt | 190.8 | 153.8 (−19.4%) | |
    | N2O, pasture, storage and spreading, kt | 10.66 | 8.47 (−20.5%) | |
    | NH3-N, house and store, kt | 45.4 | 36.6 (−19.4%) | 39.3 |
    | NH3-N, pasture and spreading, kt | 50.2 | 40.7 (−18.9%) | |
    | P leached from pasture, kt | 5.18 | 4.25 (−18.1%) | |
    | enteric CH4, kt | 449.9 | 449.9 | 432.1 |
    | manure CH4, kt | 69.6 | 69.6 | 53.4 |
    | grass eaten, Mt DM | 18.13 | 18.13 | |
    | CO2e of producing the concentrate, kt | 1,561 | 1,561 | |

  - **Why N excreted was 4% below the inventory after this change** (430.8 against 449.9 kt, 19.1 kt short; it was 17% above). Two thirds of it is the dairy cow:

    | 2020 | here | inventory (CRT 2026, Table 3.B(b)) | difference, kt N |
    |---|---|---|---|
    | dairy cows | 1.512 M × 99.8 kg = 150.8 kt | 1.512 M × 108.5 kg = 164.0 kt | −13.2 |
    | other cattle | 5.322 M × 52.6 kg = 280.0 kt | 5.713 M × 50.0 kg = 285.9 kt | −5.9 |

    - **Dairy cow, 8.7 kg short.** Same number of cows, so the difference is per animal. Her concentrate has too little protein (13.8% here, 16.1% in the inventory): +3.5 kg if corrected, or +6.3 kg if the 16.1% is of the feed as fed, at 90% dry matter (it is: see *Concentrate protein* above). She is also indoors for too long (43.4% of the time, 32.6% in the inventory), so she eats too much silage and too little grass: +4.6 kg if corrected, in livestock_generation.
    - **Other cattle, two differences that offset each other.** There are 7% fewer of them here, because the herd counts standing animals over a whole year (Henn et al. 2023) and the inventory uses the June count: −19.6 kt. Each one excretes 5% more: +13.7 kt. The small national gap therefore hides a larger one per animal.
    - The default silage (12%) was chosen from its sources, not to close this gap. `good_grass_silage` would give 457.8 kt, 2% above the inventory.
  - **Direct N2O at pasture falls more (−22.7%)**, because the urine share of the N falls with the protein of the diet (dairy cow 0.644 → 0.565), and urine gives off more N2O than dung.
  - **P falls with N**, because the package takes P excreted as a fixed share of N excreted (1.8/5). In the animal, less protein need not mean less P. That share has no source and is to be reviewed on its own (*Known issues*).
  - **Decision record:** the review dossier A2 (owner, 2026-12-17). This commit.
- **Milk fat is an optional input, with a default for each type of cow; suckler cows get their own milk protein (changes results).**
  - **What happens.** Richer milk costs the cow more energy, so she eats more grass. She then gives off more methane and excretes more N, because the N in her milk depends on its protein, not its fat.
  - **Before.** Milk fat was 3.5% for every cow (Farm LCA workbook `Milking_cows!K4`, no source), and no input could change it. Milk protein was an optional input, with the dairy default (3.55%) for suckler cows too.
  - **Now.** Two optional columns, `milk_fat` and `milk_protein` (% of milk). Where one is missing or blank, the default is:

    | | fat | protein | source |
    |---|---|---|---|
    | dairy cows | 4.20% (was 3.5%) | 3.55% (unchanged) | Ireland 2020, Annex 3.3 Table 3.3.J (ii) of NID 2026 |
    | suckler cows | 3.6% (was 3.5%) | 3.2% (was 3.55%) | O'Mara (2006), section 3.1, the method NID 2026 cites |

  - **Formula, unchanged:** energy for milk = kg milk × (1.47 + 0.40 × fat %), IPCC Eq 10.8 (2006 and 2019). NID 2026 p. 168 has another equation, part of the French energy system, which has its own maintenance and activity terms. It is not used here, so as not to mix two systems.
  - **Why two inputs.** Dairy fat and protein rose together from 1990, but since 2019 fat has gone from 4.17 to 4.36% while protein has stayed at 3.5%. They are not tied to each other by a formula.
  - **Worked case: dairy cow**, 2020, 14.953 litres a day:

    | | before | now | inventory 2020 |
    |---|---|---|---|
    | energy per kg milk, MJ | 2.87 | 3.15 | 3.27 (its own equation) |
    | feed energy, MJ a day | 267.7 | 279.4 | 273.1 |
    | grass, kg DM a day | 10.76 | 11.39 | |
    | enteric CH4, kg a year | 110.6 | 115.4 | 119.9 |
    | N excreted, kg a year | 115.2 | 121.9 | 108.5 |

  - **National 2020 cattle:**

    | | before | now | inventory 2020 |
    |---|---|---|---|
    | enteric CH4, kt | 442.5 | 449.9 (+1.7%) | 432.1 |
    | manure CH4, kt | 68.3 | 69.6 (+1.8%) | 53.4 |
    | N excreted, kt | 516.2 | 526.7 (+2.0%) | 449.9 |
    | N2O, pasture, storage and spreading, kt | 10.44 | 10.66 (+2.1%) | |
    | NH3-N, house and store, kt | 44.5 | 45.4 (+2.0%) | |
    | grass eaten, Mt DM | 17.78 | 18.13 (+2.0%) | |
    | N to the field, kt | 187.1 | 190.8 (+2.0%) | |

    The dairy cow's enteric CH4 comes closer to the inventory; her N excreted, and the national totals, move away from it. Her N intake was already too high with the present feed quality (*Known issues*, next to be reviewed).
  - **Decision record:** the review dossier D3 (owner, 2026-12-17). This commit.
- **Ammonia from spreading: the national ammonia inventory's factors, with trailing shoe and a national default (changes results).**
  - **What it is.** When manure is spread, part of its ammoniacal N escapes before it enters the soil. A splashplate throws slurry over the grass and loses most; a trailing shoe or an injector puts it at or in the soil and loses less.
  - **Before.** Factors of the Farm LCA workbook. Splashplate was 0.342 here and 0.324 in the workbook, while trailing hose and injection followed the workbook's 0.324.
  - **Now.** A new table, `manure_spreading_nh3_factors`, one row per method and cohort, each with its source: Ireland's Informative Inventory Report 2026, section 5.2.1, p. 116, and its Annex E, Tables E.5 and E.7. kg NH3-N per kg ammoniacal N:

    | `daily_spreading` | before | now | how |
    |---|---|---|---|
    | `broadcast` (splashplate) | 0.342 | **0.3475** | seasons weighted, below |
    | `trailing hose` | 0.2268 | **0.2433** | splashplate less 30% |
    | `trailing shoe` | new | **0.1911** | splashplate less 45% |
    | `injection` | 0.0972 | **0.1043** | splashplate less 70% |
    | `manure` (solid manure) | 0.68 | **0.683** | as printed |
    | `none` | stopped with an error | 0 | nothing spread |
    | `cattle_nid_default` | new | by cohort, below | the national mix |

  - **Splashplate over the year.** The inventory loses more in summer than in the other seasons. On grass: 0.484 in summer (38.8% of the slurry in 2020) and 0.261 in other seasons (58.2%). On arable land: 0.358 (1.2%) and 0.193 (1.8%). Together 0.3475.
  - **`cattle_nid_default` is derived from the inventory, not printed in it.** Slurry takes the mix of methods of 2020: splashplate 61.8%, trailing hose 10.8%, trailing shoe 23.5%, injection 3.9%, which gives 0.290. The share kept in deep bedding is spread as solid manure (0.683).

    | dairy cows | suckler cows | bulls | calves | cattle over 1 year |
    |---|---|---|---|---|
    | 0.308 | 0.323 | 0.376 | 0.467 | 0.345 |
  - **The input file decides the method.** The store does not choose it: use `manure` with `deep bedding` or `solid`, and `cattle_nid_default` with the store of the same name.
  - **Bug fixed with it.** `none`, the default when `daily_spreading` is missing, stopped with a `TypeError`: the code read a column name the database did not have.
  - **Worked case, a dairy cow of the national 2020 herd on a covered tank:** 40.14 kg N reach the field, 24.1 kg of it ammoniacal. By splashplate 8.24 → 8.37 kg is lost as ammonia; by trailing shoe 4.60 kg.
  - **Effect on the national 2020 herd, kt NH3-N from spreading:**

    | store | `broadcast`, before | `broadcast` | `cattle_nid_default` | all by `trailing shoe` |
    |---|---|---|---|---|
    | `tank_liquid_covered` | 38.39 | 39.01 | 39.55 | 21.46 |
    | `cattle_nid_default` | 38.33 | 38.94 | 39.51 | 21.42 |

    The inventory has 29.7 kt for the manure of all animals (36.02 kt NH3, NFR 3Da2a, 2020, × 14/17) and does not give cattle apart. Part of the gap is the 22% more N indoors here; the ammoniacal N, set back to 60% at each step, is another possible cause (*Known issues*).
  - **What follows from it** (`tank_liquid_covered`, `broadcast`): spreading N2O 2.932 → 2.946 kt (indirect part only); grazing and spreading eutrophication (CML) 55.95 → 56.22 kt PO4e; EF 3.1 marine 57.44 → 57.51 kt N eq, terrestrial 122.7 → 123.5 million mol N eq. Nothing else changes.
- **Ammonia from the house and from the store: one factor each, by the national ammonia inventory (bug fix; changes results).**
  - **What it is.** Ammonia escapes twice indoors: from the floor of the house, then from the store. The amount is a share of the ammoniacal N (60% of the N excreted) present at each step.
  - **Before.** The store used the factor of the house. A slurry tank lost 27.7% of its ammoniacal N, where the inventory has 5% (covered) or 10% (uncovered). Strawed sheds had no house factor of their own for calves, and `pit storage`, `deep bedding` and `cattle_nid_default` used the slurry house value as a placeholder.
  - **Now.** Each store has a house factor and a store factor, in the new table `manure_storage_nh3_factors`, one row per store and cohort, each with its source: Ireland's Informative Inventory Report 2026 (the ammonia inventory that NID 2026 cites, p. 185), section 5.2.1, p. 115, and its Annex E, Table E.7. kg NH3-N per kg ammoniacal N:

    | `mm_storage` | house: before | house: now | store: before | store: now |
    |---|---|---|---|---|
    | `tank_liquid_covered` (was `tank liquid`) | 0.277 | 0.277 | 0.277 | **0.05** |
    | `tank_liquid_uncovered` (was `tank solid`) | 0.277 | 0.277 | 0.277 | **0.10** |
    | `pit storage` | 0.277 | 0.277 | 0.277 | **0.05** (a crust forms under the slats) |
    | `deep bedding` | 0.277 | **0.168**, calves **0.042** | 0.277 | **0.263** |
    | `solid` | 0.168 | 0.168, calves **0.042** | 0.168 | **0.263** |
    | `biodigester` | 0.1 | 0.1 | 0.1 | 0.1 (*Known issues*) |
    | `cattle_nid_default` | 0.277 | by cohort, below | 0.277 | by cohort, below |

  - **`cattle_nid_default` is derived from the inventory, not printed in it:** the shares of slurry and deep bedding already used for N2O, with 93% of the slurry covered and 7% uncovered (Annex E, Table E.2.1, 2020).

    | | house | store |
    |---|---|---|
    | dairy cows | 0.2720 | 0.0631 |
    | suckler cows | 0.2679 | 0.0710 |
    | bulls | 0.2530 | 0.0996 |
    | calves | 0.1713 | 0.1478 |
    | cattle over 1 year | 0.2617 | 0.0830 |
  - **Clearer tank names.** `tank solid` never meant solid manure: it was a slurry tank without a crust. `tank liquid` was one with a crust. They are now `tank_liquid_uncovered` and `tank_liquid_covered`, which is the split the inventory uses. Their N2O (0 and 0.005) and methane (21%) factors do not change. The factors are held once, under the new names. A small table, `manure_store_names`, points the old names to the new ones; nothing is written into the code.
  - **Worked case, a dairy cow of the national 2020 herd:** 49.96 kg N excreted indoors a year, 30.0 kg of it ammoniacal. The house loses 8.30 kg as before. The store lost 6.92 kg; now 1.25 kg in a covered tank, 2.50 kg uncovered. By `cattle_nid_default` the house loses 8.15 kg and the store 1.58 kg.
  - **Effect on the national 2020 herd, kt NH3-N:**

    | | house | store | together |
    |---|---|---|---|
    | before (`tank liquid`) | 38.70 | 32.27 | 70.97 |
    | `tank_liquid_covered` | 38.70 | 5.83 | 44.53 |
    | `tank_liquid_uncovered` | 38.70 | 11.65 | 50.35 |
    | `cattle_nid_default` | 34.79 | 10.40 | 45.19 |
    | inventory, cattle (dairy cows' collecting yards included) | | | 39.3 |

    Inventory: 15.49 kt NH3 for dairy and 32.28 kt for other cattle (NFR 3B1a and 3B1b, 2020, submission of 2026), × 14/17. Most of the gap is the 22% more N indoors here (232.9 against 191.0 kt); at the inventory's N, `cattle_nid_default` gives about 37 kt.
  - **What follows from it** (`tank_liquid_covered`): indirect storage N2O 1.56 → 0.98 kt; N spread on land 160.3 → 187.1 kt; spreading N2O 2.51 → 2.93 kt; spreading NH3 32.9 → 38.4 kt NH3-N; N and P leached +6%. Manure eutrophication (CML) 30.2 → 18.9 kt PO4e, grazing and spreading 51.6 → 56.0. EF 3.1, manure and soils together: freshwater 4.79 → 5.08 kt P eq, marine 57.1 → 57.4 kt N eq, terrestrial 150.3 → 122.7 million mol N eq. Methane, direct storage N2O, grazing and fertiliser are unchanged.
- **Direct N2O from stored manure: one factor per store, from the input file, with a national inventory default (changes results).**
  - **What it is.** Some of the N in dung and urine turns into N2O while the manure is stored. How much depends on the store: very little in a slatted pit, five times more in deep bedding (straw and manure left under the animals).
  - **Before.** Four factors, IPCC 2006 values from the Farm LCA workbook, applied to the N left after ammonia was lost in the house.
  - **Now.** The store named in `mm_storage` decides the factor. All factors are in a new table, `manure_storage_n2o_factors`, one row per store and cohort, each with its source. IPCC 2019 Refinement, Vol 4 Ch 10, Table 10.21, pp. 10.91-10.93, kg N2O-N per kg N:

    | `mm_storage` | what it is | before | now |
    |---|---|---|---|
    | `tank_liquid_covered` (was `tank liquid`) | slurry tank with a natural crust or a cover | 0.005 | 0.005 |
    | `tank_liquid_uncovered` (was `tank solid`) | slurry tank without crust or cover | 0 | 0 |
    | `pit storage` | slatted pit under the animals | new | 0.002 |
    | `deep bedding` | straw and manure left under the animals, not mixed | new | 0.01 |
    | `solid` | uncovered heap | 0.005 | 0.010 |
    | `biodigester` | anaerobic digestion | 0 | 0.0006 |
    | `cattle_nid_default` | the inventory's mix of pit and deep bedding | new | by cohort, below |

    The other stores of the table that could hold cattle manure (covered heaps, dry lot, composting and so on) are listed for reference. They cannot be chosen until they have methane and ammonia factors.
  - **`cattle_nid_default` is derived from the NID, not printed in it.** The inventory uses two stores: pit 0.002 and deep bedding 0.01 (NID 2026 p. 176). The factor is their average, weighted by the N in each in 2020 (Annex 3.3 Tables 3.3.A, 3.3.E, 3.3.D.1); 2024 is nearly the same.

    | | pit | deep bedding | factor |
    |---|---|---|---|
    | dairy cows | 95.4% | 4.6% | 0.00237 |
    | suckler cows | 91.6% | 8.4% | 0.00267 |
    | bulls | 78.0% | 22.0% | 0.00376 |
    | under 1 year | 55.0% | 45.0% | 0.00560 |
    | over 1 year | 85.9% | 14.1% | 0.00313 |

  - **The factor now applies to all N excreted indoors**, before any ammonia is lost, as in IPCC Eq 10.25 (2006 and 2019) and the inventory. It was applied to 83% of it.
  - **New stores, methane and ammonia.** Methane 21%, as the inventory uses for both pit and deep bedding (NID 2026 p. 176). Ammonia: their own factors (the house and store ammonia entry).
  - **One dairy cow, 2020:** 49.96 kg N excreted indoors. `tank liquid`: × 0.005 = 393 g N2O a year (327 before). `cattle_nid_default`: × 0.002368 = 186 g. The inventory has 132 g, with less N indoors.
  - **National 2020 cattle, direct storage N2O:**

    | kt N2O | before, `tank liquid` | now, `tank liquid` | now, `cattle_nid_default` | NID 2026 |
    |---|---|---|---|---|
    | dairy cows | 0.495 | 0.593 | 0.281 | 0.199 |
    | suckler cows | 0.287 | 0.345 | 0.184 | 0.128 |
    | bulls | 0.017 | 0.020 | 0.015 | 0.011 |
    | under 1 year | 0.289 | 0.346 | 0.387 | 0.317 |
    | over 1 year | 0.438 | 0.526 | 0.329 | 0.340 |
    | **all cattle** | **1.526** | **1.830** | **1.196** | **0.994** |

    The rest of the gap to the inventory is more N indoors here (232.9 against 191.0 kt): the hours indoors and the N excreted (*Known issues*).
  - **Small knock-on:** slightly less N is left to spread, so spreading N2O falls by 0.12% and N and P leached by 0.04%. Methane, feed intake and indirect storage N2O do not change.
  - **An unknown store name** now stops with an error that lists the names that can be used.
  - Decision record: the review dossier F04 (owner, 2026-12-16). This commit.
- **Enteric CH4 rate (Ym): IPCC 2019 values, by milk yield for dairy cows (changes results).**
  - **What it is.** Part of the energy in the feed is lost as methane when the animal digests it. Ym is that part. The better the feed and the higher the yield, the smaller it is.
  - **Before.** 6.5% for every animal (Farm LCA workbook, the IPCC 2006 value), whatever the milk yield.
  - **Now.** IPCC 2019 Refinement, Vol 4 Ch 10, Table 10.12, p. 10.46:

    | | rate |
    |---|---|
    | dairy cows under 5,000 kg milk a year | 6.5% |
    | dairy cows, 5,000 to 8,500 kg | 6.3% |
    | dairy cows over 8,500 kg | 6.0% (the table's value for high fibre diets, such as good silage) |
    | all other cattle, suckler cows included | 6.3% (good quality forage) |

    NID 2026 p. 168 states the same 6.5% and 6.3%. The other values of the table are in the database but are not used unless asked for: low quality forage 7.0%, dairy cows over 8,500 kg on low fibre diets 5.7%, feedlots 4.0% and 3.0%.
  - **One dairy cow, 2020:** 14.953 litres a day = 5,638 kg a year, so 6.3%. 267.7 MJ of feed a day × 365 × 0.063 / 55.65 = 110.6 kg CH4 a year (114.1 before; NID 2026 119.9).
  - **When efficiency changes** (same cow, 0.2 kg concentrate per litre): at 4,500 kg milk, 103.8 kg CH4 a year, 23.1 g per kg milk; at 7,500 kg, 126.9 kg and 16.9 g; at 9,500 kg, 137.6 kg and 14.5 g.
  - **National 2020 cattle:** enteric CH4 456.6 → 442.5 kt (−3.1%; NID 2026 432.1). Nothing else changes: not feed intake, manure, N excretion or grass demand.
  - Decision record: the review dossier D2 (owner, 2026-12-15). This commit.
- **Weight gains of young cattle: one set in both packages (changes results).**
  - **What it is.** The feed an animal needs to grow depends on its weight gain (kg a day). `livestock_generation` supplies the animals' weights, built from its own gains; cattle_lca worked out the feed for growth from a different, older set.
  - **Before.** 18 gains with no recorded source. For DxD male calves the weight assumed 0.72 kg a day, while the feed assumed 0.56.
  - **Now.** The `livestock_generation` set everywhere, from the COHORTS herd model (Henn et al. 2023, Agricultural Systems 212, 103772): one steady gain from birth to slaughter, from ICBF slaughter ages and weights.

    | kg a day, before → now | under 1 | 1-2 years | over 2 |
    |---|---|---|---|
    | DxD males | 0.56 → 0.72 | 0.81 → 0.72 | 0.22 → 0.15 |
    | DxD females | 0.71 → 0.54 | 0.65 → 0.54 | 0.09 → 0.26 |
    | DxB males | 0.54 → 0.75 | 0.83 → 0.75 | 0.20 (same) |
    | DxB females | 0.53 → 0.65 | 0.56 → 0.65 | 0.06 → 0.07 |
    | BxB males | 0.87 → 0.94 | 0.84 → 0.94 | 0.26 → 0.14 |
    | BxB females | 0.85 → 0.74 | 0.68 → 0.74 | 0.07 → 0.13 |

  - **One DxD male calf:** energy for growth 3.77 → 4.96 MJ a day; enteric CH4 27.45 → 29.64 kg a year.
  - **National 2020 cattle:** enteric CH4 455.4 → 456.6 kt (+0.3%; NID 2026 432.1); manure CH4 68.06 → 68.33 kt; N excretion 515.4 → 516.2 kt (+0.2%); grass eaten +0.3%.
  - **Source:** Henn et al. 2023, https://doi.org/10.1016/j.agsy.2023.103772, sections 2.2 and 2.3 for the method. The paper prints no table of gains; its author confirmed the values and supplied the yearly gains of 2006 to 2020 (2026-12-15). The values are the means of 2012 to 2020, rounded to two decimals.
  - **Over 2 years** the gain is spread over a full year, although most animals are slaughtered part way through it (*Known issues*).
  - Decision record: the review dossier Q5 (owner, 2026-12-15). This commit.
- **Manure CH4 by the national inventory method: volatile solids, B0 and MCF (changes results).**
  - **What it is.** Part of what an animal eats is not digested and ends up in the dung (volatile solids). B0 is the most CH4 a kg of it can give; MCF is the share of that which really forms, high in a slurry tank and very low on grass.
  - **Before.** Volatile solids by IPCC Eq 10.24 as in the Farm LCA workbook (one digestibility, 70%, for all forage, plus 4% of energy for urine). B0 0.10 for all cattle, typed in the workbook with no source (it is the IPCC value for buffalo). MCF 17% in a slurry tank, 2% at pasture.
  - **Now.** The inventory takes priority over the workbook:
    - volatile solids = organic matter eaten × (1 − its digestibility), feed by feed: O'Mara (2006), EPA ERTDI Report 46, the method of NID 2026 pp. 174-176. Organic matter digestibility: silage 0.70 for dairy cows, 0.63 for suckler cows and 0.66 for other cattle; grass 0.774; concentrate 0.782 for cows and 0.79 for other cattle. Forage is silage for the time indoors and grass for the rest;
    - B0 **0.24** for dairy cows and **0.18** for other cattle (IPCC 2019 Refinement Vol 4 Ch 10 Table 10.16A);
    - MCF **21%** in a slurry tank and **0.47%** at pasture (Table 10.17; NID 2026 p. 176). `solid` and `biodigester` are unchanged.
  - **Not changed:** feed intake, enteric CH4, N excretion, N2O, NH3 and leaching. Intake keeps its own digestibility.
  - **One dairy cow** (49.7 MJ concentrate and 218.0 MJ forage a day, 43.4% of the time indoors): 0.54 kg from concentrate + 1.37 from silage + 1.36 from grass = 3.27 kg volatile solids a day (4.17 before; inventory 3.26).
  - **Use it with the inventory's stored share of manure.** The time indoors decides how much manure goes to the store. kg CH4 per head, 2020:

    | | before | now, current hours | now, inventory stored share | NID 2026 |
    |---|---|---|---|---|
    | dairy cow | 8.67 | 18.02 | 13.43 | 13.63 |
    | suckler cow | 6.43 | 11.42 | 9.71 | 8.78 |
    | bull | 6.78 | 11.65 | 7.02 | 10.38 |
    | male under 1 | 3.34 | 6.49 | 5.69 | 4.14 (NIR 2024: 5.86) |
    | female under 1 | 3.37 | 6.55 | 5.53 | 3.60 (NIR 2024: 5.55) |

    Cattle over 1 year are compared as national totals, not per head: the inventory divides by the June count, which includes animals slaughtered during the year, while the herd numbers used here are standing animals over the whole year (Henn et al. 2023, doi 10.1016/j.agsy.2023.103772). With the inventory stored share they give 22.0 kt CH4; NID 2026 15.7 kt, NIR 2024 13.3 kt (*Known issues*).
  - National 2020 cattle: 36.95 → 68.06 kt CH4 with the current hours (inventory 53.38).
  - Decision record: the review dossier D7 (owner, 2026-12-15). This commit.
- **Every number typed into the calculations now has one home and a source (no change in results).** About 35 numbers were written straight into `lca.py` and the data manager with no source, some of them in several places.
  - **What changes physically:** nothing. Every value and every output is the same to the last digit (golden test, both dependency sets).
  - **Conversions** go to the new module `resource_manager/units.py`: 44/12, 44/28, 17/14, 365 days, 24 hours, 1000 g/kg, 0.67 kg CH4 per m3, 55.65 MJ per kg CH4, 1.033 kg per litre of milk. Same place and pattern as landcover_lca and landcover_assignment.
  - **Every other value** goes to the database (23 new columns): the coefficients of IPCC Eq 10.3, 10.6, 10.8, 10.14 and 10.15; urinary energy 0.04, ash 0.08 and 18.45 MJ/kg DM for volatile solids; B0 0.10; pasture MCF 0.02; ammoniacal share of N 0.6; P per N 1.8/5; milk fat 3.5%; the milk / meat allocation energies 12.36 and 2.5 MJ/kg.
  - **One value, read everywhere.** The fractions of N (0.1) and P (0.03) leached were already in the database, but only fertiliser read them; grazing and spreading used their own typed copies. Worked case: doubling the N fraction in the database used to raise fertiliser N leached from 2,146 to 4,291 t (national 2020 herd, example farm inputs) and leave the 44,311 t from grazing and spreading unchanged. Now all three move together.
  - **Each value was checked against the latest edition of its source** (2026-12-15), and the result is recorded with it: `current`, `superseded`, `differs from inventory` or `not traced`. Values that are out of date are marked, not changed, here: see *Known issues*. Each will be changed on its own, with its effect measured.
  - Decision record: owner, 2026-12-15 (dossier D-Const). This commit.
- **Eutrophication by the JRC Environmental Footprint 3.1 method, alongside CML (new results; CML unchanged).**
  - **What happens physically.** The same emissions as for CML: ammonia lost to air, N and P leached to water. EF 3.1 scores where each one does harm, in three separate categories with their own units, never added together:
    - freshwater, kg P eq: P leached × 1.0 (rivers and lakes are short of P);
    - marine, kg N eq: NH3 × 0.092 (Ireland) + N leached × 1.0 (estuaries and sea are short of N);
    - terrestrial, mol N eq: NH3 × 1.085 (Ireland) (ammonia settling on land habitats).

    NH3 = NH3-N × 17/14. CML instead adds all three emissions into one phosphate total.
  - **Weights.** A new table, `characterisation_factors_ef31`, one row per factor with its source: the JRC EF 3.1 reference package (ILCD format, EPLCA platform), suggested by the Farm LCA workbook author (2026-12-14). Irish values where EF 3.1 gives one (ammonia), otherwise its default (N and P to water). `tools/extract_ef31.py` reads them from the package (held in `.goblin-context`, not in this repository) and writes `data_sources/characterisation_factors_ef31.csv`.
  - **New methods** (`EutrophicationTotals`): `total_manure_eutrophication_marine_ef31`, `total_manure_eutrophication_terrestrial_ef31`; `total_grazing_soils_eutrophication_freshwater_ef31`, `_marine_ef31`, `_terrestrial_ef31`; `total_fertiliser_soils_eutrophication_freshwater_ef31`, `_marine_ef31`, `_terrestrial_ef31`.
  - **Worked case: dairy cow**, 2020 national herd, per year. Ammonia-N 24.6 kg (house and store 15.2, spreading and grazing 9.4), N leached 10.0 kg, P leached 1.08 kg. CML: 17.9 kg PO4e. EF 3.1: freshwater 1.08 kg P eq; marine 24.6 × 17/14 × 0.092 + 10.0 = 12.7 kg N eq; terrestrial 24.6 × 17/14 × 1.085 = 32.5 mol N eq.
  - **National 2020 cattle herd:** CML 81.6 kt PO4e. EF 3.1: freshwater 4.79 kt P eq; marine 57.0 kt N eq (manure 7.9, grazing soils 49.1); terrestrial 150.0 million mol N eq (manure 93.3, grazing soils 56.7).
  - Decision record: owner, 2026-12-14 (keep CML and EF 3.1 side by side; retire CML later). This commit.
- **CML weights in their own table; eutrophication methods renamed (no change in results).** The three eutrophication weights (NH3 0.35, N 0.42, P 3.06 kg PO4e) move out of `emissions_factors_database` into a new table, `characterisation_factors_cml`, one row per factor with its unit, status and source: weights that turn an emission into an impact score are kept apart from the emission factors (owner, 2026-12-14). Source: CML, confirmed by the Farm LCA workbook author (2026-12-14); the version is not known, so the status stays `workbook`. The methods are renamed to say what they return, kg PO4e by CML (table above); the old names still work for this release.
- **Eutrophication results built as raw emission × weight (no change in results).** Each kg PO4e result is now visibly an emission (kg NH3-N from `AirQualityTotals`; kg N or kg P leached from the new raw methods) times its weight, instead of a loop that applied the weight inline. National 2020 herd raw emissions: N leached at grass and from spread manure 44.3 kt N; P leached 4.79 kt P. As advised by the Farm LCA workbook author (2026-12-14): keep raw emissions apart from the characterisation factors.
- **Manure management N2O split into direct and indirect (no change in results).** `Total_storage_N2O` added N2O from the stored manure and N2O from the NH3 lost in the house and the store into one number. Two new methods give the parts: `Total_storage_N2O_direct` (storage direct; inventory 3.B.1) and `Total_storage_N2O_indirect` (housing + storage indirect, EF4; inventory 3.B.5). National 2020 herd: 1.522 + 1.558 = 3.080 kt N2O (CRT 2026: 3.B.1 cattle direct 0.994 kt; 3.B.5 all animals 1.048 kt). As advised by the Farm LCA workbook author (2026-12-14): count indirect N2O separately.
- **The example (`README.md`, `tests/example.py`) files indirect spreading N2O as indirect (no change in results).** It put `Total_N2O_Spreading` (direct + indirect) into `manure_applied_N`, and so into `soil_organic_N_direct`. It now puts `Total_N2O_Spreading_direct` into `manure_applied_N` and adds `Total_N2O_Spreading_indirect` to `soil_organic_N_indirect`. On the example herd 87.8 t N2O moves from direct to indirect; `soils_N2O` is unchanged. goblin_lite and geo_goblin_py follow the old pattern and should change the same way when they move to 0.4.0.
- **Direct N2O from dung and urine at grass: separate factors, by the inventory method (changes results).**
  - **What happens physically.** Grazing cattle drop dung pats and urine patches. Urine N turns into N2O far more readily than dung N (Irish trials: 1.2% against 0.31% of the N). The more protein in the diet, the more of the N goes out in urine.
  - **Before.** One factor, 0.0088 kg N2O-N per kg N, for all N at pasture, every cohort: **the Farm LCA workbook value** (REFS!B34, 0.02 × 0.44, noted there as the 2021 NIR's combined urine and dung factor).
  - **Now.** The NID 2026 method. Each cohort's N at pasture is split into urine N and dung N (Annex 3.3.E, p. 366):
    - dairy cows: dung N = 0.008 kg N per kg dry matter eaten (Burke et al. 2008); urine N = the rest;
    - other cattle: urine share = 0.1369 × % N in the diet + 0.262 (De Prado et al. 2006); dung N = the rest. The NID prints this regression without a unit; it is read as the urine share of N excreted (as kg N a year it would be under 1 kg);
    - then urine N × **0.012** + dung N × **0.0031** kg N2O-N per kg N (Table 5.6, p. 183; Krol et al. 2016, the Teagasc trials).

    Dry matter eaten and diet N are those of the package's N excretion method (GE × 365 / 18.8; NID Eq 10.32). Five new database values, source NID 2026. The 0.0088 value stays in the database, labelled as no longer read.
  - **Worked case: dairy cow**, 2020 national herd, per head per year. Dry matter 5,197 kg, so dung N 41.6 kg of 115.2 kg excreted: urine share 0.639. N at pasture 65.21 kg: urine 41.68 kg × 0.012 + dung 23.54 kg × 0.0031 = 0.573 kg N2O-N (before 65.21 × 0.0088 = 0.574). A suckler cow (diet 2.90% N): urine share 0.659, 0.428 kg N2O-N (before 0.420).
  - **Effect on the national 2020 herd:** urine share 0.63-0.67 by cohort. Direct N2O from grazing **3.913 → 3.968 kt N2O (+1.4%)**; the combined factor comes out at 0.00892 (NID 2026: 0.0086 for cattle; the package's diet N is higher, see Known issues). Cattle N2O +0.05 kt. Nothing else changes.
  - Decision record: the review dossier D9b (owner, 2026-12-14). This commit.
- **Eutrophication from ammonia by the Farm LCA workbook factors (changes results).**
  - **What happens physically.** Ammonia lost from the house, the store, spreading, grazing and fertiliser settles on land and water and adds N to it; N and P leached reach rivers directly. Eutrophication potential weights each by how much it fertilises water compared with 1 kg of phosphate (kg PO4e). It is not in the national inventory or the IPCC guidelines, which cover greenhouse gases only.
  - **Before.** NH3-N × 0.01 (EF4, an N2O factor), then × 0.42 again for housing and storage: 0.0042 kg PO4e per kg NH3-N from manure and 0.01 from spreading, grazing and fertiliser. In effect only 1% of the ammonia was counted. No source.
  - **Now.** As the Farm LCA workbook (`TOTAL!P4`, `Q4`): every kg of NH3-N × 17/14 (N to NH3) × **0.35** kg PO4e per kg NH3 = 0.425 kg PO4e, from every pathway. N leached × **0.42** and P leached × **3.06**, as before. The three weights are now database values (`ef_eutrophication_nh3`, `ef_eutrophication_n_to_water`, `ef_eutrophication_p_to_water`) with status `workbook`: the workbook types them into its formulas with no note, so their primary source is still to be traced (they match the CML characterisation factors; the workbook author has been asked). The workbook also adds grazing NH3 to its manure total as well as its soils total; the package counts it once, under soils.
  - **Worked case: dairy cow**, 2020 national herd, per head per year. NH3-N lost: house and store 15.23 kg, spreading and grazing 9.41 kg. Before 15.23 × 0.0042 + 9.41 × 0.01 = 0.16 kg PO4e; now 24.64 × 0.425 = 10.47 kg PO4e. Its 9.96 kg of leached N gives 4.19 kg PO4e, unchanged.
  - **Effect on the national 2020 herd** (114 kt NH3-N lost), kt PO4e:

    | | before | after |
    |---|---|---|
    | `total_manure_NH3_EP` (housing + storage NH3) | 0.30 | 30.10 |
    | `total_grazing_soils_NH3_and_LEACH_EP` (grazing + spreading NH3, N leached) | 19.04 | 36.91 |
    | `grazing_soils_P_LEACH_EP` | 14.64 | 14.64 |
    | **cattle eutrophication** (manure + grazing soils) | **33.98** | **81.65** (×2.4) |

    Ammonia's share rises from 2% to 59% of the total. On the package's fertiliser test case, `total_fertiliser_soils_NH3_and_LEACH_EP` rises 119%. No inventory comparison exists. The package's NH3 was then above the inventory; its factors have since been corrected (the house and store ammonia entry), and this total moved with them.
  - Decision record: the review dossier C4 (owner, 2026-12-14). This commit.
- **DxB male calves read their own weight gain (bug fix; changes results).**
  - **What happens physically.** A growing calf needs energy for its gain in weight, so it eats more, belches more CH4 and excretes more N.
  - **Before.** `Animal_Features` read the DxB male calves' daily gain from the DxB female calves' database column: 0.53 kg/day.
  - **Now.** Their own column, `DxB_calves_m_weight_gain` = 0.54 kg/day. The value itself is unchanged and still to be traced (status `not_traced`). The other 20 cohorts already read their own column (checked by the new test).
  - **Worked case: DxB male calf**, 2020 national herd: grass intake 2.281 → 2.299 kg DM/day; enteric CH4 27.69 → 27.83 kg/yr; N excreted 28.10 → 28.16 kg/yr.
  - **Effect on the national 2020 herd** (320,162 DxB male calves): enteric CH4 455.33 → 455.38 kt (+0.01%); manure CH4 and every N output rise by 0.02% or less. Nothing for other cohorts.
  - Decision record: the review dossier F6 (owner, 2026-12-14). This commit.
- **Grazing volatile solids: the share of time outdoors applies to the whole amount (bug fix; changes results).**
  - **What happens physically.** Volatile solids (VS) are the organic matter in dung that can turn into methane. An animal outdoors for part of the day drops that share of its VS at pasture and the rest in the house; the two parts add up to what it excretes.
  - **Before.** `GrazingStage.volatile_solids_excretion_rate_GRAZING` = grass VS + concentrate VS × share outdoors: a misplaced bracket scaled only the concentrate part, so all the grass VS went to pasture, whatever the time outdoors, while the housed method also counted the indoor share of it. An animal housed all year still had VS at pasture.
  - **Now.** (grass VS + concentrate VS) × share outdoors, as the housed method ((grass VS + concentrate VS) × share indoors) and the Farm LCA workbook (`Milking_cows!P4`: whole VS × (1 − housed share)). No factor changes: B0 0.10, 0.67 and MCF pasture 0.02 as before.
  - **Worked case: dairy cow**, 2020 national herd, outdoors 57% of the day. Whole VS 4.17 kg/day. Before: pasture 3.96 + house 1.81 = 5.77 kg/day (38% more than excreted). Now: pasture 2.36 + house 1.81 = 4.17. Pasture CH4 1.94 → 1.15 kg CH4 per cow per year; manure CH4 per cow 9.45 → 8.67 kg.
  - **Effect on the national 2020 herd:** manure management CH4 **40.46 → 36.95 kt CH4 (−8.7%)**; CRT 2026 (2020), cattle: 53.38 kt. The package was already below the inventory and moves further below it; the larger gap is in B0 (0.10 here; the CRT implies 0.24 dairy, 0.18 other cattle) and MCF, which are still to be reviewed (Known issues). Nothing else changes: VS feeds only manure CH4.
  - Decision record: the review dossier C2 (owner, 2026-12-14). This commit.
- **EF1 0.01 → 0.006: direct N2O from manure spread on land (changes results).**
  - **What happens physically.** Slurry and farmyard manure spread on land carry N (from urine and dung, after the losses in the house and the store). Soil microbes turn a share of that N into N2O on the spot. EF1 is that share. It does not change how much N is spread or lost as NH3.
  - **Before.** EF1 = 0.01 kg N2O-N per kg N: **the Farm LCA workbook value** (REFS!B32, the IPCC 2006 aggregate default for all N applied).
  - **Now.** EF1 = **0.006**, the IPCC 2019 Refinement (Vol 4 Ch 11, Table 11.1 (Updated), p. 11.13) value for "other N inputs" in wet climates, which the table's footnote 6 defines as organic amendments and animal manures (slurries, digested manures). Synthetic fertiliser has its own factor there (0.016), not used here. NID 2026 names 0.006 as the 2019 default (p. 182); the inventory applied 0.00592 to the manure spread in 2020 (CRT 2026, 3.D.1.b.i), the check. This departs from the workbook value. One database value changes (`ef_direct_n2o_emissions_soils`, source IPCC 2019).
  - **Where it acts:** `DailySpread.SPREAD_N2O_direct` (N to spreading × EF1) only, and the totals built on it (`Total_N2O_Spreading_direct`, `Total_N2O_Spreading`). Fertiliser and grazing N2O use other factors.
  - **Worked case: dairy cow**, 2020 national herd, per head per year. N spread 34.43 kg. Before × 0.01 = 0.344 kg N2O-N; now × 0.006 = 0.207 kg N2O-N: −0.216 kg N2O per cow, −327 t N2O for the 1,511,850 dairy cows.
  - **Effect on the national 2020 herd** (6.83 M head), kt N2O:

    | | before | after | inventory (CRT 2026, 2020) |
    |---|---|---|---|
    | spreading, direct | 2.516 | 1.510 (−40%) | 1.641 for all manure spread (3.D.1.b.i: 176.3 kt N, IEF 0.00592) |
    | spreading, direct + indirect (`Total_N2O_Spreading`) | 3.516 | 2.509 | |
    | **cattle N2O** (storage, spreading, pasture) | **11.222** | **10.216** (−9.0%) | |
    | cattle CO2e, Mt (AR5, N2O 265) | | −0.27 | |

    Nothing else changes: EF1 is not subtracted from any N flow.
  - Decision record: the review dossier D9a (owner, 2026-12-14). This commit.
- **EF4 0.01 → 0.014: N2O from the ammonia lost from manure and fertiliser (changes results).**
  - **What happens physically.** NH3 leaves the manure in the house, in the store, when it is spread and from dung and urine at grass; fertiliser loses NH3 too. That N lands on soil or water elsewhere, and a share of it is emitted there as N2O. EF4 is that share. It does not change how much NH3 is lost.
  - **Before.** EF4 = 0.01 kg N2O-N per kg NH3-N + NOx-N volatilised: **the Farm LCA workbook value** (REFS!B37, noted there as IPCC 2006; the workbook's "2020 update" row below it is blank).
  - **Now.** EF4 = **0.014**, the value of NID 2026 (Eq 11.9, p. 184, wet climate), used there for NH3 from housing, storage, spreading, grazing and fertiliser alike. CRT 2026 (2020) shows the same implied factor (3.D.2.a and 3.B.5: 0.014). This departs from the workbook value. One database value changes (`ef_indirect_n2o_atmospheric_deposition_to_soils_and_water`, source NID 2026).
  - **Where it acts:** `HousingStage.HOUSING_N2O_indirect`, `StorageStage.STORAGE_N2O_indirect`, `DailySpread.SPREAD_N2O_indirect`, `GrazingStage.PRP_N2O_indirect`, `FertiliserInputs.urea_N2O_indirect` and `n_fertiliser_indirect`, and the totals built on them.
  - **Eutrophication unchanged.** Three eutrophication totals (`total_manure_NH3_EP`, `total_fertiliser_soils_NH3_and_LEACH_EP`, `total_grazing_soils_NH3_and_LEACH_EP`) had also multiplied NH3-N by EF4, which the workbook does not do (it uses NH3-N × 17/14 × 0.35). They no longer read EF4: they now use the workbook's eutrophication factors (above).
  - **Worked case: dairy cow**, 2020 national herd, per head per year. NH3-N lost: house 8.30 + store 6.92 + spreading 7.07 + grazing 2.35 = 24.65 kg N. Before 24.65 × 0.01 = 0.247 kg N2O-N; now × 0.014 = 0.345 kg N2O-N: +0.155 kg N2O per cow, +234 t N2O for the 1,511,850 dairy cows.
  - **Effect on the national 2020 herd** (6.83 M head), kt N2O:

    | | before | after | inventory (CRT 2026, 2020) |
    |---|---|---|---|
    | housing + storage, indirect | 1.113 | 1.558 | 1.048, all animals (3.B.5: 47.66 kt N × 0.014 × 44/28) |
    | spreading, indirect | 0.794 | 1.000 | |
    | grazing, indirect | 0.649 | 0.713 | |
    | spreading, direct | 2.518 | 2.516 | |
    | **cattle N2O** (storage, spreading, pasture) | **10.509** | **11.222** (+6.8%) | |
    | cattle CO2e, Mt (AR5, N2O 265) | | +0.19 | |

    Fertiliser indirect N2O rises 21% wherever fertiliser is given (the national herd input has none). The factor now matches the inventory, but the NH3 it applies to does not yet: cattle housing and storage lose 70.8 kt NH3-N against 47.7 kt for all animals in 3.B.5. That gap was in the NH3 factors, since corrected (the house and store ammonia entry).

    Small knock-ons: spreading direct N2O −0.08%, grazing eutrophication −0.03%, grazing air-quality NH3 −0.06%. The N sent to spreading subtracts the storage indirect N2O, so a higher EF4 leaves slightly less N in the slurry (since corrected, see *Fixed*). Nothing else changes: CH4, N excretion and the other NH3 outputs are unchanged.
  - Decision record: the review dossier D8 (owner, 2026-12-12; Farm LCA workbook author consulted 2026-12-11). This commit.
- **Spreading N2O counted for the whole herd (changes results).**
  - **What happens physically.** Slurry and dung from the house are stored and then spread on the land. Once spread, part of the N leaves as N2O straight from the soil (direct). More N2O comes later from the NH3 that volatilises and lands elsewhere, and from the N that leaches (indirect). Every animal's manure contributes to both.
  - **Before (0.3.1 and earlier in 0.4.0).** `Total_N2O_Spreading` added, for each cohort, `direct + indirect × population`. Python multiplies before it adds, so the direct N2O of one animal per cohort was added to the indirect N2O of the whole herd. The bracket had been like this since the method was written (2023-05).
  - **Now.** `Total_N2O_Spreading = Total_N2O_Spreading_direct + Total_N2O_Spreading_indirect`, each summed over cohorts of the per-head value × population × 44/28:
    - direct per head = N to spreading × EF1 (`DailySpread.SPREAD_N2O_direct`);
    - indirect per head = NH3-N lost at spreading × EF4 + N leached × EF5, with N leached = N to spreading × 0.1 (`DailySpread.SPREAD_N2O_indirect`).

    The per-head methods are unchanged.
  - **Origin and inventory.**
    - The Farm LCA workbook works on whole categories and adds direct (`BA4 = AX4 × REFS!B32`) and indirect (`BD4`) on the same basis (`BM4`).
    - NID 2026 does the same: direct = F_ON × EF1 (Eq 11.1, p. 181), indirect by Eq 11.9 and 11.10 (pp. 184-185), each on the national manure N.
    - The N basis matches the NID: N applied is counted after housing and storage losses and before NH3 lost at spreading, and leaching is taken on that same N.
  - **The factors (unchanged here):**

    | factor | value | what it does | source |
    |---|---|---|---|
    | EF1 | 0.01 kg N2O-N/kg N | share of spread N emitted directly as N2O | IPCC 2006, via Farm LCA REFS!B32. NID 2026 / CRT 2026 use about 0.006 (3.D.1.b.i IEF 0.00592), decision D9 |
    | EF4 | 0.01 kg N2O-N/kg NH3-N | share of volatilised N re-emitted as N2O where it lands | IPCC 2006, via REFS!B37. NID 2026 Table 5.7 / Eq 11.9 use 0.014, decision D8 |
    | FracLEACH | 0.1 | share of spread N that leaches | NID 2026 Table 5.7 |
    | EF5 | 0.011 kg N2O-N/kg N leached | N2O from leached N | NID 2026 Eq 11.10; CRT 2026 3.D.2.b |
  - **Worked case: dairy cows**, 2020 national herd, 1,511,850 head:
    - N to spreading: 34.46 kg N/head/yr.
    - Direct: 34.46 × 0.01 = 0.345 kg N2O-N/head. Before, the whole dairy herd got 0.54 kg N2O; now 0.345 × 1,511,850 × 44/28 = **818.6 t N2O**.
    - Indirect: 7.07 kg NH3-N × 0.01 + 3.45 kg N leached × 0.011 = 0.109 kg N2O-N/head, × population × 44/28 = 258.0 t N2O (counted correctly before as well).
  - **Effect on the national 2020 herd** (6.83 M head):

    | | before | after | inventory (CRT 2026, 2020) |
    |---|---|---|---|
    | N to spreading, cattle, kt N | 160.25 | 160.25 | 176.26 all livestock (3.D.1.b.i); about 152 for cattle* |
    | direct spreading N2O, kt N2O | 0.0000065 | 2.518 | 1.641 all livestock; about 1.42 for cattle* |
    | indirect spreading N2O, kt N2O | 0.794 | 0.794 | about 0.82 for cattle* (atmospheric 0.56 + leaching 0.26) |
    | `Total_N2O_Spreading`, kt N2O | **0.794** | **3.312** | about 2.24 for cattle* |
    | cattle N2O (storage, spreading, pasture), kt N2O | 7.99 | 10.51 | |
    | cattle CO2e, Mt (AR5: CH4 28, N2O 265) | 16.00 | 16.67 (+0.67) | total agriculture 20.88 |

    \* The CRT does not split manure applied to soils by animal. The cattle figures scale the all-livestock values by cattle's share of housed manure N (191.0 of 221.3 kt N, Table3.B(b)).

    Most of what is left of the gap is the two factors: with EF1 0.0059 and EF4 0.014, spreading N2O would be 2.49 kt. Nothing else changes: no CH4, NH3 or N excretion output moves.
  - **Downstream** (measured, no consumer change needed):
    - The fix reaches goblin_lite and geo_goblin_py only when they move their `^0.3.1` pin to 0.4.0.
    - On the DECC December 2023 goblin_lite run (25 national scenarios for 2050), agriculture CO2e rises by 0.55-0.79 Mt per scenario (2020 baseline +3.7%), measured with the 0.3.1 code that made the run.
    - Scenario N2O reductions move by up to 1.8 points, and CO2e reductions by up to 0.16 points. No scenario changes rank.
    - goblin_lite files the whole of `Total_N2O_Spreading` (indirect part included) under `soil_organic_N_direct`; the new direct and indirect methods allow it to split them.
  - Decision record: the review dossier C1 (owner, 2026-12-11). This commit.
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

    Milk kg = daily milk (litres) × the milk density (1.033 kg/l then, 1.0297 now, above). NEg is the package's own net energy for growth (IPCC Eq 10.6). The weight-gain term applies only to cohorts that gain weight.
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
  - **Sources found since for six values, none of which changes:**

    | value | source |
    |---|---|
    | CO2 from urea, 0.20 t C per t of urea | IPCC 2006 Eq 11.13; 2019 Refinement unchanged; NID 2026 p. 188 |
    | CO2 from limestone, 0.12 t C per t | IPCC 2006 Eq 11.12; 2019 Refinement unchanged; NID 2026 p. 187 |
    | Methane factor of `biodigester`, 0.0959 | IPCC 2019 Table 10.17, p. 10.69 |
    | Mature weight, dairy cows, 538 kg | O'Mara 2006, printed p. 3 (NID 2026: 535 kg) |
    | Mature weight, suckler cows, 600 kg | O'Mara 2006, printed p. 12 |
    | Birth weight, 40 kg (read by no calculation) | Henn et al. 2023, p. 5 |
  - **Give `total_urea` in kg of urea, not kg of N.** 100 kg of urea N is 217 kg of urea (46% N) and gives 217 × 0.20 = 43.5 kg C, or 159 kg CO2. The Farm LCA workbook (`Farm!F4`) divides by 0.27 instead of 0.46 and gets 74.1 kg C. That was never copied here.
  - `cattle_database_transaction.sql` and `tests/data/*_database.csv` are now generated by the build. The emission-factor CSV copy had been missing two columns, and one feed value in the concentrate copy had been rounded.
  - See `data_sources/README.md`. Commit 345eb48.

### Fixed
- **README and function descriptions (text only, no result changes).** The README gave the protein of concentrate as 17.9% (dairy) and 16.8% (other cattle) of dry matter; the package uses 18.9% and 17.8%. It listed `N_direct_PRP` twice and called `crop_residue_direct` by another name. It now says what a blank store or spreading method means, and that amounts are passed by name. `INSTALLATION.md` gives the current dependency ranges. In `lca.py`, 114 headings such as `Parameters:` lose the colon, so that the docs show the arguments and results of every function.
- **Notes in the database (text only, no result changes).** References to the review's working papers, which readers cannot open, are taken out of 70 notes and references: `(dossier C9)` goes, `(owner, 2026-12-17)` is now `(decided 2026-12-17)`. Every value, unit and source is unchanged.
- **The five functions that load one data table work again.** `load_grass_data`, `load_concentrate_data`, `load_upstream_data`, `load_emissions_factors_data` and `load_animal_features_data` (`resource_manager.models`) always stopped with `TypeError`. They now read the table from the database: `load_upstream_data("ireland").get_upstream_kg_co2e("diesel_direct")` gives 3.0468 kg CO2e per kg. The country can be left out (Ireland). The calculations do not use these functions, so no result changes. New test `tests/load_tables_test.py`.
- **Milk / meat allocation: a missing cohort or a farm that produces nothing no longer stops it (bug; no change in results that worked).**
  - **What it does.** A dairy farm sells milk and animals. `Allocation` shares its emissions between them by the energy in each: milk 2.5 MJ per kg, live weight sold 12.36 MJ per kg.
  - **What was wrong.** All 21 cattle cohorts had to be on the farm, or it stopped with an `AttributeError`. A farm with no milk and no animals sold stopped it with a `ZeroDivisionError`.
  - **Now.** A cohort that is not on the farm counts as nothing. With no milk and no animals sold, both shares are not a number (NaN), with a `RuntimeWarning`: there is no product to give the emissions to. Zero would make them vanish from a total.
  - **Worked case, the example farm of the Farm LCA workbook:** 110 cows giving 643,500 litres (664,736 kg × 2.5 = 1,661,839 MJ); 22 cows of 650 kg and 16 heifers of 300 kg sold (19,100 kg × 12.36 = 236,076 MJ). Milk **0.8756**, meat **0.1244**, as in the workbook (`Products!O18`, `O19`).

    | farm | before | now |
    |---|---|---|
    | the example, only its two cohorts in the file | error | 0.8756 / 0.1244 |
    | a beef farm selling steers, no dairy cows in the file | error | 0 / 1 |
    | a beef farm selling nothing that year | error | NaN / NaN, with a warning |
    | the example, sales left out | 1 / 0 | 1 / 0 (now stated in the docstring) |

  - **Source of the energy values found.** They were recorded as "not in the Farm LCA workbook"; they are, on its hidden sheet `Products` (`O4`, `O6`). Published as gross energy contents of 2.5 MJ per kg of fat and protein corrected milk and 12.4 MJ per kg live weight in Brook et al. (2022), doi:10.1007/s13593-022-00834-z, section "Life cycle assessment goal and scope". It cites Soteriades et al. (2018), doi:10.1016/j.jclepro.2018.08.206, which allocates by the same method (gross energy of milk and of the animals sold, p. 1243) but does not print the two values in its text. The values do not change.
  - **Test:** `tests/allocation_test.py`. No national result changes.
  - **Decision record:** the review dossier C8 (owner, 2026-12-23). This commit.
- **N reaching the field with spread manure: indirect N2O from the store is no longer subtracted (bug; changes results slightly).**
  - **What happens physically.** Slurry in a store loses some N as ammonia (NH3) and a little as N2O. The rest is spread on the field. The ammonia lands elsewhere, and a small part of it then turns into N2O: the indirect N2O.
  - **What was wrong.** `DailySpread.net_excretion_SPREAD` subtracted the NH3, the direct N2O and also the indirect N2O. The indirect N2O is made from N that had already left as NH3, so that N was taken off twice.
  - **Now.** N to the field = N put into the store − direct N2O − NH3 from the store. Source: IPCC 2019 Vol 4 Ch 10, Eq 10.34a (p. 10.95), which has no term for indirect N2O. NID 2026 (p. 182) does not mention one, and the Farm LCA workbook does not subtract it (`AX4`). The indirect N2O itself is still calculated and reported under manure storage, unchanged.
  - **Factors.** None changes. The term removed was the store's NH3-N × EF4 (0.014, NID 2026 p. 184).
  - **Worked case: dairy cow, 2020, covered slurry tank**, kg N a year: 45.167 excreted indoors − 7.507 NH3 in the house − 1.130 NH3 in the store − 0.226 direct N2O = **36.305** (was 36.289, with 0.016 more taken off).
  - **National 2020 cattle:**

    | | before | now |
    |---|---|---|
    | N reaching the field, kt N | 157.638 | 157.707 |
    | spreading N2O (`Total_N2O_Spreading`), t N2O | 2,481.9 | 2,483.0 |
    | grazing and spreading NH3 (`total_grazing_soils_NH3_AQ`), kt NH3-N | 41.660 | 41.674 |
    | grazing and spreading eutrophication (`total_grazing_soils_PO4e_cml`), kt PO4e | 39.740 | 39.749 |

    N leached and the EF 3.1 marine and terrestrial results for grazing soils rise by 0.02 to 0.03%. Storage N2O, CH4, N excreted, feed and P do not change.
  - **Not included here:** N2 lost from the store, which the IPCC equation also takes off. It is its own change (*Changed*, "N2 lost from the manure store").
  - **Test:** `tests/spreading_n_balance_test.py`: for every cohort and store, the N reaching the field plus the losses equals the N excreted indoors.
  - **Decision record:** the review dossier C7 (owner, 2026-12-23). This commit.
- **One energy balance for grass and concentrate (bug; changes results).**
  - **What was wrong.** The package worked out the grass an animal eats twice, by two formulas that disagreed.
    - Behind enteric CH4, N and volatile solids (`Energy.gross_energy_from_grass`): grass GE = digestible energy required ÷ forage digestibility (70%) − concentrate GE. This takes away the concentrate's *gross* energy, as if the concentrate were no more digestible than grass.
    - Sent to grassland_production (`GrassFeed.dry_matter_from_grass`): a diet digestibility averaged from the concentrate's **dry matter content** (90%, read as if it were a digestibility) and the forage's 70%.
    - For the national dairy cow the two gave 12.41 and 11.39 kg grass dry matter a day.
  - **Now: the Farm LCA workbook's balance** (`Milking_cows!M4`, `N4`), which is also the inventory's principle: the concentrate is fixed and the forage makes up the rest (NID 2026 p. 167).
    - concentrate GE = kg fed × dry matter × 18.45 MJ per kg dry matter;
    - grass GE = (digestible energy required − concentrate GE × concentrate digestibility) ÷ forage digestibility;
    - grass dry matter = grass GE ÷ 18.5 MJ per kg (`GrassFeed.dry_matter_from_grass`), so CH4, N and grassland_production use the same grass;
    - `Energy.total_gross_energy` = concentrate GE + grass GE (it was the requirement ÷ forage digestibility);
    - `GrassFeed.gross_amount_from_con_in_percent` reads the concentrate's digestibility, not its dry matter (no GOBLIN package calls it).
  - **Factors** (row `concentrate` of `concentrate_database`):

    | | before | now | source |
    |---|---|---|---|
    | dry matter, % as fed (`con_dry_matter_digestibility`, a dry matter content despite its name) | 90 | **85** | Farm LCA workbook, typed into `Milking_cows!M4` and `Feed!D15` with no note; primary source pending, probably the AHDB ration of the DE and CP rows (not found in Feedipedia, checked 2026-12-19: barley 87.1, maize grain 86.3, wheat 87.0, oats 87.9). The 90 had no origin. |
    | digestibility, % of GE (`con_digestible_energy`) | 85 (not read) | **80** | NID 2026 p. 175, concentrates 80% (O'Mara 2006: organic matter digestibility 0.782 for cows, 0.79 for other cattle). The workbook's 85 (REFS!C49, AHDB Beef Ration Calculator) is replaced: the inventory takes priority. |
    | concentrate protein by cohort, % of dry matter (`concentrate_by_cohort`) | dairy 17.9, beef 16.8 | **dairy 18.9, beef 17.8** | the same 16.1% and 15.1% as fed, on 0.85 dry matter, so the N in a kg fed does not change |

  - **Worked case: dairy cow, 2020**, 2.99 kg concentrate fed a day, 195.5 MJ of digestible energy needed.
    - Concentrate: 2.99 × 0.85 = 2.54 kg dry matter × 18.45 = 46.9 MJ GE (was 49.7 at 90%), of which 80% is digestible: 37.5 MJ.
    - Grass: (195.5 − 37.5) ÷ 0.70 = 225.7 MJ = **12.20 kg dry matter a day** for CH4, N and grassland_production alike (was 12.41 behind CH4 and N, 11.39 sent to grassland_production).
    - Gross energy 272.6 MJ a day (was 279.3; inventory 273.1, NID 2026 Annex 3.3 Table 3.3.J (iii)). Enteric CH4 115.4 → 112.7 kg (inventory 119.9). N excreted 106.1 → 104.1 kg (inventory 108.5).
  - **National 2020 cattle:**

    | | before | now | inventory 2020 |
    |---|---|---|---|
    | grass eaten, Mt DM (`dry_matter_from_grass` × head × 365) | 18.13 | 18.86 | |
    | enteric CH4, kt | 449.9 | 443.0 | 432.1 (CRT 2026) |
    | manure CH4, kt | 69.56 | 68.40 | 53.38 (CRT 2026) |
    | N excreted, kt | 445.1 | 440.4 | 449.9 (CRT 2026) |
    | N to pasture, kt | 246.5 | 244.2 | 258.9 (CRT 2026) |

    Every N2O, NH3 and N eutrophication total falls by 0.8 to 1.2%. The CO2e and PO4e of producing the concentrate are per kg fed and do not change.
  - **grassland_production** (its own national example, 2020 herd; run in a scratch environment, read only): grassland area 2020 3,926,655 → 3,925,066 ha (3,910,393 with cattle_lca 0.3.1). Its utilisation rate is grass required ÷ grass grown by the farm-survey herd in the calibration year, so more grass per head raises the rate, not the area: dairy 0.766 → 0.816 (0.731 with 0.3.1), beef 0.604 → 0.619. In its 2050 scenarios the rate is held, so area follows the grass eaten.
  - **Decision record:** the review dossier G2 (owner, 2026-12-19). This commit.
- **Phosphorus excreted: P2O5 was counted as P (bug; changes results).**
  - **What was wrong.** P excreted was N excreted × 1.8/5 (= 0.36), from the Farm LCA workbook (`Milking_cows!W4`, `BE4`, no source note). 1.8 kg per 5 kg N is the **P2O5** content of cattle slurry: S.I. 605/2017, Schedule 2 Table 7, gives 5.0 kg N and 0.8 kg P per m³, and 0.8 kg P = 1.83 kg P2O5. But the workbook and the package both treated the result as **elemental P**. The workbook heads it "kg P leach", sums it as P (`Goblin!I4`) and multiplies it by 3.06, the P → PO4 factor (`TOTAL!Q4`). The package documents it as kg P, multiplies it by 3.06 for CML kg PO4e and by 1.0 for EF 3.1 kg P eq. So P was about 2.3 times too high for that reason alone.
  - **A second, smaller error.** P reaching the field was worked out from the N left after storage losses. P is not lost to air in the house or store, so all P excreted indoors reaches the field.
  - **Now.** kg P excreted per animal per year, from the Nitrates Regulations: S.I. 113/2022, Schedule 2, Table 6, *Annual nutrient excretion rates for livestock*, as substituted by S.I. 42/2025, Article 10. This is the table the regulations use for stocking rates. New table `p_excretion_by_cohort`:

    | cohort | kg P a year | line of Table 6 |
    |---|---|---|
    | dairy cows, by milk yield: under 4,500 / 4,500-6,500 / over 6,500 kg a year | 12 / 13.6 / 15.8 | Dairy cow band 1 / 2 / 3 |
    | suckler cows | 10 | Suckler cow |
    | bulls | 10 | Cattle > 2 years (the table has no line for bulls; owner, 2026-12-18) |
    | calves (all six) | 2.9 | Calf 0-90 days 0.1 + cattle 91 days to 1 year 2.8 |
    | heifers under 2 years | 8 | Cattle (female 1-2 years old) |
    | steers under 2 years | 9 | Cattle (male 1-2 years old) |
    | heifers and steers over 2 years | 10 | Cattle > 2 years |

    The dairy cow's band comes from her milk input (daily milk × milk density × 365). At exactly 4,500 or 6,500 kg the middle band applies, as in the statute. The bands are steps, as in the law (owner, 2026-12-18). P goes to pasture for the share of time outdoors and to the field for the share indoors. The 3% that leaches (`Frac_P_Leach`) is unchanged (*Known issues*).
  - **P no longer moves with the feed.** Before, P followed N, so raising the protein of the feed raised P. The statutory rate depends on the type of animal (and the milk of a dairy cow) only.
  - **Worked case: dairy cow**, 2020, 5,638 kg milk (band 2), outdoors 56.6% of the time. P excreted 106.1 kg N × 0.36 = **38.2 → 13.6 kg P**. P leached: pasture 0.65 → 0.23 kg, spreading 0.40 → 0.18 kg, together **1.05 → 0.41 kg P**.
  - **National 2020 cattle** (no inventory figure: the NID covers greenhouse gases, not P):

    | | before | now |
    |---|---|---|
    | P excreted, kt | 160.2 | 56.2 |
    | P leached, pasture and spreading, kt (`total_grazing_soils_P_leach`) | 4.39 | 1.69 (−61.6%) |
    | the same as kg PO4e, CML, kt (`grazing_soils_P_LEACH_PO4e_cml`) | 13.42 | 5.16 |
    | eutrophication from animals on soils, CML, kt PO4e (`total_grazing_soils_PO4e_cml`; `total_grazing_soils_EP` in 0.3.1) | 48.38 | 40.12 (−17.1%) |
    | freshwater eutrophication, EF 3.1, kt P eq | 4.39 | 1.69 |
    | manure ammonia, kt PO4e; N leached; NH3; N2O; CH4 | | unchanged |

  - **Downstream** (read only; no code change needed beyond the new method names, above). goblin_lite and geo_goblin_py (`impact_categories/eutrophication.py`) report "Eutrophication, PO4e kt" split into manure management and soils. Only *soils* changes. In the test herds of goblin_lite and grassland_production (`.artifacts/baseline`), the same 6 totals change and nothing else.
  - **The old ratio** stays in the database (`ef_p_per_n_excreted`, now labelled kg P2O5 per kg N, check result *superseded*) and is no longer read.
  - **Decision record:** the review dossier A2, *Phosphorus* (owner, 2026-12-18). This commit.

- **P lost to water from fertiliser: nitrogen was counted as phosphorus (bug; changes results).**
  - **What happens physically.** Phosphorus reaches rivers and lakes from fertiliser P (superphosphate, and the P in compound NPK and PK products) washed off or drained from the field. Urea and CAN contain no phosphorus. The P in compound fertilisers is in `total_p_fert`; their N is in the non-urea N.
  - **What was wrong.** `total_fertiliser_soils_P_leach` added three parts, each × 0.03 (`Frac_P_Leach`): urea N (`urea_P_leach`), non-urea N (`n_fertiliser_P_leach`) and fertiliser P (`p_fertiliser_P_leach`). So 3% of the nitrogen spread was counted as phosphorus lost to water. The Farm LCA workbook applies 0.03 (`REFS!B47`) to fertiliser P only, in its one formula that reads it (`Farm!O4`); urea and AN N have their own N leaching there.
  - **Now.** kg P leached from fertiliser = `total_p_fert` × 0.03. The method keeps its four arguments, so callers do not change; the three N arguments are no longer used. `urea_P_leach` and `n_fertiliser_P_leach` return 0 and give a `DeprecationWarning`. The 0.03 is unchanged.
  - **Worked case:** 100 kg N as urea and 10 kg P. Before: 100 × 0.03 + 10 × 0.03 = **3.3 kg P** leached, × 3.06 = 10.1 kg PO4e. Now: 10 × 0.03 = **0.3 kg P**, 0.92 kg PO4e.
  - **National 2020** (grassland_production's 2020 fertiliser for all grassland: urea N 68,625 t, other N 310,894 t, P 62,440 t):

    | | before | after |
    |---|---|---|
    | P leached from fertiliser, kt P (`total_fertiliser_soils_P_leach`; = EF 3.1 freshwater, kt P eq) | 13.26 (urea 2.06, other N 9.33, P 1.87) | 1.87 |
    | the same as kg PO4e, CML, kt (`fertiliser_soils_P_LEACH_PO4e_cml`) | 40.57 | 5.73 |
    | fertiliser NH3, N leached, N2O; everything from animals | | unchanged |

    The national inventory covers greenhouse gases only and gives no P figure. For scale, P leached from cattle on pasture and in spread manure is 1.69 kt.
  - **Golden tests** (the README example's fertiliser, used by both input sets): P leached 692.1 → 48.5 t P; fertiliser soils eutrophication 3,432 → 1,462 t PO4e (−57%).
  - **Downstream** (read only; no code change needed beyond the new method names, above). goblin_lite and geo_goblin_py: their soils eutrophication from fertiliser falls. No consumer calls `urea_P_leach` or `n_fertiliser_P_leach`. sheep_lca and crop_lca have the same error in their own code (noted for their reviews).
  - **Decision record:** the review dossier Q7 (owner, 2026-12-22). This commit.

- **Fertiliser P and K: one input was read in two units (bug; changes results).**
  - **What happens physically.** Making phosphate fertiliser (triple superphosphate) and potash (potassium chloride) emits CO2 and eutrophying substances at the mine and factory. The database gives those footprints per kg of the nutrient written as its oxide: 2.02 kg CO2e and 0.0453 kg PO4e per kg P2O5; 0.495 kg CO2e and 0.000766 kg PO4e per kg K2O (`upstream.csv`, from the Farm LCA workbook, `REFS!K6`, `K7`). 1 kg of P is 2.29 kg of P2O5, and 1 kg of K is 1.20 kg of K2O.
  - **What was wrong.** `total_p_fert` had no stated unit. P lost to water read it as kg P (× 0.03, then × 3.06 kg PO4e per kg P). The fertiliser footprint read the same number as kg P2O5, and `total_k_fert` as kg K2O, with no conversion. Whatever a caller passed, one of the two was wrong. The workbook takes elemental P and K and converts for the footprint only (`Farm!AL4`: P × 142/62, K × 94/78).
  - **Now.** `total_p_fert` and `total_k_fert` are kg of elemental P and K, as stated in the docstrings, the README example and the interface. This is the unit of the national statistics: CSO Fertiliser Sales, compiled by DAFM, "Phosphorus (P)", "Potassium (K)" (2020: 44,259 t P, 118,016 t K); the Teagasc Fertiliser Use Survey 2005-2015 states its figures, which track DAFM's sales, in elemental form. FAOSTAT carries the same numbers under its "P2O5" and "K2O" labels. The footprint converts with two new constants in `units.py`, from molecular weights: `P_TO_P2O5` = 141.94 / 61.95 = 2.2913 and `K_TO_K2O` = 94.20 / 78.20 = 1.2046 (Teagasc: 2.291 and 1.205). P lost to water is unchanged.
  - **Worked case:** 1,000 kg P and 1,000 kg K. Making the P fertiliser: 1,000 × 2.02 = **2,020 → 4,628 kg CO2e** (2,291 kg P2O5 × 2.02). Making the K fertiliser: 1,000 × 0.495 = **495 → 596 kg CO2e** (1,205 kg K2O). P lost to water stays 30 kg P.
  - **National 2020**, fertiliser upstream footprint:

    | | before | after |
    |---|---|---|
    | grassland_production's 2020 fertiliser (P 62,440 t, K 142,261 t): CO2e, Mt | 2.514 | 2.691 (+7.1%; P 126.1 → 289.0 kt, K 70.4 → 84.8 kt) |
    | the same, PO4e, kt | 5.67 | 9.35 (+65%) |
    | CSO P and K (44,259 t, 118,016 t): CO2e, Mt | 2.465 | 2.592 (+5.2%) |
    | the same, PO4e, kt | 4.83 | 7.44 (+54%) |
    | P lost to water; every on-farm emission | | unchanged |

    The national inventory covers neither P nor K, nor the footprint of making fertiliser.
  - **Golden tests** (the README example's fertiliser): `fert_upstream_CO2` 84,754 → 89,364 t CO2e (+5.4%); `fert_upstream_EP` 166.1 → 261.2 t PO4e (+57%). Nothing else changes.
  - **Downstream** (read only; no code change needed). No consumer calls `fert_upstream_*` or `upstream_and_inputs_and_fuel_*`. grassland_production's 2020 figure of 62,440 t P has no recorded source and is above the national 44,259 t; noted for its review. sheep_lca has the same upstream methods and is to copy this change (owner, 2026-12-22).
  - **Decision record:** the review dossier Q7b (owner, 2026-12-22). This commit.
- **Upstream eutrophication: CO2e was added into a PO4e total; electricity takes the European market average (bug; changes results).**
  - **What happens physically.** Making fertiliser, generating electricity and refining diesel each release greenhouse gases (counted in kg CO2e) and substances that over-fertilise water (counted in kg PO4e). They are two separate footprints and cannot be added together.
  - **What was wrong.** `EutrophicationTotals.upstream_and_inputs_and_fuel_po4` was `diesel_PO4 + elec_CO2 + fert_upstream_CO2`: PO4e for diesel, CO2e for electricity and fertiliser.
  - **Now.** `diesel_PO4 + elec_PO4 + fert_upstream_EP`, all kg PO4e, as in the Farm LCA workbook (`TOTAL!S4` = `Farm!AL4` + `Farm!AA4` + `Farm!V4`).
  - **Electricity.** The row `electricity_consumed` held a value described in the code as Norway hydropower, with no source. It now holds the workbook's row (`REFS!L16:P16`), the European (RER) market average of ecoinvent 3.9. Not checked against ecoinvent itself.

    | per kWh | before | after |
    |---|---|---|
    | kg CO2e | 0.01028 | 0.3548 |
    | kg PO4e | 0.0000396 | 0.001154 |
    | kg SO2e | 0.0000435 | 0.001723 |
    | MJ | 0 | 8.531 |
    | kg Sb eq | 0.00000129 | 0.00000430 |

  - **Worked case:** 1,000 kg N of CAN: **6,100 → 6.78 kg PO4e** (1,000 × 0.00678; 6,100 was its CO2e). 1,000 kWh: **10.3 → 354.8 kg CO2e** and **0.040 → 1.154 kg PO4e**.
  - **National 2020**, making the fertiliser (N 379,519 t, lime 907,916 t; CSO P 44,259 t, K 118,016 t): 7.44 kt PO4e. The method returned 2,592 kt, nearly all of it CO2e. The CO2e total does not change, as national runs pass no electricity. The national inventory does not cover these footprints.
  - **Golden tests** (the README example's fertiliser, no electricity): `upstream_and_inputs_and_fuel_po4` 89,364 → 261.2 t PO4e. Nothing else changes.
  - **Downstream** (read only; no code change needed). goblin_lite, geo_goblin_py and grassland_production do not call the upstream totals. sheep_lca has the same error and the same electricity value and is to copy this change; crop_lca has the electricity value only.
  - **Decision record:** the review dossier C5, with finding F4 (owner, 2026-12-22). This commit.

### Added
- **The example is now the national cattle herd of 2020, compared with the inventory (no result changes).** `tests/example.py`, the README and the first page of the docs.
  - Before, the example was a small herd of 2018, with nothing to compare the results with.
  - Now it runs the national herd of 2020 (6.83 million cattle, the herd of `tests/national_total_test.py`) on the inventory's average store and spreading methods, with the fertiliser, urea and lime of 2020 for all farming (IIR 2026 Annex E Table E.4; CRT 2026 Table 3.G-J).
  - **The time indoors is the inventory's**, the share of the year's manure that is stored (NID 2026 Annex 3.3 Table 3.3.D.1). A dairy cow is indoors 7.8 hours a day; the herd file has 10.4.

    | 2020, kt | here | inventory | difference |
    |---|---|---|---|
    | enteric CH4, cattle | 424.95 | 432.13 | −1.7% |
    | manure CH4, cattle | 58.64 | 53.38 | +9.9% |
    | direct N2O from storage, cattle | 0.89 | 0.99 | −10.0% |
    | direct N2O from grazing, cattle | 3.32 | 3.50 (worked out) | −5.2% |
    | direct N2O from fertiliser | 7.24 | 7.24 | +0.1% |
    | CO2 from lime and urea | 509.66 | 509.66 | 0.0% |
    | total, Mt CO2e | 17.08 | 17.21 | −0.7% |
  - Spreading and indirect N2O are left out of the comparison: the inventory gives them for all livestock together.
  - The herd of the golden tests keeps its own hours, so no golden result changes.
  - New test `tests/example_test.py`: the README has the same code and results as `tests/example.py`, the hours and inventory figures are right, and the total is within 5% of the inventory.
- **Docs rebuilt for 0.4.0.** A new page on the database and its sources. `docs/requirements.txt` and `.readthedocs.yaml` added, as in the other GOBLIN packages; the pages with a copy of the source code are gone.
- **Activity energy test** (`tests/activity_energy_test.py`): the worked dairy cow; every cohort by its own hours; always outdoors and always housed, for each grazing type; stabled hours count as housed; more time outdoors means more grass eaten; the three coefficients and their source.
- **Upstream PO4e test** (`tests/upstream_po4_test.py`): the worked case; the PO4e and CO2e totals each the sum of their own parts, with diesel and electricity; the electricity row equal to the workbook's.
- **Fertiliser upstream unit test** (`tests/fertiliser_upstream_unit_test.py`): the worked case; the P and K conversions against the Teagasc appendix; each footprint the sum of its parts with the oxide conversion; P lost to water still read as P.
- **Fertiliser P leaching test** (`tests/fertiliser_p_leach_test.py`): the worked case; urea, protected urea and other N give no P; P leached = fertiliser P × 0.03; the two old methods warn and return 0; the totals do not warn.
- **Fertiliser ammonia test** (`tests/urea_nh3_test.py`): the three values as printed, their unit and source, the old columns gone and named in the notes and docstrings, the conversion to FracGASF, protected urea = urea × 0.215, the worked case, the old getters warning and converting, and the national 2020 total within 2% of the inventory.
- **Energy balance test** (`tests/concentrate_energy_test.py`): the concentrate's values and sources, protein on the same dry matter, the balance for every cohort, the two grass figures equal, the worked dairy cow, and the share of concentrate reading the digestibility.
- **Methods** `LCADataManager.get_concentrate_dry_matter(con_type)` and `get_concentrate_digestible_energy(con_type)`. `get_concentrate_digestibility` keeps returning the dry matter content (its old meaning in the code).
- **Phosphorus test** (`tests/phosphorus_excretion_test.py`): the statutory rate for every cohort, the dairy cow's milk bands and their boundaries, the worked dairy cow, P not moving with the diet, the old ratio kept but not used, and that only the 6 P totals move nationally.
- **`Energy.p_excretion_per_year(animal)`**: kg P excreted per head per year (statutory rate). **Table `p_excretion_by_cohort`** (`data_sources/p_excretion_by_cohort.csv`), each row with its source.
- **Concentrate protein test** (`tests/concentrate_protein_test.py`): every cattle cohort has its concentrate, the protein as fed converted with the dry matter share the code uses, the sources, the dairy and suckler cow, other concentrate names keeping their own protein, the concentrate table and its average unchanged, and that the production of the concentrate, the feed eaten and methane stay exactly the same.
- **Table `concentrate_by_cohort`** (`data_sources/concentrate_by_cohort.csv`): the concentrate of each cattle cohort, with the protein as fed, the dry matter share and the protein of dry matter, each row with its source.
- **Database table `feed_nutrition`**: all 26 feeds of Teagasc's guide (12 forages, 14 concentrate ingredients), with protein, UFL, UFV, PDI and fibre on a dry matter basis, each row with its source. Only the protein of grazed grass and of the silages is read so far. It is kept apart from the grass and concentrate tables, so that their averages and the production factors of the concentrate do not move. Database schema version 8.
- **Method** `LCADataManager.get_indoor_forage_crude_protein(forage, silage)`; `get_grass_crude_protein("irish_grass")` now returns 18.0, from `feed_nutrition`.
- **Forage protein test** (`tests/forage_protein_test.py`): every silage, blank and unknown names, other forages, the dairy cow, all 26 feeds written out, and that only what follows from N excreted moves: methane, feed eaten and the production of the concentrate stay exactly the same.
- **Milk content test** (`tests/milk_content_test.py`): the fat and protein defaults of each type of cow and their sources, the two inputs, blank inputs, and that fat moves the feed while protein moves only the N in milk.
- **Methods** `LCADataManager.get_milk_fat_percent(cohort)` and `get_milk_protein_percent(cohort)`.
- **Database table `manure_spreading_nh3_factors`**: ammonia lost by each spreading method, by cohort, each row with its source; the spreading methods `trailing shoe` and `cattle_nid_default`.
- **Spreading ammonia test** (`tests/manure_spreading_nh3_factors_test.py`): every method and cohort with the inventory's factors, seasons and mix of methods written out, the dairy-cow case, and `none`.
- **Database tables `manure_storage_nh3_factors`** (ammonia of the house and the store, by store and cohort, each row with its source) and **`manure_store_names`** (old store names and the names that replace them); `LCADataManager.get_housing_NH3(store, cohort)` and `get_storage_NH3(store, cohort)`.
- **House and store ammonia test** (`tests/manure_storage_nh3_factors_test.py`): every store and cohort with the inventory's factors written out, the dairy-cow case, and the old store names giving the same results with a warning.
- **Database table `methane_conversion_factors`**: all eight values of IPCC 2019 Table 10.12, one row per animal group, milk level and diet, with the milk limits, feed digestibility, fibre and source of each. `is_default` marks the values used. Read by `LCADataManager.get_methane_conversion_factor(cohort, milk_kg_per_year, diet)`; for example `diet="low_quality_forage"` returns 7.0%. Database schema version 4.
- **Enteric rate test** (`tests/enteric_rate_test.py`): the rate on each side of both milk limits, 6.3% for every other cohort whatever its milk, the 2020 dairy cow, and the whole table written out.
- **Database table `volatile_solids_feeds`** (gross energy, organic matter and its digestibility for each feed and animal group, each row with its source), read by `LCADataManager.get_volatile_solids_feed`; `Energy.volatile_solids_per_day(animal)`. `ef_manure_b0` becomes `ef_manure_b0_dairy_cows` and `ef_manure_b0_other_cattle`. The three Eq 10.24 constants stay in the database, marked not used.
- **Manure CH4 test** (`tests/manure_ch4_test.py`): store and pasture CH4 of every cohort with the inventory's B0 and MCF written out, and the dairy cow with the inventory stored share.
- `resource_manager/units.py`, with `SOURCES`: unit, source, date checked and result for every conversion.
- `column_metadata` columns `checked_against`, `checked_on`, `check_result` (blank for the older columns not yet checked); database schema version 2.
- `Allocation` takes an optional `ef_country` (default `"ireland"`), because its two energy values now come from the database. `Allocation()` works as before.
- `tests/constants_test.py`: fails if a number is typed into `lca.py` or the data manager, if a conversion or a moved value lacks a source or a check, or if a database value does not reach every method that uses it.
- **Raw emissions test** (`tests/raw_emissions_test.py`): the four raw totals equal the per-head methods × population, and each kg PO4e result equals raw emission × weight.
- **Storage N2O test** (`tests/storage_n2o_test.py`): direct and indirect equal the per-head methods × population × 44/28, and their sum equals `Total_storage_N2O`.
- **Weight gain test** (`tests/weight_gain_test.py`): every cohort reads its own weight-gain column from the database; the gains are the COHORTS model's, the same under 1 year and from 1 to 2 years.
- **Volatile solids test** (`tests/volatile_solids_test.py`): O'Mara's feed values written out for every cohort, his own worked cow (1,018 kg organic matter a year) reproduced, and grazing + housed VS = whole VS.
- **EF1 test** (`tests/ef1_test.py`): spreading direct N2O equals N to spreading × 0.006 for every cohort of the national herd, every cohort reads 0.006, and the database records one source for EF1 (IPCC 2019 Table 11.1). `tests/spreading_n2o_test.py` now writes out EF1 = 0.006.
- **EF4 test** (`tests/ef4_test.py`): each indirect N2O method equals NH3-N × 0.014 (+ leached N × 0.011 where it includes leaching), every cohort reads 0.014, the eutrophication totals do not read EF4, and the database records one source for EF4.
- **Database table `characterisation_factors_cml`** (method, category, flow, compartment, location, unit, value, status, source_id, reference, note): the CML eutrophication weights, 0.35, 0.42, 3.06 kg PO4e per kg NH3, N, P. Read through `DataManager.characterisation_factors_data`, `models.CharacterisationFactors`, `LCADataManager.get_characterisation_factor_cml` (and `get_eutrophication_nh3`, `get_eutrophication_n_to_water`, `get_eutrophication_p_to_water`).
- **`GrazingStage.urine_n_share(animal)`**: the share of N excreted that is in urine (NID 2026 Annex 3.3.E).
- **Database columns** `ef_prp_n2o_cattle_urine` (0.012), `ef_prp_n2o_cattle_dung` (0.0031), `ef_nex_dung_n_per_kg_dmi_dairy` (0.008), `ef_nex_urine_share_diet_n_slope` (0.1369), `ef_nex_urine_share_intercept` (0.262), source NID 2026, read by name with `Emissions_Factors.value` and with getters on `LCADataManager` (`get_prp_n2o_cattle_urine`, `get_prp_n2o_cattle_dung`, `get_nex_dung_n_per_kg_dmi_dairy`, `get_nex_urine_share_diet_n_slope`, `get_nex_urine_share_intercept`).
- **Grazing N2O test** (`tests/grazing_n2o_test.py`): the urine share and direct N2O of every cohort with the NID numbers written out, the dairy-cow case, a higher-protein grass raising the urine share, and the five database values with their source.
- **EF 3.1 test** (`tests/ef31_test.py`): each EF 3.1 result equals raw emission × the EF 3.1 weight written out, the national 2020 values, and the table's values, locations and source.
- **Database table `characterisation_factors_ef31`** and `tools/extract_ef31.py`; `LCADataManager.get_characterisation_factor_ef31`.
- **Eutrophication test** (`tests/eutrophication_test.py`; also checks the CML table and that the old method names are gone): each eutrophication total equals its NH3-N × 17/14 × 0.35, N × 0.42 and P × 3.06 terms built from the per-head methods, and the database records the three weights with status `workbook`.
- **`ClimateChangeTotals.Total_N2O_Spreading_direct(animal)` and `Total_N2O_Spreading_indirect(animal)`** (kg N2O/yr): direct and indirect N2O from manure spreading, summed over the herd. `Total_N2O_Spreading` is their sum.
- **Spreading N2O test** (`tests/spreading_n2o_test.py`): herd totals equal the per-head values × population × 44/28, built independently of the methods under test. It also covers a dairy-cow case with the factors written out, checks that doubling the population doubles every total, and checks that sheep cohorts in a mixed collection are skipped.
- **Golden outputs test** (`tests/golden_outputs_test.py`, `tests/golden/`): every public method on two input sets, the package example and the national 2020 herd, compared exactly. The expected files change only in a commit that is meant to change results.
- **Database build test** (`tests/database_build_test.py`): rebuilds are identical, the committed file equals a fresh build, and every column and row has a source.
- **N excretion test** (`tests/n_excretion_test.py`): the NID method with its numbers written out, the milk protein input and its default, and the database factors with their sources.

### Known issues (found in the review, not yet changed)
- **The share of P that leaches, 3% (`Frac_P_Leach`),** is from "Cattle feed or bioenergy? Consequential life cycle assessment of biogas feedstock options on dairy farms" (GCB Bioenergy 7, doi:10.1111/gcbb.12189), Table 3. The paper applies it to "all P amendments". Here it is applied to P from fertiliser, spread manure and dung dropped while grazing; the paper does not say whether the last is included.
- **sheep_lca has the same P2O5-as-P error** (`lca.py:583, 1000`), noted for its review. Sheep's statutory rates are in the same table.
- The CML eutrophication weights (0.35, 0.42, 3.06 kg PO4e) are confirmed as CML by the Farm LCA workbook author, but the CML version and document are not held (status `workbook`).
- Ammonia: the ammoniacal N is set back to 60% of the N left at each step. The inventory carries it forward from step to step, adds 10% of the organic N in slurry stores, and counts the dairy cows' collecting yards (0.225 of the ammoniacal N there). None of this is done here.
- `biodigester`: ammonia 0.1 for both house and store (Farm LCA workbook). The house value should be that of a slurry house (0.277). Its methane factor, 0.0959, is that of a leaky, low-quality digester with a gastight digestate store (IPCC 2019 Table 10.17, p. 10.69); a good plant is 0.01. Digestion is to be reviewed as a whole; no herd file uses it.
- Fertiliser other than urea is one figure (`total_n_fert`) at the CAN factor, 24 g NH3 per kg N. The inventory gives ammonium sulphate and other straight N 84 g; about 1% of fertiliser N in 2020, so national fertiliser ammonia is 1.1% below the inventory.
- `cattle_nid_default` uses the 2020 shares of pit, deep bedding and covered slurry for every year, and the 2020 spreading methods. By 2024 only 30% of cattle slurry was spread by splashplate and 50% by trailing shoe; on that mix spreading would lose 27.6 kt NH3-N instead of 30.8. Scenarios can name the method themselves.
- **Hours indoors (livestock_generation) are to be reviewed** (owner, 2026-12-17). A dairy cow is indoors 43.4% of the time here and 32.6% in the inventory (2020, share of manure stored), so she gets too much silage and too little grazed grass: with the inventory's hours she would excrete about 5.4 kg N a year more. Young males of 1-2 years go the other way (23.1 against 51.9%). The hours also set the energy for walking and grazing, so how much each animal eats (above). National N excreted indoors is 3% below the inventory (185.8 against 191.0 kt).
- National N excreted is 6.9% below the inventory (2020; 418.9 against 449.9 kt). Per animal, the dairy cow is 7.9% low (100.0 against 108.5 kg) and other cattle are within 1% (50.3 against 50.0 kg), but there are 7% fewer of them here (standing animals over a year against the June count). Judge it per animal, not on the total.
- Concentrate protein is the figure of 2020 (dairy) or 2023-24 (beef) for every year; as fed, dairy was 16.6% in 2015 and 16.1% in 2024. The NID does not say whether it converts its figure to dry matter in its own calculation.
- The CO2e and PO4e of producing the concentrate (0.56 and 0.00708 kg per kg) are the same for dairy and beef concentrate. A feed with more protein can have another footprint.
- Silage is taken to be all the forage eaten indoors and none of that eaten outdoors. The inventory's diets have less silage than the time indoors suggests (dairy cow 27.6% of forage energy, 2020; IIR 2026 Annex E, Table E.6).
- The N excreted by an animal is split between house and pasture by time, at the protein of its whole year's diet, although the grass eaten outdoors holds more protein than silage.
- The 18.5% protein of `irish_grass` in `grass_database` is no longer read for that forage, but still counts in the `average` forage.
- N that leaches from the manure store is not counted, as in the inventory (CRT 2026 Table 3.B(b): not occurring). The IPCC default is 3.5% of the N in deep bedding and 2% in a solid heap (2019 Refinement, Table 10.22); tanks and pits lose none. With it, about 1 kt N would leach from the national 2020 store; CH4 and N2O together would rise by 0.001%.
- Forage digestibility is a calibrated 70% for all forage and all year (above). A housed animal eats no less digestible feed than a grazing one, so a scenario that changes the hours indoors changes feed intake and enteric CH4 only through the energy for walking and grazing (above), not through feed quality. Working out feed by the inventory's INRA energy system is a possible later project.
- The combined N2O factor of grazing is now 0.00845, against the NID's 0.0086.
- Manure CH4 with the current livestock_generation hours indoors is above the inventory (a dairy cow 17.75 against 13.63 kg; all cattle 65.1 against 53.4 kt). The hours should become the inventory's stored share of manure (NID 2026 Annex 3.3 Table 3.3.D.1), in livestock_generation.
- Manure CH4 of young cattle stays above NID 2026 even then (2020: 29.5 against 23.9 kt; under 1 year 10.6 against 8.2, over 1 year 18.9 against 15.7). Two causes: they eat more here, and their feed is less digestible here: about 72% by O'Mara's beef feeds, against about 77% implied by the inventory's figures. With the digestibilities of NID 2026 p. 176 (silage 70%, grazed grass 80%, concentrate 80%) young cattle would fall to 26.2 kt, but dairy cows would go from 3% to 9% below the inventory. Kept as it is: the forage stays at the calibrated 70% (above).
- The inventory lowered its young cattle between editions: 2020 enteric CH4 of a male calf 34.6 kg (NIR 2024), 27.6 (NID 2026), 29.5 here; of a female calf 31.8, 23.0, 27.0 here. All cattle, enteric: 424 kt here, 450 (NIR 2024), 432 (NID 2026).
- Part of the growth of cattle over 2 years gets no feed. Their gain is spread over a full year (Henn et al. 2023), but the herd numbers are also already reduced for the part of the year they are present, so the part year counts twice in the feed for growth. A DxD steer slaughtered at about 820 days (2020) gains about 65 kg in its third year and is fed for about 16 kg. The average weights are right. Feeding the 1-2 year gain instead would raise national 2020 enteric CH4 by 6.6 kt (423.7 → 430.3; NID 2026 432.1), all of it in cattle over 2 years. Cattle over 1 year are already 9% above the inventory (135.2 against 123.9 kt). Kept as it is, to be looked at with the feed of young cattle as a whole.
- The enteric CH4 rate of dairy cows changes in steps, as printed by the IPCC: a cow that passes 5,000 kg milk a year drops 3.1% in CH4 at once, and one that passes 8,500 kg drops 4.8%. A scenario that crosses a limit shows the jump.
- **Enteric CH4: cows are below the inventory and other cattle above it; the total is close (2020).**

  | kt CH4 | here | NID 2026 | difference |
  |---|---|---|---|
  | dairy cows | 164.6 | 181.3 | −9% |
  | suckler cows | 62.8 | 69.2 | −9% |
  | other cattle | 196.3 | 181.7 | +8% |
  | all cattle | 423.7 | 432.1 | −2% |

  - A dairy cow gives 108.9 kg a year, against 119.9. A little over a third of the gap is feed: she eats 263.5 MJ a day, against 273.1. The rest is the rate: the inventory's published figures work out at 6.69% of feed energy for dairy cattle (CRT 2026 Table 3.A, CH4 ÷ gross energy), although its text states 6.5 or 6.3%. Here it is 6.3% at her milk yield.
  - The rate stays at the stated value, IPCC 2019 Table 10.12 (decided 2026-12-21): a rate worked back from published results is not a source.
- O'Mara's feed values are for 2003, with one concentrate mix per animal group, used for every `con_type`.
- The milk / meat allocation uses the gross energy in the products (2.5 and 12.36 MJ per kg). The International Dairy Federation standard (Bulletin 520/2022) uses the net energy the animal needs to make them: 3.1 MJ per kg of fat and protein corrected milk, and per kg live weight 15 for cows, 11 for heifers and fattened calves. On the workbook's example farm that would give milk 88.5% instead of 87.5%.
- The concentrate's dry matter, 85% as fed, is expert judgement: the figure of the Farm LCA workbook, which gives no source. Teagasc (2023) assumes 90% and expects 87% to 91%.
- The `average` forage, used when `forage` is blank, is the mean of 32 grasses and forages, most of them tropical. Irish herds should name `irish_grass`.
- Nine footprints of bought inputs are recorded as expert judgement until their origin is confirmed (*Changed*, "Footprints of bought inputs marked as ecoinvent"). The package does not read them.
