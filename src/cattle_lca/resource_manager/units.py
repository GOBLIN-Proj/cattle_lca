"""Unit conversions for cattle_lca, kept in one place (the same pattern as landcover_lca and landcover_assignment).

This module holds conversions only: numbers that turn one unit into another and do not depend on the country, the year
or the animal. Every other value (emission factors, equation coefficients, feed and animal data) is in the package
database, with its source in the ``column_metadata`` table.

Each constant has an entry in ``SOURCES``: its unit, its source, when it was last checked against that source, and the
result. The results are the ones used in ``column_metadata``:

- ``current``: equals the latest edition of its source;
- ``superseded``: a newer edition gives another value;
- ``differs from inventory``: Ireland's inventory uses another value;
- ``not traced``: no primary source found yet.

To add a constant, add it here with its entry; ``tests/constants_test.py`` checks that none is missing.
"""

# molecular-weight ratios
C_TO_CO2 = 44 / 12  # kg C to kg CO2
N2O_N_TO_N2O = 44 / 28  # kg N2O-N to kg N2O
NH3_N_TO_NH3 = 17 / 14  # kg NH3-N to kg NH3
P_TO_P2O5 = (2 * 30.973762 + 5 * 15.999) / (2 * 30.973762)  # kg P to kg P2O5 (2.2913)
K_TO_K2O = (2 * 39.0983 + 15.999) / (2 * 39.0983)  # kg K to kg K2O (1.2046)

# methane
CH4_KG_PER_M3 = 0.67  # m3 CH4 to kg CH4
CH4_ENERGY_MJ_PER_KG = 55.65  # MJ per kg CH4

# milk
MILK_KG_PER_LITRE = 1.0297  # litres of milk to kg

# time
DAYS_PER_YEAR = 365
HOURS_PER_DAY = 24

# mass
G_PER_KG = 1000

# powers of ten: the IPCC prints some coefficients as "4.092 x 10^-3". The database holds the printed number (4.092),
# so it can be checked by eye, and the data manager applies the power on read.
PER_THOUSAND = 10**-3
PER_HUNDRED_THOUSAND = 10**-5

_CHECKED = "2026-12-15"


def _source(unit, source, check_result="current", checked_on=_CHECKED):
    return {"unit": unit, "source": source, "checked_on": checked_on, "check_result": check_result}


SOURCES = {
    "C_TO_CO2": _source("kg CO2 (kg C)-1", "Molecular weights, 44/12"),
    "N2O_N_TO_N2O": _source(
        "kg N2O (kg N2O-N)-1", "Molecular weights, 44/28; IPCC 2019 Refinement, Vol. 4, Ch. 11, p. 11.11"),
    "NH3_N_TO_NH3": _source("kg NH3 (kg NH3-N)-1", "Molecular weights, 17/14"),
    "P_TO_P2O5": _source(
        "kg P2O5 (kg P)-1",
        "Molecular weights, P2O5 / 2 P, IUPAC standard atomic weights (P 30.973762, O 15.999); Teagasc Fertiliser Use "
        "Survey 2005-2015 (Dillon et al. 2018), appendix: 2.291", checked_on="2026-12-22"),
    "K_TO_K2O": _source(
        "kg K2O (kg K)-1",
        "Molecular weights, K2O / 2 K, IUPAC standard atomic weights (K 39.0983, O 15.999); Teagasc Fertiliser Use "
        "Survey 2005-2015 (Dillon et al. 2018), appendix: 1.205", checked_on="2026-12-22"),
    "CH4_KG_PER_M3": _source(
        "kg CH4 (m3 CH4)-1",
        "IPCC Vol. 4, Ch. 10, Eq 10.23: 2006 Guidelines p. 10.41-10.42; 2019 Refinement p. 10.64 (same value)"),
    "CH4_ENERGY_MJ_PER_KG": _source(
        "MJ (kg CH4)-1",
        "IPCC Vol. 4, Ch. 10, Eq 10.21: 2006 Guidelines p. 10.31; 2019 Refinement p. 10.47 (same value)"),
    "MILK_KG_PER_LITRE": _source(
        "kg l-1",
        "NID 2026 Annex 3.3 Table 3.3.J (ii), worked out: milk yield per cow in kg / in L, 1.02969 every year 1990-2024. "
        "Was 1.033 (Farm LCA workbook, Milking_cows!K4, no source)", checked_on="2026-12-27"),
    "DAYS_PER_YEAR": _source("day year-1", "Calendar; IPCC Vol. 4, Ch. 10, Eq 10.21 and 10.23 use 365"),
    "HOURS_PER_DAY": _source("hour day-1", "Definition"),
    "G_PER_KG": _source("g kg-1", "Definition"),
    "PER_THOUSAND": _source("dimensionless", "Power of ten, 10^-3"),
    "PER_HUNDRED_THOUSAND": _source("dimensionless", "Power of ten, 10^-5"),
}
