# 🐮 Cattle_lca, a lifecycle assessment tool for livestock systems
[![license](https://img.shields.io/badge/License-MIT-red)](https://github.com/GOBLIN-Proj/cattle_lca/blob/0.1.0/LICENSE)
[![python](https://img.shields.io/badge/python-3.9-blue?logo=python&logoColor=white)](https://github.com/GOBLIN-Proj/cattle_lca)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

 Based on the [GOBLIN](https://gmd.copernicus.org/articles/15/2239/2022/) (**G**eneral **O**verview for a **B**ackcasting approach of **L**ivestock **IN**tensification) LifeCycle Analysis tool, the Cattle_lca module decouples this module making it an independent distribution package.

 The package is shipped with key data for emissions factors, concentrate feed inputs, animal features, grassland parameters and upstream emissions. 

 Currently parameterised for Ireland, but the database can be updated with additional emissions factor contexts, which are selected able with an emissions factor key. 

 Final results are output as a dictionary object capturing emissions for:

    -   enteric_ch4
    -   manure_management_N2O
    -   manure_management_CH4
    -   manure_applied_N
    -   N_direct_PRP
    -   N_indirect_PRP
    -   N_direct_fertiliser
    -   N_indirect_fertiliser
    -   soils_CO2
    -   soil_organic_N_direct
    -   soil_organic_N_indirect
    -   soil_inorganic_N_direct
    -   soil_inorganic_N_indirect
    -   soil_histosol_N_direct
    -   crop_residue_direct
    -   soil_N_direct
    -   soil_N_indirect
    -   soils_N2O

Note, that the soil_histosol_N_direct and crop_residue_direct category will be 0. Estimation of the soils N2O direct emissions from histosols uses requires the land use data. Emissions can be included using the [landcover_lca](https://github.com/GOBLIN-Proj/landcover_lca) module and the [crop_lca](https://github.com/GOBLIN-Proj/crop_lca) module.

## Installation

Install from git hub. 

```bash
pip install "cattle_lca@git+https://github.com/GOBLIN-Proj/cattle_lca.git@main" 

```

Install from PyPI. 

```bash
pip install cattle_lca

```

## Usage
The example runs the national cattle herd of 2020 (6.83 million head, the herd grassland_production uses) and compares the results with Ireland's national inventory for that year (NID 2026 and CRT 2026). The time indoors is the inventory's: the share of the year's manure that is stored, for example 32.6% for a dairy cow, or 7.8 hours a day. Fertiliser, urea and lime are the national amounts of 2020, for all farming. The same code is in `tests/example.py`.

```python
"""National cattle emissions in Ireland, 2020, against the national inventory (NID 2026 and CRT 2026)."""
import pandas as pd
from cattle_lca.resource_manager.models import load_livestock_data, load_farm_data
from cattle_lca.lca import ClimateChangeTotals

# kt a year, 2020. The first four are for cattle. Fertiliser, urea and lime are for all farming, as in farm_data().
INVENTORY_KT = {
    "enteric_ch4": 432.130,                 # CRT 2026 Table 3.A, 3.A.1
    "manure_management_CH4": 53.376,        # CRT 2026 Table 3.B(a), 3.B.1
    "manure_management_N2O_direct": 0.994,  # CRT 2026 Table 3.B(b), 3.B.1
    "N_direct_PRP": 3.499,                  # N at pasture (CRT Table 3.B(b)) x 0.0086 (NID Annex 3.3.F) x 44/28
    "N_direct_fertiliser": 7.235,           # CRT 2026 Table 3.D, 3.D.1.a
    "soils_CO2": 509.661,                   # CRT 2026 Table 3.G-J: lime 399.483, urea 110.178
}
GWP = {"CH4": 28, "N2O": 265, "CO2": 1}  # kg CO2e per kg, IPCC AR5, 100 years, as in the inventory


def livestock_data():
    """One row per cohort: the national herd of 2020."""
    # cohort, number of animals, weight (kg), milk (litres a day), concentrate (kg a day)
    herd = pd.DataFrame([
        ("dairy_cows", 1511850, 538, 14.953, 2.993),
        ("suckler_cows", 953000, 600, 1.411, 0.843),
        ("bulls", 50950, 773, 0, 0.654),
        ("DxD_calves_m", 248603, 171.4, 0, 1),
        ("DxD_calves_f", 353737, 138.55, 0, 1),
        ("DxB_calves_m", 320162, 176.875, 0, 1),
        ("DxB_calves_f", 318938, 158.625, 0, 1),
        ("BxB_calves_m", 405995, 211.55, 0, 1),
        ("BxB_calves_f", 404151, 175.05, 0, 1),
        ("DxD_heifers_less_2_yr", 346588, 335.65, 0, 0),
        ("DxD_steers_less_2_yr", 239469, 434.2, 0, 0),
        ("DxB_heifers_less_2_yr", 308322, 395.875, 0, 0),
        ("DxB_steers_less_2_yr", 309256, 450.625, 0, 0),
        ("BxB_heifers_less_2_yr", 390849, 445.15, 0, 0),
        ("BxB_steers_less_2_yr", 392329, 554.65, 0, 0),
        ("DxD_heifers_more_2_yr", 10467, 481.65, 0, 0),
        ("DxD_steers_more_2_yr", 58237, 592.975, 0, 0),
        ("DxB_heifers_more_2_yr", 20215, 527.275, 0, 0),
        ("DxB_steers_more_2_yr", 71218, 624, 0, 0),
        ("BxB_heifers_more_2_yr", 56568, 603.925, 0, 0),
        ("BxB_steers_more_2_yr", 62664, 751.75, 0, 0),
    ], columns=["cohort", "pop", "weight", "daily_milk", "con_amount"])

    # Share of the year's manure that is stored, 2020: NID 2026 Annex 3.3 Table 3.3.D.1. It sets the hours indoors.
    stored = {"dairy": 0.3260, "suckler": 0.4274, "bulls": 0.3308, "calves_m": 0.5997, "calves_f": 0.5812,
              "steers": 0.4334, "heifers": 0.4663}
    share = herd["cohort"].map(lambda cohort: next(stored[group] for group in stored if group in cohort))

    return herd.assign(
        ef_country="ireland", farm_id=2020, year=2020,
        t_indoors=24 * share, t_outdoors=24 - 24 * share, t_stabled=0,
        forage="irish_grass", grazing="pasture", con_type="concentrate",
        mm_storage="cattle_nid_default",      # the inventory's mix of slatted pits and deep bedding
        daily_spreading="cattle_nid_default",  # the inventory's mix of spreading methods
        wool=0, n_sold=0, n_bought=0,
    )


def farm_data():
    """Fertiliser and lime used in Ireland in 2020, kg."""
    return pd.DataFrame({
        "ef_country": ["ireland"],
        "farm_id": [2020],
        "year": [2020],
        "urea_n_fert": [43976000],         # kg N in urea: IIR 2026 Annex E Table E.4
        "total_urea_abated": [19984000],   # kg N in protected urea: the same table
        "an_n_fert": [315549000],          # kg N in CAN, compounds and all other fertiliser: the same table
        "total_urea_kg": [150243000],      # kg urea, not N: CRT 2026 Table 3.G-J
        "total_lime_kg": [907916000],      # kg limestone: CRT 2026 Table 3.G-J
        "total_p_fert": [44259000],        # kg elemental P (not P2O5): CSO Fertiliser Sales
        "total_k_fert": [118016000],       # kg elemental K (not K2O): CSO Fertiliser Sales
        "diesel_kg": [0],
        "elec_kwh": [0],
    })


def national_emissions():
    """The climate change results, kg of each gas a year."""
    # one collection of animals and one farm for each farm_id; here the country is one farm
    animals = load_livestock_data(livestock_data())[2020]["animals"]
    farm = load_farm_data(farm_data())[0]
    fertiliser = {
        "total_urea": farm.urea_n_fert,
        "total_urea_abated": farm.total_urea_abated,
        "total_n_fert": farm.an_n_fert,
    }

    climate = ClimateChangeTotals("ireland")
    kg = {row: 0 for row in climate.create_emissions_dictionary([2020])}  # the names of the results, all 0

    kg["enteric_ch4"] = climate.CH4_enteric_ch4(animals)
    kg["manure_management_CH4"] = climate.CH4_manure_management(animals)
    kg["manure_management_N2O"] = climate.Total_storage_N2O(animals)  # direct and indirect

    # Manure spread on land: the direct part has its own row, the indirect part goes into soil_organic_N_indirect.
    kg["manure_applied_N"] = climate.Total_N2O_Spreading_direct(animals)
    kg["N_direct_PRP"] = climate.N2O_total_PRP_N2O_direct(animals)
    kg["N_indirect_PRP"] = climate.N2O_total_PRP_N2O_indirect(animals)

    # Amounts are passed by name.
    kg["N_direct_fertiliser"] = climate.N2O_direct_fertiliser(**fertiliser)
    kg["N_indirect_fertiliser"] = climate.N2O_fertiliser_indirect(**fertiliser)
    kg["soils_CO2"] = climate.CO2_soils_GWP(total_urea=farm.total_urea_kg, total_lime=farm.total_lime_kg)

    # Add up the soil N2O.
    kg["soil_organic_N_direct"] = kg["manure_applied_N"] + kg["N_direct_PRP"]
    kg["soil_organic_N_indirect"] = kg["N_indirect_PRP"] + climate.Total_N2O_Spreading_indirect(animals)
    kg["soil_inorganic_N_direct"] = kg["N_direct_fertiliser"]
    kg["soil_inorganic_N_indirect"] = kg["N_indirect_fertiliser"]
    kg["soil_N_direct"] = kg["soil_organic_N_direct"] + kg["soil_inorganic_N_direct"]
    kg["soil_N_indirect"] = kg["soil_organic_N_indirect"] + kg["soil_inorganic_N_indirect"]
    kg["soils_N2O"] = kg["soil_N_direct"] + kg["soil_N_indirect"]

    # The inventory gives storage N2O for cattle as the direct part only, so it is kept apart for the comparison.
    kg["manure_management_N2O_direct"] = climate.Total_storage_N2O_direct(animals)
    return kg


def gas(row):
    return next((name for name in ("CH4", "CO2") if name in row.upper()), "N2O")


def mt_co2e(kt):
    """Mt CO2e of the rows that the inventory also gives."""
    return sum(kt[row] * GWP[gas(row)] for row in INVENTORY_KT) / 1000


def main():
    kt = {row: kg / 1e6 for row, kg in national_emissions().items()}

    print("Ireland, 2020, kt a year")
    for row, value in kt.items():
        print(f"{row:<30}{gas(row)}{value:>10.3f}")

    print()
    print(f"{'Against the inventory':<30}{'gas':<5}{'here':>9}{'inventory':>11}{'difference':>12}")
    for row, inventory in INVENTORY_KT.items():
        print(f"{row:<30}{gas(row):<5}{kt[row]:>9.2f}{inventory:>11.2f}{kt[row] / inventory - 1:>+12.1%}")
    here, inventory = mt_co2e(kt), mt_co2e(INVENTORY_KT)
    print(f"{'total, Mt CO2e':<35}{here:>9.2f}{inventory:>11.2f}{here / inventory - 1:>+12.1%}")


if __name__ == "__main__":
    main()
```

It prints:

```text
Ireland, 2020, kt a year
enteric_ch4                   CH4   424.945
manure_management_N2O         N2O     1.649
manure_management_CH4         CH4    58.637
manure_applied_N              N2O     1.317
N_direct_PRP                  N2O     3.316
N_indirect_PRP                N2O     0.628
N_direct_fertiliser           N2O     7.240
N_indirect_fertiliser         N2O     0.964
soils_CO2                     CO2   509.661
soil_organic_N_direct         N2O     4.632
soil_organic_N_indirect       N2O     1.515
soil_inorganic_N_direct       N2O     7.240
soil_inorganic_N_indirect     N2O     0.964
soil_histosol_N_direct        N2O     0.000
crop_residue_direct           N2O     0.000
soil_N_direct                 N2O    11.873
soil_N_indirect               N2O     2.479
soils_N2O                     N2O    14.352
manure_management_N2O_direct  N2O     0.895

Against the inventory         gas       here  inventory  difference
enteric_ch4                   CH4     424.95     432.13       -1.7%
manure_management_CH4         CH4      58.64      53.38       +9.9%
manure_management_N2O_direct  N2O       0.89       0.99      -10.0%
N_direct_PRP                  N2O       3.32       3.50       -5.2%
N_direct_fertiliser           N2O       7.24       7.24       +0.1%
soils_CO2                     CO2     509.66     509.66       +0.0%
total, Mt CO2e                         17.08      17.21       -0.7%
```

**How to read the comparison:**

- Only the results that the inventory also gives for cattle, or for all fertiliser and lime, are compared. The inventory gives N2O from spread manure and indirect N2O for all livestock together, so those have no row.
- The inventory figure for `N_direct_PRP`, N2O from grazing cattle, is not printed there. It is worked out from the N that cattle leave at pasture and the inventory's factor.
- Lime and urea agree exactly because the amounts and the factors are the inventory's own.
- The known reasons for the other differences are under *Known issues* in the [changelog](https://github.com/GOBLIN-Proj/cattle_lca/blob/main/CHANGELOG.md).

**Manure storage and spreading:** where `mm_storage` or `daily_spreading` is missing or blank, cattle get `cattle_nid_default`, the inventory's mix of stores and of spreading methods.

**Fertiliser, lime, diesel and electricity:** pass the amounts by name, as in the example (`total_urea=...`). Without the names Python raises an error, so two amounts cannot be swapped by mistake.

**N excretion** follows the national inventory method (NID 2026 Annex 3.3.E, Eq 10.31-10.33): N intake from gross energy and crude protein, minus the N retained in milk and liveweight gain, for each cohort.

**Milk fat and protein:** the animal data can carry two optional columns, `milk_fat` and `milk_protein` (% of milk). Fat sets the energy the cow needs for her milk, and so how much she eats; protein sets the N that leaves in the milk. Where a column is missing or blank, the database default is used: dairy cows 4.20% fat and 3.55% protein (Ireland 2020, NID 2026 Annex 3.3 Table 3.3.J (ii)), suckler cows 3.6% and 3.2% (O'Mara 2006).

**Silage:** the animal data can carry an optional column, `silage`, the silage eaten indoors: `average_grass_silage` (12% protein, the default when missing or blank), `good_grass_silage` (14%), `maize_silage` (8%), `red_clover_silage` (15%) or `whole_crop_wheat_silage` (9%). It sets the protein of the forage for the share of time indoors, and so the N excreted; outdoors, `irish_grass` is grazed grass (18%). Any other `forage` keeps its own protein all year unless a silage is named. Values: Teagasc, *Nutritional Characteristics of Feed Ingredients for Ruminants* (2026).

**Concentrate:** with `con_type` `concentrate`, each cohort eats dairy or beef concentrate (table `concentrate_by_cohort`): dairy cows, dairy-bred heifers and heifer calves 18.9% protein of dry matter (the inventory's 16.1% as fed), every other cohort 17.8% (IGFA, beef rations, 15.1% as fed). Any other `con_type` keeps its own protein.

**Phosphorus:** P excreted is the statutory rate per animal, kg P a year, from the Nitrates Regulations (S.I. 42/2025, Schedule 2 Table 6; table `p_excretion_by_cohort`). Dairy cows are banded by milk yield (12, 13.6 or 15.8 kg P), suckler cows and cattle over 2 years 10, cattle under 2 years 8 (female) or 9 (male), calves 2.9. It is split between pasture and the field by time outdoors and indoors; 3% leaches.

**Database:** `src/cattle_lca/database/cattle_database_<version>.db` is built by `tools/build_database.py` from `data_sources/`, and records a source for every value (see [data sources](https://github.com/GOBLIN-Proj/cattle_lca/blob/main/docs/data_sources.md)).

## License
This project is licensed under the terms of the MIT license.
